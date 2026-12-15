# Document BERTScore Metrics

The [five-metric usage guide](document-metrics-quickstart.md) covers the full
evaluation set: four BERTScore variants and SentAlign-COMET. This document
explains the four BERTScore variants; COMET is not a BERTScore metric.

These metrics use only the generated candidate C and target-language reference T;
term recall additionally requires manifest terminology.
Neither requires original source S. They use contextual token matching to compute
precision, recall and F1, not cosine similarity between pooled document embeddings.
They measure agreement with the reference, not fidelity to an unavailable source.

## The Variants

| Metric | Passage alignment | Scoring encoder | Default token budget per text |
| --- | --- | --- | --- |
| `sentalign_bertscore` | SentAlign T-to-C, contiguous many-to-many with gaps | `xlm-roberta-large`, standard layer selection (17) | 512 |
| `sentalign_bge_m3_bertscore` | Same SentAlign T-to-C pairing and gaps | `BAAI/bge-m3`, layer 24 | 8192 |
| `long_context_bertscore` | None; compare complete T and C | `BAAI/bge-m3`, layer 24 | 8192 |
| `long_context_term_bertscore_recall` | None; reference terms against complete C | `BAAI/bge-m3`, layer 24 | 8192 |

SentAlign uses BGE-M3/CLS for passage alignment in both aligned variants. That is
separate from the XLM-R or BGE-M3 token embeddings used to score each paired passage.
The new `sentalign_bge_m3_bertscore` is a separate metric/configuration, not a
replacement for `sentalign_bertscore`. Blocks above 512 but at most 8192 tokens per
side remain scorable in the new variant. The BGE-M3 variants use contextual token
embeddings through the BERTScore library, not its
pooled dense vector, sparse scores or ColBERT head. It is an experimental custom
encoder variant, not a validated improvement or a score calibrated against standard
BERTScore. Its scores should not be compared numerically as an interchangeable scale.

All use unrescaled scores and `idf=False`. Raw F1 is not a percentage of correct
translation. Formula identity, numerical correctness, negation and legal scope are
not guaranteed by a high semantic score. Long-context global token matches can
connect repeated terms in unrelated passages; aligned scoring instead introduces
sentence-alignment error risk.

## Scoring And Coverage

Both aligned variants segment only T and C using their shared target language,
then performs one SentAlign pass. Each matched pair becomes one scoring block.
Unmatched reference spans are `omission` blocks; unmatched candidate spans are
`addition` blocks. Those names describe alignment outcomes, not proven translator
errors. No three-way reference-span closure is needed.

Matched blocks receive BERTScore precision, recall and F1. Gap blocks receive
`null_score` (default zero) in all three fields. Document F1 is the equal-weight
mean of retained block F1 values, including gap penalties. Precision and recall
are averaged separately, so reported F1 need not equal the harmonic mean of the
reported aggregate precision and recall. This is a custom document aggregation.
A long merged passage has the same block weight as a short one.

The whole-document variant has one block and no sentence segmentation or SentAlign.
Its full display name is **whole-document BGE-M3 BERTScore F1** and its metric
ID remains `long_context_bertscore`. BGE-M3 names the scoring encoder;
BERTScore names the token-matching method, and F1 names the primary result.
An empty candidate with a nonempty reference receives a zero gap score by default;
an empty reference is rejected. Whitespace-only candidates are treated as empty.

Before scoring a complete block, both inputs are tokenized without truncation,
including special tokens. The effective budget is the minimum of the configured
budget, tokenizer limit and encoder position capacity. XLM-R's normal 512-token
limit leaves 510 content tokens. Raising only `max_input_tokens` does not extend an
encoder's actual capacity.

Both SentAlign variants exclude overlong matched blocks by default; the bare
whole-document scorer raises instead. All bundled presets explicitly enable
`exclude_overlong_blocks = true`: an overlong block remains in details but is excluded from the
score denominator. If exclusions leave no scored matched blocks, the document is
unscored (`score = null`), not assigned a misleading zero. All-gap documents without
exclusions still receive the configured gap score.

Report fields include the main metric (F1), `_precision`, `_recall`,
`_null_alignment_ratio`, `_unscored`, block counts and per-side scored/excluded
character percentages. Character coverage counts non-whitespace characters, not
tokens. For unscored documents the numeric F1/precision/recall keys are omitted,
while details and coverage remain. Compare applicable/scored-row counts as well as
means; exclusions must not be hidden.

`metric_details` preserves block texts, indices, states, scores, checked token
counts, exclusions, configuration and alignment audit. With the actual backend it
also records the effective layer, token limit and BERTScore version/settings hash.
The whole-document block's indices refer to its single input record, not sentences.
Long token-matching matrices can consume substantial memory even within 8192 tokens.

## Long-Context Term Recall

`term_bertscore_recall` already scores without SentAlign, using the ordinary XLM-R
BERTScore backend. `long_context_term_bertscore_recall` adds the same term-retention
calculation using the checked long-context BGE-M3 backend. Neither uses source text,
sentence segmentation, passage alignment, or reference/source triplet closure.

Both select target terms from the configured terminology groups, keep only terms
present in the full reference, deduplicate them, and join them with `; `. The complete
candidate is compared with that term-only reference. The reported metric is token
**recall**, not F1, a mean of separately scored terms, or an exact term-presence rate.
Reference embeddings come from the synthesized term list, not each term's original
sentence context. This is a soft term-retention proxy, not a correctness guarantee.

