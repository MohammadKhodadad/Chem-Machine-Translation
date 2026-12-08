import importlib.util
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

SCRIPT_PATH = Path(__file__).resolve().parents[1] / "scripts" / "evaluate_parallel_manifest.py"
SPEC = importlib.util.spec_from_file_location("evaluate_parallel_manifest", SCRIPT_PATH)
assert SPEC and SPEC.loader
evaluator = importlib.util.module_from_spec(SPEC)
sys.modules["evaluate_parallel_manifest"] = evaluator
SPEC.loader.exec_module(evaluator)


@pytest.mark.parametrize("preset, count", [
    ("document_metrics", 5), ("context_safe_all", 14), ("cheap", 12),
])
def test_saved_predictions_route_to_shared_writer_without_translation(
    monkeypatch, tmp_path, preset, count,
):
    predictions = tmp_path / "predictions.jsonl"
    predictions.write_text(json.dumps({"source_id": "saved-1"}) + "\n", encoding="utf-8")
    output = tmp_path / "scores.jsonl"
    config = SCRIPT_PATH.parents[1] / "config/evaluation" / f"{preset}.toml"
    calls = []

    def writer(**kwargs):
        calls.append(kwargs)
        return kwargs["prediction_rows"]

    def unexpected(*args, **kwargs):
        pytest.fail("Saved predictions must bypass translation and manifest model construction.")

    monkeypatch.setattr(evaluator, "write_scores", writer)
    monkeypatch.setattr(evaluator, "load_settings", lambda: SimpleNamespace())
    monkeypatch.setattr(evaluator, "build_translator", unexpected)
    monkeypatch.setattr(evaluator, "build_document_bertscore_scorers", unexpected)
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--predictions", str(predictions),
        "--output", str(output), "--evaluation-config", str(config), "--overwrite-scores",
    ])
    evaluator.main()
    assert len(calls) == 1
    assert len(calls[0]["evaluation"].metrics) == count
    assert calls[0]["prediction_rows"] == [{"source_id": "saved-1"}]
    assert calls[0]["scores_path"] == output
    assert calls[0]["overwrite"] is True


def test_saved_predictions_cannot_overwrite_input(monkeypatch, tmp_path):
    path = tmp_path / "predictions.jsonl"
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--predictions", str(path), "--output", str(path),
    ])
    with pytest.raises(ValueError, match="different files"):
        evaluator.main()


def test_saved_predictions_reject_translation_options(monkeypatch, tmp_path):
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--predictions", str(tmp_path / "predictions.jsonl"),
        "--output", str(tmp_path / "scores.jsonl"), "--translator", "one-shot",
    ])
    with pytest.raises(ValueError, match="translation/manifest"):
        evaluator.main()


def test_predictions_input_is_mutually_exclusive_with_dataset(monkeypatch):
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--predictions", "predictions.jsonl",
        "--dataset-dir", "dataset", "--output", "scores.jsonl",
    ])
    with pytest.raises(SystemExit) as exc:
        evaluator.parse_args()
    assert exc.value.code == 2


def test_resolve_translator_maps_openai_alias() -> None:
    assert evaluator.resolve_translator(None, "openai") == "one-shot"
    assert evaluator.resolve_translator("dry-run", None) == "dry-run"


def test_resolve_translator_rejects_two_options() -> None:
    with pytest.raises(ValueError, match="Use either --translator"):
        evaluator.resolve_translator("one-shot", "openai")


def test_resolve_translation_domain_infers_legal_source() -> None:
    assert (
        evaluator.resolve_translation_domain(
            "auto",
            [{"dataset": "jrc_acquis", "direction": "en-es"}],
        )
        == "legal"
    )


def test_resolve_translation_domain_infers_chemistry_source() -> None:
    assert (
        evaluator.resolve_translation_domain(
            "auto",
            [{"dataset": "google_patents", "direction": "en-de"}],
        )
        == "chemistry"
    )


def test_aligned_comet_cli_accepts_configuration(monkeypatch) -> None:
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--dataset-dir", "unused", "--output", "unused.jsonl",
        "--metric", "aligned_comet", "--aligned-comet-config", "custom.toml",
    ])
    args = evaluator.parse_args()
    assert args.metric == ["aligned_comet"]
    assert args.aligned_comet_config == Path("custom.toml")


@pytest.mark.parametrize("metric_name", ["reference_assignment_metricx", "sentalign_metricx"])
def test_metricx_cli_rejects_removed_metrics(monkeypatch, metric_name):
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--dataset-dir", "unused", "--output", "unused.jsonl",
        "--metric", metric_name, "--metricx-config", "metricx.toml",
    ])
    with pytest.raises(SystemExit) as exc:
        evaluator.parse_args()
    assert exc.value.code == 2


def test_metricx_cli_rejects_removed_config_flag(monkeypatch):
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--dataset-dir", "unused", "--output", "unused.jsonl",
        "--metric", "bleu", "--metricx-config", "metricx.toml",
    ])
    with pytest.raises(SystemExit) as exc:
        evaluator.parse_args()
    assert exc.value.code == 2


@pytest.mark.parametrize("metric_name", ["reference_assignment_comet", "sentalign_comet"])
def test_named_document_metrics_accept_configuration(monkeypatch, metric_name):
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--dataset-dir", "unused", "--output", "unused.jsonl",
        "--metric", metric_name, f"--{metric_name.replace('_', '-')}-config", "custom.toml",
    ])
    args = evaluator.parse_args()
    assert args.metric == [metric_name]
    attribute = "aligned_comet_config" if metric_name == "reference_assignment_comet" else (
        "sentalign_comet_config"
    )
    assert getattr(args, attribute) == Path("custom.toml")


