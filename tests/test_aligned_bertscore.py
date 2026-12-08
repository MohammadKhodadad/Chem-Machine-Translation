from types import SimpleNamespace

import pytest

from chem_machine_translation.evaluation.aligned_bertscore import (
    BertScoreConfig,
    LongContextBertScoreConfig,
    LongContextBertScoreScorer,
    SentAlignBertScoreScorer,
    SentAlignBgeM3BertScoreConfig,
    TokenCheckedBertScoreScorer,
)
from chem_machine_translation.evaluation.metrics import (
    DEFAULT_METRIC_NAMES,
    BertScoreResult,
    compute_translation_metrics,
    parse_metric_names,
)
from chem_machine_translation.experiment.config import evaluation_config_from_mapping
from chem_machine_translation.experiment.pipeline import score_prediction_row


class Segmenter:
    def segment(self, text, language):
        assert language == "de"
        return [part.strip() for part in text.split("|") if part.strip()]


class Aligner:
    def align(self, left, right):
        assert left == ["r1", "r2", "missing"]
        assert right == ["c1", "extra"]
        return SimpleNamespace(links=[
            SimpleNamespace(src=(0, 1), trg=(0,)),
            SimpleNamespace(src=(2,), trg=()),
            SimpleNamespace(src=(), trg=(1,)),
        ])


class Scorer:
    def __init__(self):
        self.calls = []

    def token_count(self, text):
        return len(text.split()) + 2

    def token_limit(self):
        return 5

    def score_many(self, blocks):
        self.calls.extend(blocks)
        return [BertScoreResult(0.9, 0.7, 0.8)] * len(blocks)


def test_sentalign_bertscore_scores_pairs_without_source_and_penalizes_gaps():
    backend = Scorer()
    result = SentAlignBertScoreScorer(
        segmenter=Segmenter(), aligner=Aligner(), bertscore_scorer=backend,
    ).score_document("c1 | extra", "r1 | r2 | missing", target_language="de")
    assert result.score == pytest.approx(0.8 / 3)
    assert result.precision == pytest.approx(0.9 / 3)
    assert result.recall == pytest.approx(0.7 / 3)
    assert result.null_alignment_ratio == pytest.approx(2 / 3)
    assert backend.calls[0]["reference"] == "r1 r2"
    assert len(backend.calls) == 1
    assert result.coverage["scored_blocks"] == 1


def test_long_context_uses_whole_text_without_alignment():
    backend = Scorer()
    result = LongContextBertScoreScorer(bertscore_scorer=backend).score_document("c1 c2", "r1 r2")
    assert result.score == 0.8
    assert result.config["model_name"] == "BAAI/bge-m3"
    assert result.config["alignment"] == "whole_document"
    assert result.config["custom_encoder_variant"] is True
    assert backend.calls[0]["prediction"] == "c1 c2"


def test_long_context_rejects_overlong_inputs_without_truncation():
    with pytest.raises(ValueError, match="not truncated"):
        LongContextBertScoreScorer(bertscore_scorer=Scorer()).score_document("a b c d", "r")


def test_exclusion_does_not_turn_unscored_input_into_zero():
    result = LongContextBertScoreScorer(
        LongContextBertScoreConfig(exclude_overlong_blocks=True), bertscore_scorer=Scorer(),
    ).score_document("a b c d", "r")
    assert result.score is None
    assert result.coverage["excluded_blocks"] == 1
    assert result.coverage["prediction"]["excluded_percentage"] == 100


def test_empty_candidate_is_an_explicit_zero_penalty():
    result = LongContextBertScoreScorer(bertscore_scorer=Scorer()).score_document("", "r")
    assert result.score == 0
    assert result.null_alignment_ratio == 1


