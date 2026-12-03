# SentAlign-COMET: How It Works And How To Run It

SentAlign-COMET is this project's opt-in document-evaluation protocol. Official
SentAlign 2 aligns text spans; COMET evaluates the resulting source, generated
translation and reference triples. BGE-M3 provides alignment embeddings, not the
translation-quality score. The aggregation protocol is custom to this project,
not an independently validated published document metric.

## Alignment And Scoring

1. Segment the original source, generated translation and reference. The generated
   translation and reference use the same target-language code.
2. Independently align reference-to-source and reference-to-generated sentences.
   SentAlign embeds sentences and candidate concatenations using BGE-M3 with CLS
   pooling, then uses monotonic dynamic programming to choose contiguous groups.
   It allows one-to-many, many-to-one, many-to-many and empty-sided links. Matches
   cannot cross in document order.
3. Join reference indices connected by either alignment into common reference-span
   groups. Attach each group's source and generated spans to form scoring blocks.
   Keep unmatched material explicitly rather than silently dropping it.
4. Score complete source/generated/reference triples with `Unbabel/wmt22-comet-da`.
   Check each input against the configured and effective COMET token limits before
   inference. The default budget is 510 tokens per input, including special tokens;
   overlong blocks raise an error instead of being silently truncated.
5. Give incomplete blocks `null_score` (default zero) and average all block scores
   with equal weight. A long merged block has the same weight as a short block.

With complete-triple scores $q_b$, total block count $B$, complete-block set $M$,
and gap score $g$, the default aggregate is:

$$
Q = \frac{\sum_{b \in M} q_b + (B-|M|)g}{B}.
$$

The null-alignment ratio is $1-|M|/B$. Neither quantity is a percentage of correct
translation. An unmatched span can be an alignment failure or defective reference,
not necessarily an omission or addition by the translator. SentAlign embedding
inputs can still truncate at their encoder budget; the COMET checks do not prove
lossless embedding coverage. An optional overlong-block exclusion mode changes
the retained-block denominator; it is not enabled in the examples below.

## The Two Configurations

| Setting | Default | Experimental Stanza |
| --- | --- | --- |
| Segmenter | spaCy rule-based sentencizer | Stanza learned tokenizer |
| Maximum concatenations | 4 | 8 |
| Alignment encoder / pooling | BGE-M3 / CLS | BGE-M3 / CLS |
| Alignment search | SentAlign dynamic programming | Same |
| Similarity cutoff | 0.4 | 0.4 |

The default spaCy sentencizer needs no pretrained language-model downloads.
Stanza uses language-specific resources and exact original-text offsets. Resources
must be downloaded explicitly before evaluation; there is no silent fallback or
automatic download. Both segmentation and merge limit change between these setups,
so this comparison does not isolate either setting's effect. A cutoff of 0.4 is
not a 40% correctness probability.

The [four-metric preset](../config/evaluation/document_metrics.toml) records
the Stanza settings and excludes overlong scoring blocks. Merely opening that file does not configure a Python scorer;
pass the corresponding configuration when constructing it.

## Environment

Run the examples from the repository root in the prepared project environment.
The project requires its `sentalign` extra, model dependencies and downloaded model
weights. BGE-M3 and COMET can require substantial memory and runtime on CPU. Model
IDs can download weights when first used; set `alignment_model` to a local encoder
directory when needed.

Use `uv run --no-sync` in the existing environment: exact synchronization can remove
separately installed spaCy language-model wheels. To prepare Stanza resources for
the English/German example explicitly:

```powershell
uv run --no-sync python -c "import stanza; stanza.download('en', processors='tokenize'); stanza.download('de', processors='tokenize')"
```

Install resources for every language being evaluated. Set `stanza_model_dir` if
they are outside Stanza's default resource directory.

## Full Metric: Source, Translation And Reference

```python
from chem_machine_translation.evaluation.aligned_comet import (
    SentAlignCometConfig,
    SentAlignCometScorer,
)

config = SentAlignCometConfig(
    segmenter_backend="stanza",
    max_concatenations=8,
)
scorer = SentAlignCometScorer(config)
result = scorer.score_document(
    source="The valve is closed.",
    prediction="Das Ventil ist geschlossen.",
    reference="Das Ventil ist geschlossen.",
    source_language="en",
    target_language="de",
)
print(result.score)
print(result.null_alignment_ratio)
print(result.blocks)
print(result.coverage)
```

Use `SentAlignCometConfig()` for the default spaCy/cap-4 setup. Reuse a scorer across
documents to reuse loaded models. Full scoring needs all three texts and COMET
weights. Block states, texts, indices and token counts support inspection of the
aggregate rather than treating it as an unexplained quality percentage.

## Alignment Only: Generated Translation And Reference

The review helper below runs only the reference-to-generated alignment pass.
It does not generate translations, align the original source, or run COMET.
It is a repository script helper, not a stable public package API.

```python
import sys
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path("scripts").resolve()))

from evaluate_generated_reference_alignment import align_generated_case
from chem_machine_translation.evaluation.aligned_comet import (
    SentAlignCometConfig,
    SentAlignCometScorer,
)

case = {
    "case_id": "example",
    "target_language": "de",
    "generated_translation": "Das Ventil ist geschlossen.",
    "reference_target": "Das Ventil ist geschlossen.",
}
base = SentAlignCometConfig()
configs = {
    "spacy": base,
    "stanza": replace(base, segmenter_backend="stanza", max_concatenations=8),
}
for name, config in configs.items():
    scorer = SentAlignCometScorer(config)
    result = align_generated_case(case, scorer)
    print(name, result["links"])
    print(result["summary"])
```

Each raw link has zero-based `src` indices into `result["sentences"]["reference"]`
and `trg` indices into `result["sentences"]["generated"]`. Each sentence record
contains its original text and offsets. An empty index list means unmatched.
The summary reports pairing coverage, not semantic accuracy. For multiple cases,
create one scorer per configuration outside the case loop.

The [saved-output runner](../scripts/evaluate_generated_reference_alignment.py)
applies this helper to selected JSONL records, runs both configurations and saves
audited links and a full-text review. Its selection is intentionally limited, not
an exhaustive evaluator; inspect `--help` before running it.

## Interpretation

Correct passage location does not guarantee equivalent span boundaries or faithful
translation. A high-similarity fragment can be a poor standalone scoring unit;
100% paired coverage can coexist with under-grouping. Do not remove correctly
located poor translations merely because similarity is low: that can bias scores.
This metric also does not explicitly evaluate document-wide coherence or persistent
terminology consistency.

The good/acceptable/bad percentages in the
[evaluation review](evaluation-metrics.md#generated-translation--reference-alignment-review)
are separate subjective inspections, not labels returned by these APIs.
Implementation: [aligned_comet.py](../src/chem_machine_translation/evaluation/aligned_comet.py).

For source-free reference/candidate scoring, see the separate
[document BERTScore guide](bertscore-document-metrics.md). Both BERTScore variants
and SentAlign-COMET can be selected in the same evaluation configuration.