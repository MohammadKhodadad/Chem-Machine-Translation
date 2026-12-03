from __future__ import annotations

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path

from chem_machine_translation.config import DEFAULT_MODEL, load_settings
from chem_machine_translation.core.schemas import Document
from chem_machine_translation.evaluation.aligned_comet import (
    AlignedCometScorer,
    SentAlignCometScorer,
)
from chem_machine_translation.evaluation.metrics import (
    GENERAL_METRIC_NAMES,
    TERMINOLOGY_TERM_GROUPS,
    HuggingFaceBertScoreScorer,
    OfficialBleurtScorer,
    OpenAIMqmJudge,
    UnbabelCometScorer,
    UnbabelXCometScorer,
    compute_corpus_overlap_metrics,
    compute_translation_metrics,
    parse_metric_names,
)
from chem_machine_translation.experiment.config import (
    evaluation_config_from_mapping,
    load_mapping_from_file,
)
from chem_machine_translation.experiment.pipeline import (
    build_document_bertscore_scorers,
    load_jsonl,
    write_scores,
)
from chem_machine_translation.translation.terminology import ManifestTerminologyLayer
from chem_machine_translation.translation.translators import build_translator
from chem_machine_translation.utils.text import approximate_token_count, normalize_text


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Evaluate a source.csv/target.csv/manifest.jsonl benchmark direction or a "
            "multidirectional root dataset, or rescore saved prediction JSONL."
        ),
    )
    inputs = parser.add_mutually_exclusive_group(required=True)
    inputs.add_argument("--dataset-dir", type=Path)
    inputs.add_argument(
        "--predictions", type=Path,
        help="Score saved prediction JSONL without generating translations.",
    )
    parser.add_argument("--manifest", type=Path, default=None)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--overwrite-scores", action="store_true",
        help="Recompute an existing output when using --predictions.",
    )
    parser.add_argument(
        "--evaluation-config", type=Path, default=None,
        help="One TOML for metric selection and scorer settings; CLI flags override it.",
    )
    parser.add_argument(
        "--translator",
        default=None,
        choices=["dry-run", "one-shot"],
        help="Translation behavior. Defaults to dry-run for pipeline checks.",
    )
    parser.add_argument(
        "--strategy",
        default=None,
        choices=["dry-run", "openai", "one-shot"],
        help="Deprecated alias for --translator. 'openai' maps to one-shot.",
    )
    parser.add_argument(
        "--provider",
        default="openai",
        choices=["openai", "openai-compatible"],
        help="Text generation provider used by one-shot translation.",
    )
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--temperature", type=float, default=0.0)
    parser.add_argument("--provider-base-url", default=None)
    parser.add_argument("--provider-timeout", type=float, default=None)
    parser.add_argument(
        "--translation-domain",
        default="auto",
        choices=["auto", "chemistry", "legal", "generic"],
        help="Prompt domain. Auto maps Google Patents to chemistry and legal corpora to legal.",
    )
    parser.add_argument(
        "--use-manifest-terminology",
        action="store_true",
        help="Inject selected manifest terminology into one-shot translation prompts.",
    )
    parser.add_argument("--max-manifest-terminology-terms", type=int, default=None)
    parser.add_argument(
        "--metric",
        action="append",
        choices=GENERAL_METRIC_NAMES,
        default=None,
        help="Metric to compute. Repeat to select multiple metrics.",
    )
    parser.add_argument("--comet-model", default=None)
    parser.add_argument(
        "--aligned-comet-config", "--reference-assignment-comet-config", type=Path, default=None,
        help="Evaluation TOML with a [reference_assignment_comet] or legacy [aligned_comet] table.",
    )
    parser.add_argument(
        "--sentalign-comet-config", type=Path, default=None,
        help="Evaluation TOML with a [sentalign_comet] table.",
    )
    parser.add_argument("--bertscore-model", default=None)
    parser.add_argument("--bertscore-batch-size", type=int, default=None)
    parser.add_argument("--bertscore-device", default=None)
    parser.add_argument(
        "--bleurt-checkpoint",
        default=None,
        help="Local BLEURT checkpoint directory. Required when selecting --metric bleurt.",
    )
    parser.add_argument("--cometkiwi-model", default=None)
    parser.add_argument("--xcomet-model", default=None)
    parser.add_argument("--comet-batch-size", type=int, default=None)
    parser.add_argument("--comet-gpus", type=int, default=None)
    parser.add_argument("--fsp-mqm-model", default=None)
    parser.add_argument("--fsp-mqm-timeout", type=float, default=None)
    parser.add_argument(
        "--terminology-term-group",
        action="append",
        choices=TERMINOLOGY_TERM_GROUPS,
        default=None,
        help="Terminology groups used by target terminology metrics. Defaults to refined.",
    )
    return parser.parse_args()