def test_checked_backend_uses_real_limits_and_disables_truncation():
    class Tokenizer:
        model_max_length = 8192

        def encode(self, text, **kwargs):
            assert kwargs == {"add_special_tokens": True, "truncation": False}
            return list(range(len(text.split()) + 2))

    backend = SimpleNamespace(
        _tokenizer=Tokenizer(),
        _model=SimpleNamespace(config=SimpleNamespace(
            max_position_embeddings=8194, model_type="xlm-roberta", pad_token_id=1,
        )),
        score=lambda candidates, references, **kwargs: ([0.9], [0.7], [0.8]),
    )
    scorer = TokenCheckedBertScoreScorer(LongContextBertScoreConfig(), backend=backend)
    assert scorer.token_limit() == 8192
    assert scorer.token_count("a b") == 4
    assert scorer.score_many([{"prediction": "c", "reference": "r"}])[0].f1 == 0.8


@pytest.mark.parametrize("options", [
    {"model_name": ""}, {"batch_size": 0}, {"num_layers": 0},
    {"max_input_tokens": 2}, {"null_score": float("nan")},
])
def test_bertscore_config_rejects_invalid_values(options):
    with pytest.raises(ValueError):
        BertScoreConfig(**options)


def test_registry_and_pipeline_accept_both_metrics_in_one_config(tmp_path):
    names = ("sentalign_bertscore", "long_context_bertscore", "sentalign_bge_m3_bertscore")
    assert parse_metric_names(names) == names
    assert not set(names).intersection(DEFAULT_METRIC_NAMES)
    evaluation = evaluation_config_from_mapping({
        "metrics": names,
        "sentalign_bertscore": {"max_input_tokens": 400},
        "long_context_bertscore": {"num_layers": 20},
        "sentalign_comet": {"segmenter_backend": "stanza", "max_concatenations": 8},
    }, base_dir=tmp_path)
    assert evaluation.sentalign_bertscore.max_input_tokens == 400
    assert evaluation.sentalign_bge_m3_bertscore.max_input_tokens == 8192
    assert evaluation.sentalign_bge_m3_bertscore.model_name == "BAAI/bge-m3"
    assert evaluation.long_context_bertscore.num_layers == 20
    assert evaluation.sentalign_comet.max_concatenations == 8
    scorers = {name + "_scorer": LongContextBertScoreScorer(bertscore_scorer=Scorer())
               for name in names}
    details = {}
    scores = compute_translation_metrics("c", "r", metric_names=names,
                                         metric_details=details, **scorers)
    assert all(scores[name] == 0.8 for name in names)
    assert all(details[name]["coverage"]["scored_blocks"] == 1 for name in names)
    row = score_prediction_row(
        {"source_text": "unused", "predicted_translation": "c", "ground_truth_translation": "r",
         "target_language": "de"}, evaluation=evaluation,
        bertscore_scorer=None, bleurt_scorer=None, comet_scorer=None,
        cometkiwi_scorer=None, xcomet_scorer=None, mqm_judge=None, **scorers,
    )
    assert not row["evaluation_error"]
    assert all(row["metrics"][name] == 0.8 for name in names)


@pytest.mark.parametrize("token_count", [512, 513, 8192, 8193])
def test_sentalign_bge_m3_keeps_long_blocks_until_8192_tokens(token_count):
    class PairAligner:
        def align(self, left, right):
            return SimpleNamespace(links=[SimpleNamespace(src=(0,), trg=(0,))])

    text = " ".join(["token"] * (token_count - 2))
    results = []
    for config in (BertScoreConfig(), SentAlignBgeM3BertScoreConfig()):
        backend = Scorer()
        backend.token_limit = lambda config=config: config.max_input_tokens
        results.append(SentAlignBertScoreScorer(
            config, segmenter=Segmenter(), aligner=PairAligner(), bertscore_scorer=backend,
        ).score_document(text, text, target_language="de"))
    assert results[0].coverage["excluded_blocks"] == int(token_count > 512)
    assert results[1].coverage["excluded_blocks"] == int(token_count > 8192)
    assert results[1].score == (None if token_count > 8192 else 0.8)


