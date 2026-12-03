from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from hashlib import sha256
from os.path import relpath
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


def render_review(samples, report_path, report_digest, *, output_path=None):
    output_dir = output_path.parent if output_path is not None else Path("docs")
    report_link = Path(relpath(report_path, output_dir)).as_posix()
    lines = [
        "# SentAlign Manual Alignment Review: 10 Language Directions", "",
        "Ten actual source-reference alignment links from the saved SentAlign run. No model "
        "was rerun, no new translation was generated, and no text was corrected or shortened.", "",
        f"Source report: [{report_path.as_posix()}]({report_link})",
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
    return "\n".join(lines).rstrip() + "\n"


def select_comparison_samples(report, previous_review, variant="stanza_original_cap"):
    digest = re.search(r"Report SHA-256: `([a-f0-9]{64})`", previous_review)
    if digest is None or digest[1] != report["baseline_sha256"]:
        raise ValueError("The previous review must describe the same baseline report.")
    ratings = {int(number): int(score) for number, score in re.findall(
        r"^\| (\d{2}) \| [a-z]{2}-[a-z]{2} \| (\d+) \|", previous_review, re.MULTILINE,
    )}
    headings = list(re.finditer(r"^## Sample (\d{2}): .+$", previous_review, re.MULTILINE))
    if {int(match[1]) for match in headings} != set(ratings):
        raise ValueError("Every previous sample must have a rating.")
    rows = {row["case_id"]: row for row in report["results"]}
    if any(variant not in row["variants"] for row in rows.values()):
        raise ValueError("The selected comparison variant must be complete for every case.")
    samples = []
    for position, heading in enumerate(headings):
        end = len(previous_review)
        if position + 1 < len(headings):
            end = headings[position + 1].start()
        block = previous_review[heading.end():end]
        case = re.search(r"case: `([^`]+)`", block)
        number = re.search(r"raw source-alignment link: (\d+)", block)
        if case is None or number is None:
            raise ValueError("Previous samples must identify a case and raw link.")
        row = rows[case[1]]
        baseline, updated = (row["variants"][name] for name in ("baseline", variant))
        for side, language in (("source", row["source_language"]),
                               ("reference", row["target_language"])):
            text = row[f"{side}_text"]
            if row[side] != language + ":" + sha256(text.encode("utf-8")).hexdigest():
                raise ValueError("Original text hash changed.")
            for result in (baseline, updated):
                previous_end = 0
                for span in result["sentences"][side]:
                    start, end = span["start"], span["end"]
                    if (not previous_end <= start < end <= len(text)
                            or text[start:end] != span["text"]
                            or text[previous_end:start].strip()):
                        raise ValueError("Sentence offsets must preserve original text.")
                    previous_end = end
                if text[previous_end:].strip():
                    raise ValueError("Sentence offsets must preserve original text.")
        original_index = int(number[1]) - 1
        original = baseline["links"][original_index]
        anchors = [baseline["sentences"]["source"][index] for index in original["trg"]]
        selected = []
        for index, link in enumerate(updated["links"]):
            intersects = False
            for part in link["trg"]:
                sentence = updated["sentences"]["source"][part]
                for anchor in anchors:
                    start, end = max(sentence["start"], anchor["start"]), min(
                        sentence["end"], anchor["end"],
                    )
                    overlap = row["source_text"][start:end] if start < end else ""
                    meaningful = (any(char.isalnum() for char in overlap)
                                  if any(char.isalnum() for char in anchor["text"])
                                  else bool(overlap.strip()))
                    intersects |= meaningful
            if intersects:
                selected.append(index)
        if not selected:
            raise ValueError("A source passage disappeared from the new alignment.")
        samples.append({"number": int(heading[1]), "previous_score": ratings[int(heading[1])],
                        "case": row, "baseline_link": original_index,
                        "new_links": selected, "variant": variant})
    return samples


def render_comparison_review(samples, report_path, report_digest, *, output_path=None):
    output_dir = output_path.parent if output_path is not None else Path("docs")
    report_link = Path(relpath(report_path, output_dir)).as_posix()
    lines = [
        "# SentAlign Paired Review: Previous Versus Stanza", "",
        f"Comparison report: [{report_path.as_posix()}]({report_link})",
        f"Comparison snapshot SHA-256: `{report_digest}`", "",
        "## Method", "",
        "The same 41 previously reviewed source passages are the fixed review units. Each new",
        "unit contains all actual Stanza/cap-4 links overlapping the original source content,",
        "including source-only gaps. Punctuation-only overlap with an adjacent unit is ignored.",
        "No new matches are manually regrouped or repaired, and all displayed text is original.",
        "One source passage can now cover several links; its rating considers those links",
        "individually, including their missing or extra content, not just their concatenation.", "",
        "Scores are subjective Copilot semantic-correspondence ratings, not COMET, probabilities,",
        "independent human labels, or an accuracy estimate. Scale: 10 fully corresponding;",
        "8-9 mostly corresponding; 6-7 substantive local omission/ambiguity; 4-5 substantial",
        "coverage mismatch; 2-3 wrong clauses; 1 unmatched or no useful correspondence.",
        "The previous published scores are retained. The earlier threshold <=7 still means",
        "needs attention. These are targeted, dependent examples with repeated cases/links.", "",
        "Source anchoring means a former target overhang may now be a separate unmatched target",
        "outside this cohort. Therefore the all-case coverage audit remains necessary; cleaner",
        "selected pairs do not imply that the full document has been recovered.", "",
        "## Summary", "", "REVIEW_SUMMARY_PENDING", "",
        "## Scores", "",
        "| Sample | Case | Direction | Previous | Stanza, cap 4 | Assessment |",
        "| --- | --- | --- | ---: | ---: | --- |",
    ]
    for sample in samples:
        number, row = sample["number"], sample["case"]
        lines.append(f"| {number:02d} | {row['case_id']} | {row['direction']} | "
                     f"{sample['previous_score']} | PENDING | REVIEW_{number:02d}_PENDING |")
    for sample in samples:
        number, row = sample["number"], sample["case"]
        lines.extend(["", f"## Sample {number:02d}: {row['direction']}", "",
                      f"Case: `{row['case_id']}`; document: `{row['doc_id']}`.",
                      "All link and sentence numbers below are 1-based."])
        variants = [("Previous", "baseline", [sample["baseline_link"]]),
                    ("Stanza, cap 4", sample["variant"], sample["new_links"])]
        for label, name, indices in variants:
            result = row["variants"][name]
            lines.extend(["", f"### {label}", ""])
            for index in indices:
                link = result["links"][index]
                lines.extend([f"Raw link {index + 1}:", ""])
                for side, key in (("source", "trg"), ("reference", "src")):
                    language = row["source_language" if side == "source" else "target_language"]
                    label = LANGUAGES.get(language, language)
                    lines.extend([f"{side.title()} ({label}):", ""])
                    if not link[key]:
                        lines.extend(["**Unmatched: no text on this side.**", ""])
                    for part in link[key]:
                        lines.extend([f"Sentence {part + 1}:", "", "~~~~text",
                                      result["sentences"][side][part]["text"], "~~~~", ""])
    return "\n".join(lines).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description="Export saved SentAlign links for manual review")
    parser.add_argument("--report", type=Path, default=Path(
        "reports/real_document_metrics/sentalign_three_per_language_20261124.json"))
    parser.add_argument("--output", type=Path,
                        default=Path(
                            "docs/archive/evaluation/sentalign-manual-review-10-pairs.md"
                        ))
    parser.add_argument("--comparison-report", type=Path)
    parser.add_argument("--previous-review", type=Path,
                        default=Path(
                            "docs/archive/evaluation/sentalign-manual-review-10-pairs.md"
                        ))
    args = parser.parse_args()
    if args.output.exists():
        raise FileExistsError(f"Preserving existing review notes: {args.output}")
    report_path = args.comparison_report or args.report
    report_bytes = report_path.read_bytes()
    report = json.loads(report_bytes)
    if args.comparison_report is not None:
        samples = select_comparison_samples(
            report, args.previous_review.read_text(encoding="utf-8"),
        )
        rendered = render_comparison_review(
            samples, report_path, sha256(report_bytes).hexdigest(), output_path=args.output,
        )
    else:
        samples = select_samples(report, SpacySentenceSegmenter({}))
        rendered = render_review(
            samples, report_path, sha256(report_bytes).hexdigest(), output_path=args.output,
        )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(rendered, encoding="utf-8")
    print(f"Exported {len(samples)} review samples to {args.output}")


if __name__ == "__main__":
    main()