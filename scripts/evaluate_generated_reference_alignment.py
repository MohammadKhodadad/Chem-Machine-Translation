from __future__ import annotations

import argparse
import json
from dataclasses import asdict, replace
from difflib import SequenceMatcher
from hashlib import sha256
from pathlib import Path

from evaluate_sentalign_filter_comparison import alignment_inputs, describe_alignment


def select_generated_cases(paths):
    selected, target_counts = [], {}
    for path in paths:
        used_targets = set()
        digest = sha256(path.read_bytes()).hexdigest()
        for line_number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            row = json.loads(line)
            metadata = row.get("metadata", {})
            language = metadata.get("target_language_code")
            if language not in {"de", "en", "fr", "zh"}:
                continue
            texts = [row.get(key, "") for key in (
                "source_text", "predicted_translation", "ground_truth_translation",
            )]
            if any(not isinstance(text, str) or not text.strip() for text in texts):
                continue
            if len(set(text.strip() for text in texts)) != 3:
                continue
            normalized_source, normalized_reference = (
                " ".join(text.casefold().split()) for text in (texts[0], texts[2])
            )
            if SequenceMatcher(None, normalized_source, normalized_reference).ratio() >= 0.9:
                continue
            if language in used_targets or target_counts.get(language, 0) >= 2:
                continue
            selected.append({
                "case_id": f"generated-{len(selected) + 1:02d}",
                "input_report": path.as_posix(), "input_sha256": digest,
                "input_line": line_number, "model": row["model"],
                "direction": row["direction"], "target_language": language,
                "source_id": row["source_id"], "metadata": metadata,
                "original_source_text": texts[0],
                "generated_translation": texts[1], "reference_target": texts[2],
            })
            used_targets.add(language)
            target_counts[language] = target_counts.get(language, 0) + 1
    return selected


def align_generated_case(case, scorer):
    language = case["target_language"]
    row = {"case_id": case["case_id"], "source_language": language,
           "target_language": language}
    for side, field in (("source", "generated_translation"), ("reference", "reference_target")):
        text = case[field]
        row[f"{side}_text"] = text
        row[side] = language + ":" + sha256(text.encode("utf-8")).hexdigest()
    inputs = alignment_inputs(row, scorer.segmenter)
    scorer._alignment_audits = []
    scorer._align([span["text"] for span in inputs["reference"]],
                  [span["text"] for span in inputs["source"]])
    audit = scorer._alignment_audits[-1]
    result = describe_alignment(inputs, audit["links"])
    result["sentences"]["generated"] = result["sentences"].pop("source")
    result["summary"]["generated"] = result["summary"].pop("source")
    result["audit"] = {key: value for key, value in audit.items() if key != "links"}
    return result