def test_real_bertscore_backend_with_tiny_encoder_without_downloads(monkeypatch):
    import bert_score.scorer as backend_module
    import torch
    from transformers import XLMRobertaConfig, XLMRobertaModel

    class Tokenizer:
        model_max_length = 1024
        pad_token_id = 1
        sep_token_id = 2
        cls_token_id = 0

        def encode(self, text, **kwargs):
            tokens = [3 + sum(map(ord, word)) % 25 for word in text.split()]
            if kwargs.get("truncation"):
                tokens = tokens[:kwargs["max_length"] - 2]
            return [0, *tokens, 2]

    with torch.random.fork_rng():
        torch.manual_seed(42)
        model = XLMRobertaModel(XLMRobertaConfig(
            vocab_size=32, hidden_size=16, num_hidden_layers=2,
            num_attention_heads=2, intermediate_size=32, max_position_embeddings=1026,
            hidden_dropout_prob=0, attention_probs_dropout_prob=0, pad_token_id=1,
        )).eval()
    monkeypatch.setattr(backend_module, "get_model", lambda *args: model)
    monkeypatch.setattr(backend_module, "get_tokenizer", lambda *args: Tokenizer())
    scorer = LongContextBertScoreScorer(LongContextBertScoreConfig(
        model_name="tiny-local-test", num_layers=2, device="cpu",
    ))
    identical = scorer.score_document("valve closed", "valve closed")
    changed = scorer.score_document("different words", "valve closed")
    assert identical.score == pytest.approx(1, abs=1e-6)
    assert changed.score < identical.score
    assert identical.config["effective_token_limit"] == 1024
    assert identical.config["effective_num_layers"] == 2
    assert "tiny-local-test" in identical.config["bertscore_hash"]
    long_text = "valve " * 520
    long_result = scorer.score_document(long_text, long_text)
    assert long_result.score == pytest.approx(1, abs=1e-6)
    assert long_result.blocks[0]["token_counts"]["prediction"] == 522
    details = {}
    term_scores = compute_translation_metrics(
        long_text, "valve", metric_names=["long_context_term_bertscore_recall"],
        terminology=[{"target_terms": ["valve"], "term_group": "refined"}],
        long_context_term_bertscore_scorer=scorer, metric_details=details,
    )
    term_details = details["long_context_term_bertscore_recall"]
    assert term_scores["long_context_term_bertscore_recall"] == term_details["recall"]
    assert term_details["blocks"][0]["token_counts"]["prediction"] == 522
    assert term_details["config"]["effective_token_limit"] == 1024
    assert term_details["config"]["primary_statistic"] == "recall"

    class PairAligner:
        def align(self, left, right):
            return SimpleNamespace(links=[SimpleNamespace(src=(0,), trg=(0,))])

    aligned_bge = SentAlignBertScoreScorer(
        SentAlignBgeM3BertScoreConfig(model_name="tiny-local-test", num_layers=2, device="cpu"),
        segmenter=Segmenter(), aligner=PairAligner(), bertscore_scorer=scorer.bertscore,
    )
    aligned_details = {}
    aligned_scores = compute_translation_metrics(
        long_text, long_text, target_language="de", metric_names=["sentalign_bge_m3_bertscore"],
        sentalign_bge_m3_bertscore_scorer=aligned_bge, metric_details=aligned_details,
    )
    assert aligned_scores["sentalign_bge_m3_bertscore"] == pytest.approx(1, abs=1e-6)
    assert aligned_scores["sentalign_bge_m3_bertscore_excluded_blocks"] == 0
    result = aligned_details["sentalign_bge_m3_bertscore"]
    assert result["blocks"][0]["token_counts"]["prediction"] == 522
    assert result["config"]["effective_token_limit"] == 1024
    assert result["config"]["max_input_tokens"] == 8192