def evaluation_from_args(args):
    path = args.evaluation_config
    payload = load_mapping_from_file(path) if path else {}
    base_dir = path.parent if path else Path.cwd()
    for attribute in (
        "bertscore_model", "bertscore_batch_size", "bertscore_device", "bleurt_checkpoint",
        "comet_model", "cometkiwi_model", "xcomet_model", "comet_batch_size", "comet_gpus",
        "fsp_mqm_model", "fsp_mqm_timeout",
    ):
        value = getattr(args, attribute)
        if value is not None:
            payload[attribute] = value
    if args.metric is not None:
        payload["metrics"] = args.metric
    if args.terminology_term_group is not None:
        payload["terminology_groups"] = args.terminology_term_group
    for config_path, keys in (
        (args.aligned_comet_config, ("aligned_comet", "reference_assignment_comet")),
        (args.sentalign_comet_config, ("sentalign_comet",)),
    ):
        if config_path is not None:
            overrides = load_mapping_from_file(config_path)
            payload.update({key: overrides[key] for key in keys if key in overrides})
    defaults = evaluation_config_from_mapping(payload, base_dir=base_dir)
    if "config" in payload:
        return defaults
    comet_settings = {"comet_model": defaults.comet_model,
                      "comet_batch_size": defaults.comet_batch_size,
                      "comet_gpus": defaults.comet_gpus}
    if not {"aligned_comet", "reference_assignment_comet"}.intersection(payload):
        payload["reference_assignment_comet"] = comet_settings
    payload.setdefault("sentalign_comet", comet_settings)
    return evaluation_config_from_mapping(payload, base_dir=base_dir)