def test_single_evaluation_config_selects_old_and_new_metrics(monkeypatch, tmp_path):
    path = tmp_path / "evaluation.toml"
    path.write_text(
        'metrics = ["bertscore", "sentalign_bertscore", '
        '"long_context_bertscore", "sentalign_comet"]\n'
        'bertscore_batch_size = 3\n'
        '[long_context_bertscore]\nnum_layers = 20\n'
        '[sentalign_comet]\nmax_concatenations = 8\n', encoding="utf-8",
    )
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--dataset-dir", "unused", "--output", "unused.jsonl",
        "--evaluation-config", str(path), "--bertscore-batch-size", "2",
    ])
    evaluation = evaluator.evaluation_from_args(evaluator.parse_args())
    assert evaluation.metrics == (
        "bertscore", "sentalign_bertscore", "long_context_bertscore", "sentalign_comet",
    )
    assert evaluation.bertscore_batch_size == 2
    assert evaluation.long_context_bertscore.num_layers == 20
    assert evaluation.sentalign_comet.max_concatenations == 8


def test_metric_flag_overrides_config_and_legacy_settings_still_apply(monkeypatch, tmp_path):
    path = tmp_path / "evaluation.toml"
    path.write_text('metrics = ["bleu"]\n', encoding="utf-8")
    legacy = tmp_path / "legacy.toml"
    legacy.write_text('[sentalign_comet]\nmax_concatenations = 3\n', encoding="utf-8")
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--dataset-dir", "unused", "--output", "unused.jsonl",
        "--evaluation-config", str(path), "--metric", "sentalign_bertscore",
        "--sentalign-comet-config", str(legacy),
    ])
    evaluation = evaluator.evaluation_from_args(evaluator.parse_args())
    assert evaluation.metrics == ("sentalign_bertscore",)
    assert evaluation.sentalign_comet.max_concatenations == 3


def test_single_config_cli_writes_document_and_term_metric_details(monkeypatch, tmp_path):
    from chem_machine_translation.evaluation.aligned_bertscore import LongContextBertScoreScorer
    from chem_machine_translation.evaluation.metrics import BertScoreResult

    config = tmp_path / "evaluation.toml"
    config.write_text(
        'metrics = ["sentalign_bertscore", "long_context_bertscore", '
        '"long_context_term_bertscore_recall"]\n'
        '[long_context_bertscore]\nbatch_size = 1\n'
        '[long_context_term_bertscore]\nmax_input_tokens = 700\n', encoding="utf-8",
    )
    output = tmp_path / "report.jsonl"
    manifest = tmp_path / "manifest.jsonl"
    manifest.write_text(json.dumps({
        "source_id": "example", "source_row_id": "1", "target_row_id": "1",
        "source_language": "en", "target_language": "de",
        "terminology": [{"target_terms": ["example"], "term_group": "refined"}],
    }) + "\n", encoding="utf-8")
    for side in ("source", "target"):
        (tmp_path / f"{side}.csv").write_text("id,context\n1,example\n", encoding="utf-8")
    backend = SimpleNamespace(
        token_count=lambda text: 3, token_limit=lambda: 512,
        score_many=lambda blocks: [BertScoreResult(0.9, 0.7, 0.8)] * len(blocks),
    )

    def build_scorers(evaluation):
        from chem_machine_translation.experiment.pipeline import build_document_bertscore_scorers

        assert evaluation.long_context_bertscore.batch_size == 1
        assert evaluation.long_context_term_bertscore.max_input_tokens == 700
        scorers = build_document_bertscore_scorers(evaluation)
        scorers["sentalign_bertscore_scorer"] = LongContextBertScoreScorer(
            bertscore_scorer=backend,
        )
        for scorer in scorers.values():
            scorer.bertscore = backend
        return scorers

    monkeypatch.setattr(evaluator, "build_document_bertscore_scorers", build_scorers)
    monkeypatch.setattr(evaluator, "load_settings", lambda: SimpleNamespace())
    translator = SimpleNamespace(translate=lambda **kwargs: SimpleNamespace(
        translated_text="example", strategy="dry-run", model="test", approved=True,
        review_rounds=0, review_notes=[], terminology_section="",
    ))
    monkeypatch.setattr(evaluator, "build_translator", lambda **kwargs: translator)
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--dataset-dir", str(tmp_path), "--output", str(output),
        "--evaluation-config", str(config),
    ])
    evaluator.main()
    report = json.loads(output.read_text(encoding="utf-8"))
    for name in ("sentalign_bertscore", "long_context_bertscore"):
        assert report["metrics"][name] == 0.8
        assert report["metric_details"][name]["coverage"]["scored_blocks"] == 1
    name = "long_context_term_bertscore_recall"
    assert report["metrics"][name] == 0.7
    assert report["metric_details"][name]["score"] == 0.7
    assert report["metric_details"][name]["reference_terms"] == ["example"]


def test_single_config_preserves_referenced_alignment_tables(monkeypatch, tmp_path):
    base = tmp_path / "base.toml"
    base.write_text(
        'metrics = ["sentalign_bertscore"]\n[sentalign_comet]\nmax_concatenations = 7\n',
        encoding="utf-8",
    )
    config = tmp_path / "evaluation.toml"
    config.write_text('config = "base.toml"\n', encoding="utf-8")
    monkeypatch.setattr(sys, "argv", [
        "evaluate_parallel_manifest", "--dataset-dir", "unused", "--output", "unused.jsonl",
        "--evaluation-config", str(config),
    ])
    evaluation = evaluator.evaluation_from_args(evaluator.parse_args())
    assert evaluation.metrics == ("sentalign_bertscore",)
    assert evaluation.sentalign_comet.max_concatenations == 7
