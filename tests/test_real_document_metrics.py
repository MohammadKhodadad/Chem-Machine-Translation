import importlib.util
import json
import sys
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
SPEC = importlib.util.spec_from_file_location(
    "evaluate_real_document_metrics", SCRIPTS / "evaluate_real_document_metrics.py",
)
assert SPEC and SPEC.loader
runner = importlib.util.module_from_spec(SPEC)
try:
    SPEC.loader.exec_module(runner)
finally:
    sys.path.remove(str(SCRIPTS))

def test_coverage_summary_uses_pooled_counts_not_mean_document_percentages():
    rows = []
    for matched, excluded in ((2, 1), (8, 0)):
        coverage = {
            "total_blocks": matched, "matched_blocks": matched,
            "scored_blocks": matched - excluded, "excluded_blocks": excluded,
            "sentences": {side: {"total_sentences": matched, "excluded_sentences": excluded,
                                 "scored_sentences": matched - excluded}
                          for side in ("source", "reference", "prediction")},
        }
        rows.append({
            "dataset": "sample", "direction": "en-de",
            "scores": {metric: 0.9 for metric in runner.METRICS},
            "metric_details": {metric: {"coverage": coverage} for metric in runner.METRICS[1:]},
        })
    summary = runner.summarize_coverage(rows)
    assert len(summary) == 4
    assert all(item["excluded_matched_block_percentage"] == 10 for item in summary)
    assert all(item["sentences"]["reference"]["excluded_percentage"] == 10 for item in summary)


REAL_DOCUMENTS = json.loads(
    (Path(__file__).parent / "fixtures" / "real_document_metrics.json").read_text(encoding="utf-8")
)["documents"]


@pytest.mark.parametrize("renderer_name", ["render_review", "render_comparison_review"])
def test_review_report_links_follow_archive_output_path(tmp_path, renderer_name):
    sys.path.insert(0, str(SCRIPTS))
    try:
        import export_sentalign_manual_review as exporter
    finally:
        sys.path.remove(str(SCRIPTS))

    report_path = tmp_path / "reports" / "snapshot.json"
    output_path = tmp_path / "docs" / "archive" / "evaluation" / "review.md"
    rendered = getattr(exporter, renderer_name)(
        [], report_path, "snapshot", output_path=output_path,
    )
    assert "](../../../reports/snapshot.json)" in rendered
    assert rendered.endswith("\n")
    assert not rendered.endswith("\n\n")


def test_generated_reference_selection_rejects_source_near_copies(tmp_path):
    sys.path.insert(0, str(SCRIPTS))
    try:
        from evaluate_generated_reference_alignment import select_generated_cases
    finally:
        sys.path.remove(str(SCRIPTS))
    source = "Original source material with detailed technical conditions."
    base = {"source_text": source, "predicted_translation": "Generated German text.",
            "ground_truth_translation": source + " -", "model": "saved-model",
            "source_id": "bad-reference", "direction": "en-de",
            "metadata": {"target_language_code": "de"}}
    valid = {**base, "source_id": "valid-reference",
             "ground_truth_translation": "Distinct real German reference."}
    path = tmp_path / "saved.jsonl"
    path.write_text("\n".join(json.dumps(row) for row in (base, valid)), encoding="utf-8")
    selected = select_generated_cases([path])
    assert len(selected) == 1
    assert selected[0]["source_id"] == "valid-reference"
    assert selected[0]["input_line"] == 2


def test_generated_reference_alignment_uses_prediction_not_original_source():
    sys.path.insert(0, str(SCRIPTS))
    try:
        from evaluate_generated_reference_alignment import align_generated_case
    finally:
        sys.path.remove(str(SCRIPTS))

    class Segmenter:
        def segment(self, text, language):
            assert language == "de"
            return [text]

    class Scorer:
        segmenter = Segmenter()

        def _align(self, left, right):
            assert left == ["Real target."]
            assert right == ["Generated translation."]
            self._alignment_audits.append({"links": [{"src": [0], "trg": [0]}]})

    result = align_generated_case({
        "case_id": "generated-01", "target_language": "de",
        "original_source_text": "Must never be aligned here.",
        "generated_translation": "Generated translation.", "reference_target": "Real target.",
    }, Scorer())
    assert result["sentences"]["generated"][0]["text"] == "Generated translation."
    assert "source" not in result["sentences"]
    assert result["summary"]["generated"]["paired_text_percentage"] == 100


