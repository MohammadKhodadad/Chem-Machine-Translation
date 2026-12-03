# SentAlign Stanza Test Run

Historical review. For current setup and usage, see the
[evaluation guide](../../evaluation-metrics.md).

## Scope And Status

This compares the same 24 original source-reference cases as the earlier review, including
three Chinese-target and three Japanese-target cases. There are eight target languages and
11 translation directions. No translations, benchmark text, or original review scores are changed.
The encoder is the baseline BGE-M3 snapshot `5617a9f61b028005a4858fdac845db406aefb181` with CLS
pooling. The cutoff and word-length penalties are held fixed.

The saved baseline and all 24 Stanza/four-sentence-cap passes are complete. The interrupted
Stanza/eight-sentence-cap run has been resumed from its saved checkpoints. Final expanded-cap
results and a full link export will be added after that run finishes.

Raw links, original text, character offsets, configurations and per-case summaries are in
[the comparison JSON](../../../reports/real_document_metrics/sentalign_stanza_alignment_comparison_20261202.json).
The unchanged earlier assessments are in
[the original manual review](sentalign-manual-review-10-pairs.md).

## Completed Four-Sentence Comparison

| Measure | Saved baseline | Stanza, cap 4 |
| --- | ---: | ---: |
| Source-reference paired links | 152 | 204 |
| Paired source characters | 43,720 / 73,188 (59.74%) | 53,154 / 73,188 (72.63%) |
| Paired reference characters | 41,925 / 65,323 (64.18%) | 47,895 / 65,323 (73.32%) |

Character counts exclude whitespace and are pooled across documents. More links or greater
coverage does **not** establish better semantic pairing. Splitting changes the number and size
of possible links, and incorrect links can increase coverage. This is a risk-selected test set,
not a random accuracy sample or a held-out evaluation of the earlier reviewed examples.

### Case-By-Case Coverage

Each cell is paired source / reference character percentage, not alignment accuracy.
The comparison below holds the four-sentence cap fixed, isolating the segmentation change.

| Case | Direction | Previous | Stanza, cap 4 |
| --- | --- | --- | --- |
| `de-1` | en-de | 68.88 / 68.79 | 65.07 / 65.02 |
| `de-2` | en-de | 0.00 / 0.00 | 3.82 / 4.77 |
| `de-3` | en-de | 100.00 / 100.00 | 100.00 / 100.00 |
| `en-1` | de-en | 100.00 / 100.00 | 55.96 / 43.67 |
| `en-2` | de-en | 60.74 / 60.10 | 97.66 / 100.00 |
| `en-3` | de-en | 30.58 / 31.21 | 87.83 / 100.00 |
| `es-1` | en-es | 87.70 / 89.03 | 92.63 / 86.98 |
| `es-2` | en-es | 0.00 / 0.00 | 0.00 / 0.00 |
| `es-3` | en-es | 0.00 / 0.00 | 0.00 / 0.00 |
| `fr-1` | en-fr | 33.55 / 53.55 | 76.39 / 83.42 |
| `fr-2` | en-fr | 100.00 / 100.00 | 39.26 / 100.00 |
| `fr-3` | de-fr | 100.00 / 100.00 | 100.00 / 66.54 |
| `ja-1` | fr-ja | 32.37 / 37.12 | 100.00 / 90.87 |
| `ja-2` | fr-ja | 100.00 / 100.00 | 100.00 / 100.00 |
| `ja-3` | en-ja | 68.62 / 81.72 | 68.62 / 64.12 |
| `pt-1` | fr-pt | 76.73 / 76.54 | 76.80 / 76.61 |
| `pt-2` | de-pt | 12.88 / 13.61 | 87.83 / 81.94 |
| `pt-3` | de-pt | 7.52 / 6.78 | 73.60 / 59.34 |
| `ru-1` | en-ru | 85.39 / 85.99 | 85.39 / 86.10 |
| `ru-2` | en-ru | 99.34 / 99.69 | 99.34 / 100.00 |
| `ru-3` | en-ru | 93.53 / 94.33 | 93.53 / 94.65 |
| `zh-1` | en-zh | 31.17 / 38.97 | 44.38 / 58.17 |
| `zh-2` | en-zh | 100.00 / 100.00 | 100.00 / 100.00 |
| `zh-3` | en-zh | 39.86 / 100.00 | 63.44 / 52.36 |

### Comparison With Earlier Flagged Samples

The earlier subjective scores are retained, not transferred to newly segmented links.
"Improved" here refers only to the inspected content, not the complete case.