def main() -> None:
    args = parse_args()
    evaluation = evaluation_from_args(args)
    metric_names = parse_metric_names(evaluation.metrics)
    if args.predictions is not None:
        if args.translator or args.strategy or args.manifest or args.use_manifest_terminology:
            raise ValueError(
                "Saved-prediction scoring does not accept translation/manifest options."
            )
        if args.predictions.resolve() == args.output.resolve():
            raise ValueError("Prediction input and score output must be different files.")
        reused = args.output.exists() and not args.overwrite_scores
        rows = write_scores(
            prediction_rows=load_jsonl(args.predictions), evaluation=evaluation,
            scores_path=args.output, settings=load_settings(), overwrite=args.overwrite_scores,
        )
        action = "Reused existing scores for" if reused else "Scored"
        print(f"{action} {len(rows)} saved predictions: {args.output}")
        return
    for attribute in (
        "bertscore_model", "bertscore_batch_size", "bertscore_device", "bleurt_checkpoint",
        "comet_model", "cometkiwi_model", "xcomet_model", "comet_batch_size", "comet_gpus",
        "fsp_mqm_model", "fsp_mqm_timeout",
    ):
        setattr(args, attribute, getattr(evaluation, attribute))
    args.terminology_term_group = evaluation.terminology_groups
    settings = load_settings()
    document_bertscore_scorers = build_document_bertscore_scorers(evaluation)
    manifest_rows = load_manifest_rows(args.manifest or discover_manifest(args.dataset_dir))
    translation_domain = resolve_translation_domain(args.translation_domain, manifest_rows)
    terminology_layer = (
        ManifestTerminologyLayer(
            term_groups=tuple(args.terminology_term_group or ("refined",)),
            max_terms=args.max_manifest_terminology_terms,
        )
        if args.use_manifest_terminology
        else None
    )
    comet_scorer = (
        UnbabelCometScorer(
            model_name=args.comet_model,
            batch_size=args.comet_batch_size,
            gpus=args.comet_gpus,
        )
        if "comet" in metric_names
        else None
    )
    aligned_comet_scorer = None
    if {"aligned_comet", "reference_assignment_comet"}.intersection(metric_names):
        aligned_comet_scorer = AlignedCometScorer(config=evaluation.aligned_comet)
    sentalign_comet_scorer = None
    if "sentalign_comet" in metric_names:
        sentalign_comet_scorer = SentAlignCometScorer(config=evaluation.sentalign_comet)
    bertscore_scorer = (
        HuggingFaceBertScoreScorer(
            model_name=args.bertscore_model,
            batch_size=args.bertscore_batch_size,
            device=args.bertscore_device,
        )
        if {"bertscore", "term_bertscore_recall"}.intersection(metric_names)
        else None
    )
    bleurt_scorer = (
        OfficialBleurtScorer(checkpoint=args.bleurt_checkpoint or "")
        if "bleurt" in metric_names
        else None
    )
    cometkiwi_scorer = (
        UnbabelCometScorer(
            model_name=args.cometkiwi_model,
            batch_size=args.comet_batch_size,
            gpus=args.comet_gpus,
        )
        if "cometkiwi_qe" in metric_names
        else None
    )
    xcomet_scorer = (
        UnbabelXCometScorer(
            model_name=args.xcomet_model,
            batch_size=args.comet_batch_size,
            gpus=args.comet_gpus,
        )
        if "xcomet_xl" in metric_names
        else None
    )
    mqm_judge = (
        OpenAIMqmJudge(
            api_key=settings.openai_api_key,
            base_url=settings.openai_base_url,
            model=args.fsp_mqm_model,
            timeout=args.fsp_mqm_timeout,
            domain=translation_domain,
        )
        if "fsp_mqm" in metric_names
        else None
    )
    translator = build_translator(
        translator=resolve_translator(args.translator, args.strategy),
        settings=settings,
        model=args.model,
        temperature=args.temperature,
        terminology_layer=terminology_layer,
        provider=args.provider,
        provider_base_url=args.provider_base_url,
        provider_timeout=args.provider_timeout,
        translation_domain=translation_domain,
    )

    row_loader = ParallelRowsLoader(args.dataset_dir)

    args.output.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    with args.output.open("w", encoding="utf-8") as handle:
        for manifest_row in manifest_rows:
            source_row, target_row = row_loader.rows_for_manifest(manifest_row)
            text_field = str(manifest_row.get("text_field") or "context")
            source_text = normalize_text(source_row[text_field])
            target_text = normalize_text(target_row[text_field])
            document = Document(
                dataset="parallel_manifest",
                source_id=str(manifest_row["source_id"]),
                text=source_text,
                ground_truth=target_text,
                metadata=manifest_row,
            )
            result = translator.translate(
                document=document,
                target_language=str(manifest_row["target_language"]),
                source_language=str(manifest_row["source_language"]),
            )
            metric_details: dict[str, object] = {}
            metrics = compute_translation_metrics(
                prediction=result.translated_text,
                reference=target_text,
                source=source_text,
                metric_names=metric_names,
                bertscore_scorer=bertscore_scorer,
                bleurt_scorer=bleurt_scorer,
                comet_scorer=comet_scorer,
                cometkiwi_scorer=cometkiwi_scorer,
                xcomet_scorer=xcomet_scorer,
                terminology=manifest_row.get("terminology"),
                terminology_term_groups=args.terminology_term_group,
                mqm_judge=mqm_judge,
                metric_details=metric_details,
                aligned_comet_scorer=aligned_comet_scorer,
                sentalign_comet_scorer=sentalign_comet_scorer,
                **document_bertscore_scorers,
                source_language=str(manifest_row.get("source_language") or "xx"),
                target_language=str(manifest_row.get("target_language") or "xx"),
            )
            output_row = {
                "dataset": document.dataset,
                "source_id": document.source_id,
                "direction": manifest_row.get("direction"),
                "source_language": manifest_row.get("source_language"),
                "target_language": manifest_row.get("target_language"),
                "strategy": result.strategy,
                "provider": args.provider if result.strategy == "one-shot" else "",
                "model": result.model,
                "approved": result.approved,
                "review_rounds": result.review_rounds,
                "review_notes": result.review_notes,
                "terminology_section": result.terminology_section,
                "approx_source_tokens": approximate_token_count(source_text),
                "source_text": source_text,
                "predicted_translation": result.translated_text,
                "ground_truth_translation": target_text,
                "metrics": metrics,
                "metric_details": metric_details,
                "metadata": manifest_row,
            }
            rows.append(output_row)
            handle.write(json.dumps(output_row, ensure_ascii=False) + "\n")

    print_summary(rows, args.output)


