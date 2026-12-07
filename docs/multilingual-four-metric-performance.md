# Four Metrics: Multilingual Term-Edit Performance

## Main Finding

**Whole-document BGE-M3 F1 was the most consistent on the basic kept-versus-corrupted comparisons in this small test: 19/20 checks passed, versus 18/20 for each other metric.** This is a one-comparison lead, not evidence of statistical superiority or general translation-quality accuracy.

All four metrics sometimes fail. The term-focused BGE-M3 recall increases after deleting the selected term in two cases. Both SentAlign metrics score both corrupted Spanish candidates above the intact candidate in case 08. The saved block audits show that this reversal involves changed alignment and gap penalties, not over-budget exclusions.

**Practical conclusion:** retain whole-document BGE-M3 as a useful global diagnostic, use term recall as additional evidence rather than a correctness verdict, and inspect SentAlign block coverage whenever an edit improves its score. None of these results justifies treating a high score as proof that terminology was preserved. The existing metrics and earlier reports have not been removed or changed.

## Experiment

- Ten saved translations, two per target language: German, English, Spanish, French and Portuguese. The directions and selected terms are listed with the scores below.
- Three conditions per case: the original candidate (**kept**), deletion of every literal occurrence of one intact refined term (**removed**), and replacement of those occurrences by a same-language unrelated astronomy phrase (**wrong**).
- Source, reference, all other candidate characters and the full refined-term query remain fixed within a case. Only final refined terms present in both reference and original candidate can be selected for editing.
- Four metrics times 30 candidate conditions: **120 scalar metric evaluations**. All conditions obtained scores; none is missing. The two long-context metrics share the BGE-M3 scoring stage.
- Offline CPU execution, four Torch threads, cached models, no new translations or judge calls. IDF is off. SentAlign uses the existing Stanza/cap-8/cutoff-0.4 preset, BGE-M3 CLS alignment, checked scoring budgets and zero-valued gaps.
- These are controlled synthetic edits, not human-labelled translation-quality examples. Deletion damages grammar, replacements are not length matched, and all occurrences are edited rather than just one. The stricter removed-versus-wrong order is a diagnostic expectation, not independent severity ground truth.

### Unchanged Metric Definitions And Settings

The production metric implementations and evaluation presets were not modified for this experiment. Use the existing [four-metric preset](../config/evaluation/document_metrics.toml), with these scoring definitions:

| Metric ID | Inputs and primary score | Model and scoring limit |
| --- | --- | --- |
| `long_context_bertscore` | Full candidate against full reference; document F1, without sentence alignment | BGE-M3, layer 24; 8192 tokens per input |
| `long_context_term_bertscore_recall` | Reference-present final refined target terms joined with `; ` against the full candidate; token recall, without sentence alignment | BGE-M3, layer 24; 8192 tokens per input |
| `sentalign_bertscore` | SentAlign reference/candidate blocks; retained equal-block mean F1, with zero-valued gaps | XLM-R-large, layer 17; 512 tokens per scoring input |
| `sentalign_comet` | Reference/source and reference/candidate SentAlign alignments closed into consistent source/reference/candidate blocks; retained equal-block mean COMET, with zero-valued gaps | wmt22-comet-da; 510 tokens per scoring side |

Scoring limits include special tokens. Over-budget scoring blocks are excluded with audits rather than silently truncated. The research long-context trace routine additionally refuses over-budget inputs; all actual inputs fit. SentAlign uses Stanza, BGE-M3 CLS alignment on CPU, merge cap 8, cutoff 0.4 and an 8192-token alignment embedding limit. The alignment embedding step has its own limit and must not be described as universally truncation-free. BERTScore variants keep IDF off and baseline rescaling off. Only the `refined` terminology group is used, without fallback to older groups.

The research runner points these same models at cached local snapshots and loads the official cached COMET checkpoint; this changes model loading, not the metric definition or production implementation. The preference-check tolerance and average boosts are report analysis, not changes to any metric's score.

## Overall Performance

A preference passes only when the intact score exceeds the edited score by more than 0.000001. Each case contributes two basic checks. "Intact best" requires both checks to pass in the same case. Counts are descriptive agreement with the controlled protocol, not calibrated accuracy estimates.

