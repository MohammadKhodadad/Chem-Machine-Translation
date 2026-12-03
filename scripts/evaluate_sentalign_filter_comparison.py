from __future__ import annotations

import argparse
import json
import math
import time
from collections import defaultdict
from dataclasses import asdict, replace
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path

from evaluate_parallel_manifest import ParallelRowsLoader

SIDES = ("source", "reference", "prediction")


def alignment_inputs(row, segmenter):
    inputs = {}
    for side, language in (("source", row["source_language"]),
                           ("reference", row["target_language"])):
        text = row[f"{side}_text"]
        if row[side] != language + ":" + sha256(text.encode("utf-8")).hexdigest():
            raise ValueError(f"Saved text hash differs for {row['case_id']}/{side}.")
        spans, previous_end = [], 0
        for sentence in segmenter.segment(text, language):
            start = text.find(sentence, previous_end)
            if not sentence.strip() or start < 0 or text[previous_end:start].strip():
                raise ValueError("Segmentation must preserve original text and sentence order.")
            previous_end = start + len(sentence)
            spans.append({"text": sentence, "start": start, "end": previous_end})
        if text[previous_end:].strip():
            raise ValueError("Segmentation must preserve original text and sentence order.")
        inputs[side] = spans
    return inputs


def describe_alignment(inputs, links):
    summary = {"paired_links": sum(bool(link["src"] and link["trg"]) for link in links)}
    summary["merged_links"] = sum(
        bool(link["src"] and link["trg"])
        and (len(link["src"]) > 1 or len(link["trg"]) > 1) for link in links
    )
    for side, indices_key in (("source", "trg"), ("reference", "src")):
        indices = [index for link in links for index in link[indices_key]]
        if sorted(indices) != list(range(len(inputs[side]))):
            raise ValueError("Alignment must cover every original sentence exactly once.")
        total = sum(len("".join(span["text"].split())) for span in inputs[side])
        paired = sum(
            len("".join(inputs[side][index]["text"].split()))
            for link in links if link["src"] and link["trg"] for index in link[indices_key]
        )
        summary[side] = {
            "sentences": len(inputs[side]), "nonwhitespace_characters": total,
            "paired_nonwhitespace_characters": paired,
            "paired_text_percentage": 100 * paired / total if total else None,
        }
    return {"sentences": inputs, "links": links, "summary": summary}