def test_sentalign_comparison_selects_three_distinct_length_strata_per_language():
    sys.path.insert(0, str(SCRIPTS))
    try:
        from evaluate_sentalign_filter_comparison import select_cases
    finally:
        sys.path.remove(str(SCRIPTS))
    audit = {"records": [], "text_audits": {}}
    for language in ("de", "zh"):
        for index, maximum in enumerate((100, 511, 600)):
            key = f"{language}:{index}"
            audit["text_audits"][key] = {
                "language": language, "sentence_count": 2, "max_sentence_embedding_tokens": 600,
                "max_sentence_tokens": maximum, "max_word_eligible_local_span_tokens": maximum,
                "full_tokens": 1200,
                "overlong_sentences": [{"words": 100}] if maximum > 510 else [],
            }
            audit["records"].append({
                "dataset": "sample", "direction": f"en-{language}", "source": key,
                "reference": key, "manifest_line": index + 1, "doc_id": key,
                "source_row_id": key,
            })
    selected = select_cases(audit)
    assert len(selected) == 6
    for language in ("de", "zh"):
        rows = [row for row in selected if row["target_language"] == language]
        assert len({row["doc_id"] for row in rows}) == 3
        assert [row["stratum"] for row in rows] == [
            "safe", "overlong_sentence", "overlong_sentence",
        ]


@pytest.mark.parametrize("broken", [False, True])
def test_alignment_comparison_tracks_original_offsets_and_text_coverage(broken):
    from hashlib import sha256

    sys.path.insert(0, str(SCRIPTS))
    try:
        from evaluate_sentalign_filter_comparison import alignment_inputs, describe_alignment
    finally:
        sys.path.remove(str(SCRIPTS))

    class Segmenter:
        def segment(self, text, language):
            return text.strip().split("\n")

    source, reference = " First.\nSecond. ", "Target."
    row = {
        "case_id": "test", "source_language": "en", "target_language": "de",
        "source_text": source, "reference_text": reference,
        "source": "en:" + sha256(source.encode()).hexdigest(),
        "reference": "de:" + sha256(reference.encode()).hexdigest(),
    }
    inputs = alignment_inputs(row, Segmenter())
    assert inputs["source"] == [
        {"text": "First.", "start": 1, "end": 7},
        {"text": "Second.", "start": 8, "end": 15},
    ]
    links = [{"src": [0], "trg": [0], "score": 0.8}]
    if broken:
        with pytest.raises(ValueError, match="exactly once"):
            describe_alignment(inputs, links)
    else:
        result = describe_alignment(inputs, links + [{"src": [], "trg": [1], "score": 0.0}])
        assert result["summary"]["paired_links"] == 1
        assert result["summary"]["source"]["paired_text_percentage"] == pytest.approx(600 / 13)
        assert result["summary"]["reference"]["paired_text_percentage"] == 100


@pytest.mark.parametrize("changed", [None, "audit", "cases"])
def test_sentalign_comparison_resume_checks_audit_and_selected_cases(changed):
    sys.path.insert(0, str(SCRIPTS))
    try:
        from evaluate_sentalign_filter_comparison import validate_resume
    finally:
        sys.path.remove(str(SCRIPTS))
    report = {"audit_sha256": "original", "results": [{"case_id": "de-1", "dataset": "sample"}]}
    cases = [{"case_id": "de-1", "dataset": "sample"}, {"case_id": "de-2", "dataset": "sample"}]
    if changed == "audit":
        with pytest.raises(ValueError, match="audit changed"):
            validate_resume(report, "different", cases)
    elif changed == "cases":
        cases[0]["case_id"] = "de-3"
        with pytest.raises(ValueError, match="selected cases changed"):
            validate_resume(report, "original", cases)
    else:
        validate_resume(report, "original", cases)