def test_nonfinite_backend_scores_are_rejected():
    backend = Scorer()
    backend.score_many = lambda blocks: [BertScoreResult(1, 1, float("nan"))]
    with pytest.raises(ValueError, match="nonfinite"):
        LongContextBertScoreScorer(bertscore_scorer=backend).score_document("c", "r")


def test_unscored_registry_omits_score_and_keeps_coverage():
    scorer = LongContextBertScoreScorer(
        LongContextBertScoreConfig(exclude_overlong_blocks=True), bertscore_scorer=Scorer(),
    )
    details = {}
    result = compute_translation_metrics(
        "a b c d", "r", metric_names=["long_context_bertscore"],
        long_context_bertscore_scorer=scorer, metric_details=details,
    )
    assert "long_context_bertscore" not in result
    assert result["long_context_bertscore_unscored"] == 1
    assert result["long_context_bertscore_excluded_blocks"] == 1
    assert details["long_context_bertscore"]["score"] is None


def test_combined_preset_loads_all_document_metrics():
    from pathlib import Path

    from chem_machine_translation.experiment.config import load_mapping_from_file
    from chem_machine_translation.experiment.pipeline import build_document_bertscore_scorers

    path = Path(__file__).resolve().parents[1] / "config/evaluation/document_metrics.toml"
    evaluation = evaluation_config_from_mapping(load_mapping_from_file(path), base_dir=path.parent)
    assert set(evaluation.metrics) == {
        "sentalign_bertscore", "long_context_bertscore", "sentalign_comet",
        "long_context_term_bertscore_recall",
        "sentalign_bge_m3_bertscore",
    }
    scorers = build_document_bertscore_scorers(evaluation)
    assert scorers["sentalign_bertscore_scorer"].config.num_layers == 17
    assert scorers["sentalign_bge_m3_bertscore_scorer"].config.num_layers == 24
    assert scorers["sentalign_bge_m3_bertscore_scorer"].config.max_input_tokens == 8192
    assert scorers["long_context_bertscore_scorer"].config.num_layers == 24
    assert not hasattr(scorers["sentalign_bertscore_scorer"].alignment, "comet")
    assert scorers["long_context_bertscore_scorer"].bertscore._backend is None
    assert scorers["long_context_term_bertscore_scorer"] is scorers["long_context_bertscore_scorer"]


def test_only_three_bundled_presets_use_final_terminology_group():
    from pathlib import Path

    from chem_machine_translation.experiment.config import load_mapping_from_file

    directory = Path(__file__).resolve().parents[1] / "config/evaluation"
    paths = list(directory.glob("*.toml"))
    assert {path.stem for path in paths} == {"cheap", "document_metrics", "context_safe_all"}
    for path in paths:
        config = evaluation_config_from_mapping(load_mapping_from_file(path), base_dir=path.parent)
        assert config.terminology_groups == ("refined",)
        assert config.terminology_metric_sets == ()
        assert "sentalign_bge_m3_bertscore" in config.metrics
        assert config.sentalign_bge_m3_bertscore.max_input_tokens == 8192
        assert config.sentalign_bge_m3_bertscore.exclude_overlong_blocks


def test_context_safe_preset_contains_five_metrics_and_checked_legacy_metrics():
    from pathlib import Path

    from chem_machine_translation.experiment.config import load_mapping_from_file

    directory = Path(__file__).resolve().parents[1] / "config/evaluation"
    presets = {}
    for name in ("document_metrics", "context_safe_all"):
        path = directory / f"{name}.toml"
        presets[name] = evaluation_config_from_mapping(
            load_mapping_from_file(path), base_dir=path.parent,
        )
    main = presets["document_metrics"]
    broad = presets["context_safe_all"]
    assert set(broad.metrics) == set(main.metrics) | {
        "sequence_similarity", "bleu", "chrf", "chrf2++",
        "terminology_success_rate", "variant_aware_terminology_success_rate",
        "target_term_coverage", "variant_aware_target_term_coverage",
        "reference_assignment_comet",
    }
    assert parse_metric_names(broad.metrics) == broad.metrics
    assert broad.terminology_groups == main.terminology_groups
    for field in ("sentalign_comet", "sentalign_bertscore", "long_context_bertscore",
                  "long_context_term_bertscore", "sentalign_bge_m3_bertscore"):
        assert getattr(broad, field) == getattr(main, field)
        assert getattr(broad, field).exclude_overlong_blocks
    assert broad.aligned_comet.exclude_overlong_blocks
    assert broad.aligned_comet.segmenter_backend == "stanza"