The new metric checks both complete inputs against its effective token budget,
8192 by default, including special tokens. It does not window, align, or silently
truncate. Overlong inputs raise by default; opt-in exclusion leaves the row unscored
and records token counts, exclusion details and coverage. Reference-side coverage
describes the synthesized term list, not the full original reference. An empty
candidate receives `null_score`, zero by default. Rows without applicable terms
return no metric or term details and do not load a model.

The main key is `long_context_term_bertscore_recall`. Companion keys include
`long_context_term_bertscore_precision`, `long_context_term_bertscore_f1`, and
`long_context_term_bertscore_reference_term_count`. Status, block counts and coverage
use the full metric name as their prefix, for example
`long_context_term_bertscore_recall_unscored`. In `metric_details`, this metric's
`score` is recall, `f1` is the diagnostic F1, and `reference_terms` records the terms.

Its `[long_context_term_bertscore]` table has the same options as
`[long_context_bertscore]`. Identical settings share one lazy encoder instance
within a run; different settings create independent scorers. Both long-context
variants are experimental custom encoder metrics, not calibrated standard XLM-R
BERTScore. The existing ordinary term metric and its truncation behavior are unchanged.

## Single Configuration

Use [config/evaluation/document_metrics.toml](../config/evaluation/document_metrics.toml)
for the combined comparison, or select only the new metrics:

```toml
name = "reference_candidate_metrics"
metrics = [
    "sentalign_bertscore", "sentalign_bge_m3_bertscore",
    "long_context_bertscore", "long_context_term_bertscore_recall",
]

[sentalign_comet]
segmenter_backend = "stanza"
max_concatenations = 8
alignment_model = "BAAI/bge-m3"

[sentalign_bertscore]
model_name = "xlm-roberta-large"
num_layers = 17
max_input_tokens = 512
exclude_overlong_blocks = true

[long_context_bertscore]
model_name = "BAAI/bge-m3"
num_layers = 24
max_input_tokens = 8192
batch_size = 1
exclude_overlong_blocks = true

[sentalign_bge_m3_bertscore]
model_name = "BAAI/bge-m3"
num_layers = 24
max_input_tokens = 8192
batch_size = 1
exclude_overlong_blocks = true

[long_context_term_bertscore]
model_name = "BAAI/bge-m3"
num_layers = 24
max_input_tokens = 8192
batch_size = 1
exclude_overlong_blocks = true
```

The shared `[sentalign_comet]` table supplies alignment settings to both
`sentalign_bertscore` and `sentalign_bge_m3_bertscore`; its COMET scoring options have
no effect on BERTScore. The new scorer's settings are isolated in
`[sentalign_bge_m3_bertscore]`, including its 8192-token limit.
The default sentence segmenter remains the language-neutral spaCy sentencizer.
The opt-in Stanza backend needs explicitly installed target-language resources and
never silently downloads or falls back. SentAlign needs the project's `sentalign`
extra. Models load lazily and can download weights on first use; set model paths
to local cached checkpoints for offline use. For custom model paths, set
`num_layers` explicitly because BERTScore's built-in layer lookup uses model IDs.

Pass the same evaluation file to the manifest CLI with `--evaluation-config`, or
reference it from an experiment's `[evaluation] config` field. See
[the evaluation guide](evaluation-metrics.md#one-evaluation-configuration) for the
CLI command, override precedence and dry-run warning. Existing metric selections
and bare API defaults are unchanged; all four checked BERTScore variants are opt-in
there, while every bundled evaluation preset selects them explicitly.

## Python Usage

```python
from pathlib import Path

from chem_machine_translation.evaluation import (
    LongContextBertScoreScorer,
    SentAlignBertScoreScorer,
    compute_translation_metrics,
)
from chem_machine_translation.experiment.config import (
    evaluation_config_from_mapping,
    load_mapping_from_file,
)

path = Path("config/evaluation/document_metrics.toml")
config = evaluation_config_from_mapping(load_mapping_from_file(path), base_dir=path.parent)
aligned = SentAlignBertScoreScorer(
    config.sentalign_bertscore, alignment_config=config.sentalign_comet,
)
aligned_bge = SentAlignBertScoreScorer(
    config.sentalign_bge_m3_bertscore, alignment_config=config.sentalign_comet,
)
whole = LongContextBertScoreScorer(config.long_context_bertscore)
details = {}
scores = compute_translation_metrics(
    prediction="Das Ventil ist geschlossen.",
    reference="Das Ventil ist geschlossen.",
    target_language="de",
    metric_names=("sentalign_bertscore", "sentalign_bge_m3_bertscore", "long_context_bertscore"),
    sentalign_bertscore_scorer=aligned,
    sentalign_bge_m3_bertscore_scorer=aligned_bge,
    long_context_bertscore_scorer=whole,
    metric_details=details,
)
print(scores)
```

Reuse these scorer instances across rows to avoid reloading encoder weights.
Ordinary `bertscore` remains unchanged, including its library's truncation behavior;
the new checked variants do not silently truncate their scoring inputs. SentAlign's
separate embedding budget still needs auditing for exceptionally long sentences.

Implementation: [aligned_bertscore.py](../src/chem_machine_translation/evaluation/aligned_bertscore.py).