@pytest.mark.parametrize("changed", [None, "baseline_sha256", "versions", "settings", "text",
                                     "baseline_links", "coverage"])
def test_alignment_resume_preserves_completed_work_and_rejects_changed_inputs(changed):
    from copy import deepcopy

    sys.path.insert(0, str(SCRIPTS))
    try:
        from evaluate_sentalign_filter_comparison import (
            describe_alignment,
            validate_alignment_resume,
        )
    finally:
        sys.path.remove(str(SCRIPTS))
    inputs = {
        side: [{"text": "Original.", "start": 0, "end": 9}]
        for side in ("source", "reference")
    }
    result = describe_alignment(inputs, [{"src": [0], "trg": [0], "score": 0.9}])
    expected = {
        "baseline_sha256": "original", "seed": 42, "torch_threads": 4,
        "versions": {"stanza": "pinned"},
        "variants": {"stanza_original_cap": {"max_concatenations": 4}},
        "results": [{"case_id": "zh-1", "source_text": "Original.",
                     "variants": {"baseline": result}}],
    }
    saved = deepcopy(expected)
    saved["results"][0]["variants"]["stanza_original_cap"] = deepcopy(result)
    saved["variants"]["stanza_original_cap"]["backend_config"] = {"max_concatenations": 4}
    if changed in {"baseline_sha256", "versions"}:
        saved[changed] = "changed"
    elif changed == "settings":
        saved["variants"]["stanza_original_cap"]["max_concatenations"] = 8
    elif changed == "text":
        saved["results"][0]["source_text"] = "Changed."
    elif changed == "baseline_links":
        saved["results"][0]["variants"]["baseline"]["links"][0]["score"] = 0.1
    elif changed == "coverage":
        saved["results"][0]["variants"]["stanza_original_cap"]["links"][0]["trg"] = []
    before = deepcopy(saved)
    if changed is None:
        validate_alignment_resume(saved, expected)
    else:
        with pytest.raises(ValueError):
            validate_alignment_resume(saved, expected)
    assert saved == before


def test_alignment_review_requires_completion_and_keeps_unmatched_original_text():
    sys.path.insert(0, str(SCRIPTS))
    try:
        from evaluate_sentalign_filter_comparison import describe_alignment, render_alignment_review
    finally:
        sys.path.remove(str(SCRIPTS))
    inputs = {
        "source": [{"text": "First.  ", "start": 0, "end": 8},
                   {"text": "Second.", "start": 9, "end": 16}],
        "reference": [{"text": "Original target.", "start": 0, "end": 16}],
    }
    result = describe_alignment(inputs, [
        {"src": [0], "trg": [0], "score": 0.9}, {"src": [], "trg": [1], "score": 0},
    ])
    report = {"completed": False, "baseline_sha256": "digest", "results": [{
        "case_id": "zh-1", "direction": "en-zh", "variants": {
            name: result for name in ("baseline", "stanza_original_cap", "stanza_expanded_cap")
        },
    }]}
    with pytest.raises(ValueError, match="completed"):
        render_alignment_review(report)
    report["completed"] = True
    text = render_alignment_review(report)
    assert "zh-1: en-zh" in text
    assert "Link 2: unmatched" in text
    assert "~~~~text\nFirst.  \n~~~~" in text
    assert "~~~~text\nSecond.\n~~~~" in text
    assert "Overlapping baseline links: 2." in text
    assert "Pooled characters" in text