def test_context_safe_preset_loads_through_experiment_reference():
    from pathlib import Path

    path = Path(__file__).resolve().parents[1] / "config/evaluation/context_safe_all.toml"
    config = evaluation_config_from_mapping({"config": str(path)}, base_dir=path.parent)
    assert len(config.metrics) == 14
    assert config.sentalign_comet.max_concatenations == 8
    assert config.long_context_bertscore.exclude_overlong_blocks
    assert config.long_context_term_bertscore.exclude_overlong_blocks


def test_all_bundled_experiments_include_five_document_metrics():
    from pathlib import Path

    from chem_machine_translation.experiment.config import load_experiment_config

    required = {"sentalign_bertscore", "sentalign_bge_m3_bertscore", "sentalign_comet",
                "long_context_bertscore", "long_context_term_bertscore_recall"}
    for path in (Path(__file__).resolve().parents[1] / "config/experiments").glob("*.toml"):
        evaluation = load_experiment_config(path).evaluation
        assert required.issubset(evaluation.metrics), path
        assert evaluation.sentalign_bge_m3_bertscore.max_input_tokens == 8192
        assert evaluation.sentalign_comet.segmenter_backend == "stanza"


def test_aligned_exclusion_keeps_other_pairs_and_reports_removed_characters():
    class PairAligner:
        def align(self, left, right):
            return SimpleNamespace(links=[
                SimpleNamespace(src=(0,), trg=(0,)),
                SimpleNamespace(src=(1,), trg=(1,)),
            ])

    result = SentAlignBertScoreScorer(
        BertScoreConfig(exclude_overlong_blocks=True), segmenter=Segmenter(),
        aligner=PairAligner(), bertscore_scorer=Scorer(),
    ).score_document("a b c d | c", "a b c d | r", target_language="de")
    assert result.score == 0.8
    assert result.coverage["excluded_blocks"] == 1
    assert result.coverage["scored_blocks"] == 1
    assert result.coverage["prediction"]["scored_percentage"] == 20
    assert result.coverage["prediction"]["excluded_percentage"] == 80
    assert result.blocks[0]["score"] is None


def test_alignment_rejects_reused_sentences_before_scoring():
    class DuplicateAligner:
        def align(self, left, right):
            return SimpleNamespace(links=[
                SimpleNamespace(src=(0,), trg=(0,)),
                SimpleNamespace(src=(0,), trg=(1,)),
            ])

    with pytest.raises(ValueError, match="exactly once"):
        SentAlignBertScoreScorer(
            segmenter=Segmenter(), aligner=DuplicateAligner(), bertscore_scorer=Scorer(),
        ).score_document("c1 | c2", "r1 | r2", target_language="de")