| Earlier sample | Earlier score | Observed new result |
| --- | ---: | --- |
| 04, English to French | 4/10 | Improved: the previously omitted crystal parameters and conditions appear in corresponding new groups. A gamma-angle boundary still crosses groups. |
| 10, English to Japanese | 5/10 | Improved first three statements: now three separate corresponding pairs. The additional STEM-EDS procedure is unmatched rather than attached to the wrong source span. |
| 12, French to Japanese | 2/10 | The wrong B-versus-X link is removed. B is grouped with B, but the X definition is not fully recovered. |
| 17, French to Japanese | 4/10 | Improved: French A+B now matches Japanese A+B, with the Ar definitions handled separately. |
| 41, English to Chinese | 2/10 | Improved: the composition now matches the Chinese composition rather than the particle-size/density statement. Other gaps and partial groups remain in that document. |

These observations do not produce a new bad-pair count comparable to the old 12/41: segmentation
changes the review units, some old spans are now unmatched, and new erroneous links also occur.
Rescoring only the surviving matches would hide failures. The new settings do not repair underlying
chemical-name, formula, or translation/extraction defects in the original text.

### Expanded-Cap Checkpoint

At this comparison checkpoint, 11 of the 24 eight-sentence-cap passes were saved. Ten have
exactly the same sentence-index links as their four-sentence-cap counterparts. The exception is
`fr-2`: source coverage rises from 39.26% to 48.18%, while reference coverage stays at 100%; the
baseline had 100% on both sides. This is a coverage change, not a verified semantic repair.
Do not compare this incomplete 11-case subset's pooled coverage with the complete 24-case totals.
The remaining expanded-cap passes, including Chinese and Japanese, were still running.

## Inspected Pairings

These are qualitative checks of selected regions, not new scores for every document. All new
link and sentence numbers below are 1-based within `stanza_original_cap`.

| Case | Observed result versus baseline | Remaining limitation |
| --- | --- | --- |
| `fr-1`, English to French | Improved crystal-parameter grouping: links 10-11 now cover the c dimension, angle material, space group, asymmetric-unit count, -50-degree condition and Table 6, rather than pairing only the first a/b fragments with the full French statement. | The boundary still splits the gamma-angle material across the two groups. This is not a fully clean standalone sentence pair. |
| `ja-1`, French to Japanese | Improved component and formula boundaries: link 3 pairs French components A+B with Japanese A+B; link 4 separately pairs the Ar definitions. The old component-B/formula-X mismatch is removed. | The Japanese X/formula-(2) definition is now unmatched at link 5, while the related French span at link 6 contains additional material. Other partial groups remain. |
| `ja-3`, English to Japanese | The first three new links separately pair capacitor construction, perovskite composition, and the Ba/Ca/Sr, Ti/Zr and rare-earth definitions. This removes the old first link's extra unmatched STEM-EDS procedure from those pairs. | The STEM-EDS procedure is still unmatched. Its English span has 116 whitespace-delimited words, above the unchanged 110-word eligibility limit. |
| `zh-1`, English to Chinese | Mixed, not a clean improvement. The old component-B/formula-X mismatch disappears, but link 4 still groups the B clause with extra Ar definitions. | Link 13 incorrectly pairs English Ar/X material with Chinese Q/R1 definitions. Link 16 pairs the English X1/Y1/L/Y2/X2 formula with a Chinese Rq1/*2 definition. Increased coverage does not make these links valid. |
| `zh-2`, English to Chinese | Unchanged: the same single chemical-list link and similarity score are retained. | A document-level link is not evidence that every chemical name is correct or that a later COMET input fits its budget. |
| `zh-3`, English to Chinese | Clear fixes in the middle: links 3-5 now separately pair the pharmaceutical composition, synthesis processes and impurity-testing method with their actual Chinese counterparts. | The first particle/impurity-limit statement remains unmatched. Link 6 pairs a full English batch-validation statement with only its first Chinese fragment; links 7-8 leave its continuation unmatched. |
| `en-1`, German to English | Regression in retained pairing coverage: source/reference coverage falls from 100%/100% to about 56.0%/43.7%. | Stanza creates a 285-word English span; the unchanged 110-word SentAlign limit rejects it, leaving the corresponding German material unmatched too. Increasing the sentence cap cannot fix this eligibility failure. |

## Interpretation

The learned segmenter fixes some concrete boundary and displacement errors, including in Chinese
and Japanese, but it does not make pairing uniformly reliable. Do not replace the baseline by
default on the strength of the pooled coverage increase. Keep the settings experimental, inspect
unmatched text as well as paired links, and evaluate changes to length eligibility separately.
Any further algorithm or segmentation changes must remain language/domain-general rather than
adding exceptions for these passages or their vocabulary.

No COMET scores were rerun here. Semantic accuracy gains, full metric behavior, and performance
on unseen documents remain unverified.