@pytest.mark.parametrize("mutation", [None, "unmatched", "missing_variant", "hash", "span"])
def test_paired_review_maps_source_content_without_punctuation_overhang(mutation):
    from copy import deepcopy
    from hashlib import sha256

    sys.path.insert(0, str(SCRIPTS))
    try:
        from export_sentalign_manual_review import (
            render_comparison_review,
            select_comparison_samples,
        )
    finally:
        sys.path.remove(str(SCRIPTS))
    source, target = "First. (Second.", "Target. Other."
    baseline = {
        "sentences": {
            "source": [{"text": "First. (", "start": 0, "end": 8},
                       {"text": "Second.", "start": 8, "end": 15}],
            "reference": [{"text": "Target.", "start": 0, "end": 7},
                          {"text": "Other.", "start": 8, "end": 14}],
        }, "links": [{"src": [0], "trg": [0]}, {"src": [1], "trg": [1]}],
    }
    updated = deepcopy(baseline)
    updated["sentences"]["source"] = [
        {"text": "First.", "start": 0, "end": 6},
        {"text": "(Second.", "start": 7, "end": 15},
    ]
    row = {
        "case_id": "de-1", "doc_id": "document", "direction": "en-de",
        "source_language": "en", "target_language": "de",
        "source_text": source, "reference_text": target,
        "source": "en:" + sha256(source.encode()).hexdigest(),
        "reference": "de:" + sha256(target.encode()).hexdigest(),
        "variants": {"baseline": baseline, "stanza_original_cap": updated},
    }
    report = {"baseline_sha256": "a" * 64, "results": [row]}
    previous = ("Report SHA-256: `" + "a" * 64 + "`\n"
                "| 01 | en-de | 9 | Aligned |\n"
                "## Sample 01: English -> German\n"
                "- case: `de-1`; raw source-alignment link: 1 (1-based).\n")
    if mutation == "missing_variant":
        del row["variants"]["stanza_original_cap"]
    elif mutation == "hash":
        row["source"] = "changed"
    elif mutation == "span":
        updated["sentences"]["source"][0]["text"] = "Changed."
    elif mutation == "unmatched":
        updated["links"][0]["src"] = []
    if mutation in {"missing_variant", "hash", "span"}:
        with pytest.raises(ValueError):
            select_comparison_samples(report, previous)
        return
    samples = select_comparison_samples(report, previous)
    assert len(samples) == 1
    assert samples[0]["new_links"] == [0]
    assert samples[0]["previous_score"] == 9
    text = render_comparison_review(samples, Path("report.json"), "digest")
    assert "First. (" in text
    assert "First.\n~~~~" in text
    assert "(Second." not in text
    assert ("**Unmatched: no text on this side.**" in text) == (mutation == "unmatched")


CHINESE_DOCUMENTS = json.loads(
    (
        Path(__file__).parent / "fixtures" / "real_document_metrics_chinese_length_safe.json"
    ).read_text(encoding="utf-8")
)["documents"]


def test_sentalign_summary_separates_recovered_scores_from_changed_missingness():
    sys.path.insert(0, str(SCRIPTS))
    try:
        from evaluate_sentalign_filter_comparison import summarize
    finally:
        sys.path.remove(str(SCRIPTS))
    rows = [{"target_language": "de", "strict_score": before, "filtered_score": after,
             "strict_error": "size error" if before is None else None}
            for before, after in ((None, 0.9), (0, None), (None, None), (0.8, 0.8))]
    summary = summarize(rows)
    for item in summary:
        assert item["case_count"] == 4
        assert item["strict_scored_rows"] == item["filtered_scored_rows"] == 2
        assert item["recovered_rows"] == item["zero_to_unscored_rows"] == 1
        assert item["unscored_in_both_rows"] == 1
        assert item["paired_mean_score_change"] == 0
        assert item["audited_case_count"] == 0