| Metric | Kept > removed | Kept > wrong | Basic checks passed | Intact best | Kept > removed > wrong |
| --- | --- | --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 9/10 | 10/10 | **19/20 (95%)** | 9/10 | 8/10 |
| All refined terms: BGE-M3 recall | 8/10 | 10/10 | 18/20 (90%) | 8/10 | 8/10 |
| SentAlign + XLM-R-large BERTScore F1 | 9/10 | 9/10 | 18/20 (90%) | 9/10 | 4/10 |
| SentAlign + COMET | 9/10 | 9/10 | 18/20 (90%) | 9/10 | 5/10 |

The whole-document metric has the best basic-check count, but ties both SentAlign metrics on the number of cases where intact is best. The dedicated term metric does not improve deletion detection here. SentAlign frequently prefers the wrong phrase to deletion; this is not automatically a failure because the deletion also creates grammatical gaps. The stronger failure is preferring either corrupted version to the intact one.

Do not compare absolute scores or raw drops across metrics: these use different encoders, contexts and aggregation. A drop of 0.02 in COMET is not intrinsically stronger evidence than a drop of 0.002 in BGE-M3.

## Average Scores And Boost

These are arithmetic means over all ten cases, with equal weight per case and two cases per target language. No failures or outliers are removed. A higher average score is not evidence that a metric performs better than another metric; the score scales differ.

| Metric | Average kept | Average removed | Average wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.965677 | 0.961405 | 0.952697 |
| All refined terms: BGE-M3 recall | 0.792597 | 0.780351 | 0.773478 |
| SentAlign + XLM-R-large BERTScore F1 | 0.838472 | 0.831470 | 0.840885 |
| SentAlign + COMET | 0.668605 | 0.646672 | 0.643326 |

**Boost** means the intact score minus the edited score, paired within the same case. Positive means the correct term has a score advantage; negative means the corrupted candidate scores better. Average paired boosts equal the corresponding differences of average scores, before rounding.

For the relative boost, each case's boost is divided by that same case's edited score and multiplied by 100, then the ten percentages are averaged. This is the **mean of paired percentage changes**, not the percentage change of the mean scores. All denominators in this run are positive. These percentages describe score changes, not percentage improvements in translation quality or correctness; they do not calibrate different metrics onto a common quality scale.

| Metric | Average boost over removed | Average relative boost over removed | Average boost over wrong | Average relative boost over wrong |
| --- | --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | +0.004272 | +0.45% | +0.012980 | +1.37% |
| All refined terms: BGE-M3 recall | +0.012247 | +1.64% | +0.019119 | +2.54% |
| SentAlign + XLM-R-large BERTScore F1 | +0.007002 | +0.83% | **-0.002413** | **-0.34%** |
| SentAlign + COMET | +0.021933 | +3.04% | +0.025279 | +3.72% |

Medians show the typical paired response without allowing a single large reversal to dominate the mean:

| Metric | Median boost over removed | Median boost over wrong |
| --- | --- | --- |
| Whole-document BGE-M3 F1 | +0.003153 | +0.012337 |
| All refined terms: BGE-M3 recall | +0.010978 | +0.020088 |
| SentAlign + XLM-R-large BERTScore F1 | +0.003841 | +0.003078 |
| SentAlign + COMET | +0.019718 | +0.021381 |

### Which Shows The Difference Better?

- **COMET has the largest observed average raw and relative boosts in this run.** It gives a visibly larger separation on its own scale, but some changes include alignment and gap effects. This is not proof of better-calibrated term sensitivity than BGE-M3.
- **Whole-document BGE-M3 gives the most consistent direction:** 19/20 basic checks. Its average gaps are smaller, but it never rewards the wrong-term replacement in these ten cases. Consistency and gap size answer different questions.
- **Term-focused BGE-M3 recall has positive average and median gaps for both edits**, but its two deletion failures remain. The average does not make those failures disappear.
- **SentAlign-BERTScore has an undesirable negative mean boost over wrong-term replacement**, despite a positive median and nine positive cases. The Spanish case-08 boost of -0.063168 outweighs the nine positive boosts together. This makes its average wrong-term separation unstable on this set; the earlier alignment audit explains the reversal.