def render_alignment_review(report):
    if not report.get("completed"):
        raise ValueError("Only completed alignment comparisons can be exported for review.")
    names = ("baseline", "stanza_original_cap", "stanza_expanded_cap")
    lines = [
        "# SentAlign Segmentation And Merge Test", "",
        "Original source-reference inputs only; no new translations or COMET scores.",
        "Coverage measures how much text was paired, not whether the pairing is correct.",
        "The cases were selected for length/merge risks, not as a random accuracy sample.",
        "Original sentence slices are shown without corrections or normalization.", "",
        f"Baseline SHA-256: `{report['baseline_sha256']}`.", "",
        "## Coverage Comparison", "",
        "Percentages are paired non-whitespace characters, shown as source / reference.", "",
        "| Case | Direction | Baseline | Stanza, original cap | Stanza, expanded cap |",
        "| --- | --- | --- | --- | --- |",
    ]
    totals = {name: {side: [0, 0] for side in ("source", "reference")} for name in names}
    for row in report["results"]:
        cells = []
        for name in names:
            result = row["variants"][name]
            summary = describe_alignment(result["sentences"], result["links"])["summary"]
            if summary != result["summary"]:
                raise ValueError("Saved alignment summary does not match its links.")
            values = []
            for side in ("source", "reference"):
                counts = summary[side]
                totals[name][side][0] += counts["paired_nonwhitespace_characters"]
                totals[name][side][1] += counts["nonwhitespace_characters"]
                value = counts["paired_text_percentage"]
                values.append(f"{value:.1f}%" if value is not None else "NA")
            cells.append(" / ".join(values))
        lines.append(f"| {row['case_id']} | {row['direction']} | " + " | ".join(cells) + " |")
    cells = []
    for name in names:
        cells.append(" / ".join(
            f"{100 * paired / total:.1f}%" if total else "NA"
            for paired, total in totals[name].values()
        ))
    lines.extend(["| Pooled characters | All | " + " | ".join(cells) + " |", "",
                  "## Expanded-Cap Links", "",
                  "All links are included, including unmatched spans. Indices below are 1-based;",
                  "character offsets in the JSON report are 0-based. Baseline link references",
                  "overlap the same original reference text (source text for source-only gaps).",
                  ""])
    for row in report["results"]:
        lines.extend([f"### {row['case_id']}: {row['direction']}", ""])
        baseline = row["variants"]["baseline"]
        updated = row["variants"]["stanza_expanded_cap"]
        for number, link in enumerate(updated["links"], 1):
            state = "paired" if link["src"] and link["trg"] else "unmatched"
            side, key = ("reference", "src") if link["src"] else ("source", "trg")
            spans = [updated["sentences"][side][index] for index in link[key]]
            previous = [
                str(index + 1) for index, old in enumerate(baseline["links"])
                if any(
                    sentence["start"] < span["end"] and span["start"] < sentence["end"]
                    for part in old[key] for sentence in [baseline["sentences"][side][part]]
                    for span in spans
                )
            ]
            lines.extend([f"#### Link {number}: {state}", "",
                          f"Overlapping baseline links: {', '.join(previous) or 'none'}.", ""])
            for side, key in (("source", "trg"), ("reference", "src")):
                indices = link[key]
                label = ", ".join(str(index + 1) for index in indices) or "none"
                lines.extend([f"{side.title()} sentences: {label}.", ""])
                if indices:
                    text = "\n\n".join(updated["sentences"][side][index]["text"]
                                       for index in indices)
                    lines.extend(["~~~~text", text, "~~~~", ""])
    return "\n".join(lines)


def validate_alignment_resume(saved, expected):
    for key in ("baseline_sha256", "seed", "torch_threads", "versions"):
        if saved.get(key) != expected[key]:
            raise ValueError(f"Cannot resume: {key} changed.")
    if len(saved["results"]) != len(expected["results"]):
        raise ValueError("Cannot resume: selected cases changed.")
    for actual, original in zip(saved["results"], expected["results"], strict=True):
        if any(actual.get(key) != value for key, value in original.items() if key != "variants"):
            raise ValueError("Cannot resume: selected cases or original texts changed.")
        if actual["variants"].get("baseline") != original["variants"]["baseline"]:
            raise ValueError("Cannot resume: baseline links changed.")
        for name, result in actual["variants"].items():
            if name != "baseline" and name not in saved["variants"]:
                raise ValueError("Cannot resume: variant settings missing.")
            summary = describe_alignment(result["sentences"], result["links"])["summary"]
            if summary != result["summary"]:
                raise ValueError("Cannot resume: saved alignment summary changed.")
    for name, config in saved["variants"].items():
        settings = {key: value for key, value in config.items() if key != "backend_config"}
        if settings != expected["variants"].get(name):
            raise ValueError("Cannot resume: variant settings changed.")


