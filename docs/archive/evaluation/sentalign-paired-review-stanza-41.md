# SentAlign Paired Review: Previous Versus Stanza

Historical review. For current setup and usage, see the
[evaluation guide](../../evaluation-metrics.md).

Comparison report: [reports/real_document_metrics/sentalign_stanza_alignment_comparison_20261202.json](../../../reports/real_document_metrics/sentalign_stanza_alignment_comparison_20261202.json)
Comparison snapshot SHA-256: `3534fef7c3e971d3990f4dac3ed59a6cc2469a9ed851891fa9963c6d1fb5b1a6`

## Method

The same 41 previously reviewed source passages are the fixed review units. Each new
unit contains all actual Stanza/cap-4 links overlapping the original source content,
including source-only gaps. Punctuation-only overlap with an adjacent unit is ignored.
No new matches are manually regrouped or repaired, and all displayed text is original.
One source passage can now cover several links; its rating considers those links
individually, including their missing or extra content, not just their concatenation.

Scores are subjective Copilot semantic-correspondence ratings, not COMET, probabilities,
independent human labels, or an accuracy estimate. Scale: 10 fully corresponding;
8-9 mostly corresponding; 6-7 substantive local omission/ambiguity; 4-5 substantial
coverage mismatch; 2-3 wrong clauses; 1 unmatched or no useful correspondence.
The previous published scores are retained. The earlier threshold <=7 still means
needs attention. These are targeted, dependent examples with repeated cases/links.

Source anchoring means a former target overhang may now be a separate unmatched target
outside this cohort. Therefore the all-case coverage audit remains necessary; cleaner
selected pairs do not imply that the full document has been recovered.

## Summary

**Verdict: no convincing overall winner; retain the previous setup as the default.**
Stanza fixes several clear wrong-clause/overhang errors, but introduces losses elsewhere.
The small numerical advantage for the previous setup is not a statistically established difference.

| Measure | Previous | Stanza, cap 4 |
| --- | ---: | ---: |
| Mean of the same 41 source-anchored review units | **7.95 / 10** | **7.88 / 10** |
| Rating total / number of units | 326 / 41 | 323 / 41 |
| Mean giving each of the 21 represented cases equal weight | 8.04 / 10 | 7.90 / 10 |
| Units needing attention, score <=7 | 12 / 41 | 11 / 41 |

The new setup improves **6** units, worsens **8**, and ties **27**. Fewer units below the
threshold does not mean a higher mean: some new failures are severe. There are **5 cases
with a higher new mean, 5 with a lower new mean, and 11 tied**. Case means summarize only
the selected passages, not every link in a document; unequal numbers of samples and repeated
links make the weighting important. Neither averaging method establishes population accuracy.

This compares the completed **24-case `stanza_original_cap` variant**, with maximum
concatenation **4**, against the saved original spaCy/SentAlign results. It does **not** rate
the expanded-cap-8 experiment, which was still incomplete when this review was prepared.
The encoder and input documents are held fixed; no new translation or COMET run is used.
The baseline ratings are from the [previous scored review](sentalign-manual-review-10-pairs.md).

### Case By Case

The numbers below are arithmetic means of the inspected sample ratings, not model scores.
Winner means only the higher mean within that selected case. Sample numbers refer to the
table and full original-text comparisons below.

| Case | Direction | Samples | Previous mean | Stanza mean | Higher mean |
| --- | --- | ---: | ---: | ---: | --- |
| de-1 | en-de | 2 | 9.00 | 5.00 | Previous |
| en-1 | de-en | 1 | 9.00 | 9.00 | Tie |
| es-1 | en-es | 3 | 8.33 | 8.33 | Tie |
| fr-1 | en-fr | 3 | 6.67 | 8.00 | Stanza |
| ja-1 | fr-ja | 6 | 7.17 | 8.17 | Stanza |
| pt-1 | fr-pt | 3 | 9.00 | 9.00 | Tie |
| ru-1 | en-ru | 1 | 7.00 | 8.00 | Stanza |
| zh-1 | en-zh | 1 | 10.00 | 10.00 | Tie |
| fr-3 | de-fr | 4 | 6.75 | 5.00 | Previous |
| ja-3 | en-ja | 5 | 9.00 | 10.00 | Stanza |
| ja-2 | fr-ja | 1 | 10.00 | 10.00 | Tie |
| fr-2 | en-fr | 2 | 8.00 | 5.50 | Previous |
| de-3 | en-de | 1 | 6.00 | 6.00 | Tie |
| en-2 | de-en | 1 | 9.00 | 9.00 | Tie |
| en-3 | de-en | 1 | 9.00 | 9.00 | Tie |
| pt-2 | de-pt | 1 | 9.00 | 5.00 | Previous |
| pt-3 | de-pt | 1 | 8.00 | 6.00 | Previous |
| ru-2 | en-ru | 1 | 9.00 | 9.00 | Tie |
| ru-3 | en-ru | 1 | 9.00 | 9.00 | Tie |
| zh-2 | en-zh | 1 | 8.00 | 8.00 | Tie |
| zh-3 | en-zh | 1 | 2.00 | 9.00 | Stanza |

### What Actually Changed

- **Clear improvements:** sample 12 fixes B/formula (1) being paired to X/formula (2)
	(2 -> 9); sample 17 removes the extra Ar definition (4 -> 9); sample 41 now pairs the
	laquinimod composition with the correct Chinese composition (2 -> 9).
- **Better boundaries, not complete recovery:** sample 04 recovers the cell parameters
	(4 -> 8); sample 10 separates three corresponding capacitor statements (5 -> 10), but
	their former extra STEM-EDS target passage is now unmatched. Do not call that missing
	procedure successfully aligned.
- **New serious regressions:** sample 01 becomes unmatched (9 -> 1); sample 26 breaks an
	HTML chemical list into a short paired fragment and nine source-only fragments (7 -> 2).
	Samples 09/16 pair a long German formulation with only its French opening fragment.
- **New over-grouping:** samples 18/31 now include unmatched source star-2/q2 definitions
	around their otherwise corresponding q3/q4 clauses (9 -> 6 each). Samples 36 and 37 also
	have source clauses with no counterpart inside their actual new link.
- **Not independent fixes/failures:** samples 09/16, 12/17 and 18/31 reuse the same new link
	within their respective case. Their full texts are repeated below deliberately to preserve
	the original 41-unit cohort, not to imply independent evidence.

### Whole-Case Safeguard

The [24-case coverage audit](sentalign-stanza-test-run-20261202.md) remains part of the
decision. Pooled paired-source text rises from **59.74% to 72.63%**, and paired-reference
text from **64.18% to 73.32%**, but coverage alone does not establish correct matching.
For example, `en-1` ties on its selected opening passage yet its full-document coverage
falls from 100%/100% to 55.96%/43.67%. The new 285-word English sentence exceeds the unchanged
110-word alignment limit. Conversely, `zh-3` fixes its selected composition but does not
recover its entire first crystal-specification passage.

The original no-pair cases `de-2`, `es-2` and `es-3` cannot appear among the original 41 paired
samples. They are not successes hidden by this review: the full-case audit includes them;
`de-2` gains only 3.82%/4.77% paired source/reference text and both Spanish cases remain at
zero. The source and reference sentence inventories retain the original input content;
unmatched means not paired, not deleted from the source document.

**Recommendation:** keep Stanza optional. The next generalized issues to investigate are
HTML/formula-safe segmentation and the interaction between learned sentence lengths and
the existing word limit. Do not choose a backend by language or vocabulary based on these
few examples, or increase merge size and assume that quality improves. No such alignment
behavior was changed for this review.

## Scores

| Sample | Case | Direction | Previous | Stanza, cap 4 | Assessment |
| --- | --- | --- | ---: | ---: | --- |
| 01 | de-1 | en-de | 9 | 1 | Worse: the long semiconductor-contacting passage is now source-only. Keeping the original source in the denominator exposes this loss. |
| 02 | en-1 | de-en | 9 | 9 | Tie: heading and first recital correspond in separate links. This says nothing about the later, now-unmatched legal provisions in the same case. |
| 03 | es-1 | en-es | 8 | 8 | Tie: both industrial wastewater and potable-water applications correspond; the same wording/terminology limitations remain. |
| 04 | fr-1 | en-fr | 4 | 8 | Better: a, b, c and beta are now together with the French cell-parameter passage. Still a fragment ending at gamma, not a clean complete crystallographic statement. |
| 05 | ja-1 | fr-ja | 10 | 10 | Tie: low pretilt, AC-afterimage suppression, film and display element all correspond. |
| 06 | pt-1 | fr-pt | 9 | 9 | Tie: EEA heading, authority and amendment recital remain corresponding across two actual links; numbering artifacts remain minor. |
| 07 | ru-1 | en-ru | 7 | 8 | Better: the incomplete Russian claim-count fragment is no longer attached to the effect. English scale versus Russian carbon deposits still warrants a terminology check. |
| 08 | zh-1 | en-zh | 10 | 10 | Tie: the opening liquid-crystal agent, film and display proposition remains corresponding. Later wrong formula pairings in this case are outside this sample. |
| 09 | fr-3 | de-fr | 7 | 3 | Worse: almost the entire German blend/formula/attachment passage is paired with only the opening French fragment, ending in untranslated bzw. Same new link as sample 16. |
| 10 | ja-3 | en-ja | 5 | 10 | Better: capacitor construction, perovskite main component and element groups each have their own corresponding link. The former target STEM-EDS overhang is now outside these links and unmatched, not recovered. |
| 11 | ja-2 | fr-ja | 10 | 10 | Tie: the motor-neuron degeneration inhibitor proposition corresponds. |
| 12 | ja-1 | fr-ja | 2 | 9 | Better: B/formula (1) is now with Japanese B/formula (1), alongside correctly corresponding A definitions; no longer paired with X/formula (2). Same new link as sample 17. |
| 13 | ja-3 | en-ja | 10 | 10 | Tie: a3 preserves the half-value-width construction, exclusion and 0.002 interval width. |
| 14 | fr-1 | en-fr | 7 | 7 | Tie: the correct forms are together, but French still omits the explicit 1:1 ratio for the final L-proline hemihydrate. Alignment cannot repair that original-text defect. |
| 15 | fr-2 | en-fr | 9 | 9 | Tie: breakthrough capacity, sorption/desorption rates, corrosion and regeneration correspond. |
| 16 | fr-3 | de-fr | 6 | 3 | Worse: the large source now has only the short French blend introduction, rather than its full explanatory counterpart. Oligomer scope is not recovered. Same new link as sample 09. |
| 17 | ja-1 | fr-ja | 4 | 9 | Better: the actual new link contains A and B on both sides; the previous extra Ar-definition passage is no longer attached. Minor open-parenthesis artifact remains. Same new link as sample 12. |
| 18 | ja-1 | fr-ja | 9 | 6 | Worse: the previously clean q3 definition is inside a larger source link also containing the star-2 and q2 definitions, absent from its Japanese side. q3/q4 themselves correspond. Same new link as sample 31. |
| 19 | ja-3 | en-ja | 10 | 10 | Tie: a4 preserves half-value width divided by the concentration-ratio arithmetic mean. |
| 20 | de-3 | en-de | 6 | 6 | Tie: corresponding chemical enumeration, but the original malformed German names/brackets and lost piperazinyl unit remain. This is not a segmentation repair. |
| 21 | de-1 | en-de | 9 | 9 | Tie: at least 70 and especially 200 micrometres correspond; the original um typography remains. |
| 22 | en-2 | de-en | 9 | 9 | Tie: unrestricted cabotage permission under point 5 corresponds, with cleaner grouping. No score increase solely for a boundary change. |
| 23 | en-3 | de-en | 9 | 9 | Tie: substance list, 0.005 percent threshold and PCB-equipment definition remain together with their English counterparts. |
| 24 | es-1 | en-es | 9 | 9 | Tie: the multifunctional plant's separation and wastewater-treatment purpose corresponds. |
| 25 | es-1 | en-es | 8 | 8 | Tie: screen identifiers 10-14, vibration and motor 15 correspond; the earlier equipment/sludge wording concern remains. |
| 26 | fr-2 | en-fr | 7 | 2 | Worse: only the first formula fragment is paired with the whole French preparation sentence; nine following source fragments are unmatched. HTML-formula splitting makes the original scope ambiguity secondary. |
| 27 | fr-1 | en-fr | 9 | 9 | Tie: claim 2's substantially pure structures condition corresponds; French extraction spelling is unchanged. |
| 28 | fr-3 | de-fr | 5 | 5 | Tie: the correct copolymer passage is selected, but the original French formulas still introduce C in SCO2X instead of SO2X. |
| 29 | fr-3 | de-fr | 9 | 9 | Tie: the possibility of statistical copolymers with partially fluorinated and nonfluorinated units corresponds. The following block-copolymer link is not part of this source anchor. |
| 30 | ja-1 | fr-ja | 9 | 9 | Tie: the liquid-crystal alignment agent contains A and B on both sides. |
| 31 | ja-1 | fr-ja | 9 | 6 | Worse: q4 itself corresponds, but its actual new link also brings in unmatched source star-2/q2 definitions. Do not silently crop that source overhang. Same new link as sample 18. |
| 32 | ja-3 | en-ja | 10 | 10 | Tie: a1 preserves the arithmetic mean and its belonging-section definition. |
| 33 | ja-3 | en-ja | 10 | 10 | Tie: a2 preserves half the relative frequency and the defined half-value. |
| 34 | pt-1 | fr-pt | 9 | 9 | Tie: the legal recital retains decision 2004/11/EC, dates, directives and 2004/2005; adjoining recital numbering remains harmless. |
| 35 | pt-1 | fr-pt | 9 | 9 | Tie: decision 2004/57/EC, continued trials, named species, directives and incorporation into the agreement correspond. |
| 36 | pt-2 | de-pt | 9 | 5 | Worse: the new source link includes the PCB-equipment definition after the substance list, but Portuguese stops at b). A formerly cleaner definition now has substantial source overhang. |
| 37 | pt-3 | de-pt | 8 | 6 | Worse: both sides introduce disease-free criteria, but the German link additionally states the animal-health-surveillance requirement while Portuguese stops at a). |
| 38 | ru-2 | en-ru | 9 | 9 | Tie: the field of organic compounds corresponds; the English SUBSTANCE label is only metadata. |
| 39 | ru-3 | en-ru | 9 | 9 | Tie: nanoparticle, composition, eye-drop preparation and applicator all correspond. |
| 40 | zh-2 | en-zh | 8 | 8 | Tie: the same broad chemical enumeration is retained, including the original truncated English ending and longer Chinese continuation. No claim of repaired text or certified molecule-by-molecule accuracy. |
| 41 | zh-3 | en-zh | 2 | 9 | Better: the English laquinimod composition is now with the corresponding Chinese composition and six named constituents, not the sodium-crystal particle specifications. |