For a practical comparison, read the boost alongside the preference count and block audit. COMET offers the largest measured average signal here; whole-document BGE-M3 is the most consistent of these four on the controlled comparisons. Neither finding establishes a general winner from ten purposive cases.

## Language Breakdown

Each cell counts passed basic checks out of four: two cases times two edits. This is a target-language breakdown, not an estimate of which language translates best.

| Target language | Whole-document BGE-M3 | Refined-term BGE-M3 recall | SentAlign-BERTScore | SentAlign-COMET |
| --- | --- | --- | --- | --- |
| German | 4/4 | 4/4 | 4/4 | 4/4 |
| English | 4/4 | 4/4 | 4/4 | 4/4 |
| Spanish | 4/4 | 4/4 | 2/4 | 2/4 |
| French | 4/4 | 3/4 | 4/4 | 4/4 |
| Portuguese | 3/4 | 3/4 | 4/4 | 4/4 |

The Spanish SentAlign deficit comes entirely from case 08, not from both Spanish cases. French and Portuguese term-recall failures are deletions in cases 04 and 05. The whole-document Portuguese failure is deletion in case 10. Two selected cases per language cannot support population-level language rankings.

## Failure Analysis

### Spanish: A Corrupted Candidate Receives A Better Alignment

Case 08 edits **Comunidad Económica Europea** in a German-to-Spanish candidate. Both new variants score higher than intact under both SentAlign metrics:

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| SentAlign-BERTScore | 0.751621 | **0.815063** | **0.814789** |
| SentAlign-COMET | 0.492967 | **0.517223** | **0.497376** |

No block is excluded in any variant. However, the second reference sentence, "La Comunidad Económica Europea podrá ser Parte Contratante en el Acuerdo mediante la firma del mismo.", has no candidate alignment in the intact version and receives zero. It becomes a matched block after either edit:

| Scorer | Intact block | Removed block | Wrong block |
| --- | --- | --- | --- |
| XLM-R-large BERTScore | omission: 0.000000 | matched: 0.935470 | matched: 0.934900 |
| COMET | omission: 0.000000 | matched: 0.734580 | matched: 0.534224 |

Other already-matched term-bearing blocks score lower after corruption. The newly scored match offsets those decreases. BERTScore changes from 11 to 12 matched blocks out of 14; COMET changes from 9 to 10 out of 16. This is an observed **end-to-end alignment/aggregation failure**, not evidence that either neural scorer independently prefers the incorrect entity in a fixed block. It also does not establish that alignment changes explain every score difference.

### Term Recall: Two Deletions Improve The Score

- Case 04, Portuguese to French, deletes **niveau calculé de consommation**: all-term recall increases from **0.799077 to 0.800626**.
- Case 05, German to Portuguese, deletes **maioria das partes**: all-term recall increases from **0.803373 to 0.806870**.

The reference-term query is unchanged. These are real non-monotonic responses of the registered all-term metric, not missing evaluations. They demonstrate that semantic token recall over the complete term query is not a literal or occurrence-level preservation check. The aggregate alone does not identify which token matches caused the increases; a causal token-level diagnosis would require inspecting those traces separately.

### Whole-Document F1: One Deletion Improves The Score

Case 10, German to Portuguese, deletes **Secretário-geral do Conselho da Europa**. Whole-document F1 increases slightly, from **0.968114 to 0.968819**. Its global similarity does not guarantee a penalty for every important omission. This metric passes every wrong-replacement comparison but is still unsuitable as a stand-alone terminology verifier.

### Large Drops Can Include Gap Effects

In English case 07, deleting **European Economic Community** changes both SentAlign pipelines from 11 matched blocks and no gaps to 11 matched blocks plus one zero-valued addition, across 12 blocks. BERTScore drops from **0.971434 to 0.884543**, while COMET drops from **0.889697 to 0.783371**. Those changes include an additional gap penalty and a changed denominator, so their size is not a pure measure of term sensitivity.

## Coverage And Validation