def load_rows_by_id(csv_path: Path) -> dict[str, dict[str, str]]:
    with csv_path.open("r", encoding="utf-8", newline="") as handle:
        return {str(row["id"]): row for row in csv.DictReader(handle)}


class ParallelRowsLoader:
    def __init__(self, dataset_dir: Path) -> None:
        self.dataset_dir = dataset_dir
        self._cache: dict[Path, tuple[dict[str, dict[str, str]], dict[str, dict[str, str]]]] = {}

    def rows_for_manifest(self, manifest_row: dict) -> tuple[dict[str, str], dict[str, str]]:
        direction = str(manifest_row.get("direction") or "")
        direction_dir = self.dataset_dir / direction if direction else self.dataset_dir
        source_rows, target_rows = self._rows_for_dir(direction_dir)
        return (
            source_rows[str(manifest_row["source_row_id"])],
            target_rows[str(manifest_row["target_row_id"])],
        )

    def _rows_for_dir(
        self,
        direction_dir: Path,
    ) -> tuple[dict[str, dict[str, str]], dict[str, dict[str, str]]]:
        if direction_dir not in self._cache:
            self._cache[direction_dir] = (
                load_rows_by_id(direction_dir / "source.csv"),
                load_rows_by_id(direction_dir / "target.csv"),
            )
        return self._cache[direction_dir]


def discover_manifest(dataset_dir: Path) -> Path:
    manifests = sorted(dataset_dir.glob("*manifest.jsonl"))
    if len(manifests) != 1:
        raise ValueError(
            f"Expected exactly one manifest in {dataset_dir}, found {len(manifests)}."
        )
    return manifests[0]


def load_manifest_rows(manifest_path: Path) -> list[dict]:
    return [
        json.loads(line)
        for line in manifest_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def resolve_translator(translator: str | None, strategy: str | None) -> str:
    if translator and strategy:
        raise ValueError("Use either --translator or deprecated --strategy, not both.")
    selected = translator or strategy or "dry-run"
    if selected == "openai":
        return "one-shot"
    return selected


def resolve_translation_domain(requested: str, manifest_rows: list[dict]) -> str:
    if requested != "auto":
        return requested
    datasets = {str(row.get("dataset") or "").lower() for row in manifest_rows}
    directions = {str(row.get("direction") or "").lower() for row in manifest_rows}
    combined = " ".join(sorted(datasets | directions))
    if "google" in combined or "patent" in combined:
        return "chemistry"
    if "eurolex" in combined or "jrc" in combined or "acquis" in combined:
        return "legal"
    return "generic"


def print_summary(rows: list[dict], output: Path) -> None:
    print(f"Wrote {len(rows)} evaluated translations to {output}")
    by_direction: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        by_direction[str(row["direction"])].append(row)

    for direction, direction_rows in sorted(by_direction.items()):
        metrics = defaultdict(list)
        for row in direction_rows:
            for metric_name, value in row["metrics"].items():
                metrics[metric_name].append(value)
        corpus_metrics = compute_corpus_overlap_metrics(
            predictions=[row["predicted_translation"] for row in direction_rows],
            references=[row["ground_truth_translation"] for row in direction_rows],
            metric_names=tuple(metrics),
        )
        metric_summary = ", ".join(
            f"{metric_name}={corpus_metrics.get(metric_name, sum(values) / len(values)):.2f}"
            for metric_name, values in sorted(metrics.items())
        )
        print(f"{direction}: n={len(direction_rows)}, {metric_summary}")


if __name__ == "__main__":
    main()
