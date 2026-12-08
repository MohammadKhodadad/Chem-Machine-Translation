"""Run the frozen four-metric term study or append fifth-only BGE-M3 block scores."""

from __future__ import annotations

import argparse
import gc
import hashlib
import json
import os
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import review_long_context_bertscore_terms as review

REPLACEMENTS = {
    "de": "Mondfinsternis",
    "en": "lunar eclipse",
    "es": "eclipse lunar",
    "fr": "eclipse lunaire",
    "pt": "eclipse lunar",
}
DEFAULT_OUTPUT = Path("reports/multilingual_metric_ablation_10")
PRESET = Path("config/evaluation/document_metrics.toml")


def write_json(path, payload):
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def bounded_occurrences(text, term):
    spans = review.occurrences(text, term)
    return bool(spans) and all(
        (start == 0 or not (text[start - 1].isalnum() or text[start - 1] == "_"))
        and (end == len(text) or not (text[end].isalnum() or text[end] == "_"))
        for start, end in spans
    )


def select_ablation_cases(candidates, languages, cases_per_language):
    if cases_per_language < 1 or not languages or len(set(languages)) != len(languages):
        raise ValueError("Choose distinct languages and a positive cases-per-language count.")
    eligible = []
    for case in candidates:
        language = case["target_language"]
        if language not in languages:
            continue
        replacement = REPLACEMENTS[language]
        texts = (case["candidate"], case["reference"])
        if any(review.occurrences(text, replacement) for text in texts):
            continue
        terms = [term for term in case["terms"]
                 if any(character.isalpha() for character in term) and len(term) >= 4
                 and all(bounded_occurrences(case[field], term)
                         for field in ("candidate", "reference"))]
        if terms:
            term = min(terms, key=lambda value: (len(value.split()) < 2, -len(value), value))
            eligible.append({**case, "term": term, "replacement": replacement})
    required = {language: cases_per_language for language in languages}
    counts = Counter(case["target_language"] for case in eligible)
    if any(counts[language] < count for language, count in required.items()):
        raise ValueError(f"Not enough intact-term cases per target language: {dict(counts)}.")
    selected = review.select_cases(eligible, count=len(languages) * cases_per_language)
    if Counter(case["target_language"] for case in selected) != required:
        raise ValueError("Cannot select balanced languages with distinct saved source IDs.")
    return selected