def compare_alignments(baseline_path, output_path, encoder, max_concatenations=8, *, resume=False):
    import gc
    from importlib.metadata import version

    import numpy as np
    import torch

    from chem_machine_translation.evaluation.aligned_comet import (
        SentAlignCometConfig,
        SentAlignCometScorer,
        SpacySentenceSegmenter,
    )

    if output_path.exists() and not resume:
        raise FileExistsError(f"Preserving existing comparison: {output_path}")
    if resume and not output_path.exists():
        raise FileNotFoundError("Cannot resume without an existing comparison report.")
    if not Path(encoder).is_dir():
        raise FileNotFoundError(f"A local copy of the baseline encoder is required: {encoder}")
    original = baseline_path.read_bytes()
    baseline = json.loads(original)
    if not baseline.get("completed"):
        raise ValueError("The baseline report must be completed.")
    base_config = SentAlignCometConfig(**{
        **baseline["filtered_config"], "alignment_model": str(Path(encoder).resolve()),
    })
    configs = {
        name: replace(base_config, segmenter_backend="stanza", segmenter_models={},
                      max_concatenations=cap)
        for name, cap in (("stanza_original_cap", base_config.max_concatenations),
                          ("stanza_expanded_cap", max_concatenations))
    }
    torch.set_num_threads(baseline.get("torch_threads", 4))
    seed = baseline.get("seed", 42)
    torch.manual_seed(seed)
    np.random.seed(seed)
    report = {
        "completed": False, "started_at": datetime.now(timezone.utc).isoformat(),
        "baseline_report": baseline_path.as_posix(),
        "baseline_sha256": sha256(original).hexdigest(),
        "protocol": "Original source-reference links only; no COMET or new translations. "
                    "Saved spaCy baseline versus learned segmentation at the original and expanded "
                    "merge caps. Coverage and similarity do not establish semantic correctness.",
        "seed": seed, "torch_threads": torch.get_num_threads(),
        "versions": {name: version(name) for name in ("sentalign", "stanza", "transformers")},
        "variants": {name: asdict(config) for name, config in configs.items()}, "results": [],
    }
    legacy = SpacySentenceSegmenter(base_config.segmenter_models)
    for row in baseline["results"]:
        inputs = alignment_inputs(row, legacy)
        links = row["filtered_details"]["config"]["source_alignment"]["links"]
        report["results"].append({
            **{key: row.get(key) for key in (
                "case_id", "dataset", "direction", "source_language", "target_language",
                "doc_id", "source_id", "manifest_line", "source", "reference",
                "source_text", "reference_text",
            )},
            "variants": {"baseline": describe_alignment(inputs, links)},
        })
    output_path.parent.mkdir(parents=True, exist_ok=True)
    if resume:
        saved = json.loads(output_path.read_text(encoding="utf-8"))
        validate_alignment_resume(saved, report)
        report = saved
        report["resumed_at"] = datetime.now(timezone.utc).isoformat()

    def save():
        temporary = output_path.with_suffix(output_path.suffix + ".tmp")
        temporary.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False),
                             encoding="utf-8")
        temporary.replace(output_path)

    for name, config in configs.items():
        if all(name in row["variants"] for row in report["results"]):
            print(f"Already completed: {name}", flush=True)
            continue
        report["variants"].setdefault(name, asdict(config))
        scorer = SentAlignCometScorer(config)
        for original_row, row in zip(baseline["results"], report["results"], strict=True):
            if name in row["variants"]:
                continue
            started = time.perf_counter()
            inputs = alignment_inputs(original_row, scorer.segmenter)
            scorer._alignment_audits = []
            scorer._align([span["text"] for span in inputs["reference"]],
                          [span["text"] for span in inputs["source"]])
            audit = scorer._alignment_audits[-1]
            result = describe_alignment(inputs, audit["links"])
            result["audit"] = {key: value for key, value in audit.items() if key != "links"}
            result["seconds"] = time.perf_counter() - started
            row["variants"][name] = result
            report["variants"][name]["backend_config"] = scorer.aligner.config.to_dict()
            save()
            print(json.dumps({"case_id": row["case_id"], "variant": name,
                              **result["summary"], "seconds": result["seconds"]}), flush=True)
        del scorer
        gc.collect()
    report["completed"] = True
    report["finished_at"] = datetime.now(timezone.utc).isoformat()
    save()
    return report