def render_generated_review(report):
    if not report["completed"]:
        raise ValueError("Cannot review an incomplete run.")
    lines = ["# Generated Translation / Reference Target Alignment", "",
             "Actual saved model translations, not source/reference pairs or self-controls.",
             "Both aligned sides are in the target language. No translations were generated anew.",
             "This runs the existing SentAlign candidate/reference pass, not three-field COMET.",
             "All links and unmatched spans are shown without editing the input texts.",
             "Similarity and paired coverage are not translation-quality or accuracy scores.",
             "A poor translation may still be correctly located; "
             "unmatched does not prove omission.",
             "Selection: first eligible record per input report/target language, at most two",
             "records per target overall; skip blank and exact self-matches. No score selection.",
             "Also skip source/reference near-copies (normalized character similarity >= 0.9).",
             "This integrity guard is not a general language-identification guarantee.",
             "This small targeted inspection is not an accuracy estimate.", "",
             "Scope: German, English, French and Chinese targets. Spanish is excluded from",
             "this initial selection after inspection found German references labeled Spanish",
             "in the older patent report. The near-copy guard alone cannot detect all such cases.",
             "No claim is made about all references in that report.", "",
             "Raw src indices address references; raw trg indices address generated translations.",
             "Displayed sentence numbers are 1-based; JSON indices and offsets are 0-based.", "",
             "| Case | Direction | Variant | Paired links | Merged | "
             "Generated coverage | Reference coverage |",
             "| --- | --- | --- | --- | --- | --- | --- |"]
    for case in report["results"]:
        for name, result in case["variants"].items():
            summary = result["summary"]
            lines.append(f"| {case['case_id']} | {case['direction']} | {name} | "
                         f"{summary['paired_links']} | {summary['merged_links']} | "
                         f"{summary['generated']['paired_text_percentage']:.1f}% | "
                         f"{summary['reference']['paired_text_percentage']:.1f}% |")
    for case in report["results"]:
        lines.extend(["", f"## {case['case_id']}: {case['direction']}", "",
                      f"Model: `{case['model']}`; source ID: `{case['source_id']}`.",
                      f"Saved report: `{case['input_report']}`, line {case['input_line']}.",
                      f"Input SHA-256: `{case['input_sha256']}`.", "",
                      "### Original Source (Context Only, Not An Aligned Side)", "",
                      "~~~~text", case["original_source_text"], "~~~~", ""])
        for name, result in case["variants"].items():
            lines.extend([f"### {name}", ""])
            for number, link in enumerate(result["links"], 1):
                state = "paired" if link["src"] and link["trg"] else "unmatched"
                lines.extend([f"#### Link {number}: {state}", ""])
                for side, key, label in (("generated", "trg", "Generated Translation"),
                                         ("reference", "src", "Real Reference Target")):
                    lines.extend([f"**{label}**", ""])
                    if not link[key]:
                        lines.extend(["(No aligned span.)", ""])
                    for index in link[key]:
                        lines.extend([f"Sentence {index + 1}:", "", "~~~~text",
                                      result["sentences"][side][index]["text"], "~~~~", ""])
    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, action="append", required=True)
    parser.add_argument("--encoder", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--review-output", type=Path, required=True)
    args = parser.parse_args()
    for path in (args.output, args.review_output):
        if path.exists():
            raise FileExistsError(f"Preserving existing artifact: {path}")
    if not args.encoder.is_dir():
        raise FileNotFoundError(args.encoder)
    import numpy as np
    import torch

    from chem_machine_translation.evaluation.aligned_comet import (
        SentAlignCometConfig,
        SentAlignCometScorer,
    )

    torch.set_num_threads(4)
    torch.manual_seed(42)
    np.random.seed(42)
    base = SentAlignCometConfig(
        alignment_model=str(args.encoder.resolve()),
        alignment_cache=str(Path("benchmark_work/sentalign_three_per_language").resolve()),
    )
    configs = {"spacy_default": base,
               "stanza_expanded_cap": replace(base, segmenter_backend="stanza",
                                               max_concatenations=8)}
    report = {"completed": False, "seed": 42, "torch_threads": 4,
              "alignment_sides": {"src": "reference_target", "trg": "generated_translation"},
              "configs": {name: asdict(config) for name, config in configs.items()},
              "results": [{**case, "variants": {}} for case in select_generated_cases(args.input)]}
    if not report["results"]:
        raise ValueError("No eligible generated/reference pairs found.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    for name, config in configs.items():
        scorer = SentAlignCometScorer(config)
        for case in report["results"]:
            case["variants"][name] = align_generated_case(case, scorer)
            temporary = args.output.with_suffix(".json.tmp")
            temporary.write_text(json.dumps(report, ensure_ascii=False, indent=2,
                                             allow_nan=False), encoding="utf-8")
            temporary.replace(args.output)
            print(case["case_id"], case["direction"], name,
                  json.dumps(case["variants"][name]["summary"]), flush=True)
    report["completed"] = True
    args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False),
                           encoding="utf-8")
    args.review_output.parent.mkdir(parents=True, exist_ok=True)
    args.review_output.write_text(render_generated_review(report), encoding="utf-8")


if __name__ == "__main__":
    main()