- All 60 SentAlign aggregate scores were independently reconstructed as the mean of retained block scores and agreed within absolute tolerance 0.00000001.
- **Zero over-budget scoring-block exclusions** across both SentAlign metrics and all 30 variants. Some term-bearing reference spans nevertheless receive zero because they are gaps or source-unmatched, as case 08 illustrates.
- Alignment index/state structures change in **cases 07, 08 and 10** for both SentAlign metrics. They remain unchanged across conditions in the other seven cases.
- Maximum observed BGE-M3 input lengths including special tokens: candidate **760**, reference **807**, term query **57**, all below 8192. Long-context document P/R/F1 were reconstructed and checked against production by the runner for every condition.
- Frozen manifest/source checks were enforced by the runner. Complete scored texts, edits, selected terms, token counts, model revisions and alignment blocks are saved in the raw evidence linked below.

## Runtime

These numbers are sums of saved per-condition stage timings, not isolated model benchmarks or total process wall time. They exclude some startup overhead. The COMET stage also constructs the SentAlign embedding cache; the later SentAlign-BERTScore stage reuses it. The long-context diagnostic stage computes both metrics plus token traces and reconstruction checks.

| Measured stage, 30 conditions | Seconds | Minutes |
| --- | --- | --- |
| Shared BGE-M3 long-context diagnostics | 134.11 | 2.24 |
| SentAlign-COMET, including alignment work | 2499.16 | 41.65 |
| SentAlign-BERTScore, with warmed alignment cache | 166.24 | 2.77 |

Do not interpret this as a fair COMET-versus-BERTScore throughput comparison. It describes the cost of this particular execution order on CPU, not hardware-independent speed or per-metric latency.

## All Case Scores

Values below are rounded to six decimal places; preference counts use unrounded values. Within each case, the source and reference remain unchanged. The astronomy replacements differ from the earlier one-case "water contamination" experiment, which remains preserved separately.

### Case 01: Portuguese To German

Term: **Verordnung (EG) Nr. 1035/97**. Wrong replacement: **Mondfinsternis**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.944299 | 0.941022 | 0.937371 |
| All-term BGE-M3 recall | 0.785041 | 0.762561 | 0.752882 |
| SentAlign-BERTScore | 0.942275 | 0.935743 | 0.934836 |
| SentAlign-COMET | 0.721036 | 0.701864 | 0.694345 |

### Case 02: Spanish To English

Term: **ozone depletion**. Wrong replacement: **lunar eclipse**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.984536 | 0.983171 | 0.980532 |
| All-term BGE-M3 recall | 0.808525 | 0.803570 | 0.796782 |
| SentAlign-BERTScore | 0.757013 | 0.756404 | 0.756549 |
| SentAlign-COMET | 0.650510 | 0.647538 | 0.647745 |

### Case 03: German To Spanish

Term: **sustancias que agotan la capa de ozono**. Wrong replacement: **eclipse lunar**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.958661 | 0.946231 | 0.930206 |
| All-term BGE-M3 recall | 0.838863 | 0.826265 | 0.813246 |
| SentAlign-BERTScore | 0.902678 | 0.899332 | 0.899401 |
| SentAlign-COMET | 0.747013 | 0.723734 | 0.730918 |

### Case 04: Portuguese To French

Term: **niveau calculé de consommation**. Wrong replacement: **eclipse lunaire**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.951957 | 0.950473 | 0.949308 |
| All-term BGE-M3 recall | 0.799077 | 0.800626 | 0.796984 |
| SentAlign-BERTScore | 0.638145 | 0.637435 | 0.636945 |
| SentAlign-COMET | 0.573523 | 0.568755 | 0.560547 |

### Case 05: German To Portuguese

Term: **maioria das partes**. Wrong replacement: **eclipse lunar**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.957831 | 0.953500 | 0.955990 |
| All-term BGE-M3 recall | 0.803373 | 0.806870 | 0.802819 |
| SentAlign-BERTScore | 0.934528 | 0.934268 | 0.934070 |
| SentAlign-COMET | 0.668877 | 0.666656 | 0.661183 |

### Case 06: Portuguese To German

