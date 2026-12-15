# Five Main Evaluation Metrics

The [main preset](../config/evaluation/document_metrics.toml) selects exactly these
five metrics. Other metrics remain available but are not selected by this preset.

The set contains four BERTScore variants and SentAlign-COMET. In particular,
`long_context_bertscore` is **whole-document BGE-M3 BERTScore F1**: it uses
the BERTScore token-matching algorithm with BGE-M3 as its encoder, not pooled
document-vector cosine similarity. Its custom encoder scores are not
interchangeable with standard XLM-R BERTScore.

For measured term-edit evidence on actual saved candidates, see the
[five-metric multilingual comparison](multilingual-four-metric-performance.md),
including all scores, average boosts, coverage audits and limitations.

## Choose A Preset

| Run | Configuration |
| --- | --- |
| Only the five main metrics | [document_metrics.toml](../config/evaluation/document_metrics.toml) |
| All context-checked metrics plus the five | [context_safe_all.toml](../config/evaluation/context_safe_all.toml) |
| Overlap and terminology checks plus the five | [cheap.toml](../config/evaluation/cheap.toml) |

These are the only three bundled evaluation presets.

The broad preset selects 14 metrics: the five below, `reference_assignment_comet`,
`sequence_similarity`, `bleu`, `chrf`, `chrf2++`, `terminology_success_rate`,
`variant_aware_terminology_success_rate`, `target_term_coverage`, and
`variant_aware_target_term_coverage`. All three presets use identical settings for the
five main metrics. The legacy `cheap` preset now selects 12 metrics and requires
neural models; it is no longer a model-free smoke check. All three presets select only `refined`, the final LLM-refiner
output. Raw `llm` candidates and the earlier `verified` group are not scored.

It excludes ordinary whole-record `bertscore`, `term_bertscore_recall`, `comet`,
`cometkiwi_qe`, `xcomet_xl`, and `bleurt`: those paths do not provide the checked
block-exclusion behavior needed for long inputs. The paid `fsp_mqm` API judge is
also opt-in, not in this preset; it has no explicit input-budget check.
`aligned_comet` is omitted because it aliases `reference_assignment_comet`.
These are selection decisions, not a claim that the excluded metrics are always bad.

## The Five Metrics

| Metric | What it scores | Model and input budget |
| --- | --- | --- |
| `sentalign_comet` | SentAlign aligns reference/source and reference/candidate, then reference-span closure forms consistent source/reference/candidate triplets. Complete triplets receive COMET scores; gap blocks receive zero. | BGE-M3/CLS alignment; `Unbabel/wmt22-comet-da` scoring; configured 510 tokens per scoring input. |
| `sentalign_bertscore` | SentAlign pairs reference/candidate spans, then averages pair F1 with zero-valued gap blocks. No source required. | BGE-M3/CLS alignment; **XLM-R-large**, layer 17, scoring; 512 tokens per scoring input. |
| `sentalign_bge_m3_bertscore` | Same SentAlign pairing and retained equal-block F1 protocol, with BGE-M3 token scoring. No source required. | BGE-M3/CLS alignment; **BGE-M3**, layer 24, scoring; 8192 tokens per scoring input. |
| `long_context_bertscore` | Whole-document BGE-M3 BERTScore; reports F1, precision and recall. No sentence alignment or source required. | **BGE-M3**, layer 24; 8192 tokens per input. |
| `long_context_term_bertscore_recall` | Token recall from selected reference-present terms against the full candidate. No sentence alignment or source required. | **BGE-M3**, layer 24; 8192 tokens per input. |

Budgets include special tokens and cannot exceed actual model capacity. All scores
are higher-is-better, not percentages of correct translation. BGE-M3 BERTScore
variants and document aggregation are custom protocols, not validated improvements
or interchangeable numerical scales. Term recall is not exact term accuracy.

The new BGE-M3 aligned variant retains blocks between 513 and 8192 tokens instead
of excluding them at XLM-R-large's 512-token limit. Either side exceeding 8192 is
still excluded with coverage audits. Budgets apply to complete aligned blocks,
which may contain merged sentences, not to individual sentences or word counts.
The existing XLM-R-large metric remains unchanged. Longer scoring context does not
remove SentAlign errors or its separate alignment-embedding budget.

## Prepare Once