def prepare_manifest(args):
    protocol = {
        "version": 1, "languages": sorted(args.languages),
        "cases_per_language": args.cases_per_language,
        "predictions": [{"path": path.resolve().as_posix(),
                         "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                        for path in args.predictions],
        "evaluation_preset_sha256": hashlib.sha256(PRESET.read_bytes()).hexdigest(),
        "replacements": {language: REPLACEMENTS[language] for language in args.languages},
    }
    path = args.output_dir / "manifest.json"
    if path.exists():
        manifest = json.loads(path.read_text(encoding="utf-8"))
        if manifest["protocol"] != protocol:
            raise ValueError(
                "Inputs/settings changed. Use a new --output-dir; old results are kept.",
            )
    else:
        if args.output_dir.exists() and any(args.output_dir.iterdir()):
            raise ValueError(
                "Refusing a nonempty output directory without this experiment's manifest.",
            )
        candidates, inventory = review.collect_candidates(args.predictions)
        cases = select_ablation_cases(candidates, args.languages, args.cases_per_language)
        manifest = {
            "created_at": datetime.now(timezone.utc).isoformat(), "protocol": protocol,
            "selection": "Balanced target languages, distinct direction-prefixed source IDs; "
                         "deterministic lower/higher literal term coverage. Longest intact "
                         "multiword refined term preferred; all its literal occurrences edited. "
                         "Purposive diagnostics, not independent random documents or human gold.",
            "inventory": inventory, "cases": cases,
        }
        args.output_dir.mkdir(parents=True, exist_ok=True)
        write_json(path, manifest)
    review.verify_sources(manifest["cases"])
    return manifest


def validate_cached_cases(expected, actual):
    lookup = {case["case_id"]: case for case in actual}
    if (len(actual) != len(expected) or len(lookup) != len(expected)
            or set(lookup) != {case["case_id"] for case in expected}):
        raise ValueError("Cached scoring cases differ from the frozen manifest.")
    for case in expected:
        for field in ("candidate", "reference", "source", "terms", "condition", "target_language"):
            if lookup[case["case_id"]][field] != case[field]:
                raise ValueError(f"Cached {field} differs for {case['case_id']}.")


def summarize(comparisons):
    groups = {}
    for case in comparisons:
        for row in case["rows"]:
            for language in ("all", case["target_language"]):
                groups.setdefault((language, row["metric"], row["label"]), []).append(row)
    return [
        {"language": language, "metric": metric, "label": label, "total_cases": len(rows),
         "assessable_cases": sum(row["complete"] for row in rows),
         "kept_beats_removed": sum(row["prefers_kept_to_removed"] is True for row in rows),
         "kept_beats_wrong": sum(row["prefers_kept_to_wrong"] is True for row in rows),
         "full_order": sum(row["strict_expected_order"] is True for row in rows)}
        for (language, metric, label), rows in groups.items()
    ]


def render_report(comparisons, summary):
    has_fifth = any(row["metric"] == "sentalign_bge_m3_bertscore"
                    for row in comparisons[0]["rows"])
    combined_file = "comparison_five_metrics.json" if has_fifth else "comparison.json"
    lines = [
        f"# Multilingual {len(comparisons[0]['rows'])}-Metric Term Ablation", "",
        "Same source, reference and non-term candidate text across kept, removed and wrong-term "
        "conditions. Only final refined, reference-present terms are used. Higher is better "
        "within a metric; do not compare raw scores or delta sizes between metrics.", "",
        "## Overall Preference Checks", "",
        "| Metric | Assessable / total | Kept > removed | Kept > wrong | Kept > removed > wrong |",
        "| --- | --- | --- | --- | --- |",
    ]
    for row in summary:
        if row["language"] == "all":
            count = row["assessable_cases"]
            lines.append(f"| {row['label']} | {count}/{row['total_cases']} | "
                         f"{row['kept_beats_removed']}/{count} | "
                         f"{row['kept_beats_wrong']}/{count} | {row['full_order']}/{count} |")
    lines += ["", "## By Target Language", "",
              "| Language | Metric | Assessable / total | Kept > removed | Kept > wrong |",
              "| --- | --- | --- | --- | --- |"]
    for row in summary:
        if row["language"] != "all":
            count = row["assessable_cases"]
            lines.append(f"| {row['language']} | {row['label']} | {count}/{row['total_cases']} | "
                         f"{row['kept_beats_removed']}/{count} | "
                         f"{row['kept_beats_wrong']}/{count} |")
    for case in comparisons:
        lines += ["", f"## {case['case_id']}: {case['direction']}", "",
                  f"Term: **{review.markdown_cell(case['term'])}**; wrong replacement: "
                  f"**{review.markdown_cell(case['replacement'])}**.", "",
                  "| Metric | Kept | Removed | Wrong term |",
                  "| --- | --- | --- | --- |"]
        for row in case["rows"]:
            values = ["Unscored" if value is None else f"{value:.6f}"
                      for value in row["scores"].values()]
            lines.append(f"| {row['label']} | " + " | ".join(values) + " |")
    lines += ["", "## Caveats And Evidence", "",
              "- Ten purposively chosen cases are not a benchmark or independent expert gold. "
              "Source chunks may repeat across translation directions.",
              "- Unrelated same-language replacements are synthetic, not token-length matched "
              "or human-reviewed. Deletion also changes grammar; the full order is only a "
              "diagnostic preference. IDF remains off.",
              "- Unscored conditions are not counted as successes. SentAlign scoring budgets, "
              "gap penalties and block exclusions remain enabled. Inspect edited-block coverage "
              "in the raw audits before interpreting a preference as term detection.",
              "- [Frozen inputs and edits](manifest.json), "
              "[long-context scores](long_context_scores.json), "
              "[COMET block audits](term_ablation_sentalign_comet.json), "
              "[BERTScore block audits](term_ablation_sentalign_bertscore.json), "
              f"[combined results]({combined_file}).", ""]
    if has_fifth:
        lines += [
            "The fifth metric reuses the exact saved XLM-R SentAlign blocks; only the scoring "
            "encoder changes. Original four-metric artifacts are hash-checked and preserved. "
            "See the [BGE-M3 block audits](term_ablation_sentalign_bge_m3_bertscore.json).", "",
        ]
    return "\n".join(lines)


def fifth_preference_row(cases):
    import math

    scores = {case["condition"]: case["score"] for case in cases}
    if len(cases) != 3 or set(scores) != {"kept", "removed", "wrong_term"}:
        raise ValueError("Exactly three distinct fifth-metric conditions are required.")
    if any(value is not None and not math.isfinite(value) for value in scores.values()):
        raise ValueError("Nonfinite fifth-metric score.")
    kept, removed, wrong = (scores[key] for key in ("kept", "removed", "wrong_term"))
    complete = all(value is not None for value in scores.values())
    return {
        "metric": "sentalign_bge_m3_bertscore", "label": "SentAlign + BGE-M3 BERTScore F1",
        "scores": scores, "complete": complete,
        "kept_minus_removed": kept - removed if complete else None,
        "kept_minus_wrong": kept - wrong if complete else None,
        "prefers_kept_to_removed": kept > removed + 1e-6 if complete else None,
        "prefers_kept_to_wrong": kept > wrong + 1e-6 if complete else None,
        "strict_expected_order": (
            kept > removed + 1e-6 and removed > wrong + 1e-6 if complete else None
        ),
    }


def frozen_block_inputs(blocks):
    return [{key: block[key] for key in (
        "reference", "prediction", "reference_indices", "prediction_indices", "state",
    )} for block in blocks]


def run_fifth_metric(args):
    import copy
    import time
    from dataclasses import asdict, replace

    import torch

    from chem_machine_translation.evaluation.aligned_bertscore import SentAlignBertScoreScorer
    from chem_machine_translation.experiment.config import (
        evaluation_config_from_mapping,
        load_mapping_from_file,
    )

    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    folder = args.output_dir
    protected_names = (
        "manifest.json", "long_context_scores.json", "term_ablation_sentalign_comet.json",
        "term_ablation_sentalign_bertscore.json", "comparison.json", "comparison.md",
        "average_scores.json",
    )
    before = {name: hashlib.sha256((folder / name).read_bytes()).hexdigest()
              for name in protected_names}
    manifest = json.loads((folder / "manifest.json").read_text(encoding="utf-8"))
    for prediction in manifest["protocol"]["predictions"]:
        digest = hashlib.sha256(Path(prediction["path"]).read_bytes()).hexdigest()
        if digest != prediction["sha256"]:
            raise ValueError("Saved predictions changed since the frozen experiment.")
    review.verify_sources(manifest["cases"])
    variants = [variant for case in manifest["cases"] for variant in review.build_term_ablation(
        case, case["term"], case["replacement"],
    )]
    original = json.loads((folder / "term_ablation_sentalign_bertscore.json").read_text(
        encoding="utf-8",
    ))
    validate_cached_cases(variants, original["cases"])
    evaluation = evaluation_config_from_mapping(
        load_mapping_from_file(PRESET), base_dir=PRESET.parent,
    )
    model = review.local_model_path()
    if original["model_revisions"]["BAAI/bge-m3"] != model.name:
        raise ValueError("Cached BGE-M3 revision differs from the original alignment encoder.")
    config = replace(evaluation.sentalign_bge_m3_bertscore, model_name=str(model))
    path = folder / "term_ablation_sentalign_bge_m3_bertscore.json"
    if path.exists():
        saved = json.loads(path.read_text(encoding="utf-8"))
        validate_cached_cases(variants, saved["cases"])
        if saved["scoring_config"] != asdict(config) or saved["previous_artifact_sha256"] != before:
            raise ValueError("Fifth-metric cache settings or original artifacts differ.")
        print(f"Reusing {path}", flush=True)
    else:
        torch.set_num_threads(args.threads)
        torch.manual_seed(42)
        scorer = SentAlignBertScoreScorer(config, alignment_config=evaluation.sentalign_comet)
        records = []
        for case in original["cases"]:
            started = time.perf_counter()
            old_config = case["details"]["config"]
            result = scorer._score_blocks(
                frozen_block_inputs(case["details"]["blocks"]), case["target_language"],
                old_config["alignment"], copy.deepcopy(old_config["alignment_details"]),
            )
            records.append({**{key: value for key, value in case.items()
                               if key not in {"score", "details", "seconds"}},
                            "score": result.score, "details": asdict(result),
                            "seconds": time.perf_counter() - started})
            print(f"sentalign_bge_m3_bertscore {case['case_id']}: "
                  f"{result.score}, {records[-1]['seconds']:.1f}s", flush=True)
        saved = {
            "metric": "sentalign_bge_m3_bertscore",
            "created_at": datetime.now(timezone.utc).isoformat(),
            "alignment_strategy": "reuse_exact_frozen_sentalign_bertscore_blocks",
            "model_revision": model.name, "scoring_config": asdict(config),
            "evaluation_preset_sha256": hashlib.sha256(PRESET.read_bytes()).hexdigest(),
            "previous_artifact_sha256": before,
            "versions": {name: review.version(name)
                         for name in ("torch", "transformers", "bert-score")},
            "cases": records,
        }
        write_json(path, saved)
    comparisons = json.loads((folder / "comparison.json").read_text(encoding="utf-8"))
    for case in comparisons["cases"]:
        results = [row for row in saved["cases"] if row["original_case_id"] == case["case_id"]]
        case["rows"].append(fifth_preference_row(results))
    comparisons["summary"] = summarize(comparisons["cases"])
    comparisons["previous_artifact_sha256"] = before
    after = {name: hashlib.sha256((folder / name).read_bytes()).hexdigest() for name in before}
    if after != before:
        raise ValueError("An original four-metric artifact changed.")
    write_json(folder / "comparison_five_metrics.json", comparisons)
    report = folder / "comparison_five_metrics.md"
    report.write_text(render_report(comparisons["cases"], comparisons["summary"]), encoding="utf-8")
    print(f"Wrote {report}; {len(saved['cases'])} fifth-metric conditions, originals preserved.")


def run(args):
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    manifest = prepare_manifest(args)
    variants = [variant for case in manifest["cases"] for variant in review.build_term_ablation(
        case, case["term"], case["replacement"],
    )]
    print(f"Frozen {len(manifest['cases'])} cases / {len(variants)} conditions: "
          f"{dict(Counter(case['target_language'] for case in manifest['cases']))}", flush=True)
    if args.prepare_only:
        print(f"Prepared {args.output_dir / 'manifest.json'}; no models loaded.")
        return
    path = args.output_dir / "long_context_scores.json"
    if path.exists():
        baseline = json.loads(path.read_text(encoding="utf-8"))
        validate_cached_cases(variants, baseline["cases"])
        print(f"Reusing {path}", flush=True)
    else:
        model = review.local_model_path()
        baseline = {
            "model": "BAAI/bge-m3", "model_revision": model.name,
            "created_at": datetime.now(timezone.utc).isoformat(),
            "versions": {name: review.version(name)
                         for name in ("torch", "transformers", "bert-score")},
            "cases": review.score_cases(variants, model, args.threads),
        }
        write_json(path, baseline)
        gc.collect()
    aligned = review.score_aligned_ablation(baseline, args.output_dir, args.threads)
    validate_cached_cases(variants, aligned["cases"])
    comparisons = []
    for case in manifest["cases"]:
        identity = case["case_id"]
        rows = review.compare_ablation_metrics(
            {"cases": [row for row in baseline["cases"] if row["original_case_id"] == identity]},
            {"cases": [row for row in aligned["cases"] if row["original_case_id"] == identity]},
        )
        comparisons.append({key: case[key] for key in (
            "case_id", "direction", "target_language", "term", "replacement",
        )} | {"rows": rows})
    summary = summarize(comparisons)
    write_json(args.output_dir / "comparison.json", {"cases": comparisons, "summary": summary})
    report = args.output_dir / "comparison.md"
    report.write_text(render_report(comparisons, summary), encoding="utf-8")
    print(f"Wrote {report}")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__,
        epilog="Run from the repository root. CPU/offline scoring requires cached BGE-M3, "
               "XLM-R-large, wmt22-comet-da and Stanza tokenizers for all selected languages. "
               "Reruns reuse completed metric files; interrupted metric stages restart.",
    )
    parser.add_argument("--predictions", type=Path, nargs="+", default=review.DEFAULT_PREDICTIONS)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT)
    parser.add_argument("--languages", nargs="+", choices=sorted(REPLACEMENTS),
                        default=sorted(REPLACEMENTS))
    parser.add_argument("--cases-per-language", type=int, default=2)
    parser.add_argument("--threads", type=int, default=4)
    parser.add_argument("--prepare-only", action="store_true",
                        help="Freeze and verify the cases without loading any scoring models.")
    parser.add_argument("--fifth-only", action="store_true",
                        help="Add only BGE-M3 aligned scores using the original frozen blocks.")
    args = parser.parse_args()
    if args.threads < 1 or args.cases_per_language < 1:
        parser.error("--threads and --cases-per-language must be positive.")
    if args.fifth_only:
        if args.prepare_only:
            parser.error("--fifth-only cannot be combined with --prepare-only.")
        run_fifth_metric(args)
        return
    run(args)


if __name__ == "__main__":
    main()