@pytest.mark.parametrize("mutation", [None, "incomplete", "changed_text"])
def test_manual_review_export_preserves_original_links_and_text(mutation):
    sys.path.insert(0, str(SCRIPTS))
    try:
        from export_sentalign_manual_review import render_review, select_samples
    finally:
        sys.path.remove(str(SCRIPTS))
    from chem_machine_translation.evaluation.aligned_comet import SpacySentenceSegmenter

    report_path = Path("reports/real_document_metrics/sentalign_three_per_language_20261124.json")
    report = json.loads(report_path.read_text(encoding="utf-8"))
    segmenter = SpacySentenceSegmenter({})
    if mutation == "incomplete":
        report["completed"] = False
        with pytest.raises(ValueError, match="must be completed"):
            select_samples(report, segmenter)
        return
    if mutation == "changed_text":
        report["results"][0]["source_text"] += " changed"
        with pytest.raises(ValueError, match="text hash differs"):
            select_samples(report, segmenter)
        return
    samples = select_samples(report, segmenter)
    assert len(samples) == len({sample["direction"] for sample in samples}) == 10
    assert {sample["target_language"] for sample in samples} == {
        "de", "en", "es", "fr", "ja", "pt", "ru", "zh",
    }
    assert any(len(sample["source_indices"]) > 1 for sample in samples)
    assert any(len(sample["target_indices"]) > 1 for sample in samples)
    rendered = render_review(samples, report_path, "test-checksum")
    rows = {row["case_id"]: row for row in report["results"]}
    for sample in samples:
        row = rows[sample["case_id"]]
        link = row["filtered_details"]["config"]["source_alignment"]["links"][sample["link_index"]]
        assert sample["source_indices"] == link["trg"]
        assert sample["target_indices"] == link["src"]
        for side, field, language in (("source", "source_text", row["source_language"]),
                                      ("target", "reference_text", row["target_language"])):
            sentences = segmenter.segment(row[field], language)
            assert sample[f"{side}_segments"] == [
                sentences[index] for index in sample[f"{side}_indices"]
            ]
            assert all(text in rendered for text in sample[f"{side}_segments"])
    assert rendered.count("### Manual Review") == 10


def test_real_variants_use_only_reference_and_real_donor_sentences():
    document = {"id": "one", "dataset": "patents", "target_language": "de",
                "reference": "a\nb\nc\nd", "reference_sentences": ["a", "b", "c", "d"]}
    donor = {"id": "two", "dataset": "patents", "target_language": "de",
             "reference": "x\ny", "reference_sentences": ["x", "y"]}
    variants = {item["condition"]: item for item in runner.build_variants(document, donor)}
    assert len(variants) == 8
    assert variants["reference_control"]["prediction"] == document["reference"]
    assert variants["tail_omission_50"]["prediction"] == "a\nb"
    assert variants["tail_replacement_50"]["prediction"] == "a\nb\nx\ny"
    assert variants["tail_replacement_75"]["prediction"] == "a\nx\ny\nx"
    assert variants["wrong_document"]["prediction"] == donor["reference"]
    assert variants["tail_replacement_50"]["changed_reference_indices"] == [2, 3]


def test_real_variants_reject_cross_language_donor():
    with pytest.raises(ValueError, match="same target language"):
        runner.build_variants({"target_language": "de"}, {"target_language": "fr"})


def test_real_summary_reports_scoring_failures_without_imputation():
    result = runner.summarize([
        {"dataset": "patents", "condition": "control",
         "scores": {"comet": 0.9, "reference_assignment_comet": 0.8, "sentalign_comet": None}},
    ])
    sentalign = next(row for row in result if row["metric"] == "sentalign_comet")
    assert sentalign["case_count"] == 1
    assert sentalign["scored_count"] == 0
    assert sentalign["mean"] is None


def test_quality_checks_record_failures_instead_of_assuming_expected_order():
    results = []
    for condition, score in (
        ("reference_control", 0.9), ("tail_omission_25", 0.9), ("tail_omission_50", 0.8),
        ("tail_omission_75", 0.5), ("tail_replacement_25", 0.8),
        ("tail_replacement_50", 0.7), ("tail_replacement_75", 0.3), ("wrong_document", 0.1),
    ):
        results.append({"document_id": "one", "dataset": "patents", "condition": condition,
                        "scores": dict.fromkeys(runner.METRICS, score)})
    checks = runner.quality_checks(results)
    assert len(checks) == 27
    assert sum(check["passed"] is False for check in checks) == 6


def test_real_fixture_covers_all_three_datasets_and_directions():
    assert len(REAL_DOCUMENTS) == 9
    assert {document["dataset"] for document in REAL_DOCUMENTS} == {
        "google_patents", "jrc_articles", "jrc_definitions",
    }
    for dataset in {document["dataset"] for document in REAL_DOCUMENTS}:
        documents = [document for document in REAL_DOCUMENTS if document["dataset"] == dataset]
        assert {document["direction"] for document in documents} == {"en-de", "en-fr", "en-es"}
        assert len({document["provenance"]["doc_id"] for document in documents}) == 3


