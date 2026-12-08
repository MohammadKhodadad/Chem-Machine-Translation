import importlib.util
from pathlib import Path

import pytest


@pytest.fixture
def review():
    path = Path(__file__).parents[1] / "scripts/review_long_context_bertscore_terms.py"
    spec = importlib.util.spec_from_file_location("term_review", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_trace_keeps_greedy_direction_and_all_reference_occurrences(review):
    result = review.term_trace(
        "valve valve", "valve", [(0, 0), (0, 5), (6, 11), (0, 0)],
        [1.0, 0.8, 0.6, 1.0], [0, 2, 1, 3], "tap valve",
        [(0, 0), (0, 3), (4, 9), (0, 0)],
    )
    assert result["recall"] == pytest.approx(0.7)
    assert result["occurrences"] == 2
    assert result["token_count"] == 2
    assert result["first_occurrence_links"][0]["candidate_piece"] == "valve"
    assert result["first_occurrence_links"][0]["candidate_character_span"] == [4, 9]


def test_trace_does_not_hide_special_token_winners(review):
    result = review.term_trace("valve", "valve", [(0, 0), (0, 5), (0, 0)],
                               [1.0, 0.4, 1.0], [0, 0, 2], "tap", [(0, 0), (0, 3), (0, 0)])
    assert result["first_occurrence_links"][0]["candidate_special_token"]


def test_offset_encoding_refuses_overbudget_text_before_model_execution(review):
    pytest.importorskip("torch")
    from types import SimpleNamespace

    class Tokenizer:
        def encode(self, *args, **kwargs):
            return [0, 10, 11, 12, 2]

    backend = SimpleNamespace(_tokenizer=Tokenizer())
    with pytest.raises(ValueError, match="refusing truncation"):
        review.encode_checked("valve", backend,
                              lambda *args, **kwargs: {"input_ids": [0, 10, 11, 12, 2]}, 4)


def test_selection_diversifies_languages_and_does_not_repeat_source_ids(review):
    rows = [
        {"target_language": language, "source_id": f"{language}-{index}",
         "exact_terms": index, "terms": ["term"] * 4, "candidate": "candidate",
         "prediction_path": "predictions.jsonl", "prediction_line": index}
        for language in ("de", "en", "es", "fr", "pt") for index in range(3)
    ]
    selected = review.select_cases(rows)
    assert len(selected) == 10
    assert len({row["source_id"] for row in selected}) == 10
    assert [row["exact_terms"] for row in selected] == [0] * 5 + [2] * 5


def test_report_refuses_missing_case_mapping_judgments(review):
    with pytest.raises(ValueError, match="Incomplete mapping review"):
        review.render_report(
            {"cases": [{"case_id": "case-01", "term_results": [{"term": "valve"}]}]},
            {"case-01": {"mapping": []}},
        )


def test_report_refuses_ungrounded_nonverbatim_judgments(review):
    with pytest.raises(ValueError, match="Missing non-verbatim assessment"):
        review.render_report(
            {"cases": [{"case_id": "case-01", "term_results": [
                {"term_id": "term-01", "candidate_exact_spans": []},
            ]}]},
            {"case-01": {"mapping": ["Bad"], "nonexact": {}}},
        )


def test_ablation_changes_only_key_term_and_keeps_reference_fixed(review):
    original = "The ozone depletion problem. Ozone depletion is harmful."
    case = {"case_id": "case-01", "candidate": original,
            "reference": "The ozone depletion problem.", "terms": ["ozone depletion"]}
    kept, removed, wrong = review.build_term_ablation(case, "ozone depletion", "water pollution")
    assert kept["candidate"] == original
    assert removed["candidate"] == "The  problem.  is harmful."
    assert wrong["candidate"] == "The water pollution problem. water pollution is harmful."
    assert all(row["reference"] == case["reference"] for row in (kept, removed, wrong))
    assert [row["exact_terms"] for row in (kept, removed, wrong)] == [1, 0, 0]
    assert len(removed["replaced_spans"]) == 2


def test_ablation_refuses_a_key_term_already_missing_from_candidate(review):
    case = {"case_id": "case-01", "candidate": "A different problem.",
            "reference": "The ozone depletion problem.", "terms": ["ozone depletion"]}
    with pytest.raises(ValueError, match="must contain"):
        review.build_term_ablation(case, "ozone depletion", "water pollution")


def comparison_payloads():
    cases = [
        {"condition": condition, "candidate": condition, "reference": "reference",
         "source": "source", "candidate_sha256": condition, "reference_sha256": "reference",
         "document_score": {"f1": value}, "term_query_score": {"recall": value},
         "scores": {"sentalign_bertscore": value, "sentalign_comet": value}}
        for condition, value in (("kept", 0.9), ("removed", 0.8), ("wrong_term", 0.7))
    ]
    import copy

    return {"cases": cases}, {"cases": copy.deepcopy(cases)}


def test_comparison_preserves_both_existing_metrics_and_adds_both_aligned_metrics(review):
    baseline, aligned = comparison_payloads()
    rows = review.compare_ablation_metrics(baseline, aligned)
    assert [row["metric"] for row in rows] == [
        "long_context_bertscore", "long_context_term_bertscore_recall",
        "sentalign_bertscore", "sentalign_comet",
    ]
    assert all(row["strict_expected_order"] for row in rows)
    assert all(row["kept_minus_removed"] == pytest.approx(0.1) for row in rows)
    assert baseline["cases"][0]["document_score"]["f1"] == 0.9


def test_comparison_refuses_different_candidate_texts(review):
    baseline, aligned = comparison_payloads()
    aligned["cases"][1]["candidate"] = "different experiment"
    with pytest.raises(ValueError, match="Different candidate"):
        review.compare_ablation_metrics(baseline, aligned)


def test_comparison_does_not_count_ties_or_regressions_as_improvements(review):
    baseline, aligned = comparison_payloads()
    aligned["cases"][1]["scores"]["sentalign_comet"] = 0.9
    aligned["cases"][2]["scores"]["sentalign_comet"] = 0.95
    row = review.compare_ablation_metrics(baseline, aligned)[-1]
    assert not row["prefers_kept_to_removed"]
    assert not row["prefers_kept_to_wrong"]
    assert not row["strict_expected_order"]


def test_unscored_results_are_not_assessed_and_excluded_term_blocks_remain_visible(review):
    baseline, aligned = comparison_payloads()
    baseline["term"] = "ozone depletion"
    for case in aligned["cases"]:
        case["scores"]["sentalign_comet"] = None
        case["aligned_details"] = {"sentalign_comet": {"blocks": [
            {"reference": "The ozone depletion problem.", "state": "matched",
             "excluded": True, "score": None},
        ]}}
    rows = review.compare_ablation_metrics(baseline, aligned)
    assert not rows[-1]["complete"]
    assert rows[-1]["prefers_kept_to_removed"] is None
    assert rows[-1]["strict_expected_order"] is None
    report = review.render_all_metric_ablation(baseline, aligned, rows)
    assert "Not assessable" in report
    assert "1 / 0 / 1 | Excluded" in report
    assert "Cannot assess: at least one condition has no aggregate score." in report


@pytest.mark.parametrize("value", [float("nan"), float("inf")])
def test_comparison_refuses_nonfinite_scores(review, value):
    baseline, aligned = comparison_payloads()
    aligned["cases"][0]["scores"]["sentalign_comet"] = value
    with pytest.raises(ValueError, match="Nonfinite score"):
        review.compare_ablation_metrics(baseline, aligned)


def test_aligned_cache_distinguishes_cases_with_the_same_condition(review, tmp_path, monkeypatch):
    import json

    pytest.importorskip("torch")
    baseline, _ = comparison_payloads()
    baseline["cases"] = baseline["cases"][:2]
    for index, case in enumerate(baseline["cases"]):
        case.update(case_id=f"case-{index}-kept", condition="kept")
    model = tmp_path / "model"
    model.mkdir()
    (model / "model.ckpt").touch()
    monkeypatch.setattr(review, "local_model_path", lambda *args: model)
    for metric in ("sentalign_comet", "sentalign_bertscore"):
        records = [{**case, "score": index / 10, "details": {}}
                   for index, case in enumerate(baseline["cases"])]
        (tmp_path / f"term_ablation_{metric}.json").write_text(
            json.dumps({"cases": records}), encoding="utf-8",
        )
    result = review.score_aligned_ablation(baseline, tmp_path, 1)
    assert [case["scores"]["sentalign_comet"] for case in result["cases"]] == [0, 0.1]


@pytest.fixture
def multilingual(monkeypatch):
    path = Path(__file__).parents[1] / "scripts/run_multilingual_metric_ablation.py"
    monkeypatch.syspath_prepend(str(path.parent))
    spec = importlib.util.spec_from_file_location("multilingual_ablation", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def multilingual_candidates():
    return [
        {"source_id": f"{language}-{index}", "direction": f"es-{language}",
         "target_language": language, "source": "source", "terms": ["ozone depletion"],
         "candidate": "The ozone depletion problem.", "reference": "The ozone depletion problem.",
         "exact_terms": 1, "prediction_path": "predictions.jsonl", "prediction_line": index + 1,
         "candidate_sha256": "original", "reference_sha256": "reference"}
        for language in ("de", "en", "es", "fr", "pt") for index in range(3)
    ]


def test_multilingual_selection_is_balanced_and_deterministic(multilingual):
    from collections import Counter

    candidates = multilingual_candidates()
    selected = multilingual.select_ablation_cases(candidates, list(multilingual.REPLACEMENTS), 2)
    assert len(selected) == 10
    assert Counter(row["target_language"] for row in selected) == dict.fromkeys(
        multilingual.REPLACEMENTS, 2,
    )
    assert len({row["source_id"] for row in selected}) == 10
    assert selected == multilingual.select_ablation_cases(
        list(reversed(candidates)), list(multilingual.REPLACEMENTS), 2,
    )
    assert all(row["term"] == "ozone depletion" for row in selected)


def test_multilingual_selection_refuses_missing_terms_or_existing_replacement(multilingual):
    cases = multilingual_candidates()[:3]
    for case in cases:
        case["candidate"] = "No key phrase."
    with pytest.raises(ValueError, match="Not enough intact-term cases"):
        multilingual.select_ablation_cases(cases, ["de"], 2)
    cases = multilingual_candidates()[:3]
    for case in cases:
        case["candidate"] += " Mondfinsternis."
    with pytest.raises(ValueError, match="Not enough intact-term cases"):
        multilingual.select_ablation_cases(cases, ["de"], 2)
    assert not multilingual.bounded_occurrences("ozone depletions", "ozone depletion")


def test_multilingual_cache_rejects_changed_terms_and_duplicate_ids(multilingual):
    expected = [{**multilingual_candidates()[0], "case_id": "case-01", "condition": "kept"}]
    with pytest.raises(ValueError, match="Cached terms differs"):
        multilingual.validate_cached_cases(expected, [{**expected[0], "terms": ["other"]}])
    with pytest.raises(ValueError, match="frozen manifest"):
        multilingual.validate_cached_cases(expected, expected * 2)


def test_multilingual_orchestration_and_resume_without_models(multilingual, tmp_path, monkeypatch):
    import json
    from types import SimpleNamespace

    predictions = tmp_path / "predictions.jsonl"
    predictions.write_text("saved input", encoding="utf-8")
    args = SimpleNamespace(
        predictions=[predictions], output_dir=tmp_path / "new-results", languages=["de", "en"],
        cases_per_language=2, threads=1, prepare_only=True,
    )
    monkeypatch.setattr(multilingual.review, "collect_candidates",
                        lambda paths: (multilingual_candidates(), []))
    monkeypatch.setattr(multilingual.review, "verify_sources", lambda cases: None)
    calls = []

    def fake_long_context(cases, model, threads):
        calls.append(len(cases))
        values = {"kept": 0.9, "removed": 0.8, "wrong_term": 0.7}
        return [{**case, "document_score": {"f1": values[case["condition"]]},
                 "term_query_score": {"recall": values[case["condition"]]}} for case in cases]

    def fake_aligned(baseline, output, threads):
        return {"cases": [{**case, "scores": {"sentalign_comet": 0.8,
                                              "sentalign_bertscore": 0.8}}
                          for case in baseline["cases"]]}

    monkeypatch.setattr(multilingual.review, "score_cases", fake_long_context)
    monkeypatch.setattr(multilingual.review, "score_aligned_ablation", fake_aligned)
    monkeypatch.setattr(multilingual.review, "local_model_path", lambda: tmp_path / "cached-model")
    multilingual.run(args)
    assert calls == []
    assert not (args.output_dir / "long_context_scores.json").exists()
    args.prepare_only = False
    multilingual.run(args)
    multilingual.run(args)
    assert calls == [12]
    result = json.loads((args.output_dir / "comparison.json").read_text(encoding="utf-8"))
    assert len(result["cases"]) == 4
    assert all(len(case["rows"]) == 4 for case in result["cases"])
    assert "By Target Language" in (args.output_dir / "comparison.md").read_text(encoding="utf-8")
    predictions.write_text("changed input", encoding="utf-8")
    with pytest.raises(ValueError, match="Inputs/settings changed"):
        multilingual.run(args)


def test_multilingual_summary_does_not_count_unscored_conditions(multilingual, review):
    baseline, aligned = comparison_payloads()
    aligned["cases"][0]["scores"]["sentalign_comet"] = None
    rows = review.compare_ablation_metrics(baseline, aligned)
    result = multilingual.summarize([{"target_language": "en", "rows": rows}])
    comet = next(row for row in result if row["language"] == "all"
                 and row["metric"] == "sentalign_comet")
    assert comet["total_cases"] == 1
    assert comet["assessable_cases"] == 0
    assert comet["kept_beats_removed"] == comet["kept_beats_wrong"] == 0


def test_fifth_metric_preferences_keep_original_tolerance_and_missing_status(multilingual):
    cases = [{"condition": condition, "score": score}
             for condition, score in (("kept", 0.9), ("removed", 0.8), ("wrong_term", 0.7))]
    row = multilingual.fifth_preference_row(cases)
    assert row["metric"] == "sentalign_bge_m3_bertscore"
    assert row["strict_expected_order"]
    assert row["kept_minus_removed"] == pytest.approx(0.1)
    cases[0]["score"] = None
    assert multilingual.fifth_preference_row(cases)["prefers_kept_to_wrong"] is None
    cases[0]["score"] = float("nan")
    with pytest.raises(ValueError, match="Nonfinite"):
        multilingual.fifth_preference_row(cases)


def test_frozen_alignment_reuse_discards_previous_scores_and_exclusions(multilingual):
    original = [{"reference": "reference", "prediction": "candidate",
                 "reference_indices": [0, 1], "prediction_indices": [0], "state": "matched",
                 "score": 0.1, "precision": 0.2, "excluded": True, "token_counts": {}}]
    blocks = multilingual.frozen_block_inputs(original)
    assert blocks == [{"reference": "reference", "prediction": "candidate",
                       "reference_indices": [0, 1], "prediction_indices": [0], "state": "matched"}]
    assert original[0]["excluded"] is True


def test_fifth_report_links_combined_extension_and_frozen_block_audit(multilingual):
    row = multilingual.fifth_preference_row([
        {"condition": condition, "score": score}
        for condition, score in (("kept", 0.9), ("removed", 0.8), ("wrong_term", 0.7))
    ])
    cases = [{"case_id": "case-01", "direction": "de-en", "target_language": "en",
              "term": "ozone", "replacement": "lunar eclipse", "rows": [row]}]
    report = multilingual.render_report(cases, multilingual.summarize(cases))
    assert "[combined results](comparison_five_metrics.json)" in report
    assert "[BGE-M3 block audits](term_ablation_sentalign_bge_m3_bertscore.json)" in report
    assert "reuses the exact saved XLM-R SentAlign blocks" in report