Use the prepared project environment, including the `sentalign` extra, `bert-score`,
`unbabel-comet`, and Stanza tokenizer resources for the languages being evaluated.
Avoid blind `uv sync` in an existing environment: it can remove separately installed
spaCy models. Model weights can download on first use and require several GB of
disk and memory. Stanza never silently downloads resources or falls back.

```powershell
uv run --no-sync python -c "import stanza; [stanza.download(lang, processors='tokenize') for lang in ('en','de','es','fr','pt','ru','zh','ja')]"
```

## Score Saved Predictions

Use existing JSONL prediction records with `source_text`, `predicted_translation`,
`ground_truth_translation`, and ISO `source_language`/`target_language` codes.
For term recall, include `metadata.terminology` entries such as
`{"source_term": "valve", "target_terms": ["Ventil"], "term_group": "refined"}`.
Source-conditioned success metrics also need the source term. All terminology metrics
use the final `refined` group only, including refined terms without external verification.
There is no fallback to earlier groups. Rows without applicable refined terms have no
terminology score, not a zero; term recall requires reference-present refined terms.

Run from the repository root. Replace `predictions.jsonl` with your saved file.
These commands score existing translations and make no translation-provider calls.

Only the five main metrics:

```powershell
uv run --no-sync python scripts/evaluate_parallel_manifest.py `
    --predictions predictions.jsonl --output runs/five_metrics/scores.jsonl `
    --evaluation-config config/evaluation/document_metrics.toml --overwrite-scores
```

All 14 context-checked metrics, including the five:

```powershell
uv run --no-sync python scripts/evaluate_parallel_manifest.py `
    --predictions predictions.jsonl --output runs/context_safe_all/scores.jsonl `
    --evaluation-config config/evaluation/context_safe_all.toml --overwrite-scores
```

For lexical checks alongside all five, use the same command with
`--evaluation-config config/evaluation/cheap.toml` and a separate output path.
For a truly model-free smoke check, explicitly select lexical metrics with
`--metric sequence_similarity --metric bleu --metric chrf2++` instead.

`--overwrite-scores` recomputes an existing output. Omit it to reuse existing scores;
the CLI reports when it reuses a file. Always use separate input and output paths.
To score several models or datasets, repeat the same command with each prediction
file and a distinct output path. Neither command reruns translation or benchmark
generation. The redundant legacy and experimental preset files have been removed.

For new translations and scoring in one command:

```powershell
uv run --no-sync python scripts/evaluate_parallel_manifest.py `
  --dataset-dir <dataset-dir> --output <new-report.jsonl> `
  --evaluation-config config/evaluation/document_metrics.toml --translator one-shot
```

This CLI command calls the configured translation provider. Without `one-shot`,
the CLI copies source text as a dry run; that is not a translation benchmark.
Change only `--evaluation-config` to choose the broad preset. Experiment configs
can reference any of the three presets through `[evaluation] config = "<config path>"`.

## Languages And Coverage

All eight benchmark languages are within the encoders' advertised coverage:
English `en`, German `de`, Spanish `es`, French `fr`, Portuguese `pt`, Russian `ru`,
Chinese `zh` and Japanese `ja`. [XLM-R-large](https://huggingface.co/FacebookAI/xlm-roberta-large)
is pretrained on 100 languages; [BGE-M3](https://huggingface.co/BAAI/bge-m3) advertises
over 100; [COMET's model card](https://huggingface.co/Unbabel/wmt22-comet-da#languages-covered)
explicitly lists all eight, including simplified/traditional Chinese. Stanza
tokenization was checked locally for all eight with original text preserved.
Coverage does not establish equal quality across languages, domains, or directions,
especially for custom BGE-M3 scoring. The encoders are not language detectors.

All three presets exclude overlong scoring blocks without truncating them. Inspect
`metric_details`, exclusions, applicable-row counts and scored coverage; mapped
content is not necessarily scored content. SentAlign-COMET accounts for every
sentence, but does not invent complete triplets for unmatched material.
Context checking here refers to scoring inputs; SentAlign's separate embedding
budget and alignment quality still require inspection. Excluded blocks remain in
the audit and are removed from the scoring denominator. If no matched block can
be scored, the row is unscored rather than given a misleading zero.

Details: [BERTScore](bertscore-document-metrics.md),
[SentAlign-COMET](sentalign-comet-guide.md), [metric reference](evaluation-metrics.md).