Term: **Europäische Wirtschaftsgemeinschaft**. Wrong replacement: **Mondfinsternis**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.965683 | 0.959250 | 0.948546 |
| All-term BGE-M3 recall | 0.721450 | 0.680907 | 0.679378 |
| SentAlign-BERTScore | 0.881059 | 0.876723 | 0.875234 |
| SentAlign-COMET | 0.734834 | 0.705884 | 0.671563 |

### Case 07: Portuguese To English

Term: **European Economic Community**. Wrong replacement: **lunar eclipse**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.979044 | 0.976014 | 0.960283 |
| All-term BGE-M3 recall | 0.798476 | 0.786585 | 0.781803 |
| SentAlign-BERTScore | 0.971434 | 0.884543 | 0.963386 |
| SentAlign-COMET | 0.889697 | 0.783371 | 0.821980 |

### Case 08: German To Spanish

Term: **Comunidad Económica Europea**. Wrong replacement: **eclipse lunar**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.975015 | 0.972671 | 0.952585 |
| All-term BGE-M3 recall | 0.792927 | 0.782863 | 0.769424 |
| SentAlign-BERTScore | 0.751621 | 0.815063 | 0.814789 |
| SentAlign-COMET | 0.492967 | 0.517223 | 0.497376 |

### Case 09: English To French

Term: **Communauté économique européenne**. Wrong replacement: **eclipse lunaire**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.971633 | 0.962901 | 0.951572 |
| All-term BGE-M3 recall | 0.799857 | 0.780551 | 0.770661 |
| SentAlign-BERTScore | 0.970889 | 0.961257 | 0.961444 |
| SentAlign-COMET | 0.617074 | 0.596809 | 0.583753 |

### Case 10: German To Portuguese

Term: **Secretário-geral do Conselho da Europa**. Wrong replacement: **eclipse lunar**.

| Metric | Kept | Removed | Wrong |
| --- | --- | --- | --- |
| Whole-document BGE-M3 F1 | 0.968114 | 0.968819 | 0.960577 |
| All-term BGE-M3 recall | 0.778382 | 0.772709 | 0.770802 |
| SentAlign-BERTScore | 0.635078 | 0.613929 | 0.632199 |
| SentAlign-COMET | 0.590516 | 0.554886 | 0.563849 |

## Limits And Next Validation

This is a purposive terminology-edit diagnostic, not evaluation of overall translation quality, chemical entity accuracy or ranking across translation models. The manifest contains ten distinct source-text strings, but related document chunks, repeated concepts and direction-specific versions are not necessarily independent. Most second-round terms concern European institutions, so this is not broad chemistry-domain coverage.

There are no valid-synonym or harmless-edit controls, no independent human severity judgements and only two cases per target language. We therefore cannot establish specificity, calibrated thresholds, statistical superiority or general language performance. A stronger follow-up should include many independent documents, human-reviewed omissions/substitutions and acceptable paraphrases, length-matched controls, and a fixed-alignment analysis alongside the current end-to-end SentAlign pipeline.

## Raw Evidence And Reproduction

This is a documentation-only publication. All 120 case scores and the analysis are included above. The frozen manifest, token traces, raw score files, block audits, machine-readable averages and runner-generated comparison are retained locally under `reports/multilingual_metric_ablation_10/`; they are not included in this documentation commit. Earlier one-case reports also remain preserved locally.

The following command is for local reproduction with the research runner, which is not included in this documentation-only commit. A repository clone containing only the published Markdown should use the tracked [metric usage guide](document-metrics-quickstart.md) and [four-metric preset](../config/evaluation/document_metrics.toml) rather than assume the research runner or raw artifacts are present.

```powershell
uv run --no-sync python scripts/run_multilingual_metric_ablation.py
```

Reruns reuse the completed metric files and verify the frozen input/preset checksums. Use a new output directory for a changed experiment; do not overwrite this snapshot.

Cached revisions: BGE-M3 `5617a9f61b028005a4858fdac845db406aefb181`; XLM-R-large `c23d21b0620b635a76227c604d44e43a9f0ee389`; wmt22-comet-da `2760a223ac957f30acfb18c8aa649b01cf1d75f2`. Versions: Torch 2.13.0, Transformers 4.57.6, bert-score 0.3.13, unbabel-comet 2.2.7, SentAlign 2.0.0, Stanza 1.14.0.