def select_cases(audit):
    grouped = defaultdict(lambda: defaultdict(list))
    for record in audit["records"]:
        sides = [audit["text_audits"][record[side]] for side in ("source", "reference")]
        if any(side["sentence_count"] == 0 or side["sentence_count"] > 1000
               or side["max_sentence_embedding_tokens"] > 8192 for side in sides):
            continue
        direct = any(side["max_sentence_tokens"] > 510 for side in sides)
        merge = any(side["max_word_eligible_local_span_tokens"] > 510 for side in sides)
        stratum = "overlong_sentence" if direct else "merge_risk" if merge else "safe"
        eligible_long = sum(sentence["words"] <= 110 for side in sides
                            for sentence in side["overlong_sentences"])
        key = (-eligible_long, abs(min(side["full_tokens"] for side in sides) - 1200),
               record["dataset"], record["direction"], record["manifest_line"])
        grouped[sides[1]["language"]][stratum].append((key, record))
    selected = []
    for language, strata in sorted(grouped.items()):
        for values in strata.values():
            values.sort(key=lambda item: item[0])
        used_documents, used_references = set(), set()
        for slot, choices in enumerate((
            ("safe",), ("overlong_sentence",), ("merge_risk", "overlong_sentence"),
        ), 1):
            chosen = None
            for stratum in choices:
                for _, record in strata[stratum]:
                    identity = (record["dataset"], record.get("doc_id") or record["source_row_id"])
                    if (identity not in used_documents
                            and record["reference"] not in used_references):
                        chosen = {**record, "target_language": language, "stratum": stratum,
                                  "case_id": f"{language}-{slot}"}
                        used_documents.add(identity)
                        used_references.add(record["reference"])
                        break
                if chosen is not None:
                    break
            if chosen is None:
                raise ValueError(f"Cannot select three distinct cases for {language}: slot {slot}")
            selected.append(chosen)
    return selected


def text_coverage(result):
    coverage = {}
    for side in SIDES:
        total = sum(len("".join(block[side].split())) for block in result.blocks)
        excluded = sum(len("".join(block[side].split())) for block in result.blocks
                       if block.get("excluded"))
        scored = sum(len("".join(block[side].split())) for block in result.blocks
                     if block["state"] == "matched" and not block.get("excluded"))
        coverage[side] = {"total_nonwhitespace_characters": total,
                          "excluded_nonwhitespace_characters": excluded,
                          "scored_nonwhitespace_characters": scored}
    return coverage


def summarize(results):
    groups = {"all": results}
    for row in results:
        groups.setdefault(row["target_language"], []).append(row)
    summary = []
    for language, rows in sorted(groups.items()):
        audited = [row for row in rows if row.get("filtered_details")]
        coverages = [row["filtered_details"]["coverage"] for row in audited]
        paired = [row for row in rows if row["strict_score"] is not None
                  and row["filtered_score"] is not None]
        values = {
            "language": language, "case_count": len(rows), "audited_case_count": len(audited),
            "affected_rows": sum(item["excluded_blocks"] > 0 for item in coverages),
            "strict_scored_rows": sum(row["strict_score"] is not None for row in rows),
            "filtered_scored_rows": sum(row["filtered_score"] is not None for row in rows),
            "strict_errors": sum(bool(row.get("strict_error")) for row in rows),
            "filtered_errors": sum(bool(row.get("filtered_error")) for row in rows),
            "recovered_rows": sum(row["strict_score"] is None
                                  and row["filtered_score"] is not None for row in rows),
            "zero_to_unscored_rows": sum(row["strict_score"] == 0
                                         and row["filtered_score"] is None for row in rows),
            "unscored_in_both_rows": sum(row["strict_score"] is None
                                         and row["filtered_score"] is None for row in rows),
            "matched_blocks": sum(item["matched_blocks"] for item in coverages),
            "excluded_blocks": sum(item["excluded_blocks"] for item in coverages),
            "paired_scored_rows": len(paired),
            "paired_mean_score_change": sum(row["filtered_score"] - row["strict_score"]
                                           for row in paired) / len(paired) if paired else None,
            "sentences": {}, "text": {},
        }
        matched = values["matched_blocks"]
        values["excluded_matched_block_percentage"] = (
            100 * values["excluded_blocks"] / matched if matched else None
        )
        for side in SIDES:
            counts = {key: sum(item["sentences"][side][key] for item in coverages)
                      for key in ("total_sentences", "excluded_sentences", "scored_sentences")}
            total = counts["total_sentences"]
            counts["excluded_percentage"] = (
                100 * counts["excluded_sentences"] / total if total else None
            )
            counts["scored_percentage"] = (
                100 * counts["scored_sentences"] / total if total else None
            )
            values["sentences"][side] = counts
            chars = {key: sum(row["text_coverage"][side][key] for row in audited)
                     for key in ("total_nonwhitespace_characters",
                                 "excluded_nonwhitespace_characters",
                                 "scored_nonwhitespace_characters")}
            total_chars = chars["total_nonwhitespace_characters"]
            chars["scored_percentage"] = (
                100 * chars["scored_nonwhitespace_characters"] / total_chars
                if total_chars else None
            )
            chars["excluded_percentage"] = (
                100 * chars["excluded_nonwhitespace_characters"] / total_chars
                if total_chars else None
            )
            values["text"][side] = chars
        summary.append(values)
    return summary


