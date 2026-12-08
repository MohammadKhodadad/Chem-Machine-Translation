from __future__ import annotations

import math
from dataclasses import asdict, dataclass, field
from typing import Any

from chem_machine_translation.evaluation.aligned_comet import (
    SentAlignCometConfig,
    SentAlignSentenceAligner,
)
from chem_machine_translation.evaluation.metrics import BERTSCORE_DEFAULT_MODEL, BertScoreResult


@dataclass(frozen=True)
class BertScoreConfig:
    model_name: str = BERTSCORE_DEFAULT_MODEL
    num_layers: int | None = None
    batch_size: int = 8
    device: str | None = None
    max_input_tokens: int = 512
    exclude_overlong_blocks: bool = True
    null_score: float = 0.0

    def __post_init__(self):
        if not self.model_name.strip():
            raise ValueError("BERTScore model_name must not be empty.")
        if self.batch_size < 1 or self.max_input_tokens < 3:
            raise ValueError("BERTScore requires batch_size >= 1 and max_input_tokens >= 3.")
        if self.num_layers is not None and self.num_layers < 1:
            raise ValueError("BERTScore num_layers must be positive.")
        if not math.isfinite(self.null_score) or not 0 <= self.null_score <= 1:
            raise ValueError("BERTScore null_score must be finite and between 0 and 1.")


@dataclass(frozen=True)
class LongContextBertScoreConfig(BertScoreConfig):
    model_name: str = "BAAI/bge-m3"
    num_layers: int | None = 24
    max_input_tokens: int = 8192
    exclude_overlong_blocks: bool = False


@dataclass(frozen=True)
class SentAlignBgeM3BertScoreConfig(LongContextBertScoreConfig):
    exclude_overlong_blocks: bool = True


class TokenCheckedBertScoreScorer:
    def __init__(self, config: BertScoreConfig, *, backend=None):
        self.config = config
        self._backend = backend

    def _load(self):
        if self._backend is None:
            from bert_score import BERTScorer

            self._backend = BERTScorer(
                model_type=self.config.model_name, num_layers=self.config.num_layers,
                batch_size=self.config.batch_size, device=self.config.device,
                idf=False, rescale_with_baseline=False,
            )
        return self._backend

    def token_count(self, text):
        return len(self._load()._tokenizer.encode(
            text.strip(), add_special_tokens=True, truncation=False,
        ))

    def token_limit(self):
        backend = self._load()
        limits = [self.config.max_input_tokens]
        tokenizer_limit = backend._tokenizer.model_max_length
        if isinstance(tokenizer_limit, int) and 0 < tokenizer_limit < 1_000_000:
            limits.append(tokenizer_limit)
        model_config = backend._model.config
        positions = getattr(model_config, "max_position_embeddings", None)
        if positions is not None:
            if model_config.model_type in {"roberta", "xlm-roberta"}:
                positions -= model_config.pad_token_id + 1
            limits.append(positions)
        return min(limits)

    def score_many(self, blocks):
        limit = self.token_limit()
        for block in blocks:
            if max(self.token_count(block[side]) for side in ("prediction", "reference")) > limit:
                raise ValueError(f"BERTScore token budget exceeded ({limit} tokens).")
        precision, recall, f1 = self._load().score(
            [block["prediction"].strip() for block in blocks],
            [block["reference"].strip() for block in blocks],
            batch_size=self.config.batch_size,
        )
        return [
            BertScoreResult(float(precision_value), float(recall_value), float(f1_value))
            for precision_value, recall_value, f1_value in zip(precision, recall, f1, strict=True)
        ]

    def metadata(self):
        backend = self._load()
        return {
            "effective_token_limit": self.token_limit(),
            "effective_num_layers": backend.num_layers,
            "bertscore_hash": backend.hash,
        }


@dataclass(frozen=True)
class DocumentBertScoreResult:
    score: float | None
    precision: float | None
    recall: float | None
    null_alignment_ratio: float
    blocks: tuple[dict[str, Any], ...]
    config: dict[str, Any]
    coverage: dict[str, Any] = field(default_factory=dict)