def test_long_context_term_metric_uses_curated_terms_and_returns_recall_without_source():
    backend = Scorer()
    details = {}
    result = compute_translation_metrics(
        "full candidate", "valve closed",
        metric_names=["long_context_term_bertscore_recall"],
        terminology=[
            {"target_terms": ["valve"], "term_group": "refined"},
            {"target_terms": ["absent"], "term_group": "refined"},
            {"target_terms": ["closed"], "term_group": "verified"},
            {"target_terms": ["closed"], "term_group": "llm"},
        ],
        long_context_term_bertscore_scorer=LongContextBertScoreScorer(bertscore_scorer=backend),
        metric_details=details,
    )
    assert result["long_context_term_bertscore_recall"] == 0.7
    assert result["long_context_term_bertscore_f1"] == 0.8
    assert result["long_context_term_bertscore_reference_term_count"] == 1
    assert backend.calls[0]["prediction"] == "full candidate"
    assert backend.calls[0]["reference"] == "valve"
    assert details["long_context_term_bertscore_recall"]["reference_terms"] == ["valve"]
    assert details["long_context_term_bertscore_recall"]["score"] == 0.7
    assert details["long_context_term_bertscore_recall"]["f1"] == 0.8
    assert details["long_context_term_bertscore_recall"]["config"]["alignment"] == "whole_document"


def test_long_context_term_metric_skips_nonapplicable_rows_without_loading_model():
    assert compute_translation_metrics(
        "candidate", "reference", metric_names=["long_context_term_bertscore_recall"],
    ) == {}


@pytest.mark.parametrize("name", ["reference_assignment_metricx", "sentalign_metricx"])
def test_removed_metricx_names_are_rejected(name):
    with pytest.raises(ValueError, match="Unsupported"):
        parse_metric_names([name])


@pytest.mark.parametrize("prediction, expected, excluded", [
    ("", 0, 0), ("a b c d", None, 1),
])
def test_long_context_term_metric_preserves_empty_and_excluded_results(
    prediction, expected, excluded,
):
    name = "long_context_term_bertscore_recall"
    details = {}
    scores = compute_translation_metrics(
        prediction, "valve", metric_names=[name],
        terminology=[{"target_terms": ["valve"], "term_group": "refined"}],
        long_context_term_bertscore_scorer=LongContextBertScoreScorer(
            LongContextBertScoreConfig(exclude_overlong_blocks=True), bertscore_scorer=Scorer(),
        ),
        metric_details=details,
    )
    assert scores.get(name) == expected
    assert scores[f"{name}_unscored"] == int(expected is None)
    assert scores[f"{name}_excluded_blocks"] == excluded
    assert scores["long_context_term_bertscore_reference_term_count"] == 1
    assert details[name]["score"] == expected


def test_term_config_factory_and_pipeline_use_independent_long_context_settings(tmp_path):
    from chem_machine_translation.experiment.pipeline import build_document_bertscore_scorers

    name = "long_context_term_bertscore_recall"
    config = evaluation_config_from_mapping({
        "metrics": ["long_context_bertscore", name],
        "long_context_term_bertscore": {"max_input_tokens": 700, "num_layers": 20},
    }, base_dir=tmp_path)
    assert parse_metric_names([name]) == (name,)
    assert name not in DEFAULT_METRIC_NAMES
    scorers = build_document_bertscore_scorers(config)
    term_scorer = scorers["long_context_term_bertscore_scorer"]
    assert term_scorer is not scorers["long_context_bertscore_scorer"]
    assert term_scorer.config.max_input_tokens == 700
    assert term_scorer.config.num_layers == 20
    assert term_scorer.bertscore._backend is None
    for scorer in scorers.values():
        scorer.bertscore = Scorer()
    row = score_prediction_row(
        {"source_text": "unused", "predicted_translation": "candidate",
         "ground_truth_translation": "valve", "metadata": {"terminology": [
             {"target_terms": ["valve"], "term_group": "refined"},
         ]}},
        evaluation=config, bertscore_scorer=None, bleurt_scorer=None, comet_scorer=None,
        cometkiwi_scorer=None, xcomet_scorer=None, mqm_judge=None, **scorers,
    )
    assert not row["evaluation_error"]
    assert row["metrics"][name] == 0.7
    assert row["metric_details"][name]["config"]["max_input_tokens"] == 700


def test_removed_metricx_config_table_is_rejected(tmp_path):
    with pytest.raises(ValueError, match="MetricX is no longer supported"):
        evaluation_config_from_mapping({"metricx": {}}, base_dir=tmp_path)