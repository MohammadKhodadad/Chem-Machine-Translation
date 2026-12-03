# SentAlign Manual Alignment Review: 41 Pairs, All 11 Available Language Directions

Historical review. For current setup and usage, see the
[evaluation guide](../../evaluation-metrics.md).

Forty-one actual source-reference alignment links from the saved SentAlign run, plus a separately labeled manual regrouping for sample 04. No alignment model was rerun and none of the original paired texts was corrected or shortened. The separate Copilot reviews below add English meaning paraphrases, not new benchmark translations.

Source report: [reports/real_document_metrics/sentalign_three_per_language_20261124.json](../../../reports/real_document_metrics/sentalign_three_per_language_20261124.json)
Report SHA-256: `570ec45b3aa459ea8bb95f92f9678a0a1303a636eeafcf79f486daae0cf6c22c`

## Available Language-Pair Coverage

Here, "all pairs" means all **11 language directions available in the saved run**, not every possible combination of the eight languages. The report has 24 cases and 152 nonempty two-sided links across 21 cases. Cases `de-2` (en-de), `es-2` (en-es), and `es-3` (en-es) have no paired links; they cannot supply a source-target example and remain explicit coverage gaps. Empty-sided links are not scored as translation-equivalent pairs in this document.

Samples 20-41 add two previously unreviewed links per available direction, prioritizing cases not represented in samples 01-19. All 21 cases with paired links are now represented. This is still a selection of saved links, not an exhaustive review of all 152 links or an alignment-success estimate. A direction's example count must not hide a case with no matches.

| Direction | Reviewed pairs | Represented cases | Cases without any paired links |
| --- | --- | --- | --- |
| en-de | 3 | de-1, de-3 | de-2 |
| de-en | 3 | en-1, en-2, en-3 | - |
| en-es | 3 | es-1 | es-2, es-3 |
| en-fr | 5 | fr-1, fr-2 | - |
| de-fr | 4 | fr-3 | - |
| fr-ja | 7 | ja-1, ja-2 | - |
| en-ja | 5 | ja-3 | - |
| fr-pt | 3 | pt-1 | - |
| de-pt | 2 | pt-2, pt-3 | - |
| en-ru | 3 | ru-1, ru-2, ru-3 | - |
| en-zh | 3 | zh-1, zh-2, zh-3 | - |

## How To Read These Samples

Each sample contains the original source piece and the target-language reference piece that SentAlign paired with it. These are raw reference-to-source links, shown in source-to-target order, not candidate/reference self-matches or the later three-field COMET blocks. A 2:1 or 1:2 link is an actual many-to-one or one-to-many alignment. Separate fenced blocks preserve individual sentence boundaries.

Selection is score-blind: first available case with paired links per direction, one direction per target language first, then additional merged-link directions. Within each chosen case, use the first merged link if available, otherwise the first paired link. Model scores are omitted; the subjective Copilot ratings requested for this review are reported separately below. This is a targeted inspection set, not a random accuracy estimate. Empty-sided links are not included; original numbering can therefore contain gaps.

That selection rule describes the original ten samples. Supplemental samples 11-13 add one Japanese-target pair from each saved Japanese case: a short invention statement, a suspicious formula-definition link, and a quantitative definition. Samples 14-16 add three French-target links, and samples 17-19 add three Japanese-target links. Samples 20-41 add two links per available direction, including the previously absent de-pt direction. These supplements intentionally include different outcomes, are not randomly selected, and reuse cases already in the report. There are now nine French-target and twelve Japanese-target examples. The manual 7:1 proposal under sample 04 is not an additional observed SentAlign link.

Translate each side independently into your review language, then compare meaning, missing or extra content, names, quantities and sentence boundaries. Leave the original texts unchanged. All human review fields remain blank; separate Copilot assessments appear below each sample.

| Sample | Direction | Source:target sentence count | Case |
| --- | --- | --- | --- |
| 01 | en-de | 1:1 | de-1 |
| 02 | de-en | 4:1 | en-1 |
| 03 | en-es | 2:1 | es-1 |
| 04 | en-fr | 2:1 | fr-1 |
| 05 | fr-ja | 1:1 | ja-1 |
| 06 | fr-pt | 1:1 | pt-1 |
| 07 | en-ru | 1:2 | ru-1 |
| 08 | en-zh | 1:1 | zh-1 |
| 09 | de-fr | 2:1 | fr-3 |
| 10 | en-ja | 3:1 | ja-3 |
| 11 | fr-ja | 1:1 | ja-2 |
| 12 | fr-ja | 1:1 | ja-1 |
| 13 | en-ja | 1:1 | ja-3 |
| 14 | en-fr | 1:1 | fr-1 |
| 15 | en-fr | 1:1 | fr-2 |
| 16 | de-fr | 1:1 | fr-3 |
| 17 | fr-ja | 1:1 | ja-1 |
| 18 | fr-ja | 1:1 | ja-1 |
| 19 | en-ja | 1:1 | ja-3 |
| 20 | en-de | 1:1 | de-3 |
| 21 | en-de | 1:1 | de-1 |
| 22 | de-en | 1:2 | en-2 |
| 23 | de-en | 1:2 | en-3 |
| 24 | en-es | 1:1 | es-1 |
| 25 | en-es | 1:1 | es-1 |
| 26 | en-fr | 1:1 | fr-2 |
| 27 | en-fr | 1:1 | fr-1 |
| 28 | de-fr | 1:1 | fr-3 |
| 29 | de-fr | 1:1 | fr-3 |
| 30 | fr-ja | 1:1 | ja-1 |
| 31 | fr-ja | 1:1 | ja-1 |
| 32 | en-ja | 1:1 | ja-3 |
| 33 | en-ja | 1:1 | ja-3 |
| 34 | fr-pt | 1:1 | pt-1 |
| 35 | fr-pt | 1:1 | pt-1 |
| 36 | de-pt | 1:1 | pt-2 |
| 37 | de-pt | 1:1 | pt-3 |
| 38 | en-ru | 1:1 | ru-2 |
| 39 | en-ru | 1:1 | ru-3 |
| 40 | en-zh | 1:1 | zh-2 |
| 41 | en-zh | 1:1 | zh-3 |

## Scored Review Report (All 41 Selected Saved Pairs)

Reviewer: GitHub Copilot, 2026-12-02. These **subjective 0-10 semantic-correspondence ratings** judge the displayed source/target spans, including coverage, entities, conditions, numbers and formula references. They are not COMET scores, probabilities, independent human labels, or a certification of scientific/legal accuracy. They can flag a translation/extraction omission even when the correct passage was paired; the issue note distinguishes that from an alignment error.

Rubric: **10** = fully corresponding meaning in the inspected span; **9** = corresponding meaning with minor wording/extraction artifacts; **8** = mostly equivalent with a limited terminology/wording concern; **6-7** = identifiable passage with a substantive local omission, ambiguity or contamination; **4-5** = substantial coverage mismatch; **1-3** = different propositions/clauses despite possible shared subject matter; **0** = no meaningful correspondence. These are ordinal review judgments, not finely calibrated measurements. Short fragments and their scores do not establish whole-document correctness.

For this report, **bad / needs attention means score <= 7**. This is an inspection threshold, not a validated acceptance gate. Every such row has one specific issue note. Read originals before this table when conducting a blind human review.

| Sample | Direction | Score / 10 | Assessment | Note for bad / needs-attention pairs |
| --- | --- | --- | --- | --- |
| 01 | en-de | 9 | Aligned fragment | - |
| 02 | de-en | 9 | Correct merge | - |
| 03 | en-es | 8 | Mostly equivalent | - |
| 04 | en-fr | 4 | Substantial under-grouping | French includes c, angles, space group, temperature and Table 6, but the paired English stops after a/b. |
| 05 | fr-ja | 10 | Aligned | - |
| 06 | fr-pt | 9 | Aligned composite span | - |
| 07 | en-ru | 7 | Metadata contamination | The Russian pair attaches the incomplete claim-count fragment "3 н." to the technical effect; "scale" versus carbon deposits also needs checking. |
| 08 | en-zh | 10 | Aligned | - |
| 09 | de-fr | 7 | Technical-text ambiguity | French duplicates a spacer phrase and retains German "bis", leaving the attachment wording insufficiently reliable. |
| 10 | en-ja | 5 | Substantial under-grouping | Japanese includes the STEM-EDS procedure and numerical conditions from English segment 4, absent from the paired English 1-3. |
| 11 | fr-ja | 10 | Aligned | - |
| 12 | fr-ja | 2 | Wrong clause | French defines compound B using formula (1), whereas Japanese defines X as a divalent group using formula (2). |
| 13 | en-ja | 10 | Aligned quantitative definition | - |
| 14 | en-fr | 7 | Local translation/extraction omission | French omits the explicit 1:1 L-proline ratio for the final hemihydrate form, although it preserves that form's label. |
| 15 | en-fr | 9 | Aligned | - |
| 16 | de-fr | 6 | Local scope omission | French names polymers but omits the source's oligomer alternative and leaves "bzw." untranslated. |
| 17 | fr-ja | 4 | Substantial target overhang | French defines only component A; Japanese also defines component B and Ar groups with substitution conditions. |
| 18 | fr-ja | 9 | Aligned formula-variable definition | - |
| 19 | en-ja | 10 | Aligned quantitative definition | - |
| 20 | en-de | 6 | Chemical-name corruption | German loses a piperazinyl unit in a later fluorophenyl/indole entry and contains malformed names/brackets. |
| 21 | en-de | 9 | Aligned numerical condition | - |
| 22 | de-en | 9 | Correct numbering merge | - |
| 23 | de-en | 9 | Correct definition merge | - |
| 24 | en-es | 9 | Aligned title statement | - |
| 25 | en-es | 8 | Mostly equivalent equipment description | - |
| 26 | en-fr | 7 | Additive/alternative ambiguity | English permits polymers as well as one or more compounds; French uses "ou", leaving combination scope less explicit. |
| 27 | en-fr | 9 | Aligned purity condition | - |
| 28 | de-fr | 5 | Chemical-formula mismatch | French copolymer formulas contain SCO2X where German has SO2X, introducing an extra C. |
| 29 | de-fr | 9 | Aligned copolymer statement | - |
| 30 | fr-ja | 9 | Aligned component list | - |
| 31 | fr-ja | 9 | Aligned formula-variable definition | - |
| 32 | en-ja | 10 | Aligned mean-interval definition | - |
| 33 | en-ja | 10 | Aligned half-value definition | - |
| 34 | fr-pt | 9 | Aligned legal recital | - |
| 35 | fr-pt | 9 | Aligned legal recital | - |
| 36 | de-pt | 9 | Aligned PCB definition | - |
| 37 | de-pt | 8 | Mostly equivalent disease-free criterion | - |
| 38 | en-ru | 9 | Aligned invention field | - |
| 39 | en-ru | 9 | Aligned invention entities | - |
| 40 | en-zh | 8 | Mostly corresponding chemical enumeration | - |
| 41 | en-zh | 2 | Different pharmaceutical proposition | English lists laquinimod-composition constituents; Chinese specifies sodium-crystal particle sizes, densities and impurity limits. |

Twelve of these 41 selected pairs need attention under this rubric; twenty-nine score above the inspection threshold. This is not an estimated failure rate: cases/documents repeat and the supplements deliberately include suspicious links. Ratings 8-10 still carry the limitations and terminology caveats in their detailed reviews. No average or language ranking is inferred from these dependent, targeted examples. The three no-pair cases above are not counted as successful alignments or hidden inside these 41 scored links.

### Separate Manual-Regrouping Assessment

| Proposal | Direction | Score / 10 | Assessment | Remaining note |
| --- | --- | --- | --- | --- |
| 04-P: English 11-17 -> French 8 | en-fr | 9 | Substantially equivalent after manual regrouping | Alpha/gamma values are unavailable in the extraction, and the temperature wording differs slightly. |

Proposal 04-P is not saved SentAlign output and is excluded from the 41-pair counts. It does not replace the original sample 04's score of 4. The added English restores the major missing content, but no realignment was run.

## Copilot Review Summary (Original Ten)

Reviewer: GitHub Copilot (AI-assisted linguistic inspection), 2026-12-02. These are my assessments of all ten displayed pairs, not independent human labels, certified translations, or COMET-score judgments. The English renderings summarize meaning rather than reproduce every word. Confidence refers to the alignment assessment, not patent/legal accuracy. Review the original text independently before reading the assessment if you want to limit anchoring bias.