## Sample 01: en-de

Case: `de-1`; document: `WO-2021259536-A3`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 3:

Source (English):

Sentence 2:

~~~~text
are applied, in contrast to screen printing, with a stencil without a supporting screen so that there are no functionally detectable cavities in the connecting layer (26).
~~~~

Reference (German):

Sentence 2:

~~~~text
im Gegensatz zum Siebdruck, mit einer Schablone ohne tragendes Sieb aufgetragen werden, sodass keine funktional feststellbaren Hohlräume in der Verbindungsschicht (26) vorhanden sind.
~~~~


### Stanza, cap 4

Raw link 2:

Source (English):

Sentence 1:

~~~~text
In order to achieve improved switching behavior and a higher maximum current density, it is proposed that, in a method for contacting a power semiconductor device (2) with a substrate (4), the power semiconductor device (2) has, on a side (8) facing the substrate (4), at least two contact regions (10, 12) which are electrically isolated from each other, wherein the at least two electrically isolated contact regions (10, 12) of the power semiconductor device (2) are integrally bonded to the substrate (4) by means of a structured, in particular metal, connecting layer (26) which comprises at least two sintering layers (20, 24, 36), wherein the at least two sintering layers (20, 24, 36) are substantially closed, i.e. are applied, in contrast to screen printing, with a stencil without a supporting screen so that there are no functionally detectable cavities in the connecting layer (26).
~~~~

Reference (German):

**Unmatched: no text on this side.**


## Sample 02: de-en

Case: `en-1`; document: `jrc22004D0121`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (German):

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

Reference (English):

Sentence 1:

~~~~text
Decision of the EEA Joint Committee of 24 September 2004 amending Annex I (Veterinary and phytosanitary matters) to the EEA Agreement THE EEA JOINT COMMITTEE, Having regard to the Agreement on the European Economic Area, as amended by the Protocol adjusting the Agreement on the European Economic Area, hereinafter referred to as "the Agreement", and in particular Article 98 thereof, (1) Annex I to the Agreement was amended by Decision of the EEA Joint Committee No 68/2004 of 4 May 2004 [1]. (
~~~~


### Stanza, cap 4

Raw link 1:

Source (German):

Sentence 1:

~~~~text
Beschluss des Gemeinsamen EWR-Ausschusses vom 24. September 2004 zur Änderung des Anhangs I (Veterinärwesen und Pflanzenschutz) des EWR-Abkommens DER GEMEINSAME EWR-AUSSCHUSS — gestützt auf das Abkommen über den Europäischen Wirtschaftsraum, geändert durch das Anpassungsprotokoll zum Abkommen über den Europäischen Wirtschaftsraum, im Folgenden "Abkommen" genannt, insbesondere auf Artikel 98, (1)
~~~~

Reference (English):

Sentence 1:

~~~~text
Decision of the EEA Joint Committee of 24 September 2004 amending Annex I (Veterinary and phytosanitary matters) to the EEA Agreement THE EEA JOINT COMMITTEE, Having regard to the Agreement on the European Economic Area, as amended by the Protocol adjusting the Agreement on the European Economic Area, hereinafter referred to as "the Agreement", and in particular Article 98 thereof, (1)
~~~~

Raw link 2:

Source (German):

Sentence 2:

~~~~text
Anhang I des Abkommens wurde durch den Beschluss des Gemeinsamen EWR-Ausschusses Nr. 68/2004 vom 4.
~~~~

Sentence 3:

~~~~text
Mai 2004 [1] geändert.
~~~~

Reference (English):

Sentence 2:

~~~~text
Annex I to the Agreement was amended by Decision of the EEA Joint Committee No 68/2004 of 4 May 2004 [1].
~~~~


## Sample 03: en-es

Case: `es-1`; document: `WO-2012163308-A2`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (English):

Sentence 2:

~~~~text
The invention is an integral, multi-functional plant that is suitable for treating two types of water, i.e.
~~~~

Sentence 3:

~~~~text
industrial wastewater, particularly water from the oil sector such as, inter alia, production water and peripheral water channeled from locations and platforms, as well as for treating water intended for human use in any region and for making same drinkable.
~~~~

Reference (Spanish):

Sentence 2:

~~~~text
Como su nombre del invento lo expresa todo, en su novedad es integral y multifuncional porque esta planta es apta para tratar dos tipos de agua como son las aguas residuales industriales, en especial las del sector petrolero como son aguas de producción, aguas perimetrales canalizadas de locaciones y plataformas entre otras, también sirve para tratar y potabilizar agua para consumo humano en cualquier región.
~~~~


### Stanza, cap 4

Raw link 2:

Source (English):

Sentence 2:

~~~~text
The invention is an integral, multi-functional plant that is suitable for treating two types of water, i.e. industrial wastewater, particularly water from the oil sector such as, inter alia, production water and peripheral water channeled from locations and platforms, as well as for treating water intended for human use in any region and for making same drinkable.
~~~~

Reference (Spanish):

Sentence 2:

~~~~text
Como su nombre del invento lo expresa todo, en su novedad es integral y multifuncional porque esta planta es apta para tratar dos tipos de agua como son las aguas residuales industriales, en especial las del sector petrolero como son aguas de producción, aguas perimetrales canalizadas de locaciones y plataformas entre otras, también sirve para tratar y potabilizar agua para consumo humano en cualquier región.
~~~~


## Sample 04: en-fr

Case: `fr-1`; document: `CA-2924318-C`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 12:

Source (English):

Sentence 11:

~~~~text
The crystalline structure EtOH (form SA-1) having the formula lc: characterized by one or more of the unit cell parameters substantially equal to the following: Cell dimensions: a = 11.519(1) .ANG.
~~~~

Sentence 12:

~~~~text
b = 4.799(1) .ANG.
~~~~

Reference (French):

Sentence 8:

~~~~text
La structure cristalline EtOH (forme SA-1) avec pour formule lc: caractérisée par au moins un des paramètres dune cellule unitaire étant essentiellement égal à : dimensions cellulaires : a = 11,519(1) angströms, b = 4,799(1) angströms c = 22,648(1) angströms, alpha = degrés, bêta = 94,58(1) degrés, gamma = degrés; groupe despace = P2 1 molécules/unité asymétrique 1, où la température de ladite structure cristalline est à -50 degrés Celsius et qui est caractérisée par des coordonnées atomiques fractionnaires essentiellement telles quelles sont énumérées dans le tableau 6.
~~~~


### Stanza, cap 4

Raw link 10:

Source (English):

Sentence 6:

~~~~text
4. The crystalline structure EtOH (form SA-1) having the formula lc: characterized by one or more of the unit cell parameters substantially equal to the following: Cell dimensions: a = 11.519(1) .ANG. b = 4.799(1) .ANG. c = 22.648(1).
~~~~

Sentence 7:

~~~~text
ANG.
~~~~

Sentence 8:

~~~~text
.alpha.
~~~~

Sentence 9:

~~~~text
= - degrees .beta. = 94.58(1) degrees .gamma.
~~~~

Reference (French):

Sentence 12:

~~~~text
La structure cristalline EtOH (forme SA-1) avec pour formule lc: caractérisée par au moins un des paramètres dune cellule unitaire étant essentiellement égal à : dimensions cellulaires : a = 11,519(1) angströms, b = 4,799(1) angströms c = 22,648(1) angströms, alpha = degrés, bêta = 94,58(1) degrés, gamma = degrés;
~~~~


## Sample 05: fr-ja

Case: `ja-1`; document: `WO-2025205807-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (French):

Sentence 1:

~~~~text
L'invention concerne un agent d'alignement de cristaux liquides capable d'obtenir un film d'alignement de cristaux liquides avec lequel un angle de pré-inclinaison faible est obtenu et une image rémanente CA est supprimée, un film d'alignement de cristaux liquides obtenu à partir de l'agent d'alignement de cristaux liquides, et un élément d'affichage à cristaux liquides utilisant le film d'alignement de cristaux liquides.
~~~~

Reference (Japanese):

Sentence 1:

~~~~text
低いプレチルト角が得られ、且つ、ＡＣ残像を抑制できる液晶配向膜が得られる液晶配向剤、該液晶配向剤から得られる液晶配向膜、及び該液晶配向膜を用いた液晶表示素子を提供する。
~~~~


### Stanza, cap 4

Raw link 1:

Source (French):

Sentence 1:

~~~~text
L'invention concerne un agent d'alignement de cristaux liquides capable d'obtenir un film d'alignement de cristaux liquides avec lequel un angle de pré-inclinaison faible est obtenu et une image rémanente CA est supprimée, un film d'alignement de cristaux liquides obtenu à partir de l'agent d'alignement de cristaux liquides, et un élément d'affichage à cristaux liquides utilisant le film d'alignement de cristaux liquides.
~~~~

Reference (Japanese):

Sentence 1:

~~~~text
低いプレチルト角が得られ、且つ、ＡＣ残像を抑制できる液晶配向膜が得られる液晶配向剤、該液晶配向剤から得られる液晶配向膜、及び該液晶配向膜を用いた液晶表示素子を提供する。
~~~~


## Sample 06: fr-pt

Case: `pt-1`; document: `jrc22004D0121`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (French):

Sentence 1:

~~~~text
Décision du Comité mixte de l'EEE du 24 septembre 2004 modifiant l'annexe I (Questions vétérinaires et phytosanitaires) de l'accord EEE LE COMITÉ MIXTE DE L'EEE, vu l'accord sur l'Espace économique européen, modifié par le protocole portant adaptation de cet accord, ci-après dénommé "l'accord", et notamment son article 98, considérant ce qui suit: (1) L'annexe I de l'accord a été modifiée par la décision du Comité mixte de l'EEE no 68/2004 du 4 mai 2004 [1]. (
~~~~

Reference (Portuguese):

Sentence 1:

~~~~text
Decisão do Comité Misto do EEE de 24 de Setembro de 2004 que altera o anexo I (Questões veterinárias e fitossanitárias) do Acordo EEE O COMITÉ MISTO DO EEE, Tendo em conta o Acordo sobre o Espaço Económico Europeu, tal como alterado pelo protocolo que adapta o Acordo sobre o Espaço Económico Europeu, a seguir designado "o acordo", nomeadamente o artigo 98.o, Considerando o seguinte: (1) O anexo I do acordo foi alterado pela Decisão do Comité Misto do EEE n.o 68/2004 de 4 de Maio de 2004 [1]. (
~~~~


### Stanza, cap 4

Raw link 1:

Source (French):

Sentence 1:

~~~~text
Décision du Comité mixte de l'EEE du 24 septembre 2004 modifiant l'annexe I (Questions vétérinaires et phytosanitaires) de l'accord EEE LE COMITÉ MIXTE DE L'EEE, vu l'accord sur l'Espace économique européen, modifié par le protocole portant adaptation de cet accord, ci-après dénommé "l'accord", et notamment son article 98, considérant ce qui suit: (1)
~~~~

Reference (Portuguese):

Sentence 1:

~~~~text
Decisão do Comité Misto do EEE de 24 de Setembro de 2004 que altera o anexo I (Questões veterinárias e fitossanitárias) do Acordo
~~~~

Sentence 2:

~~~~text
EEE O COMITÉ MISTO DO EEE, Tendo em conta o Acordo sobre o Espaço Económico Europeu, tal como alterado pelo protocolo que adapta o Acordo sobre o Espaço Económico Europeu, a seguir designado "o acordo", nomeadamente o artigo 98.o, Considerando o seguinte: (1)
~~~~

Raw link 2:

Source (French):

Sentence 2:

~~~~text
L'annexe I de l'accord a été modifiée par la décision du Comité mixte de l'EEE no 68/2004 du 4 mai 2004 [1].
~~~~

Sentence 3:

~~~~text
(2)
~~~~

Reference (Portuguese):

Sentence 3:

~~~~text
O anexo I do acordo foi alterado pela Decisão do Comité Misto do EEE n.o 68/2004 de 4 de Maio de 2004 [1]. (2)
~~~~


## Sample 07: en-ru

Case: `ru-1`; document: `RU-2698683-C2`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 19:

Source (English):

Sentence 18:

~~~~text
EFFECT: technical result of group of inventions is to reduce or eliminate deposition of soot and scale on edges of holes, resulting in preventing clogging of media cells.
~~~~

Reference (Russian):

Sentence 17:

~~~~text
Техническим результатом группы изобретений является обеспечение возможности уменьшения или исключения осаждения сажи и нагара на кромках отверстий, в результате чего предотвращается забивание сот носителя.
~~~~

Sentence 18:

~~~~text
3 н.
~~~~


### Stanza, cap 4

Raw link 19:

Source (English):

Sentence 18:

~~~~text
EFFECT: technical result of group of inventions is to reduce or eliminate deposition of soot and scale on edges of holes, resulting in preventing clogging of media cells.
~~~~

Reference (Russian):

Sentence 17:

~~~~text
Техническим результатом группы изобретений является обеспечение возможности уменьшения или исключения осаждения сажи и нагара на кромках отверстий, в результате чего предотвращается забивание сот носителя.
~~~~


## Sample 08: en-zh

Case: `zh-1`; document: `TW-202602862-A`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (English):

Sentence 1:

~~~~text
Provided are a liquid crystal alignment agent capable of obtaining a liquid crystal alignment film with which a low pretilt angle is obtained and AC afterimage is suppressed, a liquid crystal alignment film obtained from the liquid crystal alignment agent, and a liquid crystal display element using the liquid crystal alignment film.
~~~~

Reference (Chinese):

Sentence 1:

~~~~text
提供可得到能夠得到低預傾角，且能夠抑制AC殘像之液晶配向膜之液晶配向劑、由該液晶配向劑得到之液晶配向膜、及使用該液晶配向膜之液晶顯示元件。
~~~~


### Stanza, cap 4

Raw link 1:

Source (English):

Sentence 1:

~~~~text
Provided are a liquid crystal alignment agent capable of obtaining a liquid crystal alignment film with which a low pretilt angle is obtained and AC afterimage is suppressed, a liquid crystal alignment film obtained from the liquid crystal alignment agent, and a liquid crystal display element using the liquid crystal alignment film.
~~~~

Reference (Chinese):

Sentence 1:

~~~~text
提供可得到能夠得到低預傾角，且能夠抑制AC殘像之液晶配向膜之液晶配向劑、由該液晶配向劑得到之液晶配向膜、及使用該液晶配向膜之液晶顯示元件。
~~~~


## Sample 09: de-fr

Case: `fr-3`; document: `WO-2008034399-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (German):

Sentence 2:

~~~~text
Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> (Ar=beliebiger Arylrest, Ar<SUB>F</SUB>=beliebiger teilfluorierter Arylrest (Polymer- oder Oligomerwiederholungseinheit), m=4-1000, n=0,1m bis 4m, X=HaI, OH, OMe, NR<SUB>1</SUB>R<SUB>2</SUB>, OR<SUB>1</SUB> mit Me=beliebiges Metallkation oder Ammoniumkation, und wobei R<SUB>1</SUB> und/oder R<SUB>2</SUB> für Wasserstoff oder einen beliebigen Aryl- oder Alkylrest steht), wobei die Sulfonatgruppe entweder direkt am Aromaten oder über einen Alkyl- oder Perfluoralkylspacer an die aromatische Hauptkette angebunden ist, mit phosphonierten Polymeren oder Oligomeren Ar<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB> bzw. (
~~~~

Sentence 3:

~~~~text
Ar<SUB>F</SUB>)<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB>, wobei die Phosponatgruppe entweder direkt am Aromaten oder über einen Alkyl- oder Perfluoralkylspacer an die aromatische Hauptkette angebunden ist. (
~~~~

Reference (French):

Sentence 2:

~~~~text
Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> (Ar=reste aryle quelconque, Ar<SUB>F</SUB>=reste aryle partiellement fluoré quelconque (unité récurrente de polymère ou oligomère), m=4-1000, n=0,1m bis 4m, X=HaI, OH, OMe, NR<SUB>1</SUB>R<SUB>2</SUB>, OR<SUB>1</SUB> où Me=cation métallique quelconque ou cation d'ammonium, et R<SUB>1</SUB> et/ou R<SUB>2</SUB> représentent hydrogène ou un reste aryle ou alkyle quelconque), le groupe sulfonate étant directement lié à l'aromate ou lié à la chaîne principale aromatique par un espaceur alkyle ou perfluoalkyle, contenant des polymères ou oligomères phosphonés Ar<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB> ou (Ar<SUB>F</SUB>)<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n </SUB>par un espaceur alkyle ou perfluoralkyle, le groupe phosponate étant lié directement à l'aromate ou bien à la chaîne principale aromatique par l'intermédiaire d'un espaceur alkyle ou perfluoralkyle. (
~~~~


### Stanza, cap 4

Raw link 1:

Source (German):

Sentence 1:

~~~~text
Beansprucht werden: (1) Mischungen (Blends) sulfonierter teilfluorierter oder nichtfluorierter aromatischer Polymere oder Oligomere Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> bzw. (Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> (Ar=beliebiger Arylrest, Ar<SUB>F</SUB>=beliebiger teilfluorierter Arylrest (Polymer- oder Oligomerwiederholungseinheit), m=4-1000, n=0,1m bis 4m, X=HaI, OH, OMe, NR<SUB>1</SUB>R<SUB>2</SUB>, OR<SUB>1</SUB> mit Me=beliebiges Metallkation oder Ammoniumkation, und wobei R<SUB>1</SUB> und/oder R<SUB>2</SUB> für Wasserstoff oder einen beliebigen Aryl- oder Alkylrest steht), wobei die Sulfonatgruppe entweder direkt am Aromaten oder über einen Alkyl- oder Perfluoralkylspacer an die aromatische Hauptkette angebunden ist, mit phosphonierten Polymeren oder Oligomeren Ar<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB> bzw. (Ar<SUB>F</SUB>)<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB>, wobei die Phosponatgruppe entweder direkt am Aromaten oder über einen Alkyl- oder Perfluoralkylspacer an die aromatische Hauptkette angebunden ist.
~~~~

Reference (French):

Sentence 1:

~~~~text
L'invention concerne des (1) mélanges (Blends) de polymères aromatiques sulfonés partiellement fluorés ou non fluorés Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> bzw.
~~~~


## Sample 10: en-ja

Case: `ja-3`; document: `WO-2026070749-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (English):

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

Reference (Japanese):

Sentence 1:

~~~~text
積層セラミックコンデンサ１は、厚み方向Ｔに積層された複数の誘電体セラミック層２０及び複数の内部電極層３０を含む素体１０と、素体１０の表面に設けられ、内部電極層３０に電気的に接続された外部電極１１、１２と、を備える。誘電体セラミック層２０は、ペロブスカイト型酸化物を主成分として含む。上記ペロブスカイト型酸化物は、バリウム（Ｂａ）、カルシウム（Ｃａ）及びストロンチウム（Ｓｒ）の少なくとも一種と、チタン（Ｔｉ）及びジルコニウム（Ｚｒ）の少なくとも一種と、希土類元素（Ｒｅ）の少なくとも一種と、を含む。誘電体セラミック層２０のＳＴＥＭ－ＥＤＳ分析（走査透過電子顕微鏡－エネルギー分散型Ｘ線分光分析）により得られる、ａｔｏｍ％換算した元素マッピング像の各ピクセルのＲｅ／（Ｔｉ＋Ｚｒ）比について、０≦Ｒｅ／（Ｔｉ＋Ｚｒ）＜２の範囲を区間幅０．００２で区切り、各区間に属するピクセル数を数え上げ、上記ピクセル数の頻度を０≦Ｒｅ／（Ｔｉ＋Ｚｒ）＜２の累積頻度が１になるよう相対頻度に換算したときに、下記ａ１～ａ４によって、Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比ばらつきが定義される。
~~~~


### Stanza, cap 4

Raw link 1:

Source (English):

Sentence 1:

~~~~text
A multilayer ceramic capacitor 1 is provided with: an element body 10 that comprises a plurality of dielectric ceramic layers 20 and a plurality of internal electrode layers 30 which are stacked in the thickness direction T; and external electrodes 11, 12 that are provided on a surface of the element body 10 and are electrically connected to the internal electrode layers 30.
~~~~

Reference (Japanese):

Sentence 1:

~~~~text
積層セラミックコンデンサ１は、厚み方向Ｔに積層された複数の誘電体セラミック層２０及び複数の内部電極層３０を含む素体１０と、素体１０の表面に設けられ、内部電極層３０に電気的に接続された外部電極１１、１２と、を備える。
~~~~

Raw link 2:

Source (English):

Sentence 2:

~~~~text
The dielectric ceramic layers 20 contain a perovskite oxide as a main component.
~~~~

Reference (Japanese):

Sentence 2:

~~~~text
誘電体セラミック層２０は、ペロブスカイト型酸化物を主成分として含む。
~~~~

Raw link 3:

Source (English):

Sentence 3:

~~~~text
The perovskite oxide contains at least one of barium (Ba), calcium (Ca), and strontium (Sr), at least one of titanium (Ti) and zirconium (Zr), and at least one of rare earth elements (Re).
~~~~

Reference (Japanese):

Sentence 3:

~~~~text
上記ペロブスカイト型酸化物は、バリウム（Ｂａ）、カルシウム（Ｃａ）及びストロンチウム（Ｓｒ）の少なくとも一種と、チタン（Ｔｉ）及びジルコニウム（Ｚｒ）の少なくとも一種と、希土類元素（Ｒｅ）の少なくとも一種と、を含む。
~~~~


## Sample 11: fr-ja

Case: `ja-2`; document: `WO-2021075477-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (French):

Sentence 1:

~~~~text
La présente invention concerne un inhibiteur de la dégénérescence des motoneurones.
~~~~

Reference (Japanese):

Sentence 1:

~~~~text
本発明は、運動神経細胞変性阻害剤を提供する。
~~~~


### Stanza, cap 4

Raw link 1:

Source (French):

Sentence 1:

~~~~text
La présente invention concerne un inhibiteur de la dégénérescence des motoneurones.
~~~~

Reference (Japanese):

Sentence 1:

~~~~text
本発明は、運動神経細胞変性阻害剤を提供する。
~~~~


## Sample 12: fr-ja

Case: `ja-1`; document: `WO-2025205807-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 4:

Source (French):

Sentence 4:

~~~~text
Composant (B) : un composé (B) représenté par la formule (1). (
~~~~

Reference (Japanese):

Sentence 4:

~~~~text
Ｘは、下記式（２）で表される２価の有機基である。
~~~~


### Stanza, cap 4

Raw link 3:

Source (French):

Sentence 3:

~~~~text
Composant (A) : un polymère (A) ayant la capacité d'aligner des cristaux liquides.
~~~~

Sentence 4:

~~~~text
Composant (B) : un composé (B) représenté par la formule (1).
~~~~

Reference (Japanese):

Sentence 3:

~~~~text
（Ａ）成分：液晶を配向させる能力を有する重合体（Ａ） （Ｂ）成分：下記式（１）で表される化合物（Ｂ） （
~~~~


## Sample 13: en-ja

Case: `ja-3`; document: `WO-2026070749-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 5:

Source (English):

Sentence 7:

~~~~text
a3: The value obtained by multiplying the number of successive sections (excluding the section of 0 ≤ Re/(Ti + Zr) < 0.002) extending to the right and left with the mean concentration ratio belonging section of Re/(Ti + Zr) ratio as the point of origin among the sections in which the relative frequency is not less than the half value of the Re/(Ti + Zr) ratio by the section width of 0.002 is defined as the half-value width of the Re/(Ti + Zr) ratio.
~~~~

Reference (Japanese):

Sentence 4:

~~~~text
ａ３：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値以上となる区間のうち、上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間を起点として左右に広がる連続区間（ただし、０≦Ｒｅ／（Ｔｉ＋Ｚｒ）＜０．００２の区間を除く）の数に、区間幅０．００２を掛けた値を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値幅と定義する。
~~~~


### Stanza, cap 4

Raw link 8:

Source (English):

Sentence 7:

~~~~text
a3: The value obtained by multiplying the number of successive sections (excluding the section of 0 ≤ Re/(Ti + Zr) < 0.002) extending to the right and left with the mean concentration ratio belonging section of Re/(Ti + Zr) ratio as the point of origin among the sections in which the relative frequency is not less than the half value of the Re/(Ti + Zr) ratio by the section width of 0.002 is defined as the half-value width of the Re/(Ti + Zr) ratio.
~~~~

Reference (Japanese):

Sentence 7:

~~~~text
ａ３：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値以上となる区間のうち、上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間を起点として左右に広がる連続区間（ただし、０≦Ｒｅ／（Ｔｉ＋Ｚｒ）＜０．００２の区間を除く）の数に、区間幅０．００２を掛けた値を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値幅と定義する。
~~~~


## Sample 14: en-fr

Case: `fr-1`; document: `CA-2924318-C`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (English):

Sentence 2:

~~~~text
A crystalline structure of a compound of formula I which is (R)-PG (form SD-3), EtOH (form SA-1), ethylene glycol (EG) structure (form SB-1), ethylene glycol (EG) structure (form SB-2), 1:2 L-proline structure (form 3), 1:1 L-proline structure (form 6), or 1:1 L-proline hemihydrate structure (form H.5-2).
~~~~

Reference (French):

Sentence 2:

~~~~text
Une structure cristalline dun composé de la formule I , qui est (R)-PG (forme SD-3), EtOH (forme SA-1), structure de léthylène glycol (EG) (forme SB-1), structure de léthylène glycol (EG) (forme SB-2), structure L-proline 1:2 (forme 3), structure L-proline 1:1 (forme 6), ou structure hémihydrate de L-proline (forme H.5-2).
~~~~


### Stanza, cap 4

Raw link 1:

Source (English):

Sentence 1:

~~~~text
What is claimed is: 1. A crystalline structure of a compound of formula I which is (R)-PG (form SD-3), EtOH (form SA-1), ethylene glycol (EG) structure (form SB-1), ethylene glycol (EG) structure (form SB-2), 1:2 L-proline structure (form 3), 1:1 L-proline structure (form 6), or 1:1 L-proline hemihydrate structure (form H.5-2).
~~~~

Reference (French):

Sentence 1:

~~~~text
Ce qui est affirmé sur cette invention : 1.
~~~~

Sentence 2:

~~~~text
Une structure cristalline dun composé de la formule I , qui est (R)-PG (forme SD-3), EtOH (forme SA-1), structure de léthylène glycol (EG) (forme SB-1), structure de léthylène glycol (EG) (forme SB-2), structure L-proline 1:2 (forme 3), structure L-proline 1:1 (forme 6), ou structure hémihydrate de L-proline (forme H.5-2).
~~~~


## Sample 15: en-fr

Case: `fr-2`; document: `WO-2008127602-A2`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (English):

Sentence 2:

~~~~text
The sorbents have numerous advantages such as high breakthrough capacity, high sorption/ desorption rates, little or no corrosive effect and are easily regenerated.
~~~~

Reference (French):

Sentence 2:

~~~~text
Les sorbants offrent de nombreux avantages du type haute capacité de percée, taux élevé de sorption/désorption, effet corrosif faible ou nul et ils sont facilement régénérés.
~~~~


### Stanza, cap 4

Raw link 10:

Source (English):

Sentence 10:

~~~~text
The sorbents have numerous advantages such as high breakthrough capacity, high sorption/ desorption rates, little or no corrosive effect and are easily regenerated.
~~~~

Reference (French):

Sentence 2:

~~~~text
Les sorbants offrent de nombreux avantages du type haute capacité de percée, taux élevé de sorption/désorption, effet corrosif faible ou nul et ils sont facilement régénérés.
~~~~


## Sample 16: de-fr

Case: `fr-3`; document: `WO-2008034399-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (German):

Sentence 1:

~~~~text
Beansprucht werden: (1) Mischungen (Blends) sulfonierter teilfluorierter oder nichtfluorierter aromatischer Polymere oder Oligomere Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> bzw. (
~~~~

Reference (French):

Sentence 1:

~~~~text
L'invention concerne des (1) mélanges (Blends) de polymères aromatiques sulfonés partiellement fluorés ou non fluorés Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> bzw. (
~~~~


### Stanza, cap 4

Raw link 1:

Source (German):

Sentence 1:

~~~~text
Beansprucht werden: (1) Mischungen (Blends) sulfonierter teilfluorierter oder nichtfluorierter aromatischer Polymere oder Oligomere Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> bzw. (Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> (Ar=beliebiger Arylrest, Ar<SUB>F</SUB>=beliebiger teilfluorierter Arylrest (Polymer- oder Oligomerwiederholungseinheit), m=4-1000, n=0,1m bis 4m, X=HaI, OH, OMe, NR<SUB>1</SUB>R<SUB>2</SUB>, OR<SUB>1</SUB> mit Me=beliebiges Metallkation oder Ammoniumkation, und wobei R<SUB>1</SUB> und/oder R<SUB>2</SUB> für Wasserstoff oder einen beliebigen Aryl- oder Alkylrest steht), wobei die Sulfonatgruppe entweder direkt am Aromaten oder über einen Alkyl- oder Perfluoralkylspacer an die aromatische Hauptkette angebunden ist, mit phosphonierten Polymeren oder Oligomeren Ar<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB> bzw. (Ar<SUB>F</SUB>)<SUB>m</SUB>(POX<SUB>2</SUB>)<SUB>n</SUB>, wobei die Phosponatgruppe entweder direkt am Aromaten oder über einen Alkyl- oder Perfluoralkylspacer an die aromatische Hauptkette angebunden ist.
~~~~

Reference (French):

Sentence 1:

~~~~text
L'invention concerne des (1) mélanges (Blends) de polymères aromatiques sulfonés partiellement fluorés ou non fluorés Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB> bzw.
~~~~


## Sample 17: fr-ja

Case: `ja-1`; document: `WO-2025205807-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 3:

Source (French):

Sentence 3:

~~~~text
Composant (A) : un polymère (A) ayant la capacité d'aligner des cristaux liquides.
~~~~

Reference (Japanese):

Sentence 3:

~~~~text
Ａ）成分：液晶を配向させる能力を有する重合体（Ａ） （Ｂ）成分：下記式（１）で表される化合物（Ｂ） （式（１）中、Ａｒ １ 、及びＡｒ １' は、それぞれ独立して、ベンゼン環、ビフェニル構造、又はナフタレン環を表し、該ベンゼン環、該ビフェニル構造、又は該ナフタレン環上の１つ以上の水素原子は１価の基（但し、（ｑ１）～（ｑ４）を除く。）で置換されてもよい。
~~~~


### Stanza, cap 4

Raw link 3:

Source (French):

Sentence 3:

~~~~text
Composant (A) : un polymère (A) ayant la capacité d'aligner des cristaux liquides.
~~~~

Sentence 4:

~~~~text
Composant (B) : un composé (B) représenté par la formule (1).
~~~~

Reference (Japanese):

Sentence 3:

~~~~text
（Ａ）成分：液晶を配向させる能力を有する重合体（Ａ） （Ｂ）成分：下記式（１）で表される化合物（Ｂ） （
~~~~


## Sample 18: fr-ja

Case: `ja-1`; document: `WO-2025205807-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 18:

Source (French):

Sentence 8:

~~~~text
Dans la formule (q3), R 4 représente un atome d'hydrogène, un groupe hydroxy, un atome d'halogène ou un groupe organique monovalent.) (
~~~~

Reference (Japanese):

Sentence 16:

~~~~text
式（ｑ３）中、Ｒ ４ は水素原子、ヒドロキシ基、ハロゲン原子、又は１価の有機基を表す。
~~~~


### Stanza, cap 4

Raw link 19:

Source (French):

Sentence 15:

~~~~text
et *2 dans *1-C(R q1 ) 2 -*2 est lié à un groupe organique monovalent ayant un groupe contenant un hétéroatome. ) (Dans la formule (q2), R 3 représente un atome d'hydrogène ou un groupe organique monovalent. ) (Dans la formule (q3), R 4 représente un atome d'hydrogène, un groupe hydroxy, un atome d'halogène ou un groupe organique monovalent.) (Dans la formule (q4), R 5 représente un atome d'hydrogène, un groupe hydroxy ou un groupe organique monovalent.)) ; et * représente une liaison à Ar 1 ou Ar 1' .)
~~~~

Reference (Japanese):

Sentence 24:

~~~~text
式（ｑ３）中、Ｒ ４ は水素原子、ヒドロキシ基、ハロゲン原子、又は１価の有機基を表す。
~~~~

Sentence 25:

~~~~text
式（ｑ４）中、Ｒ ５ は水素原子、ヒドロキシ基、又は１価の有機基を表す。
~~~~

Sentence 26:

~~~~text
＊はＡｒ １
~~~~

Sentence 27:

~~~~text
又はＡｒ １' と結合する結合手を表す。
~~~~


## Sample 19: en-ja

Case: `ja-3`; document: `WO-2026070749-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 6:

Source (English):

Sentence 8:

~~~~text
a4: The value obtained by dividing the half-value width of the Re/(Ti + Zr) ratio by the concentration ratio arithmetic mean of Re/(Ti + Zr) ratios is defined as the concentration ratio variation of the Re/(Ti + Zr) ratio.
~~~~

Reference (Japanese):

Sentence 5:

~~~~text
ａ４：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値幅を上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比算術平均で割った値を、上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比ばらつきと定義する。
~~~~


### Stanza, cap 4

Raw link 9:

Source (English):

Sentence 8:

~~~~text
a4: The value obtained by dividing the half-value width of the Re/(Ti + Zr) ratio by the concentration ratio arithmetic mean of Re/(Ti + Zr) ratios is defined as the concentration ratio variation of the Re/(Ti + Zr) ratio.
~~~~

Reference (Japanese):

Sentence 8:

~~~~text
ａ４：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値幅を上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比算術平均で割った値を、上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比ばらつきと定義する。
~~~~


## Sample 20: en-de

Case: `de-3`; document: `WO-0230422-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (English):

Sentence 1:

~~~~text
The invention relates to the use of a compound, selected from 3-[4-(4-phenyl-1,2-3,6-tetrahydro-1-pyridyl)butyl]indole-5-ol, 1-(2-(bis(4-fluorophenyl)methoxy)ethyl)-4-(3-phenyl-propyl)piperazine, 1-(4-hydroxyphenyl)-2-(4-benzyl-1-piperidinyl)propanol, 3-(4-((3S)-3-benzyl-1-piperidyl)butyl)indole-5-carbonitril, 3-(4-((3R)-3-benzyl-1-piperidyl)butyl)indole-5-carbonitril, 6-(4-(4-(5-fluoro-3-indolyl)butyl)-1-piperazinyl)-2H-1-benzopyrane-2-one, (5S)-(-)-5-[4-(4-aminobenzyl)-1-piperidylmethyl]-3-(4-ethylphenyl)oxazolidine-2-one, 6-{3-[4-(2,4-difluorobenzyl)-1-piperidyl]-1-oxopropyl}-2,3-dihydrobenzoxazole-2-one, 3-(4-(3-(4-fluorophenyl-hydroxymethyl)piperido-1-yl)butyl)-5-indole-carbonitril, 2-(4-[3-(5H-dibenz[b,f]azepine-5-yl]propyl]-1-piperazinyl)ethanol, 1-[2-(3,4-dimethoxyphenyl)ethyl]-4-(3-phenylpropyl)piperazine, (5S)-(-)-5-(4-benzyl-1-piperidylmethyl)-3-(4-chlorophenyl)oxazolidine-2-one, 6-{3-[4-(4-fluorobenzyl)-1-piperidyl]-2-methylpropionyl}-2,3-dihydrobenzoxazole-2-one, (1R,2S)-(+)-4-(3-(4-benzyl-piperidino-1-yl)-1-hydroxy-2-methyl-propyl)phenol, (E)-4-(3-(4-benzyl-piperidino-1-yl)-2-methyl-propenyl)phenol, 3-(4-(4-(2,1,3-benzothiadiazole-5-yl)-1-piperazinyl)butyl)indole-5-carbonitril, 6-(3-(4-(4-fluorobenzyl)-1-piperidyl)-2-propenyl)-2,3-dihydrobenzoxazole-2-one, 3-(4-trifluoromethylphenoxymethyl)pyrrolidine, 6-{3-[4-(4-fluorobenzyl)-1-piperidyl]-propionyl}-3H-benzothiazole-2-one, 4-{3-[4-fluorobenzyl)piperidino-1-yl]propoxy}phenol, [2-(4-methoxy-3-phenethyloxy-phenyl)ethyl]dipropyl-amine, (1S,5R)-3-(2-(2-adamantyl)ethyl-1,8,8-trimethyl-3-azabicyclo[3.2.1]octane, 6-{3-[4-(2,4-difluorobenzyl)piperidino-1-yl]propionyl}-3H-benzothiazole-2-one, 1-{1-[2-(4-fluoro-phenyl)ethyl]piperidino-4-yl}indane-1-ol, 1-[2-(4-fluoro-phenyl)ethyl]-4-(naphthalino-2-sulfinyl)piperidine, 1-(indole-4-yl)-4-[4-(4-fluorophenyl)butyl]piperazine, 3-(4-(2-(2-phenyl-ethyl)-1-piperidyl-1-butyl)indole, 2-[4-(4-(3-indolyl)butyl)-1-piperazinyl]benzonitrile, (S)-(-)-5-[4-hydroxy-4-(3,4-methylenedioxyphenyl)piperidino-1-ylmethyl]-3-(4-methoxyphenyl)oxazolidine-2-one, 5-fluoro-3-[4-phenyl-1-piperidyl)butyl]indole, 3-(1-phenethyl-1,2,3,6-tetrahydro-4-pyridyl)indole-5-carbonitril, 3-(2-phenylethyl)-1,2,3,4,5,6-hexahydrobenz[f]isoquinoline, 5-fluoro-3-(1-phenethyl-4-piperidyl)indole, N-(1-benzyl-4-piperidyl)-6-fluoro-1,2,3,4-tetrahydrocarbazolo-3-carboxamide, 3-(4-(4-(4-cyanophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 3-(3-(4-(2-carbamoyl-5-benzofuranyl)-1-piperazinyl)propyl)indole-5-carbonitril, 3-(4-(4-(4-fluorophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 3-(4-(4-(2-cyanophenyl)piperazinyl)butyl)indole-5-carbonitril, 5-[3-[4-(-fluorobenzyl-1-piperidyl)-1-oxopropyl]-6-fluoro-2,3-dihydro-1H-benzimidazole-2-one, 6-(3-[4-(4-fluorobenzyl)-1-piperidyl]-1-oxopropyl)-2,3-dihydrobenzoxazole-2-one, 3-(4-benzyl-1-piperidyl)-1-(4-hydroxyphenyl)-1-propanone, 3-(4-(4-(4-fluorophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 6-(3-[4-(4-fluorobenzyl)-1-piperidyl]-1-hydroxypropyl)-2,3-dihydrobenzoxazole-2-one, 1-(2-methoxyphenyl)-4-(2-(6,7,8,9-tetrahydro-5H-benzocycloheptene-6-ylidene)ethyl)piperazine, 3-(1-(2-(4-fluorophenoxy)ethyl)-4-piperidyl-4,5-dihydro-2H-benz[g]indazole, (5S)-(-)-5-(4-(4-fluorobenzyl)-1-piperidylmethyl)-3-(4-fluorophenyl)oxazolidine-2-one, 3-(4-((3R)-3-benzyl-1-piperidyl)butyl)-5-fluoroindole, 3-(4-((3S)-3-benzyl-1-piperidyl)butyl-5-fluoroindole, or the corresponding acids, bases or salts for use as a sigma receptor ligand and/or for combatting carcinoma or sarcoma.
~~~~

Reference (German):

Sentence 1:

~~~~text
Die Erfindung betrifft die Verwendung einer Verbindung, ausgewählt aus 3-[4-(4-Phenyl-1,2-3,6-tetrahydro-1-pyridyl)-butyl]-indol-5-ol, 1-(2-(Bis-(4-fluorphenyl)methoxy)ethyl)-4-(3-phenyl-propyl)piperazin, 1-(4-Hydroxyphenyl)-2-(4-benzyl-1-piperidinyl)-propanol, 3-(4-((3S)-3-Benzyl-1-piperidyl)-butyl)-indol-5-carbonitril, 3-(4-((3R)-3-Benzyl-1-piperidyl)-butyl)-indol-5-carbonitril, 6-(4-(4-(5-Fluor-3-indolyl)-butyl)-1-piperazinyl)-2H-1-benzopyran-2-on, (5S)-(-)-5-[4-(4-Aminobenzyl)-1-piperidylmethyl]-3-(4-ethylphenyl)-oxazolidin-2-on, 6-{3-[4-(2,4-Difluorbenzyl-1-piperidyl-1-oxopropyl}-2,3-dihydrobenzoxazol-2-on, 3-(4-(3-(4-Fluorphenyl-hydroxymethyl)piperid-1-yl)butyl)-5-indolcarbonitril, 2-(4-[3-(5H-Dibenz[b,f]azepin-5-yl]-propyl]-1-piperazinyl)-ethanol, 1-[2-(3,4-Dimethoxyphenyl)-ethyl]-4-(3-phenylpropyl)-piperazin, (5S)-(-)-5-(4-Benzyl-1-piperidylmethyl)-3-(4-chlorphenyl-oxazolidin-2-on, 6-{3-[4-(4-Fluorbenzyl)-1-piperidyl]-2-methylpropionyl}-2,3-dihydrobenzoxazol-2-on, (1R,2S)-(+)-4-(3-(4-Benzyl-piperidin-1-yl)-1-hydroxy-2-methyl-propyl)-phenol, (E)-4-(3-(4-Benzyl-piperidin-1-yl)-2-methyl-propenyl)-phenol 3-(4(4-(2,1,3-Benzothiadiazol-5-yl)-1-piperazinyl-butyl)-indol-5 carbonitril, 6-(3-(4-(4-Fluorbenzyl)-1-piperidyl)-2-propenyl)-2,3-dihydrobenzoxazol-2-on, 3-(4-Trifluormethylphenoxymethyl)-pyrrolidin 6-{3-[4-(4-Fluorbenzyl)-1-piperidyl]-propionyl}-3H-benzothiazol-2-on, 4-{3-[4-Fluorbenzyl)-piperidin-1-yl]-propoxy}-phenol [2-(4-Methoxy-3-phenethyloxy-phenyl)-ethyl]-dipropyl-amin (1S,5R)-3-(2-(2-Adamantyl)ethyl-1,8,8-trimethyl-3-azabicyclo[3.2.1]octan, 6-{3-[4-(2,4-Difluorbenzyl)-piperidin-1-yl]-propionyl}-3H-benzothiazol-2-on, 1-{1-[2-(4-Fluoro-phenyl)-ethyl]-piperidin-4-yl}-indan-1-ol, 1-[2-(4-Fluor-phenyl)-ethyl]-4-(naphthalin-2-sulfinyl)-piperidin, 1-(Indol-4-yl)-4-[4-(4-fluorphenyl)-butyl]-piperazin, 3-(4-(2-(2-Phenyl-ethyl)-1-piperidyl-1-butyl)-indol, 2-[4-(4-(3-Indolyl)-butyl)-1-piperazinl]-benzonitril, (S)-(-)-5-[4-Hydroxy-4-(3,4-methylendioxyphenyl)-piperidin-1-ylmethyl]-3-(4-methoxyphenyl)-oxazolidin-2-on, 5-Fluor-3-[4-phenyl-1-piperidyl)butyl]-indol, 3-(1-Phenethyl-1,2,3,6-tetrahydro-4-pyridyl)-indol-5-carbonitril, 3-(2-Phenylethyl)-1,2,3,4,5,6-hexahydrobenz[f]isochinolin, 5-Fluor-3-(1-phenethyl-4-piperidyl)-indol, N-(1-Benzyl-4-piperidyl)-6-fluor-1,2,3,4-tetrahydrocarbazol-3-carboxamid, 3-(4-(4-(4-Cyanophenyl)-1-piperazinyl)-butyl)-indol-5-carbonitril, 3-(3-(4-(2-Carbamoyl-5-benzofuranyl)-1-piperazinyl)-propyl)-indol-5-carbonitril, 3-(4-(4-(4-Fluorphenyl)-1-piperazinyl)-butyl)-indol-5-carbonitril, 3-(4-4-(2-Cyanophenyl)-piperazinyl-butyl)-indol-5-carbonitril, 5-[3-[4-(-Fluorbenzyl-1-piperidyl)-1-oxopropyl]-6-fluor-2,3-dihydro-1H-benzimidazol-2-on, 6-(3-[4-(4-Fluorbenzyl)-1-piperidyl]-1-oxopropyl)-2,3-dihydrobenzoxazol-2-on, 3-(4-Benzyl-1-piperidyl)-1-(4-hydroyphenyl)-1-propanon, 3-(4-(4-(4-Fluorphenyl)-1-butyl)indol-5-carbonitril, 6-(3-[4-(4-Fluorbenzyl-1-piperidyl]-1-hydroxypropyl)-2,3-dihydrobenzoxazol-2-on, 1-2(2-Methoxyphenyl)-4-(2-(6,7,8,9-tetrahydro-5H-benzocyclohepten-6-yliden)-ethyl)piperazin, 3-(1-(2-(4-Fluorphenoxy)-ethyl)-4-piperidyl-4,5-dihydro-2H-bez[g]indazol, (5S)-(-)-5-(4-(4-Fluorbenzyl)-1-piperidylmethyl)-3-(4-fluorphenyl)-oxazolidin-2-on, 3-(4-((3R)-3-Benzyl-1-piperidyl)-butyl)-5-fluorindol, 3-(4-((3S)-3-Benzyl-1-piperidyl)-butyl-5-fluorindol, oder die entsprechenden Säuren, Basen oder Salze als sigma -Rezeptor Ligand und/oder zur Bekämpfung von Karzinomen oder Sarkomen.
~~~~


### Stanza, cap 4

Raw link 1:

Source (English):

Sentence 1:

~~~~text
The invention relates to the use of a compound, selected from 3-[4-(4-phenyl-1,2-3,6-tetrahydro-1-pyridyl)butyl]indole-5-ol, 1-(2-(bis(4-fluorophenyl)methoxy)ethyl)-4-(3-phenyl-propyl)piperazine, 1-(4-hydroxyphenyl)-2-(4-benzyl-1-piperidinyl)propanol, 3-(4-((3S)-3-benzyl-1-piperidyl)butyl)indole-5-carbonitril, 3-(4-((3R)-3-benzyl-1-piperidyl)butyl)indole-5-carbonitril, 6-(4-(4-(5-fluoro-3-indolyl)butyl)-1-piperazinyl)-2H-1-benzopyrane-2-one, (5S)-(-)-5-[4-(4-aminobenzyl)-1-piperidylmethyl]-3-(4-ethylphenyl)oxazolidine-2-one, 6-{3-[4-(2,4-difluorobenzyl)-1-piperidyl]-1-oxopropyl}-2,3-dihydrobenzoxazole-2-one, 3-(4-(3-(4-fluorophenyl-hydroxymethyl)piperido-1-yl)butyl)-5-indole-carbonitril, 2-(4-[3-(5H-dibenz[b,f]azepine-5-yl]propyl]-1-piperazinyl)ethanol, 1-[2-(3,4-dimethoxyphenyl)ethyl]-4-(3-phenylpropyl)piperazine, (5S)-(-)-5-(4-benzyl-1-piperidylmethyl)-3-(4-chlorophenyl)oxazolidine-2-one, 6-{3-[4-(4-fluorobenzyl)-1-piperidyl]-2-methylpropionyl}-2,3-dihydrobenzoxazole-2-one, (1R,2S)-(+)-4-(3-(4-benzyl-piperidino-1-yl)-1-hydroxy-2-methyl-propyl)phenol, (E)-4-(3-(4-benzyl-piperidino-1-yl)-2-methyl-propenyl)phenol, 3-(4-(4-(2,1,3-benzothiadiazole-5-yl)-1-piperazinyl)butyl)indole-5-carbonitril, 6-(3-(4-(4-fluorobenzyl)-1-piperidyl)-2-propenyl)-2,3-dihydrobenzoxazole-2-one, 3-(4-trifluoromethylphenoxymethyl)pyrrolidine, 6-{3-[4-(4-fluorobenzyl)-1-piperidyl]-propionyl}-3H-benzothiazole-2-one, 4-{3-[4-fluorobenzyl)piperidino-1-yl]propoxy}phenol, [2-(4-methoxy-3-phenethyloxy-phenyl)ethyl]dipropyl-amine, (1S,5R)-3-(2-(2-adamantyl)ethyl-1,8,8-trimethyl-3-azabicyclo[3.2.1]octane, 6-{3-[4-(2,4-difluorobenzyl)piperidino-1-yl]propionyl}-3H-benzothiazole-2-one, 1-{1-[2-(4-fluoro-phenyl)ethyl]piperidino-4-yl}indane-1-ol, 1-[2-(4-fluoro-phenyl)ethyl]-4-(naphthalino-2-sulfinyl)piperidine, 1-(indole-4-yl)-4-[4-(4-fluorophenyl)butyl]piperazine, 3-(4-(2-(2-phenyl-ethyl)-1-piperidyl-1-butyl)indole, 2-[4-(4-(3-indolyl)butyl)-1-piperazinyl]benzonitrile, (S)-(-)-5-[4-hydroxy-4-(3,4-methylenedioxyphenyl)piperidino-1-ylmethyl]-3-(4-methoxyphenyl)oxazolidine-2-one, 5-fluoro-3-[4-phenyl-1-piperidyl)butyl]indole, 3-(1-phenethyl-1,2,3,6-tetrahydro-4-pyridyl)indole-5-carbonitril, 3-(2-phenylethyl)-1,2,3,4,5,6-hexahydrobenz[f]isoquinoline, 5-fluoro-3-(1-phenethyl-4-piperidyl)indole, N-(1-benzyl-4-piperidyl)-6-fluoro-1,2,3,4-tetrahydrocarbazolo-3-carboxamide, 3-(4-(4-(4-cyanophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 3-(3-(4-(2-carbamoyl-5-benzofuranyl)-1-piperazinyl)propyl)indole-5-carbonitril, 3-(4-(4-(4-fluorophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 3-(4-(4-(2-cyanophenyl)piperazinyl)butyl)indole-5-carbonitril, 5-[3-[4-(-fluorobenzyl-1-piperidyl)-1-oxopropyl]-6-fluoro-2,3-dihydro-1H-benzimidazole-2-one, 6-(3-[4-(4-fluorobenzyl)-1-piperidyl]-1-oxopropyl)-2,3-dihydrobenzoxazole-2-one, 3-(4-benzyl-1-piperidyl)-1-(4-hydroxyphenyl)-1-propanone, 3-(4-(4-(4-fluorophenyl)-1-piperazinyl)butyl)indole-5-carbonitril, 6-(3-[4-(4-fluorobenzyl)-1-piperidyl]-1-hydroxypropyl)-2,3-dihydrobenzoxazole-2-one, 1-(2-methoxyphenyl)-4-(2-(6,7,8,9-tetrahydro-5H-benzocycloheptene-6-ylidene)ethyl)piperazine, 3-(1-(2-(4-fluorophenoxy)ethyl)-4-piperidyl-4,5-dihydro-2H-benz[g]indazole, (5S)-(-)-5-(4-(4-fluorobenzyl)-1-piperidylmethyl)-3-(4-fluorophenyl)oxazolidine-2-one, 3-(4-((3R)-3-benzyl-1-piperidyl)butyl)-5-fluoroindole, 3-(4-((3S)-3-benzyl-1-piperidyl)butyl-5-fluoroindole, or the corresponding acids, bases or salts for use as a sigma receptor ligand and/or for combatting carcinoma or sarcoma.
~~~~

Reference (German):

Sentence 1:

~~~~text
Die Erfindung betrifft die Verwendung einer Verbindung, ausgewählt aus 3-[4-(4-Phenyl-1,2-3,6-tetrahydro-1-pyridyl)-butyl]-indol-5-ol, 1-(2-(Bis-(4-fluorphenyl)methoxy)ethyl)-4-(3-phenyl-propyl)piperazin, 1-(4-Hydroxyphenyl)-2-(4-benzyl-1-piperidinyl)-propanol, 3-(4-((3S)-3-Benzyl-1-piperidyl)-butyl)-indol-5-carbonitril, 3-(4-((3R)-3-Benzyl-1-piperidyl)-butyl)-indol-5-carbonitril, 6-(4-(4-(5-Fluor-3-indolyl)-butyl)-1-piperazinyl)-2H-1-benzopyran-2-on, (5S)-(-)-5-[4-(4-Aminobenzyl)-1-piperidylmethyl]-3-(4-ethylphenyl)-oxazolidin-2-on, 6-{3-[4-(2,4-Difluorbenzyl-1-piperidyl-1-oxopropyl}-2,3-dihydrobenzoxazol-2-on, 3-(4-(3-(4-Fluorphenyl-hydroxymethyl)piperid-1-yl)butyl)-5-indolcarbonitril, 2-(4-[3-(5H-Dibenz[b,f]azepin-5-yl]-propyl]-1-piperazinyl)-ethanol, 1-[2-(3,4-Dimethoxyphenyl)-ethyl]-4-(3-phenylpropyl)-piperazin, (5S)-(-)-5-(4-Benzyl-1-piperidylmethyl)-3-(4-chlorphenyl-oxazolidin-2-on, 6-{3-[4-(4-Fluorbenzyl)-1-piperidyl]-2-methylpropionyl}-2,3-dihydrobenzoxazol-2-on, (1R,2S)-(+)-4-(3-(4-Benzyl-piperidin-1-yl)-1-hydroxy-2-methyl-propyl)-phenol, (E)-4-(3-(4-Benzyl-piperidin-1-yl)-2-methyl-propenyl)-phenol 3-(4(4-(2,1,3-Benzothiadiazol-5-yl)-1-piperazinyl-butyl)-indol-5 carbonitril, 6-(3-(4-(4-Fluorbenzyl)-1-piperidyl)-2-propenyl)-2,3-dihydrobenzoxazol-2-on, 3-(4-Trifluormethylphenoxymethyl)-pyrrolidin 6-{3-[4-(4-Fluorbenzyl)-1-piperidyl]-propionyl}-3H-benzothiazol-2-on, 4-{3-[4-Fluorbenzyl)-piperidin-1-yl]-propoxy}-phenol [2-(4-Methoxy-3-phenethyloxy-phenyl)-ethyl]-dipropyl-amin (1S,5R)-3-(2-(2-Adamantyl)ethyl-1,8,8-trimethyl-3-azabicyclo[3.2.1]octan, 6-{3-[4-(2,4-Difluorbenzyl)-piperidin-1-yl]-propionyl}-3H-benzothiazol-2-on, 1-{1-[2-(4-Fluoro-phenyl)-ethyl]-piperidin-4-yl}-indan-1-ol, 1-[2-(4-Fluor-phenyl)-ethyl]-4-(naphthalin-2-sulfinyl)-piperidin, 1-(Indol-4-yl)-4-[4-(4-fluorphenyl)-butyl]-piperazin, 3-(4-(2-(2-Phenyl-ethyl)-1-piperidyl-1-butyl)-indol, 2-[4-(4-(3-Indolyl)-butyl)-1-piperazinl]-benzonitril, (S)-(-)-5-[4-Hydroxy-4-(3,4-methylendioxyphenyl)-piperidin-1-ylmethyl]-3-(4-methoxyphenyl)-oxazolidin-2-on, 5-Fluor-3-[4-phenyl-1-piperidyl)butyl]-indol, 3-(1-Phenethyl-1,2,3,6-tetrahydro-4-pyridyl)-indol-5-carbonitril, 3-(2-Phenylethyl)-1,2,3,4,5,6-hexahydrobenz[f]isochinolin, 5-Fluor-3-(1-phenethyl-4-piperidyl)-indol, N-(1-Benzyl-4-piperidyl)-6-fluor-1,2,3,4-tetrahydrocarbazol-3-carboxamid, 3-(4-(4-(4-Cyanophenyl)-1-piperazinyl)-butyl)-indol-5-carbonitril, 3-(3-(4-(2-Carbamoyl-5-benzofuranyl)-1-piperazinyl)-propyl)-indol-5-carbonitril, 3-(4-(4-(4-Fluorphenyl)-1-piperazinyl)-butyl)-indol-5-carbonitril, 3-(4-4-(2-Cyanophenyl)-piperazinyl-butyl)-indol-5-carbonitril, 5-[3-[4-(-Fluorbenzyl-1-piperidyl)-1-oxopropyl]-6-fluor-2,3-dihydro-1H-benzimidazol-2-on, 6-(3-[4-(4-Fluorbenzyl)-1-piperidyl]-1-oxopropyl)-2,3-dihydrobenzoxazol-2-on, 3-(4-Benzyl-1-piperidyl)-1-(4-hydroyphenyl)-1-propanon, 3-(4-(4-(4-Fluorphenyl)-1-butyl)indol-5-carbonitril, 6-(3-[4-(4-Fluorbenzyl-1-piperidyl]-1-hydroxypropyl)-2,3-dihydrobenzoxazol-2-on, 1-2(2-Methoxyphenyl)-4-(2-(6,7,8,9-tetrahydro-5H-benzocyclohepten-6-yliden)-ethyl)piperazin, 3-(1-(2-(4-Fluorphenoxy)-ethyl)-4-piperidyl-4,5-dihydro-2H-bez[g]indazol, (5S)-(-)-5-(4-(4-Fluorbenzyl)-1-piperidylmethyl)-3-(4-fluorphenyl)-oxazolidin-2-on, 3-(4-((3R)-3-Benzyl-1-piperidyl)-butyl)-5-fluorindol, 3-(4-((3S)-3-Benzyl-1-piperidyl)-butyl-5-fluorindol, oder die entsprechenden Säuren, Basen oder Salze als sigma -Rezeptor Ligand und/oder zur Bekämpfung von Karzinomen oder Sarkomen.
~~~~


## Sample 21: en-de

Case: `de-1`; document: `WO-2021259536-A3`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 4:

Source (English):

Sentence 3:

~~~~text
The power semiconductor (2) can be contacted by the connecting layer (26) at a distance of at least 70 μm, in particular at least 200 μm, from the substrate (4).
~~~~

Reference (German):

Sentence 3:

~~~~text
Der Leistungshalbleiter (2) kann durch die Verbindungsschicht (26) mindestens 70 um, insbesondere mindestens 200 um, vom Substrat (4) beabstandet kontaktiert werden.
~~~~


### Stanza, cap 4

Raw link 3:

Source (English):

Sentence 2:

~~~~text
The power semiconductor (2) can be contacted by the connecting layer (26) at a distance of at least 70 μm, in particular at least 200 μm, from the substrate (4).
~~~~

Reference (German):

Sentence 2:

~~~~text
Der Leistungshalbleiter (2) kann durch die Verbindungsschicht (26) mindestens 70 um, insbesondere mindestens 200 um, vom Substrat (4) beabstandet kontaktiert werden.
~~~~


## Sample 22: de-en

Case: `en-2`; document: `jrc31993R3118`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (German):

Sentence 1:

~~~~text
(3) Die Zulassung zur Kabotage im Rahmen von Verkehrsleistungen gemäß Nummer 5 des Anhangs der genannten Ersten Richtlinie ist keinerlei Beschränkungen unterworfen. (
~~~~

Reference (English):

Sentence 1:

~~~~text
3.
~~~~

Sentence 2:

~~~~text
Permission to carry out cabotage operations, within the framework of the types of carriage referred to in point 5 of the Annex to the First Directive, shall be unrestricted.
~~~~


### Stanza, cap 4

Raw link 1:

Source (German):

Sentence 1:

~~~~text
(3)
~~~~

Sentence 2:

~~~~text
Die Zulassung zur Kabotage im Rahmen von Verkehrsleistungen gemäß Nummer 5 des Anhangs der genannten Ersten Richtlinie ist keinerlei Beschränkungen unterworfen.
~~~~

Reference (English):

Sentence 1:

~~~~text
3. Permission to carry out cabotage operations, within the framework of the types of carriage referred to in point 5 of the Annex to the First Directive, shall be unrestricted.
~~~~


## Sample 23: de-en

Case: `en-3`; document: `jrc31996L0059`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 18:

Source (German):

Sentence 17:

~~~~text
Im Sinne dieser Richtlinie bezeichnet der Ausdruck - polychlorierte Biphenyle, - polychlorierte Terphenyle, - Monomethyltetrachlordiphenylmethan, Monomethyldichlordiphenylmethan, Monomethyldibromodiphenylmethan, - jedes Gemisch mit einem Summengehalt von mehr als 0,005 Gewichtsprozent der vorgenannten Stoffe; b) "PCB-haltige Geräte" jede Einrichtung, die PCB enthält oder enthalten hat (z. B. Transformatoren, Kondensatoren, Behälter mit Restbeständen) und nicht dekontaminiert worden ist.
~~~~

Reference (English):

Sentence 2:

~~~~text
For the purposes of this Directive: - polychlorinated biphenyls, - polychlorinated terphenyls, - Monomethyl-tetrachlorodiphenyl methane, Monomethyl-dichloro-diphenyl methane, Monomethyl-dibromo-diphenyl methane, - any mixture containing any of the abovementioned substances in a total of more than 0,005 % by weight; (b) 'equipment containing PCBs` means any equipment containing PCBs or having contained PCBs (e.g.
~~~~

Sentence 3:

~~~~text
transformers, capacitors, receptacles containing residual stocks) which has not been decontaminated.
~~~~


### Stanza, cap 4

Raw link 13:

Source (German):

Sentence 20:

~~~~text
Im Sinne dieser Richtlinie bezeichnet der Ausdruck - polychlorierte Biphenyle, - polychlorierte Terphenyle, - Monomethyltetrachlordiphenylmethan, Monomethyldichlordiphenylmethan, Monomethyldibromodiphenylmethan, - jedes Gemisch mit einem Summengehalt von mehr als 0,005 Gewichtsprozent der vorgenannten Stoffe; b) "PCB-haltige Geräte" jede Einrichtung, die PCB enthält oder enthalten hat (z. B. Transformatoren, Kondensatoren, Behälter mit Restbeständen) und nicht dekontaminiert worden ist.
~~~~

Reference (English):

Sentence 10:

~~~~text
For the purposes of this Directive: - polychlorinated biphenyls, - polychlorinated terphenyls, - Monomethyl-tetrachlorodiphenyl methane, Monomethyl-dichloro-diphenyl methane, Monomethyl-dibromo-diphenyl methane, - any mixture containing any of the abovementioned substances in a total of more than 0,005 % by weight; (b) 'equipment containing PCBs` means any equipment containing PCBs or having contained PCBs (e.g. transformers, capacitors, receptacles containing residual stocks) which has not been decontaminated.
~~~~


## Sample 24: en-es

Case: `es-1`; document: `WO-2012163308-A2`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (English):

Sentence 1:

~~~~text
The invention relates to a multi-functional, integrated modular plant for separating solids, oils and hydrocarbons and treating oil industry wastewater.
~~~~

Reference (Spanish):

Sentence 1:

~~~~text
Denominado:Planta Modular Integrada, Multifuncional para Separar Sólidos, aceites e hidrocarburos y tratar las aguas residuales industriales petroleras.
~~~~


### Stanza, cap 4

Raw link 1:

Source (English):

Sentence 1:

~~~~text
The invention relates to a multi-functional, integrated modular plant for separating solids, oils and hydrocarbons and treating oil industry wastewater.
~~~~

Reference (Spanish):

Sentence 1:

~~~~text
Denominado:Planta Modular Integrada, Multifuncional para Separar Sólidos, aceites e hidrocarburos y tratar las aguas residuales industriales petroleras.
~~~~


## Sample 25: en-es

Case: `es-1`; document: `WO-2012163308-A2`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 3:

Source (English):

Sentence 4:

~~~~text
The plant is multi-functional in that it contains integrated systems for separating solids and crumbly sludge using groups of micrometer screens or vibrating sieves (10), (11), (12), (13), (14) driven by an electric vibrating motor (15).
~~~~

Reference (Spanish):

Sentence 3:

~~~~text
En su novedad es multifuncional porque contiene sistemas integrados de separación de sólidos, lodos grumosos mediante conjuntos de mallas en micrones o zarandas (10),(11),(12),(13),(14) vibratorias generadas por un motor eléctrico vibrador (15).
~~~~


### Stanza, cap 4

Raw link 3:

Source (English):

Sentence 3:

~~~~text
The plant is multi-functional in that it contains integrated systems for separating solids and crumbly sludge using groups of micrometer screens or vibrating sieves (10), (11), (12), (13), (14) driven by an electric vibrating motor (15).
~~~~

Reference (Spanish):

Sentence 3:

~~~~text
En su novedad es multifuncional porque contiene sistemas integrados de separación de sólidos, lodos grumosos mediante conjuntos de mallas en micrones o zarandas (10),(11),(12),(13),(14) vibratorias generadas por un motor eléctrico vibrador (15).
~~~~


## Sample 26: en-fr

Case: `fr-2`; document: `WO-2008127602-A2`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 3:

Source (English):

Sentence 3:

~~~~text
The sorbents may be prepared by loading H<SUB>2</SUB>S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philic polymer(s) or mixtures thereof, as well as any one or more of H<SUB>2</SUB>S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philic compound(s) or mixtures thereof on to porous materials such as mesoporous, microporous or macroporous materials.
~~~~

Reference (French):

Sentence 3:

~~~~text
On peut les préparer par chargement de polymère(s) H2S-, COS-, CO2-, N2O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philes ou de mélanges correspondants, ou de l'un quelconque de composé(s) H<SUB>2</SUB>S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philes ou de mélanges correspondants sur des matériaux poreux du type mésoporeux, microporeux ou macroporeux.
~~~~


### Stanza, cap 4

Raw link 11:

Source (English):

Sentence 11:

~~~~text
The sorbents may be prepared by loading H<SUB>2</SUB>S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>
~~~~

Reference (French):

Sentence 3:

~~~~text
On peut les préparer par chargement de polymère(s) H2S-, COS-, CO2-, N2O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philes ou de mélanges correspondants, ou de l'un quelconque de composé(s) H<SUB>2</SUB>S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>O-, C<SUB>2</SUB>H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>H<SUB>4</SUB>S-, CH<SUB>3</SUB>SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philes ou de mélanges correspondants sur des matériaux poreux du type mésoporeux, microporeux ou macroporeux.
~~~~

Raw link 12:

Source (English):

Sentence 12:

~~~~text
O-, C<SUB>2</SUB>
~~~~

Reference (French):

**Unmatched: no text on this side.**

Raw link 13:

Source (English):

Sentence 13:

~~~~text
H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>
~~~~

Reference (French):

**Unmatched: no text on this side.**

Raw link 14:

Source (English):

Sentence 14:

~~~~text
H<SUB>4</SUB>S-, CH<SUB>3</SUB>
~~~~

Reference (French):

**Unmatched: no text on this side.**

Raw link 15:

Source (English):

Sentence 15:

~~~~text
SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philic polymer(s) or mixtures thereof, as well as any one or more of H<SUB>2</SUB>
~~~~

Reference (French):

**Unmatched: no text on this side.**

Raw link 16:

Source (English):

Sentence 16:

~~~~text
S-, COS-, CO<SUB>2</SUB>-, N<SUB>2</SUB>O, NO-, NO<SUB>2</SUB>-, SO<SUB>2</SUB>-, SO<SUB>3</SUB>-, HCl-, HF-, HCN-, NH<SUB>3</SUB>-, H<SUB>2</SUB>
~~~~

Reference (French):

**Unmatched: no text on this side.**

Raw link 17:

Source (English):

Sentence 17:

~~~~text
O-, C<SUB>2</SUB>
~~~~

Reference (French):

**Unmatched: no text on this side.**

Raw link 18:

Source (English):

Sentence 18:

~~~~text
H<SUB>5</SUB>OH-, CH<SUB>3</SUB>OH-, HCHO-, CHCl<SUB>3</SUB>-, CH<SUB>2</SUB>Cl<SUB>2</SUB>-, CH<SUB>3</SUB>Cl-, CS<SUB>2</SUB>-, C<SUB>4</SUB>
~~~~

Reference (French):

**Unmatched: no text on this side.**

Raw link 19:

Source (English):

Sentence 19:

~~~~text
H<SUB>4</SUB>S-, CH<SUB>3</SUB>
~~~~

Reference (French):

**Unmatched: no text on this side.**

Raw link 20:

Source (English):

Sentence 20:

~~~~text
SH-, CH<SUB>3</SUB>-S-CH<SUB>3</SUB>-philic compound(s) or mixtures thereof on to porous materials such as mesoporous, microporous or macroporous materials.
~~~~

Reference (French):

**Unmatched: no text on this side.**


## Sample 27: en-fr

Case: `fr-1`; document: `CA-2924318-C`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 4:

Source (English):

Sentence 4:

~~~~text
The crystalline structure as defined in Claim 1 wherein each of said structures is in substantially pure form.
~~~~

Reference (French):

Sentence 4:

~~~~text
La structure cristalline ainsi que définie à laffirmation 1 où chaque structure mentionnée est sous sa forme essentiellement pure.
~~~~


### Stanza, cap 4

Raw link 2:

Source (English):

Sentence 2:

~~~~text
2. The crystalline structure as defined in Claim 1 wherein each of said structures is in substantially pure form.
~~~~

Reference (French):

Sentence 3:

~~~~text
2.
~~~~

Sentence 4:

~~~~text
La structure cristalline ainsi que définie à laffirmation 1 où chaque structure mentionnée est sous sa forme essentiellement pure.
~~~~


## Sample 28: de-fr

Case: `fr-3`; document: `WO-2008034399-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 3:

Source (German):

Sentence 4:

~~~~text
2) Aromatische Polymere, die sowohl mit Sulfonatgruppen -SO<SUB>2</SUB>X als auch mit Phosphonatgruppen -POX<SUB>2</SUB> modifiziert sind, und die Sulfonat- und Phosphonatgruppen entweder direkt angebunden an die aromatische Hauptkette oder am Ende einer Alkyl- oder Perfluoralkylseitenkette an die Polymerhauptkette angebunden sind, wobei die Phosphonsäure- und der Sulfonsäuregruppen sowie nicht mit diesen Kationenaustauschergruppen modifizierte Einheiten statistisch oder in Blöcken angeordnet sein können: (2a) Statistische Copolymere: (Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-(Ar<SUB>o</SUB>(POX<SUB>2</SUB>)<SUB>p</SUB>)-stat-Ar<SUB>q</SUB> beziehungsweise: ((Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-((Ar<SUB>F</SUB>)<SUB>O</SUB>(POX<SUB>2</SUB>)<SUB>P</SUB>)- stat-(Ar<SUB>F</SUB>)<SUB>q</SUB> mit n, o, p=0, 1-1000.
~~~~

Reference (French):

Sentence 3:

~~~~text
2) des polymères aromatiques qui son modifiés tant par des groupes sulfonates -SO<SUB>2</SUB>X que par des groupes phosphonate -POX<SUB>2</SUB>, et les groupes sulfonates et phosphonates sont liés directement à la chaîne principale aromatique ou à la chaîne principale polymérique à la fin d'une chaîne latérale alkyle ou perfluoralkyle, les groupes d'acide phosphonique et les groupes d'acide sulfonique ainsi que les unités non modifiées par ces groupes d'échange cationique peuvent être placées de manière statistique ou en blocs : (2a) copolymères statistiques : (Ar<SUB>m</SUB>(SCO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-(Ar<SUB>o</SUB>(POX<SUB>2</SUB>)<SUB>p</SUB>)-stat-Ar<SUB>q</SUB> ou : ((Ar<SUB>F</SUB>)<SUB>m</SUB>(SCO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-((Ar<SUB>F</SUB>)<SUB>O</SUB>(POX<SUB>2</SUB>)<SUB>P</SUB>)- stat-(Ar<SUB>F</SUB>)<SUB>q</SUB> où n, o, p=0, 1-1000.
~~~~


### Stanza, cap 4

Raw link 3:

Source (German):

Sentence 2:

~~~~text
(2) Aromatische Polymere, die sowohl mit Sulfonatgruppen -SO<SUB>2</SUB>X als auch mit Phosphonatgruppen -POX<SUB>2</SUB> modifiziert sind, und die Sulfonat- und Phosphonatgruppen entweder direkt angebunden an die aromatische Hauptkette oder am Ende einer Alkyl- oder Perfluoralkylseitenkette an die Polymerhauptkette angebunden sind, wobei die Phosphonsäure- und der Sulfonsäuregruppen sowie nicht mit diesen Kationenaustauschergruppen modifizierte Einheiten statistisch oder in Blöcken angeordnet sein können: (2a) Statistische Copolymere: (Ar<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-(Ar<SUB>o</SUB>(POX<SUB>2</SUB>)<SUB>p</SUB>)-stat-Ar<SUB>q</SUB> beziehungsweise: ((Ar<SUB>F</SUB>)<SUB>m</SUB>(SO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-((Ar<SUB>F</SUB>)<SUB>O</SUB>(POX<SUB>2</SUB>)<SUB>P</SUB>)- stat-(Ar<SUB>F</SUB>)<SUB>q</SUB> mit n, o, p=0, 1-1000.
~~~~

Reference (French):

Sentence 3:

~~~~text
(2) des polymères aromatiques qui son modifiés tant par des groupes sulfonates -SO<SUB>2</SUB>X que par des groupes phosphonate -POX<SUB>2</SUB>, et les groupes sulfonates et phosphonates sont liés directement à la chaîne principale aromatique ou à la chaîne principale polymérique à la fin d'une chaîne latérale alkyle ou perfluoralkyle, les groupes d'acide phosphonique et les groupes d'acide sulfonique ainsi que les unités non modifiées par ces groupes d'échange cationique peuvent être placées de manière statistique ou en blocs : (2a) copolymères statistiques : (Ar<SUB>m</SUB>(SCO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-(Ar<SUB>o</SUB>(POX<SUB>2</SUB>)<SUB>p</SUB>)-stat-Ar<SUB>q</SUB> ou : ((Ar<SUB>F</SUB>)<SUB>m</SUB>(SCO<SUB>2</SUB>X)<SUB>n</SUB>)-stat-((Ar<SUB>F</SUB>)<SUB>O</SUB>(POX<SUB>2</SUB>)<SUB>P</SUB>)- stat-(Ar<SUB>F</SUB>)<SUB>q</SUB> où n, o, p=0, 1-1000.
~~~~


## Sample 29: de-fr

Case: `fr-3`; document: `WO-2008034399-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 4:

Source (German):

Sentence 5:

~~~~text
Auch statistische Copolymere dieser Art aus teilfluorierten und nichtfluorierten Polymer- Wiederholungseinheiten sind möglich. (
~~~~

Reference (French):

Sentence 4:

~~~~text
Les copolymères statistiques de ce type composés d'unités récurrentes polymériques partiellement fluorées et non fluorées sont également possibles. (
~~~~


### Stanza, cap 4

Raw link 4:

Source (German):

Sentence 3:

~~~~text
Auch statistische Copolymere dieser Art aus teilfluorierten und nichtfluorierten Polymer- Wiederholungseinheiten sind möglich.
~~~~

Reference (French):

Sentence 4:

~~~~text
Les copolymères statistiques de ce type composés d'unités récurrentes polymériques partiellement fluorées et non fluorées sont également possibles.
~~~~


## Sample 30: fr-ja

Case: `ja-1`; document: `WO-2025205807-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (French):

Sentence 2:

~~~~text
L'agent d'alignement de cristaux liquides contient un composant (A) et un composant (B).
~~~~

Reference (Japanese):

Sentence 2:

~~~~text
下記の（Ａ）成分と（Ｂ）成分とを含有する液晶配向剤。 （
~~~~


### Stanza, cap 4

Raw link 2:

Source (French):

Sentence 2:

~~~~text
L'agent d'alignement de cristaux liquides contient un composant (A) et un composant (B).
~~~~

Reference (Japanese):

Sentence 2:

~~~~text
下記の（Ａ）成分と（Ｂ）成分とを含有する液晶配向剤。
~~~~


## Sample 31: fr-ja

Case: `ja-1`; document: `WO-2025205807-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 19:

Source (French):

Sentence 9:

~~~~text
Dans la formule (q4), R 5 représente un atome d'hydrogène, un groupe hydroxy ou un groupe organique monovalent.)) ;
~~~~

Reference (Japanese):

Sentence 17:

~~~~text
式（ｑ４）中、Ｒ ５ は水素原子、ヒドロキシ基、又は１価の有機基を表す。
~~~~


### Stanza, cap 4

Raw link 19:

Source (French):

Sentence 15:

~~~~text
et *2 dans *1-C(R q1 ) 2 -*2 est lié à un groupe organique monovalent ayant un groupe contenant un hétéroatome. ) (Dans la formule (q2), R 3 représente un atome d'hydrogène ou un groupe organique monovalent. ) (Dans la formule (q3), R 4 représente un atome d'hydrogène, un groupe hydroxy, un atome d'halogène ou un groupe organique monovalent.) (Dans la formule (q4), R 5 représente un atome d'hydrogène, un groupe hydroxy ou un groupe organique monovalent.)) ; et * représente une liaison à Ar 1 ou Ar 1' .)
~~~~

Reference (Japanese):

Sentence 24:

~~~~text
式（ｑ３）中、Ｒ ４ は水素原子、ヒドロキシ基、ハロゲン原子、又は１価の有機基を表す。
~~~~

Sentence 25:

~~~~text
式（ｑ４）中、Ｒ ５ は水素原子、ヒドロキシ基、又は１価の有機基を表す。
~~~~

Sentence 26:

~~~~text
＊はＡｒ １
~~~~

Sentence 27:

~~~~text
又はＡｒ １' と結合する結合手を表す。
~~~~


## Sample 32: en-ja

Case: `ja-3`; document: `WO-2026070749-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 3:

Source (English):

Sentence 5:

~~~~text
a1: The section to which the arithmetic mean of the Re/(Ti + Zr) ratios in the dielectric ceramic layer (hereinafter referred to as the concentration ratio arithmetic mean of Re/(Ti + Zr) ratios) belongs is defined as the mean concentration ratio belonging section of Re/(Ti + Zr) ratio.
~~~~

Reference (Japanese):

Sentence 2:

~~~~text
ａ１：上記誘電体セラミック層におけるＲｅ／（Ｔｉ＋Ｚｒ）比の算術平均（以下、Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比算術平均という）が帰属する区間を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間と定義する。
~~~~


### Stanza, cap 4

Raw link 6:

Source (English):

Sentence 5:

~~~~text
a1: The section to which the arithmetic mean of the Re/(Ti + Zr) ratios in the dielectric ceramic layer (hereinafter referred to as the concentration ratio arithmetic mean of Re/(Ti + Zr) ratios) belongs is defined as the mean concentration ratio belonging section of Re/(Ti + Zr) ratio.
~~~~

Reference (Japanese):

Sentence 5:

~~~~text
ａ１：上記誘電体セラミック層におけるＲｅ／（Ｔｉ＋Ｚｒ）比の算術平均（以下、Ｒｅ／（Ｔｉ＋Ｚｒ）比の濃度比算術平均という）が帰属する区間を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間と定義する。
~~~~


## Sample 33: en-ja

Case: `ja-3`; document: `WO-2026070749-A1`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 4:

Source (English):

Sentence 6:

~~~~text
a2: The relative frequency corresponding to a half of the relative frequency of the mean concentration ratio belonging section of Re/(Ti + Zr) ratio is defined as the half value of the Re/(Ti + Zr) ratio.
~~~~

Reference (Japanese):

Sentence 3:

~~~~text
ａ２：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間の相対頻度の半分に相当する相対頻度を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値と定義する。
~~~~


### Stanza, cap 4

Raw link 7:

Source (English):

Sentence 6:

~~~~text
a2: The relative frequency corresponding to a half of the relative frequency of the mean concentration ratio belonging section of Re/(Ti + Zr) ratio is defined as the half value of the Re/(Ti + Zr) ratio.
~~~~

Reference (Japanese):

Sentence 6:

~~~~text
ａ２：上記Ｒｅ／（Ｔｉ＋Ｚｒ）比の平均濃度比帰属区間の相対頻度の半分に相当する相対頻度を、Ｒｅ／（Ｔｉ＋Ｚｒ）比の半値と定義する。
~~~~


## Sample 34: fr-pt

Case: `pt-1`; document: `jrc22004D0121`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (French):

Sentence 2:

~~~~text
2) La décision 2004/11/CE de la Commission du 18 décembre 2003 fixant les modalités applicables aux essais et analyses comparatifs communautaires concernant les semences et matériels de multiplication de certains végétaux des espèces agricoles, légumières et de vigne visés par les directives 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE et 2002/57/CE du Conseil pour les années 2004 et 2005 [2] doit être intégrée à l'accord. (
~~~~

Reference (Portuguese):

Sentence 2:

~~~~text
2) A Decisão 2004/11/CE da Comissão, de 18 de Dezembro de 2003, que estabelece as disposições relativas aos ensaios e testes comparativos comunitários de sementes e materiais de propagação de certas plantas de espécies agrícolas, de produtos hortícolas e de vinha, ao abrigo das Directivas 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE e 2002/57/CE do Conselho para os anos 2004 e 2005 [2], deve ser incorporada no acordo. (
~~~~


### Stanza, cap 4

Raw link 2:

Source (French):

Sentence 2:

~~~~text
L'annexe I de l'accord a été modifiée par la décision du Comité mixte de l'EEE no 68/2004 du 4 mai 2004 [1].
~~~~

Sentence 3:

~~~~text
(2)
~~~~

Reference (Portuguese):

Sentence 3:

~~~~text
O anexo I do acordo foi alterado pela Decisão do Comité Misto do EEE n.o 68/2004 de 4 de Maio de 2004 [1]. (2)
~~~~

Raw link 3:

Source (French):

Sentence 4:

~~~~text
La décision 2004/11/CE de la Commission du 18 décembre 2003 fixant les modalités applicables aux essais et analyses comparatifs communautaires concernant les semences et matériels de multiplication de certains végétaux des espèces agricoles, légumières et de vigne visés par les directives 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE et 2002/57/CE du Conseil pour les années 2004 et 2005 [2] doit être intégrée à l'accord.
~~~~

Reference (Portuguese):

Sentence 4:

~~~~text
A Decisão 2004/11/CE da Comissão, de 18 de Dezembro de 2003, que estabelece as disposições relativas aos ensaios e testes comparativos comunitários de sementes e materiais de propagação de certas plantas de espécies agrícolas, de produtos hortícolas e de vinha, ao abrigo das Directivas 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE e 2002/57/CE do Conselho para os anos 2004 e 2005 [2], deve ser incorporada no acordo.
~~~~


## Sample 35: fr-pt

Case: `pt-1`; document: `jrc22004D0121`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 3:

Source (French):

Sentence 3:

~~~~text
3) La décision 2004/57/CE de la Commission du 23 décembre 2003 relative à la poursuite en 2004 des essais et analyses comparatifs communautaires débutés en 2003 concernant les semences et matériels de multiplication de graminées, Triticum aestivum, Brassica napus et Allium ascalonicum en vertu des directives 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE et 2002/57/CE du Conseil [3], doit être intégrée à l'accord. (
~~~~

Reference (Portuguese):

Sentence 3:

~~~~text
3) A Decisão 2004/57/CE da Comissão, de 23 de Dezembro de 2003, relativa ao prosseguimento em 2004 dos ensaios e testes comparativos comunitários, iniciados em 2003, de sementes e propágulos de gramíneas, Triticum aestivum, Brassica napus e Allium ascalonicum ao abrigo das Directivas 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE e 2002/57/CE do Conselho [3], deve ser incorporada no acordo. (
~~~~


### Stanza, cap 4

Raw link 4:

Source (French):

Sentence 5:

~~~~text
(3)
~~~~

Reference (Portuguese):

Sentence 5:

~~~~text
(3)
~~~~

Raw link 5:

Source (French):

Sentence 6:

~~~~text
La décision 2004/57/CE de la Commission du 23 décembre 2003 relative à la poursuite en 2004 des essais et analyses comparatifs communautaires débutés en 2003 concernant les semences et matériels de multiplication de graminées, Triticum aestivum, Brassica napus et Allium ascalonicum en vertu des directives 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE et 2002/57/CE du Conseil [3], doit être intégrée à l'accord.
~~~~

Reference (Portuguese):

Sentence 6:

~~~~text
A Decisão 2004/57/CE da Comissão, de 23 de Dezembro de 2003, relativa ao prosseguimento em 2004 dos ensaios e testes comparativos comunitários, iniciados em 2003, de sementes e propágulos de gramíneas, Triticum aestivum, Brassica napus e Allium ascalonicum ao abrigo das Directivas 66/401/CEE, 66/402/CEE, 68/193/CEE, 92/33/CEE, 2002/54/CE, 2002/55/CE, 2002/56/CE e 2002/57/CE do Conselho [3], deve ser incorporada no acordo.
~~~~


## Sample 36: de-pt

Case: `pt-2`; document: `jrc31996L0059`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 18:

Source (German):

Sentence 17:

~~~~text
Im Sinne dieser Richtlinie bezeichnet der Ausdruck - polychlorierte Biphenyle, - polychlorierte Terphenyle, - Monomethyltetrachlordiphenylmethan, Monomethyldichlordiphenylmethan, Monomethyldibromodiphenylmethan, - jedes Gemisch mit einem Summengehalt von mehr als 0,005 Gewichtsprozent der vorgenannten Stoffe; b) "PCB-haltige Geräte" jede Einrichtung, die PCB enthält oder enthalten hat (z. B. Transformatoren, Kondensatoren, Behälter mit Restbeständen) und nicht dekontaminiert worden ist.
~~~~

Reference (Portuguese):

Sentence 2:

~~~~text
Para efeitos da presente directiva, entende-se por: - os policlorobifenilos, - os policlorotrifenilos, - o monometilotetraclorodifenilmetano, o monometilodiclorodifenilmetano, o monometilodibromodifenilmetano, - qualquer mistura com um teor acumulado das substâncias acima referidas superior a 0,005 % em peso; b) «Equipamentos que contenham PCB »: qualquer equipamento que contenha ou tenha contido PCB (por exemplo, transformadores, condensadores, recipientes que contenham depósitos residuais) e que não tenha sido descontaminado.
~~~~


### Stanza, cap 4

Raw link 14:

Source (German):

Sentence 20:

~~~~text
Im Sinne dieser Richtlinie bezeichnet der Ausdruck - polychlorierte Biphenyle, - polychlorierte Terphenyle, - Monomethyltetrachlordiphenylmethan, Monomethyldichlordiphenylmethan, Monomethyldibromodiphenylmethan, - jedes Gemisch mit einem Summengehalt von mehr als 0,005 Gewichtsprozent der vorgenannten Stoffe; b) "PCB-haltige Geräte" jede Einrichtung, die PCB enthält oder enthalten hat (z. B. Transformatoren, Kondensatoren, Behälter mit Restbeständen) und nicht dekontaminiert worden ist.
~~~~

Reference (Portuguese):

Sentence 11:

~~~~text
Para efeitos da presente directiva, entende-se por: - os policlorobifenilos, - os policlorotrifenilos, - o monometilotetraclorodifenilmetano, o monometilodiclorodifenilmetano, o monometilodibromodifenilmetano, - qualquer mistura com um teor acumulado das substâncias acima referidas superior a 0,005 % em peso; b)
~~~~


## Sample 37: de-pt

Case: `pt-3`; document: `jrc31994D0438`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 10:

Source (German):

Sentence 9:

~~~~text
Ein Drittland wird als frei von Gefluegelpest und Newcastle-Krankheit eingestuft, wenn es mindestens folgende allgemeine Kriterien erfuellt: a) es muß eine allgemeine Tiergesundheitsüberwachung gegeben sein, die eine angemessene Beobachtung der Gefluegelbestände erlaubt;
~~~~

Reference (Portuguese):

Sentence 2:

~~~~text
Um país terceiro será classificado como indemne de gripe aviária e da doença de Newcastle se satisfizer, pelo menos, os seguintes critérios gerais: a) Deve dispor de estruturas sanitárias gerais que permitam o controlo adequado dos bandos de aves de capoeira;
~~~~


### Stanza, cap 4

Raw link 11:

Source (German):

Sentence 10:

~~~~text
Ein Drittland wird als frei von Gefluegelpest und Newcastle-Krankheit eingestuft, wenn es mindestens folgende allgemeine Kriterien erfuellt: a) es muß eine allgemeine Tiergesundheitsüberwachung gegeben sein, die eine angemessene Beobachtung der Gefluegelbestände erlaubt;
~~~~

Reference (Portuguese):

Sentence 10:

~~~~text
Um país terceiro será classificado como indemne de gripe aviária e da doença de Newcastle se satisfizer, pelo menos, os seguintes critérios gerais: a)
~~~~


## Sample 38: en-ru

Case: `ru-2`; document: `RU-2767652-C2`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (English):

Sentence 2:

~~~~text
SUBSTANCE: invention relates to organic compounds.
~~~~

Reference (Russian):

Sentence 1:

~~~~text
Изобретение относится к области органических соединений.
~~~~


### Stanza, cap 4

Raw link 2:

Source (English):

Sentence 2:

~~~~text
SUBSTANCE: invention relates to organic compounds.
~~~~

Reference (Russian):

Sentence 1:

~~~~text
Изобретение относится к области органических соединений.
~~~~


## Sample 39: en-ru

Case: `ru-3`; document: `RU-2737893-C2`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (English):

Sentence 2:

~~~~text
SUBSTANCE: present invention relates to a nanoparticle, a composition, a preparation of eye drops and an applicator.
~~~~

Reference (Russian):

Sentence 1:

~~~~text
Настоящее изобретение относится к наночастице, композиции, препарату глазных капель и аппликатору.
~~~~


### Stanza, cap 4

Raw link 2:

Source (English):

Sentence 2:

~~~~text
SUBSTANCE: present invention relates to a nanoparticle, a composition, a preparation of eye drops and an applicator.
~~~~

Reference (Russian):

Sentence 1:

~~~~text
Настоящее изобретение относится к наночастице, композиции, препарату глазных капель и аппликатору.
~~~~


## Sample 40: en-zh

Case: `zh-2`; document: `CN-103889983-A`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 1:

Source (English):

Sentence 1:

~~~~text
2-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}ethan-1-amine; 3- aminopropyl 4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidine-1-carboxylate; 1-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}-4- (dimethylamino)butan-1-one; 5-amino-1-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3- yl]piperidin-1-yl}pentan-1-one; N-(2-aminoethyl)-4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]piperidine-1-carboxamide; N-(3-aminopropyl)-4-[1-(4-chlorophenyl)-1H- pyrrolo[2,3-c]pyridin-3-yl]piperidine-1-carboxamide; 4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]-N-[3-(dimethylamino)propyl]piperidine-1-carboxamide; 1-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)piperazine; 4-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)morpholine; 1-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)-1,4-diazepane; ethyl 1- [1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylate; ethyl 1-[1-(4- methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylate; 1-[1-(4- chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylic acid; N-(2- aminoethyl)-1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxamide; 4-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin-4 yl}carbonyl)morpholine; 1-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin- 4-yl}carbonyl)piperazine; {4-[1-(4-methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin- 3-yl}methanol; {4-[1-(4-methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin-2-yl}methanol; [(3R)-4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin-3- yl]methanol; methyl 4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholine-3- carboxylate; N-(2-aminoethyl)-4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]morpholine-3-carboxamide; 2-{4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]morpholin-3-yl}ethan-1-ol; methyl 1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]piperidine-2-carboxylate; N-(2-aminoethyl)-1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4- c]pyridin-3-yl]piperidine-2-carboxamide; 1-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4- c]pyridin-3-yl]piperidin-2-yl}carbonyl)piperazine; 4-[1-(4-methylphenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]morpholine; 1-(4-chlorophenyl)-3-(piperidin-4-yl)-1H-pyrrolo[2,3-c]pyridin-4- ol; N-butyl-1-(4-chlorophenyl)-N-methyl-1H-pyrazolo[3,4-c]pyridin-3-amine; 1-[4- (fluoromethyl)phenyl]-3-(oxan-4-yl)-1H-pyrazolo[3,4-c]pyridine; and 3-({4-[1-(4- chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin-1-yl}methyl)pyridine are useful for the inhibition of SSAO activity.
~~~~

Reference (Chinese):

Sentence 1:

~~~~text
2-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}乙-1-胺；4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酸3-氨基丙酯；1-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}-4-(二甲氨基)丁-1-酮；5-氨基-1-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}戊-1-酮；N-(2-氨基乙基)-4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酰胺；N-(3-氨基丙基)-4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酰胺；4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]-N-[3-(二甲氨基)丙基]哌啶-1-甲酰胺；1-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)哌嗪；4-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)吗啉；1-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)-1,4-二氮杂环庚烷；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸乙酯；1-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸乙酯；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸；N-(2-氨基乙基)-1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酰胺；4-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4yl}羰基)吗啉；1-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-基}羰基)哌嗪；{4-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基}甲醇；{4-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-2-基}甲醇；[(3R)-4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基]甲醇；4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-甲酸甲酯；N-(2-氨基乙基)-4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-甲酰胺；2-{4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基}乙-1-醇；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-甲酸甲酯；N-(2-氨基乙基)-1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-甲酰胺；1-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-基}羰基)哌嗪；4-[1-(4-甲基苯基)-1H-吡咯并[2,3-c]吡啶-3-基]吗啉；1-(4-氯苯基)-3-(哌啶-4-基)-1H-吡咯并[2,3-c]吡啶-4-醇；N-丁基-1-(4-氯苯基)-N-甲基-1H-吡唑并[3,4-c]吡啶-3-胺；1-[4-(氟甲基)苯基]-3-(噁烷-4-基)-1H-吡唑并[3,4-c]吡啶；和3-({4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-1-基}甲基)吡啶用于抑制SSAO活性。
~~~~


### Stanza, cap 4

Raw link 1:

Source (English):

Sentence 1:

~~~~text
2-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}ethan-1-amine; 3- aminopropyl 4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidine-1-carboxylate; 1-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}-4- (dimethylamino)butan-1-one; 5-amino-1-{4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3- yl]piperidin-1-yl}pentan-1-one; N-(2-aminoethyl)-4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]piperidine-1-carboxamide; N-(3-aminopropyl)-4-[1-(4-chlorophenyl)-1H- pyrrolo[2,3-c]pyridin-3-yl]piperidine-1-carboxamide; 4-[1-(4-chlorophenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]-N-[3-(dimethylamino)propyl]piperidine-1-carboxamide; 1-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)piperazine; 4-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)morpholine; 1-({4-[1-(4- chlorophenyl)-1H-pyrrolo[2,3-c]pyridin-3-yl]piperidin-1-yl}carbonyl)-1,4-diazepane; ethyl 1- [1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylate; ethyl 1-[1-(4- methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylate; 1-[1-(4- chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxylic acid; N-(2- aminoethyl)-1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidine-4-carboxamide; 4-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin-4 yl}carbonyl)morpholine; 1-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin- 4-yl}carbonyl)piperazine; {4-[1-(4-methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin- 3-yl}methanol; {4-[1-(4-methylphenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin-2-yl}methanol; [(3R)-4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholin-3- yl]methanol; methyl 4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]morpholine-3- carboxylate; N-(2-aminoethyl)-4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]morpholine-3-carboxamide; 2-{4-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]morpholin-3-yl}ethan-1-ol; methyl 1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3- yl]piperidine-2-carboxylate; N-(2-aminoethyl)-1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4- c]pyridin-3-yl]piperidine-2-carboxamide; 1-({1-[1-(4-chlorophenyl)-1H-pyrazolo[3,4- c]pyridin-3-yl]piperidin-2-yl}carbonyl)piperazine; 4-[1-(4-methylphenyl)-1H-pyrrolo[2,3- c]pyridin-3-yl]morpholine; 1-(4-chlorophenyl)-3-(piperidin-4-yl)-1H-pyrrolo[2,3-c]pyridin-4- ol; N-butyl-1-(4-chlorophenyl)-N-methyl-1H-pyrazolo[3,4-c]pyridin-3-amine; 1-[4- (fluoromethyl)phenyl]-3-(oxan-4-yl)-1H-pyrazolo[3,4-c]pyridine; and 3-({4-[1-(4- chlorophenyl)-1H-pyrazolo[3,4-c]pyridin-3-yl]piperidin-1-yl}methyl)pyridine are useful for the inhibition of SSAO activity.
~~~~

Reference (Chinese):

Sentence 1:

~~~~text
2-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}乙-1-胺；4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酸3-氨基丙酯；1-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}-4-(二甲氨基)丁-1-酮；5-氨基-1-{4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}戊-1-酮；N-(2-氨基乙基)-4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酰胺；N-(3-氨基丙基)-4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-甲酰胺；4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]-N-[3-(二甲氨基)丙基]哌啶-1-甲酰胺；1-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)哌嗪；4-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)吗啉；1-({4-[1-(4-氯苯基)-1H-吡咯并[2,3-c]吡啶-3-基]哌啶-1-基}羰基)-1,4-二氮杂环庚烷；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸乙酯；1-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸乙酯；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酸；N-(2-氨基乙基)-1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-甲酰胺；4-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4yl}羰基)吗啉；1-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-4-基}羰基)哌嗪；{4-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基}甲醇；{4-[1-(4-甲基苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-2-基}甲醇；[(3R)-4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基]甲醇；4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-甲酸甲酯；N-(2-氨基乙基)-4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-甲酰胺；2-{4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]吗啉-3-基}乙-1-醇；1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-甲酸甲酯；N-(2-氨基乙基)-1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-甲酰胺；1-({1-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-2-基}羰基)哌嗪；4-[1-(4-甲基苯基)-1H-吡咯并[2,3-c]吡啶-3-基]吗啉；1-(4-氯苯基)-3-(哌啶-4-基)-1H-吡咯并[2,3-c]吡啶-4-醇；N-丁基-1-(4-氯苯基)-N-甲基-1H-吡唑并[3,4-c]吡啶-3-胺；1-[4-(氟甲基)苯基]-3-(噁烷-4-基)-1H-吡唑并[3,4-c]吡啶；和3-({4-[1-(4-氯苯基)-1H-吡唑并[3,4-c]吡啶-3-基]哌啶-1-基}甲基)吡啶用于抑制SSAO活性。
~~~~


## Sample 41: en-zh

Case: `zh-3`; document: `TW-201519892-A`.
All link and sentence numbers below are 1-based.

### Previous

Raw link 2:

Source (English):

Sentence 2:

~~~~text
The subject invention also provides a pharmaceutical composition comprising an amount of laquinimod and at least one of 2-chloro-6-(3-(ethyl(phenyl)amino)-2-hydroxy-N-methyl-3-oxopropanamido)benzoic acid (BH-3-HLAQ), 5-Chloro-4-hydroxy-1-methylquinolin-2(1H)-one (MCQ), 5-Chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylic acid (MCQCA), Methyl 5-chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylate (MCQME), N-Ethylaniline (NEA), and Ethyl 5-chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylate (MCQEE).
~~~~

Reference (Chinese):

Sentence 1:

~~~~text
本發明提供拉喹莫德鈉(laquinimod sodium)結晶粒子之混合物，其中(i)佔總體積量90%或90%以上之拉喹莫德鈉粒子具有40微米或40微米以下之粒徑或(ii)佔總體積量50%或50%以上之拉喹莫德鈉粒子具有15微米或15微米以下之粒徑，且其中：a)該混合物具有0.2g/mL至0.4g/mL之容積密度；b)該混合物具有0.40g/mL至0.7g/mL之敲緊密度；c)該混合物中重金屬之量相對於拉喹莫德鈉重量計不超過0.002%的重金屬；d)該混合物中5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉(MCQ)之量如由HPLC所量測相對於拉喹莫德鈉之量不超過0.15%；e)該混合物中5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉-3-甲酸(MCQCA)之量如由HPLC所量測相對於拉喹莫德鈉之量不超過0.15%；或f)該混合物中5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉-3-甲酸甲酯(MCQME)之量如由HPLC所量測相對於拉喹莫德鈉之量不超過0.12%。
~~~~


### Stanza, cap 4

Raw link 3:

Source (English):

Sentence 2:

~~~~text
The subject invention also provides a pharmaceutical composition comprising an amount of laquinimod and at least one of 2-chloro-6-(3-(ethyl(phenyl)amino)-2-hydroxy-N-methyl-3-oxopropanamido)benzoic acid (BH-3-HLAQ), 5-Chloro-4-hydroxy-1-methylquinolin-2(1H)-one (MCQ), 5-Chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylic acid (MCQCA), Methyl 5-chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylate (MCQME), N-Ethylaniline (NEA), and Ethyl 5-chloro-4-hydroxy-1-methyl-2-oxo-1,2-dihydroquinoline-3-carboxylate (MCQEE).
~~~~

Reference (Chinese):

Sentence 2:

~~~~text
本發明亦提供一種醫藥組合物，其包含一定量拉喹莫德及2-氯-6-(3-(乙基(苯基)胺基)-2-羥基-N-甲基-3-側氧基丙醯胺基)苯甲酸(BH-3-HLAQ)、5-氯-4-羥基-1-甲基喹啉-2(1H)-酮(MCQ)、5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉-3-甲酸(MCQCA)、5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉-3-甲酸甲酯(MCQME)、N-乙基苯胺(NEA)及5-氯-4-羥基-1-甲基-2-側氧基-1,2-二氫喹啉-3-甲酸乙酯(MCQEE)中之至少一者。
~~~~