def test_chinese_fixture_uses_same_eligibility_as_original_cohort():
    assert len(REAL_DOCUMENTS) == 9
    assert len(CHINESE_DOCUMENTS) == 1
    document = CHINESE_DOCUMENTS[0]
    assert document["dataset"] == "google_patents"
    assert document["direction"] == "en-zh"
    assert document["source_language"] == "en"
    assert document["target_language"] == "zh"
    assert document["selection_allow_overlong_sentences"] is False
    assert document["maximum_sentence_tokens"] == 388
    assert len(document["reference_sentences"]) == 5
    assert document["provenance"]["publication_number"] == "TW-201519892-A"
    assert document["donor"]["selection_allow_overlong_sentences"] is False


@pytest.mark.parametrize(
    "document", REAL_DOCUMENTS + CHINESE_DOCUMENTS, ids=lambda document: document["id"],
)
def test_actual_long_record_provenance_and_all_eight_variants(document):
    donor = document["donor"]
    for item in (document, donor):
        assert runner.text_hash(item["source"]) == item["source_sha256"]
        assert runner.text_hash(item["reference"]) == item["reference_sha256"]
        assert min(item["full_token_counts"].values()) >= 600
        assert max(item["full_token_counts"].values()) <= 2000
        assert item["maximum_sentence_tokens"] <= 510
        assert item["provenance"]["manifest_line"] >= 1
    assert donor["dataset"] == document["dataset"]
    assert donor["target_language"] == document["target_language"]
    assert donor["provenance"]["doc_id"] != document["provenance"]["doc_id"]
    variants = runner.build_variants(document, donor)
    assert len(variants) == 8
    assert variants[0]["prediction"] == document["reference"]
    assert variants[-1]["prediction"] == donor["reference"]
    allowed_sentences = set(document["reference_sentences"] + donor["reference_sentences"])
    for variant in variants[1:-1]:
        assert variant["prediction"]
        assert variant["prediction"] != document["reference"]
        assert set(variant["prediction"].splitlines()).issubset(allowed_sentences)
        assert runner.text_hash(variant["prediction"]) == variant["prediction_sha256"]


@pytest.mark.parametrize("allow_overlong, expected_primary, expected_donor, eligible", [
    (False, "2", "1", 3), (True, "3", "2", 4),
])
def test_selection_reads_actual_context_column_and_keeps_distinct_donor(
    tmp_path, monkeypatch, allow_overlong, expected_primary, expected_donor, eligible,
):
    metadata = []
    pairs = {}
    for index, count in enumerate((4, 5, 6, 600)):
        identity = str(index)
        source = " | ".join(["word " * count] * 4)
        reference = " | ".join([f"target{index} " * count] * 4)
        if index == 3:
            source = " | ".join(["word " * count] + ["word"] * 3)
            reference = " | ".join([f"target{index} " * count] + [f"target{index}"] * 3)
        pairs[identity] = ({"context": source}, {"context": reference})
        metadata.append({
            "dataset": "patents", "source_id": identity, "source_row_id": identity,
            "target_row_id": identity, "doc_id": identity, "direction": "en-de",
            "source_language_code": "en", "target_language_code": "de",
        })
    manifest = tmp_path / "sample-manifest.jsonl"
    manifest.write_text("\n".join(json.dumps(row) for row in metadata), encoding="utf-8")

    class Loader:
        def __init__(self, path):
            pass

        def rows_for_manifest(self, row):
            return pairs[row["source_id"]]

    class Tokenizer:
        def encode(self, text, **kwargs):
            return text.split()

    class Segmenter:
        def segment(self, text, language):
            return [part.strip() for part in text.split("|")]

    monkeypatch.setattr(runner, "ParallelRowsLoader", Loader)
    documents, screening = runner.select_documents(
        {"patents": tmp_path}, Tokenizer(), Segmenter(), ["en-de"], min_tokens=10,
        allow_overlong_sentences=allow_overlong,
    )
    assert documents[0]["provenance"]["source_id"] == expected_primary
    assert documents[0]["donor"]["provenance"]["source_id"] == expected_donor
    assert documents[0]["selection_allow_overlong_sentences"] is allow_overlong
    assert screening[0]["eligible_count"] == eligible