class LongContextBertScoreScorer:
    def __init__(self, config=None, *, bertscore_scorer=None):
        self.config = config or LongContextBertScoreConfig()
        self.bertscore = bertscore_scorer or TokenCheckedBertScoreScorer(self.config)

    def score_document(self, prediction, reference, target_language="xx"):
        if not reference.strip():
            raise ValueError("Document BERTScore requires nonempty reference text.")
        block = {
            "prediction": prediction, "reference": reference,
            "prediction_indices": [0] if prediction.strip() else [],
            "reference_indices": [0],
            "state": "matched" if prediction.strip() else "omission",
        }
        return self._score_blocks([block], target_language, "whole_document")

    def _score_blocks(self, blocks, target_language, alignment, alignment_details=None):
        matched, excluded = [], []
        for block in blocks:
            block.update(score=self.config.null_score, precision=self.config.null_score,
                         recall=self.config.null_score)
            if block["state"] != "matched":
                continue
            counts = {side: self.bertscore.token_count(block[side])
                      for side in ("prediction", "reference")}
            block["token_counts"] = counts
            limit = self.bertscore.token_limit()
            if max(counts.values()) > limit:
                if not self.config.exclude_overlong_blocks:
                    raise ValueError(
                        f"BERTScore token budget exceeded ({limit} tokens): {counts}. "
                        "Split inputs explicitly; inputs were not truncated."
                    )
                block.update(excluded=True, exclusion_reason="bertscore_token_limit",
                             score=None, precision=None, recall=None)
                excluded.append(block)
            else:
                matched.append(block)
        if matched:
            scores = self.bertscore.score_many(matched)
            if len(scores) != len(matched):
                raise ValueError("BERTScore returned an invalid number of scores.")
            for block, result in zip(matched, scores, strict=True):
                if not all(math.isfinite(value) for value in (
                    result.f1, result.precision, result.recall,
                )):
                    raise ValueError("BERTScore returned nonfinite scores.")
                block.update(score=result.f1, precision=result.precision, recall=result.recall)
        retained = [block for block in blocks if not block.get("excluded", False)]
        scorable = bool(retained) and (bool(matched) or not excluded)
        averages = {name: sum(block[name] for block in retained) / len(retained)
                    if scorable else None for name in ("score", "precision", "recall")}
        paired = sum(block["state"] == "matched" for block in blocks)
        coverage = {
            "total_blocks": len(blocks), "matched_blocks": paired,
            "scored_blocks": len(matched), "excluded_blocks": len(excluded),
            "retained_blocks": len(retained),
            "score_status": "scored" if scorable else "unscored_no_retained_matches",
        }
        for side in ("prediction", "reference"):
            total = sum(len("".join(block[side].split())) for block in blocks)
            scored = sum(len("".join(block[side].split())) for block in matched)
            removed = sum(len("".join(block[side].split())) for block in excluded)
            coverage[side] = {
                "total_characters": total, "scored_characters": scored,
                "excluded_characters": removed,
                "scored_percentage": 100 * scored / total if total else None,
                "excluded_percentage": 100 * removed / total if total else None,
            }
        backend_details = (
            self.bertscore.metadata()
            if matched and hasattr(self.bertscore, "metadata") else {}
        )
        return DocumentBertScoreResult(
            **averages, null_alignment_ratio=1 - paired / len(blocks),
            blocks=tuple(blocks), coverage=coverage,
            config={**asdict(self.config), **backend_details, "alignment": alignment,
                    "alignment_details": alignment_details,
                    "target_language": target_language,
                    "aggregation": "retained_equal_block_mean",
                    "score_direction": "higher_is_better", "idf": False,
                    "rescale_with_baseline": False,
                    "custom_encoder_variant": self.config.model_name != BERTSCORE_DEFAULT_MODEL},
        )


class SentAlignBertScoreScorer(LongContextBertScoreScorer):
    def __init__(self, config=None, *, alignment_config=None, segmenter=None,
                 aligner=None, bertscore_scorer=None):
        super().__init__(config or BertScoreConfig(), bertscore_scorer=bertscore_scorer)
        self.alignment = SentAlignSentenceAligner(
            alignment_config or SentAlignCometConfig(), segmenter=segmenter, aligner=aligner,
        )

    def score_document(self, prediction, reference, target_language="xx"):
        if not reference.strip():
            raise ValueError("Document BERTScore requires nonempty reference text.")
        references = self.alignment.segmenter.segment(reference, target_language)
        predictions = self.alignment.segmenter.segment(prediction, target_language)
        if max(len(references), len(predictions)) > self.alignment.config.max_sentences:
            raise ValueError("SentAlign BERTScore max_sentences exceeded.")
        links = self.alignment.align(references, predictions)
        blocks = [{
            "reference": " ".join(references[index] for index in ref),
            "prediction": " ".join(predictions[index] for index in candidate),
            "reference_indices": list(ref), "prediction_indices": list(candidate),
            "state": "addition" if not ref else "omission" if not candidate else "matched",
        } for ref, candidate in links]
        return self._score_blocks(
            blocks, target_language, "sentalign_2_reference_candidate",
            {"config": asdict(self.alignment.config),
             "audit": self.alignment._alignment_audits[-1]},
        )