| Sample | Assessment | Main observation | Confidence |
| --- | --- | --- | --- |
| 01 | Aligned fragment | Same stencil/screen distinction and no-cavities result; both sides start mid-sentence. | High |
| 02 | Aligned | Correct 4:1 grouping repairs false splits inside dates and a decision number. | High |
| 03 | Mostly aligned; wording caveat | Same two water-treatment applications; Spanish adds introductory framing and English uses a debatable water-category term. | High on alignment |
| 04 | Partial overlap; boundary mismatch | French covers the full crystal-parameter passage; the English pair stops after parameters a and b. | High |
| 05 | Aligned | Same liquid-crystal agent, film, display element, low pretilt and AC-afterimage suppression. | High |
| 06 | Aligned | Same EEA decision, legal basis, dates, annex and amendment reference. | High |
| 07 | Mostly aligned; metadata attached | Technical effect matches, but the Russian pair also includes an incomplete claim-count fragment. | High |
| 08 | Aligned | Same liquid-crystal entities, conditions and relationships. | High |
| 09 | Mostly aligned; technical wording caveat | Same polymer/formula passage, with a duplicated French spacer phrase and untranslated German wording. | Medium on detailed chemistry |
| 10 | Partial overlap; boundary mismatch | Japanese includes the STEM-EDS distribution procedure, absent from the three paired English segments. | High |

Five pairs are aligned, three are mostly aligned with stated caveats, and two have substantial span-coverage mismatches. None appears to pair unrelated topics, but topical similarity alone is not sufficient. This selected set is not a random accuracy sample; these counts are not a production alignment-success rate. In particular, six samples are merged links, and samples 02 and 06 reuse the same underlying EEA decision in different language directions, so the ten judgments are not independent.

The main operational finding is a distinction between successful merging (sample 02) and under-grouping (samples 04 and 10). Their counterparts exist in neighboring original English segments, so the extra target content should not be called a hallucination merely because it lies outside the exported pair. These judgments concern raw two-way SentAlign links, not a fresh review of every later three-field COMET block or every unmatched sentence in each document.

### Supplemental Japanese Findings

| Sample | Assessment | Main observation | Confidence |
| --- | --- | --- | --- |
| 11 | Aligned | Same motor-neuron-degeneration inhibitor statement. | High |
| 12 | Wrong clause | French defines component B; Japanese defines X in formula (2). | High |
| 13 | Aligned | Same a3 half-value-width calculation, exclusions and interval width. | High on alignment |

The wrong-clause example shows why matching technical subject matter or a shared patent is insufficient. Japanese links in this small inspection set include clean matches, an under-grouped passage (sample 10), and a genuinely mismatched definition (sample 12). The two new aligned examples do not cancel the identified errors, and these selected counts should not be converted into a success-rate estimate.

## Sample 01: English -> German

- Dataset: `google_patents`; case: `de-1`.
- Document: `WO-2021259536-A3`; source ID: `within-document:abstract:en-de:WO-2021259536-A3`.
- Manifest line: 1801; raw source-alignment link: 3 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (English)

Sentence 2:

~~~~text
are applied, in contrast to screen printing, with a stencil without a supporting screen so that there are no functionally detectable cavities in the connecting layer (26).
~~~~


### Target Text (German)

Sentence 2:

~~~~text
im Gegensatz zum Siebdruck, mit einer Schablone ohne tragendes Sieb aufgetragen werden, sodass keine funktional feststellbaren Hohlräume in der Verbindungsschicht (26) vorhanden sind.
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned fragment**. Confidence: high.
- Source meaning: the material is applied with a stencil that has no supporting screen, unlike screen printing, so that connecting layer (26) has no functionally detectable cavities.
- Target meaning: the same contrast with screen printing, unsupported-stencil application, and absence of functionally detectable cavities in connecting layer (26).
- Checks: the negation, layer number 26, application method, and causal relationship agree. German "feststellbaren" is a reasonable equivalent of "detectable" here. No substantive unmatched addition is apparent.
- Boundary: both pieces start in the middle of a sentence and omit the shared subject/material. This is a plausible correspondence between fragments, not a self-contained sentence pair. Inspect the preceding pieces if evaluating the complete manufacturing claim.

## Sample 02: German -> English

- Dataset: `jrc_articles`; case: `en-1`.
- Document: `jrc22004D0121`; source ID: `de-en:jrc22004D0121:chunk-0827`.
- Manifest line: 62; raw source-alignment link: 1 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (German)

Sentence 1:

~~~~text
Beschluss des Gemeinsamen EWR-Ausschusses vom 24.
~~~~

Sentence 2:

~~~~text
September 2004 zur Änderung des Anhangs I (Veterinärwesen und Pflanzenschutz) des EWR-Abkommens DER GEMEINSAME EWR-AUSSCHUSS — gestützt auf das Abkommen über den Europäischen Wirtschaftsraum, geändert durch das Anpassungsprotokoll zum Abkommen über den Europäischen Wirtschaftsraum, im Folgenden "Abkommen" genannt, insbesondere auf Artikel 98, (1) Anhang I des Abkommens wurde durch den Beschluss des Gemeinsamen EWR-Ausschusses Nr.
~~~~

Sentence 3:

~~~~text
68/2004 vom 4.
~~~~

Sentence 4:

~~~~text
Mai 2004 [1] geändert. (
~~~~


### Target Text (English)

Sentence 1:

~~~~text
Decision of the EEA Joint Committee of 24 September 2004 amending Annex I (Veterinary and phytosanitary matters) to the EEA Agreement THE EEA JOINT COMMITTEE, Having regard to the Agreement on the European Economic Area, as amended by the Protocol adjusting the Agreement on the European Economic Area, hereinafter referred to as "the Agreement", and in particular Article 98 thereof, (1) Annex I to the Agreement was amended by Decision of the EEA Joint Committee No 68/2004 of 4 May 2004 [1]. (
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned**; the many-to-one merge is appropriate. Confidence: high.
- Source meaning: the EEA Joint Committee's decision of 24 September 2004 amends Annex I on veterinary and phytosanitary matters, invokes the adapted EEA Agreement and Article 98, and notes the earlier amendment by Decision 68/2004 of 4 May 2004 [1].
- Target meaning: the same decision heading, legal basis, defined agreement, and earlier-amendment recital.
- Checks: 24 September 2004, Annex I, Article 98, Decision 68/2004, 4 May 2004, and citation [1] all agree. I do not see a substantive omission or addition in this span.
- Boundary: the German splitter incorrectly treats the dots after "24.", "Nr.", and "4." as boundaries. Combining all four German segments restores the continuous passage corresponding to the English segment. The trailing opening parenthesis is a shared extraction fragment, not evidence of a wrong match.

## Sample 03: English -> Spanish

- Dataset: `google_patents`; case: `es-1`.
- Document: `WO-2012163308-A2`; source ID: `within-document:abstract:en-es:WO-2012163308-A2`.
- Manifest line: 2660; raw source-alignment link: 2 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (English)

Sentence 2:

~~~~text
The invention is an integral, multi-functional plant that is suitable for treating two types of water, i.e.
~~~~

Sentence 3:

~~~~text
industrial wastewater, particularly water from the oil sector such as, inter alia, production water and peripheral water channeled from locations and platforms, as well as for treating water intended for human use in any region and for making same drinkable.
~~~~


### Target Text (Spanish)

Sentence 2:

~~~~text
Como su nombre del invento lo expresa todo, en su novedad es integral y multifuncional porque esta planta es apta para tratar dos tipos de agua como son las aguas residuales industriales, en especial las del sector petrolero como son aguas de producción, aguas perimetrales canalizadas de locaciones y plataformas entre otras, también sirve para tratar y potabilizar agua para consumo humano en cualquier región.
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Mostly aligned, with wording differences**. Confidence: high on correspondence, moderate on exact domain terminology.
- Source meaning: an integrated multifunctional plant treats industrial wastewater, especially oil-sector production and peripheral waters from sites/platforms, and water intended for human use, including making it drinkable.
- Target meaning: the plant is integrated and multifunctional, treats industrial wastewater including oil-sector production and peripheral waters from sites/platforms, and treats and makes water potable for human consumption in any region.
- Checks: both water-treatment applications and the oil-sector examples correspond. Spanish adds rhetorical framing roughly meaning "as its name expresses" and "in its novelty"; that framing is absent from the displayed English but does not indicate a different passage. English "human use" is slightly broader than Spanish "human consumption".
- Terminology: "aguas perimetrales" is rendered literally as "peripheral water"; an environmental/water-treatment reviewer should check whether a more specific drainage/runoff term is intended. I would not infer the correct technical term from this excerpt alone.
- Boundary: merging the two English segments is correct; the split after "i.e." interrupts one continuous explanation.

## Sample 04: English -> French

- Dataset: `google_patents`; case: `fr-1`.
- Document: `CA-2924318-C`; source ID: `within-document:abstract:en-fr:CA-2924318-C`.
- Manifest line: 3340; raw source-alignment link: 12 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (English)

Sentence 11:

~~~~text
The crystalline structure EtOH (form SA-1) having the formula lc: characterized by one or more of the unit cell parameters substantially equal to the following: Cell dimensions: a = 11.519(1) .ANG.
~~~~

Sentence 12:

~~~~text
b = 4.799(1) .ANG.
~~~~


### Target Text (French)

Sentence 8:

~~~~text
La structure cristalline EtOH (forme SA-1) avec pour formule lc: caractérisée par au moins un des paramètres dune cellule unitaire étant essentiellement égal à : dimensions cellulaires : a = 11,519(1) angströms, b = 4,799(1) angströms c = 22,648(1) angströms, alpha = degrés, bêta = 94,58(1) degrés, gamma = degrés; groupe despace = P2 1 molécules/unité asymétrique 1, où la température de ladite structure cristalline est à -50 degrés Celsius et qui est caractérisée par des coordonnées atomiques fractionnaires essentiellement telles quelles sont énumérées dans le tableau 6.
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Partial overlap; materially incomplete source span**. Confidence: high.
- Source meaning: EtOH crystal form SA-1, formula "lc" as extracted, is characterized by unit-cell parameters including a = 11.519(1) angstroms and b = 4.799(1) angstroms.
- Target meaning: it includes those same identifiers and a/b values, but continues with c = 22.648(1), beta = 94.58(1) degrees, alpha/gamma placeholders, space group P2 1, one molecule per asymmetric unit, -50 degrees Celsius, and fractional atomic coordinates in Table 6.
- Checks: the shared form and a/b values agree; decimal commas versus points are not a discrepancy. The extra parameters and conditions mean the exported source and target do not cover the same amount of content. Missing alpha/gamma numeric values also look like extraction issues, not something to silently repair.
- Context verification: original English source segments **13-17** contain the additional c parameter, angle material, space group, asymmetric-unit count, -50 degrees condition, and Table 6 statement. They were not included in this raw link, which contains only source segments 11-12.
- Recommendation: inspect or regroup English segments 11-17 against French segment 8, after checking adjacent links for reuse. Do not label the French continuation a hallucination: its counterpart is present nearby in the source document. The observed 2:1 grouping is insufficient for this passage.

### Fuller English Pair (Manual Proposal, Not Saved SentAlign Output)

**Better semantic pairing: English sentences 11-17 -> French sentence 8 (7:1).** Keep English sentences 11-12 and French sentence 8 exactly as displayed above, and append the following five original English segments to the source side. This preserves the extracted text instead of silently reconstructing a polished sentence.

Sentence 13:

~~~~text
c = 22.648(1).ANG.
~~~~

Sentence 14:

~~~~text
.alpha.
~~~~

Sentence 15:

~~~~text
= - degrees .beta.
~~~~

Sentence 16:

~~~~text
= 94.58(1) degrees .gamma.
~~~~

Sentence 17:

~~~~text
= - degrees Space group = P2 1 Molecules/asymmetric unit 1 wherein measurement of said crystalline structure is at -50°C and which is characterized by fractional atomic coordinates substantially as listed in Table 6.
~~~~

- Saved-link check: raw link 12 pairs English 11-12 with French 8. Raw links 13-17 each leave one of English 13-17 unmatched, with no French sentence attached. The next paired link, 18, is English 18 -> French 9. Thus the proposed English continuation is not already paired to another French span in these raw links.
- Updated assessment of the **proposal**: substantially aligned in content, with high confidence. It restores c = 22.648(1), beta = 94.58(1), space group P2 1, one molecule per asymmetric unit, the -50 degrees Celsius condition and Table 6. These are the substantive items absent from the original 2:1 pair.
- Remaining caveats: the alpha/gamma values are unavailable in these extracted spans; French loses apostrophes in words such as "dune" and "despace"; and the English measurement-temperature wording becomes the crystal's temperature in French. This is a better content match, not a certification of crystallographic accuracy or perfect translation.
- Interpretation: this confirms an alignment/grouping failure in the saved output, rather than unsupported French additions. Seven English splitter segments are needed here, exceeding the run's four-segment concatenation setting. This is consistent with the bad pairing but does not prove that raising that setting alone would fix it; no realignment or parameter-change experiment was run.

## Sample 05: French -> Japanese

- Dataset: `google_patents`; case: `ja-1`.
- Document: `WO-2025205807-A1`; source ID: `within-document:abstract:fr-ja:WO-2025205807-A1`.
- Manifest line: 8447; raw source-alignment link: 1 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (French)

Sentence 1:

~~~~text
L'invention concerne un agent d'alignement de cristaux liquides capable d'obtenir un film d'alignement de cristaux liquides avec lequel un angle de pré-inclinaison faible est obtenu et une image rémanente CA est supprimée, un film d'alignement de cristaux liquides obtenu à partir de l'agent d'alignement de cristaux liquides, et un élément d'affichage à cristaux liquides utilisant le film d'alignement de cristaux liquides.
~~~~


### Target Text (Japanese)

Sentence 1:

~~~~text
低いプレチルト角が得られ、且つ、ＡＣ残像を抑制できる液晶配向膜が得られる液晶配向剤、該液晶配向剤から得られる液晶配向膜、及び該液晶配向膜を用いた液晶表示素子を提供する。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned**. Confidence: high.
- Source meaning: a liquid-crystal alignment agent produces a film with a low pretilt angle and suppressed AC afterimage; the invention also includes the film obtained from that agent and a display element using the film.
- Target meaning: provides the same alignment agent, a film obtained from it, and a liquid-crystal display element using the film; the film achieves a low pretilt angle and suppresses AC afterimage.
- Checks: all three entities, their dependency relationships, low pretilt, and suppression of the AC afterimage are present on both sides. French "CA" and Japanese "AC" refer to alternating current here, rather than different effects.
- Boundary: the displayed 1:1 pair is semantically complete for this introductory invention statement. The French "concerns" versus Japanese "provides" is normal patent phrasing, not a change of topic or an apparent omission.

## Sample 06: French -> Portuguese

- Dataset: `jrc_articles`; case: `pt-1`.
- Document: `jrc22004D0121`; source ID: `fr-pt:jrc22004D0121:chunk-0964`.
- Manifest line: 3812; raw source-alignment link: 1 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (French)

Sentence 1:

~~~~text
Décision du Comité mixte de l'EEE du 24 septembre 2004 modifiant l'annexe I (Questions vétérinaires et phytosanitaires) de l'accord EEE LE COMITÉ MIXTE DE L'EEE, vu l'accord sur l'Espace économique européen, modifié par le protocole portant adaptation de cet accord, ci-après dénommé "l'accord", et notamment son article 98, considérant ce qui suit: (1) L'annexe I de l'accord a été modifiée par la décision du Comité mixte de l'EEE no 68/2004 du 4 mai 2004 [1]. (
~~~~


### Target Text (Portuguese)

Sentence 1:

~~~~text
Decisão do Comité Misto do EEE de 24 de Setembro de 2004 que altera o anexo I (Questões veterinárias e fitossanitárias) do Acordo EEE O COMITÉ MISTO DO EEE, Tendo em conta o Acordo sobre o Espaço Económico Europeu, tal como alterado pelo protocolo que adapta o Acordo sobre o Espaço Económico Europeu, a seguir designado "o acordo", nomeadamente o artigo 98.o, Considerando o seguinte: (1) O anexo I do acordo foi alterado pela Decisão do Comité Misto do EEE n.o 68/2004 de 4 de Maio de 2004 [1]. (
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned**. Confidence: high.
- Source meaning: the EEA Joint Committee decision of 24 September 2004 amends Annex I, concerns veterinary/phytosanitary matters, relies on the adapted EEA Agreement and Article 98, and cites Decision 68/2004 of 4 May 2004 [1].
- Target meaning: the same heading, agreement and legal basis, amendment subject, and earlier decision/citation.
- Checks: the dates, Annex I, Article 98, Decision 68/2004, and [1] are preserved. Portuguese legal formatting such as "98.o" and "n.o" corresponds to article/number notation, not changed numbers. The veterinary and phytosanitary subject is consistent.
- Boundary: the 1:1 span packages a heading, legal basis and first recital together on both sides. Both end with an orphan opening parenthesis, suggesting common extraction/chunking residue rather than a unilateral omission. This is the same underlying EEA decision as sample 02, so it is not an independent document-level validation case.

## Sample 07: English -> Russian

- Dataset: `google_patents`; case: `ru-1`.
- Document: `RU-2698683-C2`; source ID: `within-document:abstract:en-ru:RU-2698683-C2`.
- Manifest line: 5049; raw source-alignment link: 19 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (English)

Sentence 18:

~~~~text
EFFECT: technical result of group of inventions is to reduce or eliminate deposition of soot and scale on edges of holes, resulting in preventing clogging of media cells.
~~~~


### Target Text (Russian)

Sentence 17:

~~~~text
Техническим результатом группы изобретений является обеспечение возможности уменьшения или исключения осаждения сажи и нагара на кромках отверстий, в результате чего предотвращается забивание сот носителя.
~~~~

Sentence 18:

~~~~text
3 н.
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Mostly aligned, with extra patent metadata in the target span**. Confidence: high.
- Source meaning: the technical effect is reducing or eliminating soot/scale deposition at hole edges to prevent clogging of the carrier cells.
- Target meaning: the technical result is enabling reduction or elimination of soot and carbon deposits at hole edges, thereby preventing clogging of the carrier cells. The following fragment "3 н." is claim-count metadata, not part of that effect statement.
- Checks: the causal relationship, affected hole edges, reduction/elimination, and anti-clogging result agree. English "scale" is not an exact literal match for Russian "нагар" (carbon deposit); a catalyst-domain reviewer should check this terminology rather than assume identical deposit types.
- Context verification: the original Russian continues "3 н." with "и 8 з.п." and "ф-лы, 10 ил.", indicating three independent and eight dependent claims and ten illustrations. The adjacent English segment 19 says "11 cl, 10 dwg". The totals are compatible, but this raw pair attaches only the first Russian metadata fragment to the English effect statement.
- Recommendation: compare the technical-effect sentences separately, and inspect metadata as a separate span. The observed 1:2 link is not a clean two-sentence translation equivalence.

## Sample 08: English -> Chinese

- Dataset: `google_patents`; case: `zh-1`.
- Document: `TW-202602862-A`; source ID: `within-document:abstract:en-zh:TW-202602862-A`.
- Manifest line: 6150; raw source-alignment link: 1 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (English)

Sentence 1:

~~~~text
Provided are a liquid crystal alignment agent capable of obtaining a liquid crystal alignment film with which a low pretilt angle is obtained and AC afterimage is suppressed, a liquid crystal alignment film obtained from the liquid crystal alignment agent, and a liquid crystal display element using the liquid crystal alignment film.
~~~~


### Target Text (Chinese)

Sentence 1:

~~~~text
提供可得到能夠得到低預傾角，且能夠抑制AC殘像之液晶配向膜之液晶配向劑、由該液晶配向劑得到之液晶配向膜、及使用該液晶配向膜之液晶顯示元件。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned**. Confidence: high.
- Source meaning: provides an alignment agent that yields a low-pretilt-angle, AC-afterimage-suppressing liquid-crystal film, the film made from that agent, and a display element using that film.
- Target meaning: the same agent, obtainable film and display element, with the same low-pretilt and AC-afterimage-suppression properties and dependencies.
- Checks: "液晶配向劑", "液晶配向膜", and "液晶顯示元件" correspond respectively to the agent, film and display element. "低預傾角" and "抑制AC殘像" preserve the two required effects. I see no substantive missing entity, reversed condition, extra claim, or number discrepancy.
- Boundary: this displayed 1:1 statement is a good semantic match. Its subject matter overlaps sample 05; that overlap should not be treated as evidence of broad topical diversity.

## Sample 09: German -> French

- Dataset: `google_patents`; case: `fr-3`.
- Document: `WO-2008034399-A1`; source ID: `within-document:abstract:de-fr:WO-2008034399-A1`.
- Manifest line: 890; raw source-alignment link: 2 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (German)

Sentence 2:

~~~~text
Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> (Ar=beliebiger Arylrest, Ar<SUB>F</SUB>=beliebiger teilfluorierter Arylrest (Polymer- oder Oligomerwiederholungseinheit), m=4-1000, n=0,1m bis 4m, X=HaI, OH, OMe, NR<SUB>1</SUB>R<SUB>2</SUB>, OR<SUB>1</SUB> mit Me=beliebiges Metallkation oder Ammoniumkation, und wobei R<SUB>1</SUB> und/oder R<SUB>2</SUB> für Wasserstoff oder einen beliebigen Aryl- oder Alkylrest steht), wobei die Sulfonatgruppe entweder direkt am Aromaten oder über einen Alkyl- oder Perfluoralkylspacer an die aromatische Hauptkette angebunden ist, mit phosphonierten Polymeren oder Oligomeren Ar<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB> bzw. (
~~~~

Sentence 3:

~~~~text
Ar<SUB>F</SUB>)<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB>, wobei die Phosponatgruppe entweder direkt am Aromaten oder über einen Alkyl- oder Perfluoralkylspacer an die aromatische Hauptkette angebunden ist. (
~~~~


### Target Text (French)

Sentence 2:

~~~~text
Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> (Ar=reste aryle quelconque, Ar<SUB>F</SUB>=reste aryle partiellement fluoré quelconque (unité récurrente de polymère ou oligomère), m=4-1000, n=0,1m bis 4m, X=HaI, OH, OMe, NR<SUB>1</SUB>R<SUB>2</SUB>, OR<SUB>1</SUB> où Me=cation métallique quelconque ou cation d'ammonium, et R<SUB>1</SUB> et/ou R<SUB>2</SUB> représentent hydrogène ou un reste aryle ou alkyle quelconque), le groupe sulfonate étant directement lié à l'aromate ou lié à la chaîne principale aromatique par un espaceur alkyle ou perfluoalkyle, contenant des polymères ou oligomères phosphonés Ar<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB> ou (Ar<SUB>F</SUB>)<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n </SUB>par un espaceur alkyle ou perfluoralkyle, le groupe phosponate étant lié directement à l'aromate ou bien à la chaîne principale aromatique par l'intermédiaire d'un espaceur alkyle ou perfluoralkyle. (
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Mostly aligned at passage level, with technical-text defects requiring review**. Confidence: high on passage identity, medium on detailed chemical equivalence.
- Source meaning: a formula/definition passage for aryl and partially fluorinated aryl polymer/oligomer units, with m = 4-1000, n from 0.1m to 4m, listed X substituents and R groups, and sulfonate/phosphonate attachment directly to an aromatic backbone or through an alkyl/perfluoroalkyl spacer.
- Target meaning: broadly the same formulas, definitions, index ranges, substituent alternatives, and direct/spacer attachment relationships.
- Checks: the SO2X and POX2 formula families, m/n ranges, metal/ammonium cations, and R1/R2 alternatives are recognizable on both sides. The target leaves the German range word "bis" untranslated and contains an extra/repeated spacer phrase immediately after the second POX2 formula. That repetition makes the French syntax less clear and merits chemical review; it is not evidence that an unrelated passage was paired.
- Boundary: merging the two German segments is justified because "bzw." and the following formula continue one technical description. Both spans start within a formula and end with an opening parenthesis, so neither is a fully self-contained chemical statement. Literal "HaI", misspelled phosphonate wording and HTML subscript tags are preserved extraction/text features; I have not corrected or certified the formulas.
- Recommendation: accept the passage as a likely alignment for manual inspection, but do not use this review to certify molecular structure, exact claim scope, or lossless translation of the attachment syntax.

## Sample 10: English -> Japanese

- Dataset: `google_patents`; case: `ja-3`.
- Document: `WO-2026070749-A1`; source ID: `within-document:abstract:en-ja:WO-2026070749-A1`.
- Manifest line: 4651; raw source-alignment link: 1 (1-based).
- Original sentence numbers below are 1-based within each full input text.

### Source Text (English)

Sentence 1:

~~~~text
A multilayer ceramic capacitor 1 is provided with: an element body 10 that comprises a plurality of dielectric ceramic layers 20 and a plurality of internal electrode layers 30 which are stacked in the thickness direction T; and external electrodes 11, 12 that are provided on a surface of the element body 10 and are electrically connected to the internal electrode layers 30.
~~~~

Sentence 2:

~~~~text
The dielectric ceramic layers 20 contain a perovskite oxide as a main component.
~~~~

Sentence 3:

~~~~text
The perovskite oxide contains at least one of barium (Ba), calcium (Ca), and strontium (Sr), at least one of titanium (Ti) and zirconium (Zr), and at least one of rare earth elements (Re).
~~~~


### Target Text (Japanese)

Sentence 1:

~~~~text
積層セラミックコンデンサ１は、厚み方向Ｔに積層された複数の誘電体セラミック層２０及び複数の内部電極層３０を含む素体１０と、素体１０の表面に設けられ、内部電極層３０に電気的に接続された外部電極１１、１２と、を備える。誘電体セラミック層２０は、ペロブスカイト型酸化物を主成分として含む。上記ペロブスカイト型酸化物は、バリウム（Ｂａ）、カルシウム（Ｃａ）及びストロンチウム（Ｓｒ）の少なくとも一種と、チタン（Ｔｉ）及びジルコニウム（Ｚｒ）の少なくとも一種と、希土類元素（Ｒｅ）の少なくとも一種と、を含む。誘電体セラミック層２０のＳＴＥＭ－ＥＤＳ分析（走査透過電子顕微鏡－エネルギー分散型Ｘ線分光分析）により得られる、ａｔｏｍ％換算した元素マッピング像の各ピクセルのＲｅ／（Ｔｉ＋Ｚｒ）比について、０≦Ｒｅ／（Ｔｉ＋Ｚｒ）＜２の範囲を区間幅０．００２で区切り、各区間に属するピクセル数を数え上げ、上記ピクセル数の頻度を０≦Ｒｅ／（Ｔｉ＋Ｚｒ）＜２の累積頻度が１になるよう相対頻度に換算したときに、下記ａ１～ａ４によって、Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比ばらつきが定義される。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Partial overlap; materially incomplete source span**. Confidence: high.
- Source meaning: a multilayer ceramic capacitor has body 10, dielectric layers 20 and internal electrode layers 30 stacked along thickness direction T, with external electrodes 11/12; the dielectric material is primarily a perovskite oxide containing Ba/Ca/Sr, Ti/Zr, and a rare-earth element Re.
- Target meaning: it states all of that, then adds a full STEM-EDS elemental-mapping procedure: per-pixel Re/(Ti+Zr) ratios in atom%, the range 0 <= ratio < 2, interval width 0.002, pixel counts and relative-frequency normalization to cumulative frequency 1, followed by definition through a1-a4.
- Checks: the shared component numbers, stacking direction, element groups and rare-earth notation agree. The measurement procedure and its quantitative conditions have no counterpart in the three displayed English segments. This is substantial extra target coverage, not just an alternative wording of the capacitor description.
- Context verification: original English **segment 4** contains that same STEM-EDS procedure, ratio range, bin width, normalization and a1-a4 introduction. The complete procedure was not hallucinated in Japanese; it was omitted from the source side of this exported 3:1 link.
- Recommendation: inspect or regroup English segments 1-4 against Japanese segment 1, checking neighboring links to avoid reuse. Japanese full stops inside the single target segment show that its "one sentence" is an under-segmented multi-sentence passage. The observed merge is not large enough to produce equivalent spans.

## Sample 11: French -> Japanese

- Dataset: `google_patents`; case: `ja-2`.
- Document: `WO-2021075477-A1`; source ID: `within-document:abstract:fr-ja:WO-2021075477-A1`.
- Manifest line: 7512; raw source-alignment link: 1 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: short invention statement from the previously unrepresented Japanese case.

### Source Text (French)

Sentence 1:

~~~~text
La présente invention concerne un inhibiteur de la dégénérescence des motoneurones.
~~~~

### Target Text (Japanese)

Sentence 1:

~~~~text
本発明は、運動神経細胞変性阻害剤を提供する。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned**. Confidence: high.
- Source meaning: the invention concerns an inhibitor of motor-neuron degeneration.
- Target meaning: the invention provides an inhibitor of motor-neuron degeneration.
- Checks: "motoneurones" corresponds to "運動神経細胞", degeneration to "変性", and inhibitor to "阻害剤". French "concerns" versus Japanese "provides" is conventional patent framing. Neither side introduces a particular compound, dosage, clinical outcome or patient population.
- Boundary: both are complete, short introductory statements. This is a clean 1:1 example, but says nothing by itself about the following long chemical enumeration or the quality of the whole document's alignment.

## Sample 12: French -> Japanese

- Dataset: `google_patents`; case: `ja-1`.
- Document: `WO-2025205807-A1`; source ID: `within-document:abstract:fr-ja:WO-2025205807-A1`.
- Manifest line: 8447; raw source-alignment link: 4 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: a suspicious formula-definition link from the same document as sample 05.

### Source Text (French)

Sentence 4:

~~~~text
Composant (B) : un composé (B) représenté par la formule (1). (
~~~~

### Target Text (Japanese)

Sentence 4:

~~~~text
Ｘは、下記式（２）で表される２価の有機基である。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Wrong pairing at clause level**. Confidence: high.
- Source meaning: component B is compound B represented by formula (1).
- Target meaning: X is a divalent organic group represented by formula (2) below.
- Checks: the defined object differs (component/compound B versus variable X), the formula number differs (1 versus 2), and "divalent organic group" has no counterpart in the source segment. These are not cosmetic notation differences or a defensible translation of the displayed clause.
- Boundary/context: the preceding Japanese segment 3 already contains the component-B/formula-(1) definition, along with component A and additional formula definitions. That Japanese segment is paired only with French segment 3 in raw link 3. This suggests an earlier under-segmented target passage and a displaced subsequent pairing; it does not make the exported link 4 correct.
- Recommendation: reject this raw 1:1 pair as a standalone translation-equivalent unit. Inspect the preceding combined target and the subsequent formula-variable definitions before proposing a full regrouping. Do not fix it by changing formula (1) into formula (2) in either original text.

## Sample 13: English -> Japanese

- Dataset: `google_patents`; case: `ja-3`.
- Document: `WO-2026070749-A1`; source ID: `within-document:abstract:en-ja:WO-2026070749-A1`.
- Manifest line: 4651; raw source-alignment link: 5 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: detailed quantitative definition from the same document as sample 10.

### Source Text (English)

Sentence 7:

~~~~text
a3: The value obtained by multiplying the number of successive sections (excluding the section of 0 ≤ Re/(Ti + Zr) < 0.002) extending to the right and left with the mean concentration ratio belonging section of Re/(Ti + Zr) ratio as the point of origin among the sections in which the relative frequency is not less than the half value of the Re/(Ti + Zr) ratio by the section width of 0.002 is defined as the half-value width of the Re/(Ti + Zr) ratio.
~~~~

### Target Text (Japanese)

Sentence 4:

~~~~text
ａ３：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値以上となる区間のうち、上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間を起点として左右に広がる連続区間（ただし、０≦Ｒｅ／（Ｔｉ＋Ｚｒ）＜０．００２の区間を除く）の数に、区間幅０．００２を掛けた値を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値幅と定義する。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned quantitative definition**. Confidence: high on correspondence, not a validation of the underlying material-characterization method.
- Source meaning: a3 defines half-value width as 0.002 times the number of consecutive qualifying intervals extending left and right from the interval containing the mean Re/(Ti+Zr) ratio, excluding the interval 0 <= ratio < 0.002.
- Target meaning: the same a3 definition, using intervals at or above the half-value threshold, the same mean-containing origin interval, expansion in both directions, the same excluded first interval, and multiplication by interval width 0.002.
- Checks: a3, Re/(Ti+Zr), the inclusive threshold ("not less than" / "以上"), exclusion of 0 <= ratio < 0.002, and the multiplying operation all agree. Full-width versus ASCII numerals and symbols are typographical differences, not changed constants.
- Boundary: this is a coherent 1:1 definition even though sample 10 from this document is under-grouped. The terms "mean" and "half value" depend on previous a1/a2 definitions, so the sentence is a good corresponding span rather than a self-contained explanation of the entire method.

## Sample 14: English -> French

- Dataset: `google_patents`; case: `fr-1`.
- Document: `CA-2924318-C`; source ID: `within-document:abstract:en-fr:CA-2924318-C`.
- Manifest line: 3340; raw source-alignment link: 2 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: crystal-form enumeration from the document in sample 04.

### Source Text (English)

Sentence 2:

~~~~text
A crystalline structure of a compound of formula I which is (R)-PG (form SD-3), EtOH (form SA-1), ethylene glycol (EG) structure (form SB-1), ethylene glycol (EG) structure (form SB-2), 1:2 L-proline structure (form 3), 1:1 L-proline structure (form 6), or 1:1 L-proline hemihydrate structure (form H.5-2).
~~~~

### Target Text (French)

Sentence 2:

~~~~text
Une structure cristalline dun composé de la formule I , qui est (R)-PG (forme SD-3), EtOH (forme SA-1), structure de léthylène glycol (EG) (forme SB-1), structure de léthylène glycol (EG) (forme SB-2), structure L-proline 1:2 (forme 3), structure L-proline 1:1 (forme 6), ou structure hémihydrate de L-proline (forme H.5-2).
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Correct passage, with a substantive local omission**. Score: **7/10**. Confidence: high on the observed omission; not a certification of crystal-form nomenclature.
- Source meaning: formula-I compounds may take any of seven listed crystalline forms, including the final 1:1 L-proline hemihydrate form H.5-2.
- Target meaning: it lists the corresponding seven forms and their labels, but calls the last item L-proline hemihydrate without explicitly retaining its 1:1 ratio.
- Checks: SD-3, SA-1, SB-1, SB-2, forms 3 and 6, H.5-2, and the first two L-proline ratios correspond. The last omitted 1:1 is material chemical information, even if a specialist might infer it from the form identifier. Missing French apostrophes are additional extraction/wording artifacts.
- Boundary: the same enumeration is paired on both sides; no extra English segment is needed to explain the omission. Treat this as a local translation/extraction fidelity issue, not evidence that SentAlign selected an unrelated passage.

## Sample 15: English -> French

- Dataset: `google_patents`; case: `fr-2`.
- Document: `WO-2008127602-A2`; source ID: `within-document:abstract:en-fr:WO-2008127602-A2`.
- Manifest line: 3433; raw source-alignment link: 2 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: sorbent-performance statement from a French-target document not previously represented here.

### Source Text (English)

Sentence 2:

~~~~text
The sorbents have numerous advantages such as high breakthrough capacity, high sorption/ desorption rates, little or no corrosive effect and are easily regenerated.
~~~~

### Target Text (French)

Sentence 2:

~~~~text
Les sorbants offrent de nombreux avantages du type haute capacité de percée, taux élevé de sorption/désorption, effet corrosif faible ou nul et ils sont facilement régénérés.
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned**. Score: **9/10**. Confidence: high on correspondence, with a domain-terminology caveat.
- Source meaning: the sorbents have high breakthrough capacity, high sorption/desorption rates, low or absent corrosiveness, and are easy to regenerate.
- Target meaning: it states the same four advantages, preserving high capacity/rates, low-or-zero corrosive effect and easy regeneration.
- Checks: the direction of every property and the "little or no" alternative agree; no quantitative condition or extra performance guarantee is introduced. French "capacité de percée" is a literal rendering of breakthrough capacity, so domain-preferred terminology still merits specialist review.
- Boundary: the whole short performance statement is paired 1:1, without the coverage mismatch found in sample 04.

## Sample 16: German -> French

- Dataset: `google_patents`; case: `fr-3`.
- Document: `WO-2008034399-A1`; source ID: `within-document:abstract:de-fr:WO-2008034399-A1`.
- Manifest line: 890; raw source-alignment link: 1 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: initial polymer/oligomer-scope statement preceding sample 09.

### Source Text (German)

Sentence 1:

~~~~text
Beansprucht werden: (1) Mischungen (Blends) sulfonierter teilfluorierter oder nichtfluorierter aromatischer Polymere oder Oligomere Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> bzw. (
~~~~

### Target Text (French)

Sentence 1:

~~~~text
L'invention concerne des (1) mélanges (Blends) de polymères aromatiques sulfonés partiellement fluorés ou non fluorés Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> bzw. (
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Correct passage, but incomplete scope wording**. Score: **6/10**. Confidence: high on the displayed omission, medium on full chemical/legal scope.
- Source meaning: claims blends of sulfonated, partly fluorinated or nonfluorinated aromatic polymers **or oligomers**, followed by the formula and an unfinished alternative.
- Target meaning: concerns blends of the corresponding aromatic polymers and formula, but does not state the oligomer alternative in this span.
- Checks: sulfonation, the fluorination alternatives and the displayed SO2X formula correspond. Omitting "or oligomers" narrows the explicit class of materials; the untranslated "bzw." also prevents the French fragment from being cleanly rendered. "Claimed" versus "concerns" is weaker patent framing but is not the main reason for the low rating.
- Boundary: both end inside a formula continuation. This is a matched fragment, not a clean standalone sentence. No complete formula or claim-scope equivalence is certified by this review.

## Sample 17: French -> Japanese

- Dataset: `google_patents`; case: `ja-1`.
- Document: `WO-2025205807-A1`; source ID: `within-document:abstract:fr-ja:WO-2025205807-A1`.
- Manifest line: 8447; raw source-alignment link: 3 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: under-grouped component-definition passage immediately before the wrong-clause link in sample 12.

### Source Text (French)

Sentence 3:

~~~~text
Composant (A) : un polymère (A) ayant la capacité d'aligner des cristaux liquides.
~~~~

### Target Text (Japanese)

Sentence 3:

~~~~text
Ａ）成分：液晶を配向させる能力を有する重合体（Ａ） （Ｂ）成分：下記式（１）で表される化合物（Ｂ） （式（１）中、Ａｒ １ 、及びＡｒ １' は、それぞれ独立して、ベンゼン環、ビフェニル構造、又はナフタレン環を表し、該ベンゼン環、該ビフェニル構造、又は該ナフタレン環上の１つ以上の水素原子は１価の基（但し、（ｑ１）～（ｑ４）を除く。）で置換されてもよい。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Partial overlap; substantial extra target coverage**. Score: **4/10**. Confidence: high.
- Source meaning: component A is polymer A capable of aligning liquid crystals.
- Target meaning: it includes that component-A definition, then defines component B by formula (1), defines Ar1/Ar1' as independently benzene, biphenyl or naphthalene structures, and permits substitution of ring hydrogens by monovalent groups subject to the q1-q4 exclusion.
- Checks: the source's component-A definition is present, but most of the displayed Japanese content is outside that source segment. These extra component and substitution definitions are material, not rhetorical elaboration.
- Boundary/context: the component-B sentence belongs at least partly with the following French segment 4, which was instead paired with an X/formula-(2) definition in sample 12. This links the two observed defects, but no complete repair is asserted without checking every neighboring formula definition.
- Recommendation: do not score this 1:1 span as a complete translation equivalent merely because its opening words match; inspect a larger bilingual formula-definition unit.

## Sample 18: French -> Japanese

- Dataset: `google_patents`; case: `ja-1`.
- Document: `WO-2025205807-A1`; source ID: `within-document:abstract:fr-ja:WO-2025205807-A1`.
- Manifest line: 8447; raw source-alignment link: 18 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: later formula-variable definition from the same document, testing recovery after the earlier mismatch.

### Source Text (French)

Sentence 8:

~~~~text
Dans la formule (q3), R 4 représente un atome d'hydrogène, un groupe hydroxy, un atome d'halogène ou un groupe organique monovalent.) (
~~~~

### Target Text (Japanese)

Sentence 16:

~~~~text
式（ｑ３）中、Ｒ ４ は水素原子、ヒドロキシ基、ハロゲン原子、又は１価の有機基を表す。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned formula-variable definition**. Score: **9/10**. Confidence: high.
- Source meaning: in formula q3, R4 can be hydrogen, a hydroxy group, a halogen atom, or a monovalent organic group.
- Target meaning: it gives the same four alternatives for R4 in formula q3.
- Checks: formula identifier q3, variable R4, each listed alternative, and monovalence correspond. No alternative is visibly dropped and the formula number is not displaced as in sample 12.
- Boundary: extra closing/opening parentheses remain on the French side, while the Japanese definition is cleanly terminated. These are minor extraction-boundary artifacts rather than a change in the listed chemical alternatives. This later correct link does not repair earlier wrong links in the document.

## Sample 19: English -> Japanese

- Dataset: `google_patents`; case: `ja-3`.
- Document: `WO-2026070749-A1`; source ID: `within-document:abstract:en-ja:WO-2026070749-A1`.
- Manifest line: 4651; raw source-alignment link: 6 (1-based).
- Original sentence numbers below are 1-based within each full input text.
- Supplemental selection: the a4 concentration-variation definition following sample 13's a3 definition.

### Source Text (English)

Sentence 8:

~~~~text
a4: The value obtained by dividing the half-value width of the Re/(Ti + Zr) ratio by the concentration ratio arithmetic mean of Re/(Ti + Zr) ratios is defined as the concentration ratio variation of the Re/(Ti + Zr) ratio.
~~~~

### Target Text (Japanese)

Sentence 5:

~~~~text
ａ４：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値幅を上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比算術平均で割った値を、上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比ばらつきと定義する。
~~~~

### Manual Review

- Reviewer / date:
- Source translated into review language:
- Target translated into review language:
- Verdict: [ ] Same meaning [ ] Partial overlap [ ] Wrong pairing [ ] Unsure
- Missing or extra content / terminology / numbers:
- Sentence-boundary or merge issue:
- Notes:

### Copilot Review

- Verdict: **Aligned quantitative definition**. Score: **10/10**. Confidence: high on correspondence, not validation of the scientific definition.
- Source meaning: a4 defines concentration-ratio variation as half-value width divided by the arithmetic mean of the Re/(Ti+Zr) ratios.
- Target meaning: the same ratio-variation definition, with the half-value width as numerator and concentration-ratio arithmetic mean as denominator.
- Checks: a4, Re/(Ti+Zr), division rather than multiplication, and the order of numerator/denominator agree. Japanese "ばらつき" expresses variation here; it does not explicitly introduce a statistical variance operation or a squared quantity.
- Boundary: the definition forms a coherent 1:1 pair. Its correctness as a match is local and does not erase the missing procedure in sample 10's earlier alignment.

## Sample 20: English -> German

- Dataset: `google_patents`; case: `de-3`.
- Document: `WO-0230422-A1`; source ID: `within-document:abstract:en-de:WO-0230422-A1`.
- Manifest line: 1826; raw source-alignment link: 1 (1-based).
- Source sentence 1; target sentence 1. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
The invention relates to the use of a compound, selected from 3-[4-(4-phenyl-1,2-3,6-tetrahydro-1-pyridyl)butyl]indole-5-ol, 1-(2-(bis(4-fluorophenyl)methoxy)ethyl)-4-(3-phenyl-propyl)piperazine, 1-(4-hydroxyphenyl)-2-(4-benzyl-1-piperidinyl)propanol, 3-(4-((3S)-3-benzyl-1-piperidyl)butyl)indole-5-carbonitril, 3-(4-((3R)-3-benzyl-1-piperidyl)butyl)indole-5-carbonitril, 6-(4-(4-(5-fluoro-3-indolyl)butyl)-1-piperazinyl)-2H-1-benzopyrane-2-one, (5S)-(-)-5-[4-(4-aminobenzyl)-1-piperidylmethyl]-3-(4-ethylphenyl)oxazolidine-2-one, 6-{3-[4-(2,4-difluorobenzyl)-1-piperidyl]-1-oxopropyl}-2,3-dihydrobenzoxazole-2-one, 3-(4-(3-(4-fluorophenyl-hydroxymethyl)piperido-1-yl)butyl)-5-indole-carbonitril, 2-(4-[3-(5H-dibenz[b,f]azepine-5-yl]propyl]-1-piperazinyl)ethanol, 1-[2-(3,4-dimethoxyphenyl)ethyl]-4-(3-phenylpropyl)piperazine, (5S)-(-)-5-(4-benzyl-1-piperidylmethyl)-3-(4-chlorophenyl)oxazolidine-2-one, 6-{3-[4-(4-fluorobenzyl)-1-piperidyl]-2-methylpropionyl}-2,3-dihydrobenzoxazole-2-one, (1R,2S)-(+)-4-(3-(4-benzyl-piperidino-1-yl)-1-hydroxy-2-methyl-propyl)phenol, (E)-4-(3-(4-benzyl-piperidino-1-yl)-2-methyl-propenyl)phenol, 3-(4-(4-(2,1,3-benzothiadiazole-5-yl)-1-piperazinyl)butyl)indole-5-carbonitril, 6-(3-(4-(4-fluorobenzyl)-1-piperidyl)-2-propenyl)-2,3-dihydrobenzoxazole-2-one, 3-(4-trifluoromethylphenoxymethyl)pyrrolidine, 6-{3-[4-(4-fluorobenzyl)-1-piperidyl]-propionyl}-3H-benzothiazole-2-one, 4-{3-[4-fluorobenzyl)piperidino-1-yl]propoxy}phenol, [2-(4-methoxy-3-phenethyloxy-phenyl)ethyl]dipropyl-amine, (1S,5R)-3-(2-(2-adamantyl)ethyl-1,8,8-trimethyl-3-azabicyclo[3.2.1]octane, 6-{3-[4-(2,4-difluorobenzyl)piperidino-1-yl]propionyl}-3H-benzothiazole-2-one, 1-{1-[2-(4-fluoro-phenyl)ethyl]piperidino-4-yl}indane-1-ol, 1-[2-(4-fluoro-phenyl)ethyl]-4-(naphthalino-2-sulfinyl)piperidine, 1-(indole-4-yl)-4-[4-(4-fluorophenyl)butyl]piperazine, 3-(4-(2-(2-phenyl-ethyl)-1-piperidyl-1-butyl)indole, 2-[4-(4-(3-indolyl)butyl)-1-piperazinyl]benzonitrile, (S)-(-)-5-[4-hydroxy-4-(3,4-methylenedioxyphenyl)piperidino-1-ylmethyl]-3-(4-methoxyphenyl)oxazolidine-2-one, 5-fluoro-3-[4-phenyl-1-piperidyl)butyl]indole, 3-(1-phenethyl-1,2,3,6-tetrahydro-4-pyridyl)indole-5-carbonitril, 3-(2-phenylethyl)-1,2,3,4,5,6-hexahydrobenz[f]isoquinoline, 5-fluoro-3-(1-phenethyl-4-piperidyl)indole, N-(1-benzyl-4-piperidyl)-6-fluoro-1,2,3,4-tetrahydrocarbazolo-3-carboxamide, 3-(4-(4-(4-cyanophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 3-(3-(4-(2-carbamoyl-5-benzofuranyl)-1-piperazinyl)propyl)indole-5-carbonitril, 3-(4-(4-(4-fluorophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 3-(4-(4-(2-cyanophenyl)piperazinyl)butyl)indole-5-carbonitril, 5-[3-[4-(-fluorobenzyl-1-piperidyl)-1-oxopropyl]-6-fluoro-2,3-dihydro-1H-benzimidazole-2-one, 6-(3-[4-(4-fluorobenzyl)-1-piperidyl]-1-oxopropyl)-2,3-dihydrobenzoxazole-2-one, 3-(4-benzyl-1-piperidyl)-1-(4-hydroxyphenyl)-1-propanone, 3-(4-(4-(4-fluorophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 6-(3-[4-(4-fluorobenzyl)-1-piperidyl]-1-hydroxypropyl)-2,3-dihydrobenzoxazole-2-one, 1-(2-methoxyphenyl)-4-(2-(6,7,8,9-tetrahydro-5H-benzocycloheptene-6-ylidene)ethyl)piperazine, 3-(1-(2-(4-fluorophenoxy)ethyl)-4-piperidyl-4,5-dihydro-2H-benz[g]indazole, (5S)-(-)-5-(4-(4-fluorobenzyl)-1-piperidylmethyl)-3-(4-fluorophenyl)oxazolidine-2-one, 3-(4-((3R)-3-benzyl-1-piperidyl)butyl)-5-fluoroindole, 3-(4-((3S)-3-benzyl-1-piperidyl)butyl-5-fluoroindole, or the corresponding acids, bases or salts for use as a sigma receptor ligand and/or for combatting carcinoma or sarcoma.
~~~~

### Target Text (German)

~~~~text
Die Erfindung betrifft die Verwendung einer Verbindung, ausgewählt aus 3-[4-(4-Phenyl-1,2-3,6-tetrahydro-1-pyridyl)-butyl]-indol-5-ol, 1-(2-(Bis-(4-fluorphenyl)methoxy)ethyl)-4-(3-phenyl-propyl)piperazin, 1-(4-Hydroxyphenyl)-2-(4-benzyl-1-piperidinyl)-propanol, 3-(4-((3S)-3-Benzyl-1-piperidyl)-butyl)-indol-5-carbonitril, 3-(4-((3R)-3-Benzyl-1-piperidyl)-butyl)-indol-5-carbonitril, 6-(4-(4-(5-Fluor-3-indolyl)-butyl)-1-piperazinyl)-2H-1-benzopyran-2-on, (5S)-(-)-5-[4-(4-Aminobenzyl)-1-piperidylmethyl]-3-(4-ethylphenyl)-oxazolidin-2-on, 6-{3-[4-(2,4-Difluorbenzyl-1-piperidyl-1-oxopropyl}-2,3-dihydrobenzoxazol-2-on, 3-(4-(3-(4-Fluorphenyl-hydroxymethyl)piperid-1-yl)butyl)-5-indolcarbonitril, 2-(4-[3-(5H-Dibenz[b,f]azepin-5-yl]-propyl]-1-piperazinyl)-ethanol, 1-[2-(3,4-Dimethoxyphenyl)-ethyl]-4-(3-phenylpropyl)-piperazin, (5S)-(-)-5-(4-Benzyl-1-piperidylmethyl)-3-(4-chlorphenyl-oxazolidin-2-on, 6-{3-[4-(4-Fluorbenzyl)-1-piperidyl]-2-methylpropionyl}-2,3-dihydrobenzoxazol-2-on, (1R,2S)-(+)-4-(3-(4-Benzyl-piperidin-1-yl)-1-hydroxy-2-methyl-propyl)-phenol, (E)-4-(3-(4-Benzyl-piperidin-1-yl)-2-methyl-propenyl)-phenol 3-(4(4-(2,1,3-Benzothiadiazol-5-yl)-1-piperazinyl-butyl)-indol-5 carbonitril, 6-(3-(4-(4-Fluorbenzyl)-1-piperidyl)-2-propenyl)-2,3-dihydrobenzoxazol-2-on, 3-(4-Trifluormethylphenoxymethyl)-pyrrolidin 6-{3-[4-(4-Fluorbenzyl)-1-piperidyl]-propionyl}-3H-benzothiazol-2-on, 4-{3-[4-Fluorbenzyl)-piperidin-1-yl]-propoxy}-phenol [2-(4-Methoxy-3-phenethyloxy-phenyl)-ethyl]-dipropyl-amin (1S,5R)-3-(2-(2-Adamantyl)ethyl-1,8,8-trimethyl-3-azabicyclo[3.2.1]octan, 6-{3-[4-(2,4-Difluorbenzyl)-piperidin-1-yl]-propionyl}-3H-benzothiazol-2-on, 1-{1-[2-(4-Fluoro-phenyl)-ethyl]-piperidin-4-yl}-indan-1-ol, 1-[2-(4-Fluor-phenyl)-ethyl]-4-(naphthalin-2-sulfinyl)-piperidin, 1-(Indol-4-yl)-4-[4-(4-fluorphenyl)-butyl]-piperazin, 3-(4-(2-(2-Phenyl-ethyl)-1-piperidyl-1-butyl)-indol, 2-[4-(4-(3-Indolyl)-butyl)-1-piperazinl]-benzonitril, (S)-(-)-5-[4-Hydroxy-4-(3,4-methylendioxyphenyl)-piperidin-1-ylmethyl]-3-(4-methoxyphenyl)-oxazolidin-2-on, 5-Fluor-3-[4-phenyl-1-piperidyl)butyl]-indol, 3-(1-Phenethyl-1,2,3,6-tetrahydro-4-pyridyl)-indol-5-carbonitril, 3-(2-Phenylethyl)-1,2,3,4,5,6-hexahydrobenz[f]isochinolin, 5-Fluor-3-(1-phenethyl-4-piperidyl)-indol, N-(1-Benzyl-4-piperidyl)-6-fluor-1,2,3,4-tetrahydrocarbazol-3-carboxamid, 3-(4-(4-(4-Cyanophenyl)-1-piperazinyl)-butyl)-indol-5-carbonitril, 3-(3-(4-(2-Carbamoyl-5-benzofuranyl)-1-piperazinyl)-propyl)-indol-5-carbonitril, 3-(4-(4-(4-Fluorphenyl)-1-piperazinyl)-butyl)-indol-5-carbonitril, 3-(4-4-(2-Cyanophenyl)-piperazinyl-butyl)-indol-5-carbonitril, 5-[3-[4-(-Fluorbenzyl-1-piperidyl)-1-oxopropyl]-6-fluor-2,3-dihydro-1H-benzimidazol-2-on, 6-(3-[4-(4-Fluorbenzyl)-1-piperidyl]-1-oxopropyl)-2,3-dihydrobenzoxazol-2-on, 3-(4-Benzyl-1-piperidyl)-1-(4-hydroyphenyl)-1-propanon, 3-(4-(4-(4-Fluorphenyl)-1-butyl)indol-5-carbonitril, 6-(3-[4-(4-Fluorbenzyl-1-piperidyl]-1-hydroxypropyl)-2,3-dihydrobenzoxazol-2-on, 1-2(2-Methoxyphenyl)-4-(2-(6,7,8,9-tetrahydro-5H-benzocyclohepten-6-yliden)-ethyl)piperazin, 3-(1-(2-(4-Fluorphenoxy)-ethyl)-4-piperidyl-4,5-dihydro-2H-bez[g]indazol, (5S)-(-)-5-(4-(4-Fluorbenzyl)-1-piperidylmethyl)-3-(4-fluorphenyl)-oxazolidin-2-on, 3-(4-((3R)-3-Benzyl-1-piperidyl)-butyl)-5-fluorindol, 3-(4-((3S)-3-Benzyl-1-piperidyl)-butyl-5-fluorindol, oder die entsprechenden Säuren, Basen oder Salze als sigma -Rezeptor Ligand und/oder zur Bekämpfung von Karzinomen oder Sarkomen.
~~~~

### Copilot Review

- Verdict: **Corresponding enumeration, with chemical-name corruption**. Score: **6/10**. Confidence: high on passage identity, medium on full chemical equivalence.
- Meaning comparison: both enumerate candidate compounds and their acids/bases/salts for sigma-receptor binding and/or combating carcinoma or sarcoma. The opening entries, many stereochemical labels, and final therapeutic purpose correspond.
- Issue: in a later fluorophenyl/indole-carbonitrile entry, English explicitly contains a piperazinyl group whereas German has the malformed "3-(4-(4-(4-Fluorphenyl)-1-butyl)indol-5-carbonitril". This is not safely interchangeable nomenclature. Other missing brackets, separators and spelling defects further limit confidence; I have not certified every listed molecule.

## Sample 21: English -> German

- Dataset: `google_patents`; case: `de-1`.
- Document: `WO-2021259536-A3`; source ID: `within-document:abstract:en-de:WO-2021259536-A3`.
- Manifest line: 1801; raw source-alignment link: 4 (1-based).
- Source sentence 3; target sentence 3. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
The power semiconductor (2) can be contacted by the connecting layer (26) at a distance of at least 70 μm, in particular at least 200 μm, from the substrate (4).
~~~~

### Target Text (German)

~~~~text
Der Leistungshalbleiter (2) kann durch die Verbindungsschicht (26) mindestens 70 um, insbesondere mindestens 200 um, vom Substrat (4) beabstandet kontaktiert werden.
~~~~

### Copilot Review

- Verdict: **Aligned numerical condition**. Score: **9/10**. Confidence: high.
- Meaning comparison: the same semiconductor (2), connecting layer (26), substrate (4), minimum distance 70 micrometres and preferred minimum 200 micrometres are present, including "at least" on both thresholds.
- Caveat: German uses literal "um" rather than the micro symbol. Context supports a micrometre rendering, but the extraction is not typographically exact; no unit conversion or correction has been made.

## Sample 22: German -> English

- Dataset: `jrc_definitions`; case: `en-2`.
- Document: `jrc31993R3118`; source ID: `de-en:jrc31993R3118:chunk-7711`.
- Manifest line: 163; raw source-alignment link: 1 (1-based).
- Source sentence 1; target sentences 1-2. Sentence numbers are 1-based within each full input.

### Source Text (German)

~~~~text
(3) Die Zulassung zur Kabotage im Rahmen von Verkehrsleistungen gemäß Nummer 5 des Anhangs der genannten Ersten Richtlinie ist keinerlei Beschränkungen unterworfen. (
~~~~

### Target Text (English)

Sentence 1:

~~~~text
3.
~~~~

Sentence 2:

~~~~text
Permission to carry out cabotage operations, within the framework of the types of carriage referred to in point 5 of the Annex to the First Directive, shall be unrestricted.
~~~~

### Copilot Review

- Verdict: **Aligned; appropriate numbering merge**. Score: **9/10**. Confidence: high.
- Meaning comparison: both state that permission for cabotage in the specified types of carriage under point 5 of the First Directive's Annex is unrestricted. Negation of restrictions, point 5 and the legal reference agree.
- Boundary: English isolates recital/paragraph number 3. Combining it with the following sentence is appropriate; the German trailing opening parenthesis is extraction residue, not a different legal condition.

## Sample 23: German -> English

- Dataset: `jrc_definitions`; case: `en-3`.
- Document: `jrc31996L0059`; source ID: `de-en:jrc31996L0059:chunk-9520`.
- Manifest line: 205; raw source-alignment link: 18 (1-based).
- Source sentence 17; target sentences 2-3. Sentence numbers are 1-based within each full input.

### Source Text (German)

~~~~text
Im Sinne dieser Richtlinie bezeichnet der Ausdruck - polychlorierte Biphenyle, - polychlorierte Terphenyle, - Monomethyltetrachlordiphenylmethan, Monomethyldichlordiphenylmethan, Monomethyldibromodiphenylmethan, - jedes Gemisch mit einem Summengehalt von mehr als 0,005 Gewichtsprozent der vorgenannten Stoffe; b) "PCB-haltige Geräte" jede Einrichtung, die PCB enthält oder enthalten hat (z. B. Transformatoren, Kondensatoren, Behälter mit Restbeständen) und nicht dekontaminiert worden ist.
~~~~

### Target Text (English)

Sentence 2:

~~~~text
For the purposes of this Directive: - polychlorinated biphenyls, - polychlorinated terphenyls, - Monomethyl-tetrachlorodiphenyl methane, Monomethyl-dichloro-diphenyl methane, Monomethyl-dibromo-diphenyl methane, - any mixture containing any of the abovementioned substances in a total of more than 0,005 % by weight; (b) 'equipment containing PCBs` means any equipment containing PCBs or having contained PCBs (e.g.
~~~~

Sentence 3:

~~~~text
transformers, capacitors, receptacles containing residual stocks) which has not been decontaminated.
~~~~

### Copilot Review

- Verdict: **Aligned; appropriate definition merge**. Score: **9/10**. Confidence: high on correspondence, not independent legal certification.
- Meaning comparison: chemical classes, the strict greater-than 0.005% by-weight threshold, equipment that contains or formerly contained PCBs, examples and the not-decontaminated condition correspond.
- Boundary: the split after "e.g." interrupts the English examples; merging both target segments restores the German span. Both excerpts have an imperfect definition lead-in, so this is not a certification of a complete standalone statutory definition.

## Sample 24: English -> Spanish

- Dataset: `google_patents`; case: `es-1`.
- Document: `WO-2012163308-A2`; source ID: `within-document:abstract:en-es:WO-2012163308-A2`.
- Manifest line: 2660; raw source-alignment link: 1 (1-based).
- Source sentence 1; target sentence 1. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
The invention relates to a multi-functional, integrated modular plant for separating solids, oils and hydrocarbons and treating oil industry wastewater.
~~~~

### Target Text (Spanish)

~~~~text
Denominado:Planta Modular Integrada, Multifuncional para Separar Sólidos, aceites e hidrocarburos y tratar las aguas residuales industriales petroleras.
~~~~

### Copilot Review

- Verdict: **Aligned title/invention statement**. Score: **9/10**. Confidence: high.
- Meaning comparison: both describe an integrated multifunctional modular plant separating solids, oils and hydrocarbons and treating petroleum-industry wastewater. No listed separation category is lost.
- Caveat: Spanish presents the text as the invention's name ("Denominado"), while English uses "relates to". This is a framing difference rather than a different apparatus or process.

## Sample 25: English -> Spanish

- Dataset: `google_patents`; case: `es-1`.
- Document: `WO-2012163308-A2`; source ID: `within-document:abstract:en-es:WO-2012163308-A2`.
- Manifest line: 2660; raw source-alignment link: 3 (1-based).
- Source sentence 4; target sentence 3. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
The plant is multi-functional in that it contains integrated systems for separating solids and crumbly sludge using groups of micrometer screens or vibrating sieves (10), (11), (12), (13), (14) driven by an electric vibrating motor (15).
~~~~

### Target Text (Spanish)

~~~~text
En su novedad es multifuncional porque contiene sistemas integrados de separación de sólidos, lodos grumosos mediante conjuntos de mallas en micrones o zarandas (10),(11),(12),(13),(14) vibratorias generadas por un motor eléctrico vibrador (15).
~~~~

### Copilot Review

- Verdict: **Mostly equivalent equipment description**. Score: **8/10**. Confidence: high on alignment, moderate on sludge terminology.
- Meaning comparison: integrated solids/sludge separation, micron-scale screens or vibrating sieves, all five item numbers 10-14, and the electric vibrating motor 15 correspond.
- Caveat: "lodos grumosos" is closer to lumpy/clumpy sludge than necessarily "crumbly sludge". Spanish also adds novelty framing. These warrant wording review, but do not indicate an unrelated or substantially incomplete equipment passage.

## Sample 26: English -> French

- Dataset: `google_patents`; case: `fr-2`.
- Document: `WO-2008127602-A2`; source ID: `within-document:abstract:en-fr:WO-2008127602-A2`.
- Manifest line: 3433; raw source-alignment link: 3 (1-based).
- Source sentence 3; target sentence 3. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
The sorbents may be prepared by loading H<SUB>2</SUB>S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philic polymer(s) or mixtures thereof, as well as any one or more of H<SUB>2</SUB>S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philic compound(s) or mixtures thereof on to porous materials such as mesoporous, microporous or macroporous materials.
~~~~

### Target Text (French)

~~~~text
On peut les préparer par chargement de polymère(s) H2S-, COS-, CO2-, N2O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philes ou de mélanges correspondants, ou de l'un quelconque de composé(s) H<SUB>2</SUB>S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philes ou de mélanges correspondants sur des matériaux poreux du type mésoporeux, microporeux ou macroporeux.
~~~~

### Copilot Review

- Verdict: **Corresponding preparation passage, with combination-scope ambiguity**. Score: **7/10**. Confidence: high on passage identity, moderate on legal/technical scope.
- Meaning comparison: both discuss loading gas-affinitive polymers/compounds or mixtures onto mesoporous, microporous or macroporous supports, with corresponding long gas lists.
- Issue: English says "as well as any one or more" compounds in addition to the polymer wording; French switches to "ou de l'un quelconque", making the permission for combinations less explicit. This needs specialist interpretation, not a claim that the entire gas enumeration is unrelated. Subscript formatting also differs, so no complete formula audit is asserted.

## Sample 27: English -> French

- Dataset: `google_patents`; case: `fr-1`.
- Document: `CA-2924318-C`; source ID: `within-document:abstract:en-fr:CA-2924318-C`.
- Manifest line: 3340; raw source-alignment link: 4 (1-based).
- Source sentence 4; target sentence 4. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
The crystalline structure as defined in Claim 1 wherein each of said structures is in substantially pure form.
~~~~

### Target Text (French)

~~~~text
La structure cristalline ainsi que définie à laffirmation 1 où chaque structure mentionnée est sous sa forme essentiellement pure.
~~~~

### Copilot Review

- Verdict: **Aligned purity condition**. Score: **9/10**. Confidence: high on correspondence.
- Meaning comparison: the crystal structure references claim 1 and requires each structure to be in substantially pure form; "essentiellement pure" preserves the qualification rather than asserting absolute purity.
- Caveat: "affirmation" is awkward patent terminology for "claim", and "laffirmation" lacks an apostrophe. These defects do not change the referenced number or the substantive purity condition.

## Sample 28: German -> French

- Dataset: `google_patents`; case: `fr-3`.
- Document: `WO-2008034399-A1`; source ID: `within-document:abstract:de-fr:WO-2008034399-A1`.
- Manifest line: 890; raw source-alignment link: 3 (1-based).
- Source sentence 4; target sentence 3. Sentence numbers are 1-based within each full input.

### Source Text (German)

~~~~text
2) Aromatische Polymere, die sowohl mit Sulfonatgruppen -SO<SUB>2</SUB>X als auch mit Phosphonatgruppen -POX<SUB>2</SUB> modifiziert sind, und die Sulfonat- und Phosphonatgruppen entweder direkt angebunden an die aromatische Hauptkette oder am Ende einer Alkyl- oder Perfluoralkylseitenkette an die Polymerhauptkette angebunden sind, wobei die Phosphonsäure- und der Sulfonsäuregruppen sowie nicht mit diesen Kationenaustauschergruppen modifizierte Einheiten statistisch oder in Blöcken angeordnet sein können: (2a) Statistische Copolymere: (Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-(Ar<SUB>o</SUB>(POX<SUB>2</SUB>)<SUB>p</SUB>)-stat-Ar<SUB>q</SUB> beziehungsweise: ((Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-((Ar<SUB>F</SUB>)<SUB>O</SUB>(POX<SUB>2</SUB>)<SUB>P</SUB>)- stat-(Ar<SUB>F</SUB>)<SUB>q</SUB> mit n, o, p=0, 1-1000.
~~~~

### Target Text (French)

~~~~text
2) des polymères aromatiques qui son modifiés tant par des groupes sulfonates -SO<SUB>2</SUB>X que par des groupes phosphonate -POX<SUB>2</SUB>, et les groupes sulfonates et phosphonates sont liés directement à la chaîne principale aromatique ou à la chaîne principale polymérique à la fin d'une chaîne latérale alkyle ou perfluoralkyle, les groupes d'acide phosphonique et les groupes d'acide sulfonique ainsi que les unités non modifiées par ces groupes d'échange cationique peuvent être placées de manière statistique ou en blocs : (2a) copolymères statistiques : (Ar<SUB>m</SUB>(SCO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-(Ar<SUB>o</SUB>(POX<SUB>2</SUB>)<SUB>p</SUB>)-stat-Ar<SUB>q</SUB> ou : ((Ar<SUB>F</SUB>)<SUB>m</SUB>(SCO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-((Ar<SUB>F</SUB>)<SUB>O</SUB>(POX<SUB>2</SUB>)<SUB>P</SUB>)- stat-(Ar<SUB>F</SUB>)<SUB>q</SUB> où n, o, p=0, 1-1000.
~~~~

### Copilot Review

- Verdict: **Same passage, with material formula discrepancies**. Score: **5/10**. Confidence: high on the observed character mismatch; chemical correctness is not certified.
- Meaning comparison: the prose broadly preserves aromatic polymers, sulfonate/phosphonate modification, direct or side-chain attachment, and statistical/block organization.
- Issue: both French statistical-copolymer expressions use "SCO2X" where German uses "SO2X". The additional C is inside the formulas, not merely a translated chemical name. French even uses SO2X earlier in the prose, making the inconsistency visible within the same span. A chemical/extraction audit is required; finding the right passage does not make its formulas faithful.

## Sample 29: German -> French

- Dataset: `google_patents`; case: `fr-3`.
- Document: `WO-2008034399-A1`; source ID: `within-document:abstract:de-fr:WO-2008034399-A1`.
- Manifest line: 890; raw source-alignment link: 4 (1-based).
- Source sentence 5; target sentence 4. Sentence numbers are 1-based within each full input.

### Source Text (German)

~~~~text
Auch statistische Copolymere dieser Art aus teilfluorierten und nichtfluorierten Polymer- Wiederholungseinheiten sind möglich. (
~~~~

### Target Text (French)

~~~~text
Les copolymères statistiques de ce type composés d'unités récurrentes polymériques partiellement fluorées et non fluorées sont également possibles. (
~~~~

### Copilot Review

- Verdict: **Aligned copolymer statement**. Score: **9/10**. Confidence: high.
- Meaning comparison: both allow statistical copolymers of this kind made of partly fluorinated and nonfluorinated polymer repeat units. Both alternatives and the possibility modality are preserved.
- Boundary: the shared trailing opening parenthesis and German spacing after the hyphen are extraction artifacts; neither side introduces extra technical content here.

## Sample 30: French -> Japanese

- Dataset: `google_patents`; case: `ja-1`.
- Document: `WO-2025205807-A1`; source ID: `within-document:abstract:fr-ja:WO-2025205807-A1`.
- Manifest line: 8447; raw source-alignment link: 2 (1-based).
- Source sentence 2; target sentence 2. Sentence numbers are 1-based within each full input.

### Source Text (French)

~~~~text
L'agent d'alignement de cristaux liquides contient un composant (A) et un composant (B).
~~~~

### Target Text (Japanese)

~~~~text
下記の（Ａ）成分と（Ｂ）成分とを含有する液晶配向剤。 （
~~~~

### Copilot Review

- Verdict: **Aligned component list**. Score: **9/10**. Confidence: high.
- Meaning comparison: the alignment agent contains both component A and component B. Japanese also refers to their definitions below; it does not replace the conjunction with an alternative.
- Boundary: Japanese ends with a stray opening parenthesis from the next definition. The core statement is equivalent, unlike the substantive overhang in sample 17 that follows it.

## Sample 31: French -> Japanese

- Dataset: `google_patents`; case: `ja-1`.
- Document: `WO-2025205807-A1`; source ID: `within-document:abstract:fr-ja:WO-2025205807-A1`.
- Manifest line: 8447; raw source-alignment link: 19 (1-based).
- Source sentence 9; target sentence 17. Sentence numbers are 1-based within each full input.

### Source Text (French)

~~~~text
Dans la formule (q4), R 5 représente un atome d'hydrogène, un groupe hydroxy ou un groupe organique monovalent.)) ;
~~~~

### Target Text (Japanese)

~~~~text
式（ｑ４）中、Ｒ ５ は水素原子、ヒドロキシ基、又は１価の有機基を表す。
~~~~

### Copilot Review

- Verdict: **Aligned variable definition**. Score: **9/10**. Confidence: high.
- Meaning comparison: q4 and R5 correspond, with the same three alternatives: hydrogen, hydroxy or a monovalent organic group. No halogen alternative is invented or carried over from q3.
- Boundary: the French closing-parenthesis/semicolon residue is absent from Japanese; this is a minor boundary artifact rather than changed chemical scope.

## Sample 32: English -> Japanese

- Dataset: `google_patents`; case: `ja-3`.
- Document: `WO-2026070749-A1`; source ID: `within-document:abstract:en-ja:WO-2026070749-A1`.
- Manifest line: 4651; raw source-alignment link: 3 (1-based).
- Source sentence 5; target sentence 2. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
a1: The section to which the arithmetic mean of the Re/(Ti + Zr) ratios in the dielectric ceramic layer (hereinafter referred to as the concentration ratio arithmetic mean of Re/(Ti + Zr) ratios) belongs is defined as the mean concentration ratio belonging section of Re/(Ti + Zr) ratio.
~~~~

### Target Text (Japanese)

~~~~text
ａ１：上記誘電体セラミック層におけるＲｅ／（Ｔｉ＋Ｚｒ）比の算術平均（以下、Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比算術平均という）が帰属する区間を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間と定義する。
~~~~

### Copilot Review

- Verdict: **Aligned mean-interval definition**. Score: **10/10**. Confidence: high on correspondence.
- Meaning comparison: both define a1 as the interval containing the arithmetic mean of Re/(Ti+Zr) ratios in the dielectric ceramic layer, including the same intermediate naming convention for that mean.
- Checks: the ratio, layer context, arithmetic rather than geometric mean, and the distinction between the mean and its containing interval are preserved. This does not independently validate the scientific method.

## Sample 33: English -> Japanese

- Dataset: `google_patents`; case: `ja-3`.
- Document: `WO-2026070749-A1`; source ID: `within-document:abstract:en-ja:WO-2026070749-A1`.
- Manifest line: 4651; raw source-alignment link: 4 (1-based).
- Source sentence 6; target sentence 3. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
a2: The relative frequency corresponding to a half of the relative frequency of the mean concentration ratio belonging section of Re/(Ti + Zr) ratio is defined as the half value of the Re/(Ti + Zr) ratio.
~~~~

### Target Text (Japanese)

~~~~text
ａ２：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間の相対頻度の半分に相当する相対頻度を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値と定義する。
~~~~

### Copilot Review

- Verdict: **Aligned half-value definition**. Score: **10/10**. Confidence: high on correspondence.
- Meaning comparison: a2 defines the half value as half the relative frequency of the interval containing the mean concentration ratio. Both define a frequency threshold, not half the elemental ratio itself.
- Checks: a2, relative frequency, the factor one-half and the mean-containing interval correspond. Correctness is local to this definition and does not repair sample 10's missing procedure.

## Sample 34: French -> Portuguese

- Dataset: `jrc_articles`; case: `pt-1`.
- Document: `jrc22004D0121`; source ID: `fr-pt:jrc22004D0121:chunk-0964`.
- Manifest line: 3812; raw source-alignment link: 2 (1-based).
- Source sentence 2; target sentence 2. Sentence numbers are 1-based within each full input.

### Source Text (French)

~~~~text
2) La décision 2004/11/CE de la Commission du 18 décembre 2003 fixant les modalités applicables aux essais et analyses comparatifs communautaires concernant les semences et matériels de multiplication de certains végétaux des espèces agricoles, légumières et de vigne visés par les directives 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE et 2002/57/CE du Conseil pour les années 2004 et 2005 [2] doit être intégrée à l'accord. (
~~~~

### Target Text (Portuguese)

~~~~text
2) A Decisão 2004/11/CE da Comissão, de 18 de Dezembro de 2003, que estabelece as disposições relativas aos ensaios e testes comparativos comunitários de sementes e materiais de propagação de certas plantas de espécies agrícolas, de produtos hortícolas e de vinha, ao abrigo das Directivas 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE e 2002/57/CE do Conselho para os anos 2004 e 2005 [2], deve ser incorporada no acordo. (
~~~~

### Copilot Review

- Verdict: **Aligned legal recital**. Score: **9/10**. Confidence: high on correspondence.
- Meaning comparison: Commission Decision 2004/11/CE of 18 December 2003, comparative seed/propagation trials, agricultural/vegetable/vine categories, all eight directive references, years 2004/2005, citation [2], and the obligation to incorporate the decision into the agreement correspond.
- Boundary: both include recital numbering and an orphan opening parenthesis; no substantive unmatched condition is apparent. This is another recital from the same document, not independent document-level validation.

## Sample 35: French -> Portuguese

- Dataset: `jrc_articles`; case: `pt-1`.
- Document: `jrc22004D0121`; source ID: `fr-pt:jrc22004D0121:chunk-0964`.
- Manifest line: 3812; raw source-alignment link: 3 (1-based).
- Source sentence 3; target sentence 3. Sentence numbers are 1-based within each full input.

### Source Text (French)

~~~~text
3) La décision 2004/57/CE de la Commission du 23 décembre 2003 relative à la poursuite en 2004 des essais et analyses comparatifs communautaires débutés en 2003 concernant les semences et matériels de multiplication de graminées, Triticum aestivum, Brassica napus et Allium ascalonicum en vertu des directives 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE et 2002/57/CE du Conseil [3], doit être intégrée à l'accord. (
~~~~

### Target Text (Portuguese)

~~~~text
3) A Decisão 2004/57/CE da Comissão, de 23 de Dezembro de 2003, relativa ao prosseguimento em 2004 dos ensaios e testes comparativos comunitários, iniciados em 2003, de sementes e propágulos de gramíneas, Triticum aestivum, Brassica napus e Allium ascalonicum ao abrigo das Directivas 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE e 2002/57/CE do Conselho [3], deve ser incorporada no acordo. (
~~~~

### Copilot Review

- Verdict: **Aligned legal recital**. Score: **9/10**. Confidence: high on correspondence.
- Meaning comparison: both require incorporation of Decision 2004/57/CE of 23 December 2003, continuing in 2004 trials begun in 2003. Grasses, the three named botanical species, eight directives and [3] correspond.
- Boundary: the shared trailing parenthesis is residue rather than a unilateral omission. Dates, continuation versus commencement and the mandatory incorporation modality are preserved.

## Sample 36: German -> Portuguese

- Dataset: `jrc_definitions`; case: `pt-2`.
- Document: `jrc31996L0059`; source ID: `de-pt:jrc31996L0059:chunk-9246`.
- Manifest line: 955; raw source-alignment link: 18 (1-based).
- Source sentence 17; target sentence 2. Sentence numbers are 1-based within each full input.

### Source Text (German)

~~~~text
Im Sinne dieser Richtlinie bezeichnet der Ausdruck - polychlorierte Biphenyle, - polychlorierte Terphenyle, - Monomethyltetrachlordiphenylmethan, Monomethyldichlordiphenylmethan, Monomethyldibromodiphenylmethan, - jedes Gemisch mit einem Summengehalt von mehr als 0,005 Gewichtsprozent der vorgenannten Stoffe; b) "PCB-haltige Geräte" jede Einrichtung, die PCB enthält oder enthalten hat (z. B. Transformatoren, Kondensatoren, Behälter mit Restbeständen) und nicht dekontaminiert worden ist.
~~~~

### Target Text (Portuguese)

~~~~text
Para efeitos da presente directiva, entende-se por: - os policlorobifenilos, - os policlorotrifenilos, - o monometilotetraclorodifenilmetano, o monometilodiclorodifenilmetano, o monometilodibromodifenilmetano, - qualquer mistura com um teor acumulado das substâncias acima referidas superior a 0,005 % em peso; b) «Equipamentos que contenham PCB »: qualquer equipamento que contenha ou tenha contido PCB (por exemplo, transformadores, condensadores, recipientes que contenham depósitos residuais) e que não tenha sido descontaminado.
~~~~

### Copilot Review

- Verdict: **Aligned PCB definition**. Score: **9/10**. Confidence: high on correspondence, not certification of legal/chemical terminology.
- Meaning comparison: the chemical classes, total concentration greater than 0.005% by weight, current/former PCB-containing equipment, transformers/capacitors/residual receptacles, and not-decontaminated condition correspond.
- Boundary: the generic definition lead-in is imperfect on both sides. This is the Portuguese counterpart of the same legal passage in sample 23, so the two scores are not independent legal-document evidence.

## Sample 37: German -> Portuguese

- Dataset: `jrc_definitions`; case: `pt-3`.
- Document: `jrc31994D0438`; source ID: `de-pt:jrc31994D0438:chunk-7592`.
- Manifest line: 920; raw source-alignment link: 10 (1-based).
- Source sentence 9; target sentence 2. Sentence numbers are 1-based within each full input.

### Source Text (German)

~~~~text
Ein Drittland wird als frei von Gefluegelpest und Newcastle-Krankheit eingestuft, wenn es mindestens folgende allgemeine Kriterien erfuellt: a) es muß eine allgemeine Tiergesundheitsüberwachung gegeben sein, die eine angemessene Beobachtung der Gefluegelbestände erlaubt;
~~~~

### Target Text (Portuguese)

~~~~text
Um país terceiro será classificado como indemne de gripe aviária e da doença de Newcastle se satisfizer, pelo menos, os seguintes critérios gerais: a) Deve dispor de estruturas sanitárias gerais que permitam o controlo adequado dos bandos de aves de capoeira;
~~~~

### Copilot Review

- Verdict: **Mostly equivalent disease-free criterion**. Score: **8/10**. Confidence: high on alignment, moderate on regulatory nuance.
- Meaning comparison: classification of a third country as free of avian influenza and Newcastle disease requires minimum general criteria, beginning with provision for adequate monitoring of poultry flocks.
- Caveat: German explicitly describes general animal-health surveillance, while Portuguese phrases this as general sanitary structures enabling adequate control. These are related but not identical institutional descriptions; a veterinary/legal reviewer should check the requirement's precise scope. Both excerpts end after criterion a, not the complete list.

## Sample 38: English -> Russian

- Dataset: `google_patents`; case: `ru-2`.
- Document: `RU-2767652-C2`; source ID: `within-document:abstract:en-ru:RU-2767652-C2`.
- Manifest line: 5604; raw source-alignment link: 2 (1-based).
- Source sentence 2; target sentence 1. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
SUBSTANCE: invention relates to organic compounds.
~~~~

### Target Text (Russian)

~~~~text
Изобретение относится к области органических соединений.
~~~~

### Copilot Review

- Verdict: **Aligned invention field**. Score: **9/10**. Confidence: high.
- Meaning comparison: both locate the invention in the field of organic compounds. Russian does not introduce a more specific compound, use or effect.
- Caveat: the English section label "SUBSTANCE:" is not repeated in Russian. This minor presentation difference does not change the technical proposition; the sentence is also too general to validate nearby compound definitions.

## Sample 39: English -> Russian

- Dataset: `google_patents`; case: `ru-3`.
- Document: `RU-2737893-C2`; source ID: `within-document:abstract:en-ru:RU-2737893-C2`.
- Manifest line: 5552; raw source-alignment link: 2 (1-based).
- Source sentence 2; target sentence 1. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
SUBSTANCE: present invention relates to a nanoparticle, a composition, a preparation of eye drops and an applicator.
~~~~

### Target Text (Russian)

~~~~text
Настоящее изобретение относится к наночастице, композиции, препарату глазных капель и аппликатору.
~~~~

### Copilot Review

- Verdict: **Aligned invention entities**. Score: **9/10**. Confidence: high.
- Meaning comparison: nanoparticle, composition, eye-drop preparation and applicator are all retained in the same invention statement; no list item is visibly missing or replaced.
- Caveat: the English "SUBSTANCE:" section label is absent on the Russian side. The wording "preparation" refers to the eye-drop product here; this span does not specify a preparation/manufacturing process.

## Sample 40: English -> Chinese

- Dataset: `google_patents`; case: `zh-2`.
- Document: `CN-103889983-A`; source ID: `within-document:abstract:en-zh:CN-103889983-A`.
- Manifest line: 5711; raw source-alignment link: 1 (1-based).
- Source sentence 1; target sentence 1. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
2-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}ethan-1-amine; 3- aminopropyl 4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidine-1-carboxylate; 1-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}-4- (dimethylamino)butan-1-one; 5-amino-1-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3- yl]piperidin-1-yl}pentan-1-one; N-(2-aminoethyl)-4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]piperidine-1-carboxamide; N-(3-aminopropyl)-4-[1-(4-chlorophenyl)-1H- pyrrolo[2,3-c]pyridin-3-yl]piperidine-1-carboxamide; 4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]-N-[3-(dimethylamino)propyl]piperidine-1-carboxamide; 1-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)piperazine; 4-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)morpholine; 1-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)-1,4-diazepane; ethyl 1- [1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylate; ethyl 1-[1-(4- methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylate; 1-[1-(4- chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylic acid; N-(2- aminoethyl)-1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxamide; 4-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin-4 yl}carbonyl)morpholine; 1-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin- 4-yl}carbonyl)piperazine; {4-[1-(4-methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin- 3-yl}methanol; {4-[1-(4-methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin-2-yl}methanol; [(3R)-4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin-3- yl]methanol; methyl 4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholine-3- carboxylate; N-(2-aminoethyl)-4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]morpholine-3-carboxamide; 2-{4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]morpholin-3-yl}ethan-1-ol; methyl 1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]piperidine-2-carboxylate; N-(2-aminoethyl)-1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4- c]pyridin-3-yl]piperidine-2-carboxamide; 1-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4- c]pyridin-3-yl]piperidin-2-yl}carbonyl)piperazine; 4-[1-(4-methylphenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]morpholine; 1-(4-chlorophenyl)-3-(piperidin-4-yl)-1H-pyrrolo[2,3-c]pyridin-4- ol; N-butyl-1-(4-chlorophenyl)-N-methyl-1H-pyrazolo[3,4-c]pyridin-3-amine; 1-[4- (fluoromethyl)phenyl]-3-(oxan-4-yl)-1H-pyrazolo[3,4-c]pyridine; and 3-({4-[1-(4- chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin-1-yl}methyl)pyridine are useful for the inhibition of SSAO activity.
~~~~

### Target Text (Chinese)

~~~~text
2-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}乙-1-胺；4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酸3-氨基丙酯；1-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}-4-(二甲氨基)丁-1-酮；5-氨基-1-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}戊-1-酮；N-(2-氨基乙基)-4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酰胺；N-(3-氨基丙基)-4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酰胺；4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]-N-[3-(二甲氨基)丙基]哌啶-1-甲酰胺；1-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)哌嗪；4-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)吗啉；1-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)-1,4-二氮杂环庚烷；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸乙酯；1-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸乙酯；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸；N-(2-氨基乙基)-1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酰胺；4-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4yl}羰基)吗啉；1-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-基}羰基)哌嗪；{4-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基}甲醇；{4-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-2-基}甲醇；[(3R)-4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基]甲醇；4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-甲酸甲酯；N-(2-氨基乙基)-4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-甲酰胺；2-{4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基}乙-1-醇；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-甲酸甲酯；N-(2-氨基乙基)-1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-甲酰胺；1-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-基}羰基)哌嗪；4-[1-(4-甲基苯基)-1H-吡咯并[2,3-c]吡啶-3-基]吗啉；1-(4-氯苯基)-3-(哌啶-4-基)-1H-吡咯并[2,3-c]吡啶-4-醇；N-丁基-1-(4-氯苯基)-N-甲基-1H-吡唑并[3,4-c]吡啶-3-胺；1-[4-(氟甲基)苯基]-3-(噁烷-4-基)-1H-吡唑并[3,4-c]吡啶；和3-({4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-1-基}甲基)吡啶用于抑制SSAO活性。
~~~~

### Copilot Review

- Verdict: **Mostly corresponding chemical enumeration**. Score: **8/10**. Confidence: high on passage identity, moderate on exact chemical nomenclature.
- Meaning comparison: the ordered pyrrolo/pyrazolopyridine compound families, representative amine/amide/ester alternatives, the explicit (3R) entry and the concluding SSAO-inhibition use correspond.
- Caveat: the long extracted names contain broken locant spacing and a malformed "4 yl"/"4yl" region. Those prevent a claim of fully lossless structure equivalence from this linguistic inspection. The complete original segments are retained; neither is truncated for presentation.

## Sample 41: English -> Chinese

- Dataset: `google_patents`; case: `zh-3`.
- Document: `TW-201519892-A`; source ID: `within-document:abstract:en-zh:TW-201519892-A`.
- Manifest line: 5853; raw source-alignment link: 2 (1-based).
- Source sentence 2; target sentence 1. Sentence numbers are 1-based within each full input.

### Source Text (English)

~~~~text
The subject invention also provides a pharmaceutical composition comprising an amount of laquinimod and at least one of 2-chloro-6-(3-(ethyl(phenyl)amino)-2-hydroxy-N-methyl-3-oxopropanamido)benzoic acid (BH-3-HLAQ), 5-Chloro-4-hydroxy-1-methylquinolin-2(1H)-one (MCQ), 5-Chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylic acid (MCQCA), Methyl 5-chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylate (MCQME), N-Ethylaniline (NEA), and Ethyl 5-chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylate (MCQEE).
~~~~

### Target Text (Chinese)

~~~~text
本發明提供拉喹莫德鈉(laquinimod sodium)結晶粒子之混合物，其中(i)佔總體積量90%或90%以上之拉喹莫德鈉粒子具有40微米或40微米以下之粒徑或(ii)佔總體積量50%或50%以上之拉喹莫德鈉粒子具有15微米或15微米以下之粒徑，且其中：a)該混合物具有0.2g/mL至0.4g/mL之容積密度；b)該混合物具有0.40g/mL至0.7g/mL之敲緊密度；c)該混合物中重金屬之量相對於拉喹莫德鈉重量計不超過0.002%的重金屬；d)該混合物中5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉(MCQ)之量如由HPLC所量測相對於拉喹莫德鈉之量不超過0.15%；e)該混合物中5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉-3-甲酸(MCQCA)之量如由HPLC所量測相對於拉喹莫德鈉之量不超過0.15%；或f)該混合物中5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉-3-甲酸甲酯(MCQME)之量如由HPLC所量測相對於拉喹莫德鈉之量不超過0.12%。
~~~~

### Copilot Review

- Verdict: **Wrong proposition despite shared pharmaceutical subject matter**. Score: **2/10**. Confidence: high.
- Meaning comparison: English describes a pharmaceutical composition containing laquinimod and at least one of six named substances. Chinese describes a mixture of crystalline laquinimod sodium particles with particle-size distributions, bulk/tapped densities, heavy-metal and HPLC impurity limits.
- Issue: the numerical particle-size, density and impurity specifications are absent from this English span, while the full six-substance composition list is not reproduced as such in Chinese. Shared laquinimod/MCQ names do not make these clauses translation equivalents. No claim is made here about where every missing counterpart occurs elsewhere in the document.
