from __future__ import annotations

import argparse
import json
from collections import defaultdict
from hashlib import sha256
from pathlib import Path

from chem_machine_translation.evaluation.aligned_comet import SpacySentenceSegmenter

LANGUAGES = {
    "de": "German", "en": "English", "es": "Spanish", "fr": "French",
    "ja": "Japanese", "pt": "Portuguese", "ru": "Russian", "zh": "Chinese",
}


def select_samples(report, segmenter, count=10):
    if not report.get("completed"):
        raise ValueError("The source alignment report must be completed.")
    directions = {}
    for row in report["results"]:
        if row["direction"] in directions:
            continue
        links = row["filtered_details"]["config"]["source_alignment"]["links"]
        paired = [(index, link) for index, link in enumerate(links)
                  if link["src"] and link["trg"]]
        if not paired:
            continue
        merged = [(index, link) for index, link in paired
                  if len(link["src"]) > 1 or len(link["trg"]) > 1]
        index, link = (merged or paired)[0]
        sources = segmenter.segment(row["source_text"], row["source_language"])
        targets = segmenter.segment(row["reference_text"], row["target_language"])
        for side, text, language in (("source", row["source_text"], row["source_language"]),
                                     ("reference", row["reference_text"], row["target_language"])):
            if row[side] != language + ":" + sha256(text.encode("utf-8")).hexdigest():
                raise ValueError(f"Saved text hash differs for {row['case_id']}/{side}.")
        directions[row["direction"]] = {
            "case_id": row["case_id"], "dataset": row["dataset"],
            "doc_id": row.get("doc_id"), "source_id": row.get("source_id"),
            "direction": row["direction"], "source_language": row["source_language"],
            "target_language": row["target_language"], "manifest_line": row["manifest_line"],
            "link_index": index, "source_indices": link["trg"], "target_indices": link["src"],
            "source_segments": [sources[position] for position in link["trg"]],
            "target_segments": [targets[position] for position in link["src"]],
        }
    by_language = defaultdict(list)
    for sample in directions.values():
        by_language[sample["target_language"]].append(sample)
    if count < len(by_language) or count > len(directions):
        raise ValueError("Sample count must cover all target languages using distinct directions.")
    selected = [by_language[language][0] for language in sorted(by_language)]
    used = {sample["direction"] for sample in selected}
    remaining = [sample for direction, sample in directions.items() if direction not in used]
    remaining.sort(key=lambda sample: (
        -(len(sample["source_indices"]) > 1 or len(sample["target_indices"]) > 1),
        sample["direction"],
    ))
    return selected + remaining[:count - len(selected)]


def render_review(samples, report_path, report_digest):
    lines = [
        "# SentAlign Manual Alignment Review: 10 Language Directions", "",
        "Ten actual source-reference alignment links from the saved SentAlign run. No model "
        "was rerun, no new translation was generated, and no text was corrected or shortened.", "",
        f"Source report: [{report_path.as_posix()}](../{report_path.as_posix()})",
        f"Report SHA-256: `{report_digest}`", "",
        "## How To Read These Samples", "",
        "Each sample contains the original source piece and the target-language reference "
        "piece that SentAlign paired with it. These are raw reference-to-source links, shown "
        "in source-to-target order, not candidate/reference self-matches or the later "
        "three-field COMET blocks. A 2:1 or 1:2 link is an actual many-to-one or one-to-many "
        "alignment. Separate fenced blocks preserve individual sentence boundaries.", "",
        "Selection is score-blind: first available case with paired links per direction, "
        "one direction per target language first, then additional merged-link directions. "
        "Within each chosen case, use the first merged link if available, otherwise the first "
        "paired link. Scores are omitted to avoid influencing manual judgments. This is a "
        "targeted inspection set, not a random accuracy estimate. Empty-sided links are not "
        "included; original numbering can therefore contain gaps.", "",
        "Translate each side independently into your review language, then compare meaning, "
        "missing or extra content, names, quantities and sentence boundaries. Leave the "
        "original texts unchanged. All samples start unreviewed.", "",
        "| Sample | Direction | Source:target sentence count | Case |",
        "| --- | --- | --- | --- |",
    ]
    for number, sample in enumerate(samples, 1):
        shape = f'{len(sample["source_indices"])}:{len(sample["target_indices"])}'
        lines.append(f'| {number:02d} | {sample["direction"]} | {shape} | '
                     f'{sample["case_id"]} |')
    for number, sample in enumerate(samples, 1):
        source_language = LANGUAGES.get(sample["source_language"], sample["source_language"])
        target_language = LANGUAGES.get(sample["target_language"], sample["target_language"])
        lines.extend([
            "", f'## Sample {number:02d}: {source_language} -> {target_language}', "",
            f'- Dataset: `{sample["dataset"]}`; case: `{sample["case_id"]}`.',
            f'- Document: `{sample["doc_id"]}`; source ID: `{sample["source_id"]}`.',
            f'- Manifest line: {sample["manifest_line"]}; raw source-alignment link: '
            f'{sample["link_index"] + 1} (1-based).',
            '- Original sentence numbers below are 1-based within each full input text.',
        ])
        for side, language in (("source", source_language), ("target", target_language)):
            lines.extend(["", f"### {side.title()} Text ({language})", ""])
            for index, text in zip(sample[f"{side}_indices"], sample[f"{side}_segments"],
                                   strict=True):
                lines.extend([f"Sentence {index + 1}:", "", "~~~~text", text, "~~~~", ""])
        lines.extend([
            "### Manual Review", "",
            "- Reviewer / date:",
            "- Source translated into review language:",
            "- Target translated into review language:",
            "- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure",
            "- Missing or extra content / terminology / numbers:",
            "- Sentence-boundary or merge issue:",
            "- Notes:",
        ])
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Export saved SentAlign links for manual review")
    parser.add_argument("--report", type=Path, default=Path(
        "reports/real_document_metrics/sentalign_three_per_language_20261124.json"))
    parser.add_argument("--output", type=Path,
                        default=Path("docs/sentalign-manual-review-10-pairs.md"))
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(f"Preserving existing review notes: {args.output}")
    report_bytes = args.report.read_bytes()
    report = json.loads(report_bytes)
    samples = select_samples(report, SpacySentenceSegmenter({}))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(render_review(samples, args.report, sha256(report_bytes).hexdigest()),
                           encoding="utf-8")
    print(f"Exported {len(samples)} pairs in distinct directions to {args.output}")


if __name__ == "__main__":
    main()