def validate_resume(report, audit_digest, cases):
    if report["audit_sha256"] != audit_digest:
        raise ValueError("Cannot resume: coverage audit changed.")
    results = report["results"]
    if len(results) > len(cases) or any(
        any(row.get(key) != value for key, value in case.items())
        for row, case in zip(results, cases, strict=False)
    ):
        raise ValueError("Cannot resume: selected cases changed.")


def main():
    parser = argparse.ArgumentParser(description="SentAlign strict/filter real-record comparison")
    parser.add_argument("--audit", type=Path, default=Path(
        "reports/comet_input_coverage/full_benchmark_20261117.json"))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--alignment-only", action="store_true")
    parser.add_argument("--baseline", type=Path, default=Path(
        "reports/real_document_metrics/sentalign_three_per_language_20261124.json"))
    parser.add_argument("--encoder", type=Path)
    parser.add_argument("--max-concatenations", type=int, default=8)
    parser.add_argument("--review-output", type=Path)
    args = parser.parse_args()
    if args.alignment_only:
        if args.encoder is None:
            parser.error("--alignment-only requires --encoder")
        report = compare_alignments(args.baseline, args.output, args.encoder,
                                    args.max_concatenations, resume=args.resume)
        if args.review_output is not None:
            if args.review_output.exists():
                raise FileExistsError(f"Preserving existing review: {args.review_output}")
            args.review_output.parent.mkdir(parents=True, exist_ok=True)
            args.review_output.write_text(render_alignment_review(report), encoding="utf-8")
        return
    if args.output.exists() and not args.resume:
        raise FileExistsError(f"Preserving existing output: {args.output}")
    if args.resume and not args.output.exists():
        parser.error("--resume requires an existing report")
    import numpy as np
    import torch
    from comet import load_from_checkpoint
    from huggingface_hub import snapshot_download
    from test_aligned_comet_long_prefix import CachedComet

    from chem_machine_translation.evaluation.aligned_comet import (
        SentAlignCometConfig,
        SentAlignCometScorer,
    )

    audit = json.loads(args.audit.read_text(encoding="utf-8"))
    cases = select_cases(audit)
    digest = sha256(args.audit.read_bytes()).hexdigest()
    previous = json.loads(args.output.read_text(encoding="utf-8")) if args.resume else None
    if previous is not None:
        validate_resume(previous, digest, cases)
        if previous.get("completed") and len(previous["results"]) == len(cases):
            print(f"Already completed: {len(cases)} cases in {args.output}")
            return
    torch.set_num_threads(4)
    torch.manual_seed(42)
    np.random.seed(42)
    checkpoint = next(Path(snapshot_download("Unbabel/wmt22-comet-da",
                                            local_files_only=True)).rglob("*.ckpt"))
    model = load_from_checkpoint(str(checkpoint))
    model.eval()
    comet = CachedComet(model)
    embedding = snapshot_download("BAAI/bge-m3", local_files_only=True)
    settings = {
        "alignment_model": embedding,
        "alignment_cache": str(Path("benchmark_work/sentalign_three_per_language").resolve()),
    }
    filtered = SentAlignCometScorer(SentAlignCometConfig(
        **settings, exclude_overlong_blocks=True), comet_scorer=comet)
    strict = SentAlignCometScorer(SentAlignCometConfig(**settings), comet_scorer=comet)
    report = {
        "completed": False, "started_at": datetime.now(timezone.utc).isoformat(),
        "audit_sha256": digest,
        "strict_config": asdict(strict.config), "filtered_config": asdict(filtered.config),
        "checkpoint": str(checkpoint), "seed": 42, "torch_threads": 4,
        "protocol": "Three distinct real records per target language; SentAlign only.",
        "candidate_origin": "Unmodified reference positive controls, not model translations.",
        "selection": "One safe, one overlong, one merge-risk (or second overlong) per language. "
                     "Prefer overlong segments within upstream 110-word limit, then nearest "
                     "1200-token shorter side; no COMET-score-based selection.",
        "limits": "Size-stratified operational test, not representative exclusion prevalence "
                  "or production translation-quality validation.",
        "results": [],
    }
    if previous is not None:
        if any(previous[key] != report[key] for key in (
            "strict_config", "filtered_config", "checkpoint", "candidate_origin",
        )):
            raise ValueError("Cannot resume: scorer settings or candidate origin changed.")
        report = previous
        report["resumed_at"] = datetime.now(timezone.utc).isoformat()
    loaders = {}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for case in cases[len(report["results"]):]:
        dataset = case["dataset"]
        if dataset not in loaders:
            loaders[dataset] = ParallelRowsLoader(Path(audit["manifests"][dataset]).parent)
        source_row, reference_row = loaders[dataset].rows_for_manifest(case)
        source, reference = source_row["context"], reference_row["context"]
        source_language = audit["text_audits"][case["source"]]["language"]
        for text, key, language in ((source, case["source"], source_language),
                                    (reference, case["reference"], case["target_language"])):
            if key != language + ":" + sha256(text.encode("utf-8")).hexdigest():
                raise ValueError(f"Actual CSV differs from saved audit: {key}")
        row = {**case, "source_text": source, "reference_text": reference,
               "prediction_text": reference, "source_language": source_language,
               "strict_score": None, "filtered_score": None}
        for name, scorer in (("filtered", filtered), ("strict", strict)):
            started = time.perf_counter()
            try:
                result = scorer.score_document(source, reference, reference, source_language,
                                               case["target_language"])
                if result.score is not None and not math.isfinite(result.score):
                    raise ValueError("Nonfinite score")
                row[f"{name}_score"] = result.score
                row[f"{name}_details"] = asdict(result)
                if name == "filtered":
                    row["text_coverage"] = text_coverage(result)
                    strict.aligner = filtered.aligner
            except (ValueError, RuntimeError) as exc:
                row[f"{name}_error"] = f"{type(exc).__name__}: {exc}"
            row[f"{name}_seconds"] = time.perf_counter() - started
        if row.get("filtered_details"):
            def links(scorer):
                return [item["links"] for item in scorer._alignment_audits]

            row["identical_alignment_links"] = links(strict) == links(filtered)
            if not row["identical_alignment_links"]:
                raise ValueError(f"Strict and filtered alignment differs for {case['case_id']}")
        report["results"].append(row)
        report["summary"] = summarize(report["results"])
        args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False),
                               encoding="utf-8")
        print(json.dumps({key: row.get(key) for key in (
            "case_id", "stratum", "strict_score", "filtered_score",
            "strict_error", "filtered_error",
        )}), flush=True)
    if len(report["results"]) != len(cases):
        raise ValueError("Comparison incomplete: not all selected cases were evaluated.")
    report["completed"] = True
    report["finished_at"] = datetime.now(timezone.utc).isoformat()
    args.output.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False),
                           encoding="utf-8")


if __name__ == "__main__":
    main()