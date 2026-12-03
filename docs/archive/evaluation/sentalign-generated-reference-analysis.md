# Matched Generated Translation / Reference Analysis

Historical review. For current setup and usage, see the
[evaluation guide](../../evaluation-metrics.md).

Reviewer: GitHub Copilot, 2026-12-02. AI-assisted linguistic inspection, not
independent human labels or certified technical/legal review.

Inputs: [full paired texts](sentalign-generated-reference-review.md) and
[saved alignment results](../../../reports/real_document_metrics/sentalign_generated_reference_20261202.json).
All 65 spaCy and 68 Stanza matched links were inspected. Unmatched neighbors and
the original sources were consulted to distinguish misplaced boundaries from
content absent in a translation or inherited from a defective source.
No alignment model was rerun for this analysis; original texts and links are unchanged.

## Main Findings

1. **The method usually finds the corresponding passage, but full paired coverage
   does not establish a correct span.** The clearest counterexample is
   `generated-04`, Stanza link 18: a budget-list introduction is paired with the
   introduction plus all four reference budget items. The generated amounts and
   their purposes are present in adjacent unmatched spans. This is under-grouping,
   not four omitted translations. The case's reference coverage is nevertheless 100%.
2. **Stanza repairs one substantial opening mismatch.** In `generated-04`, spaCy
   link 1 stops before the first Traces recital, but its reference includes that
   recital. Generated spaCy sentence 3 contains the missing counterpart. Stanza
   link 2 groups the legal basis and first recital together. This comparison changes
   both segmentation and merge cap, so it does not isolate either one's effect.
3. **Reference-only material and contaminated sources remain a major confounder.**
   In `generated-05`, reference-only regulation-commencement statements and
   article-replacement clauses have no counterpart in the supplied German source.
   Their absence from the generated French is not established model omission.
   Stanza often separates these clauses instead of attaching them to a nearby match.
4. **Matched fragments inflate the apparent number of useful units.** Examples
   include spaCy `generated-04` links 35 and 37 (only `2.` and `3.`), and German
   dates and citations split across multiple `generated-06` links. These can be
   correctly located and textually identical without being meaningful standalone
   translation-evaluation units. Stanza improves some boundaries, not all of them.
5. **Chinese passage location is good in this example.** spaCy returns one whole-
   paragraph pair; Stanza returns four corresponding sentence pairs. Parts 3, 7,
   8, 11 and 13, the seal, and the elastic-deformation relationship correspond.
   The groove/liner attachment wording in sentence 3 remains ambiguous and needs
   technical review. Better granularity is not evidence of better translation.

## Attribution Checks

- `generated-04`: repeated English `No, no` sequences translate repeated German
  `Nein, nein` in the actual source. The parliamentary speech fragment and repeated
  regulation boilerplate are also present there. They are source contamination,
  not demonstrated unsupported model additions. Correctly leaving some of this
  unmatched does not make the entire unmatched budget region irrelevant.
- `generated-05`: duplicated animal-protection wording and repeated, underspecified
  health categories occur in the German source too. French `sur la sante, la sante`
  fails to match the reference's clear animal-health/public-health distinction,
  but the supplied source itself has repeated health wording at that location.
  The reference's article-7/article-8 replacement instructions are absent from that
  source. Agreement with the reference and fidelity to the source differ here.
- `generated-06`: the reference repeats generic binding/applicability boilerplate
  before the substantive articles. The English source has only the final,
  treaty-qualified provision, which the generated German preserves. Reference-only
  duplicates should not automatically be charged as translation omissions.
- `generated-01` to `03` reuse one patent in three directions. Their clean matches
  are not three independent documents. Across all seven cases there are only five
  distinct underlying documents.

## Review Rubric

The table below covers **every matched link**, preserving its original 1-based
link number, including gaps for unmatched links. `S` = spaCy/default cap 4;
`T` = Stanza/cap 8. `G01` means `generated-01`, and so on.

The **0-10 correspondence score** is a subjective judgment of the displayed
generated/reference spans, not SentAlign similarity, COMET, a probability, or a
source-faithfulness score. 10 = equivalent displayed content; 9 = minor wording,
terminology or marker differences; 8 = meaningful ambiguity; 6-7 = substantive
local mismatch; 4-5 = major span-coverage mismatch; 0-3 = different propositions.
A score <=7 is an inspection flag, not a validated rejection threshold.

Location classes are independent of that score:

- `P`: corresponding passage; content or terminology can still differ.
- `B`: boundary/grouping defect with corresponding content in a neighboring span.
- `F`: corresponding fragment or heading, not a self-contained substantive unit.
- `R`: corresponding main passage, with reference-only clause absent from the
  candidate and original source; not a demonstrated wrong-location error.

For `F`, a score of 10 only means the fragment agrees. It does not certify its
usefulness for scoring. `P` does not mean a perfect translation or a clean dataset.
The classes identify the dominant issue, not every possible defect in a link.

### Inspection Counts

| Setup | Reviewed | P | B | F | R | Correspondence <=7 |
| --- | --- | --- | --- | --- | --- | --- |
| spaCy | 65 | 43 | 3 | 17 | 2 | 6 |
| Stanza | 68 | 53 | 3 | 12 | 0 | 3 |

These are counts within differently segmented matched subsets, not accuracy
rates or evidence that Stanza halves translation errors. The low-score links are
spaCy G04/1, G05/7, G05/13, G05/14, G05/15, G06/17; and Stanza G04/18, G05/8,
G05/14. Several concern defective inputs rather than model translation mistakes.

## All Matched Links

| Case | Setup | Link | Class | Correspondence / 10 | Observation |
| --- | --- | --- | --- | --- | --- |
| G01 | S | 1 | P | 9 | Same housing, recesses and part numbers; tab/extension and face/side terminology merits review. |
| G01 | S | 2 | P | 9 | Correct 1:2 merge; bores, pins and electrical clamping correspond. |
| G01 | T | 1 | P | 9 | Title/body merge covers the same housing description. |
| G01 | T | 2 | P | 9 | Correct merged counterpart; same technical terminology caveat. |
| G02 | S | 1 | P | 9 | Arrangement/assembly and tab/lug differ, but passage and components correspond. |
| G02 | S | 2 | P | 9 | Correct 2:1 merge of bore and contacting-element descriptions. |
| G02 | T | 1 | P | 9 | Correct body/title correspondence with a different title boundary. |
| G02 | T | 2 | P | 9 | Correct merge; no missing numbered component apparent. |
| G03 | S | 1 | P | 9 | Same title and housing description; contact-tab and bore vocabulary differs. |
| G03 | S | 2 | P | 9 | Correct 1:2 merge of bore and clamping relationships. |
| G03 | T | 1 | F | 9 | Corresponding title; reference also retains the Abstract label. |
| G03 | T | 2 | P | 9 | Correct housing description; generated Resume label is attached here. |
| G03 | T | 3 | P | 9 | Correct bore/contacting-element merge. |
| G04 | S | 1 | B | 6 | Reference includes the first Traces recital; its generated counterpart is unmatched sentence 3. |
| G04 | S | 4 | P | 8 | Same update expenditure; should versus must weakens explicit modality. |
| G04 | S | 5 | P | 10 | Equipment, security and dedicated maintenance team correspond. |
| G04 | S | 6 | P | 10 | Same reinforced logistical-support requirement. |
| G04 | S | 7 | P | 9 | Articles 37/37a and decision agree; trailing marker residue. |
| G04 | S | 8 | P | 9 | Same notification-system authorities and dates, reordered. |
| G04 | S | 9 | P | 9 | Same Article 37 financial basis; punctuation residue differs. |
| G04 | S | 10 | P | 10 | Same initiated specifications study and 2005 decision. |
| G04 | S | 11 | P | 9 | Same reprogramming and legislation; welfare/protection wording differs. |
| G04 | S | 12 | P | 9 | Same Article 17 financial basis; trailing marker differs. |
| G04 | S | 13 | P | 8 | Animal welfare is broader than the reference's explicit livestock-welfare phrase. |
| G04 | S | 14 | P | 9 | Same financial basis; punctuation residue differs. |
| G04 | S | 31 | P | 9 | Same notification system, EUR 200000 and decision; Article 2 label absent. |
| G04 | S | 33 | F | 9 | Corresponding communication heading/number; Article 3 label absent. |
| G04 | S | 34 | P | 10 | Same EUR 200000 satellite-navigation study and official checks. |
| G04 | S | 35 | F | 10 | Only the matching paragraph number 2. |
| G04 | S | 36 | P | 9 | Same EUR 240000 consumer communication; rules/legislation wording. |
| G04 | S | 37 | F | 10 | Only the matching paragraph number 3. |
| G04 | S | 40 | P | 9 | Same EUR 230000 trading-partner communication. |
| G04 | S | 42 | P | 9 | Same autumn-2006 tendering; Article 4 label absent. |
| G04 | S | 43 | P | 10 | Brussels and 17 August 2006 agree. |
| G04 | T | 1 | F | 10 | Corresponding decision title/date/identifier. |
| G04 | T | 2 | P | 10 | Legal basis and first Traces recital are now fully grouped. |
| G04 | T | 3 | P | 8 | Update expenditure corresponds; should/must modality caveat. |
| G04 | T | 4 | P | 10 | Same equipment/security/maintenance-team requirement. |
| G04 | T | 5 | P | 10 | Same logistical-support requirement. |
| G04 | T | 6 | P | 9 | Same financial basis with next recital marker attached on both sides. |
| G04 | T | 7 | P | 9 | Same notification-system legal basis, reordered. |
| G04 | T | 8 | P | 9 | Same financial basis; reference also contains next recital marker. |
| G04 | T | 9 | P | 9 | Same initiated study; generated next-recital marker is attached here. |
| G04 | T | 10 | F | 9 | Corresponding study clause cut before the regulation number; continues next link. |
| G04 | T | 11 | F | 10 | Same regulation/citation continuation; not a standalone proposition. |
| G04 | T | 12 | P | 9 | Same Article 17 financial basis; next marker attached only to reference. |
| G04 | T | 13 | P | 8 | Same policy passage; livestock versus general animal-welfare scope. |
| G04 | T | 14 | P | 9 | Same financial basis plus next recital marker. |
| G04 | T | 15 | B | 8 | Main adoption recital matches; reference also includes Traces heading, generated at unmatched link 17. |
| G04 | T | 18 | B | 4 | Budget introduction paired against all four reference allocations; generated allocations remain nearby unmatched. |
| G04 | T | 25 | F | 9 | Corresponding notification-system heading; Article 2 label absent. |
| G04 | T | 26 | P | 10 | Same EUR 200000 notification-system maintenance. |
| G04 | T | 28 | F | 9 | Corresponding welfare-communication heading; reference includes Article 3 and paragraph 1. |
| G04 | T | 29 | P | 9 | Same EUR 200000 satellite study; paragraph 1 attached only to generated text. |
| G04 | T | 30 | P | 9 | Same EUR 240000 consumer communication. |
| G04 | T | 33 | P | 9 | Same EUR 230000 trading-partner communication; number 3 differs in placement. |
| G04 | T | 35 | P | 9 | Same award procedure and autumn 2006; Article 4 label absent. |
| G04 | T | 36 | P | 10 | Matching Brussels date. |
| G05 | S | 1 | P | 9 | Same decision, legal basis and first recital; generic contribution wording differs. |
| G05 | S | 4 | P | 9 | Same study provision; protection/welfare terminology is not identical. |
| G05 | S | 5 | P | 10 | Same study categories and 2006-2010 action plan. |
| G05 | S | 7 | P | 7 | Protection repeated instead of protection and welfare; inherited German duplication. |
| G05 | S | 8 | P | 10 | Same need for rules on journey times and loading density. |
| G05 | S | 11 | P | 8 | Same impact-study passage; animal-health attachment is less explicit in generated wording. |
| G05 | S | 13 | P | 6 | Repeated health wording loses the reference's explicit public-health distinction; source already defective. |
| G05 | S | 14 | R | 7 | Main procurement clause matches; reference additionally says Article 7 is replaced. |
| G05 | S | 15 | R | 7 | Main adoption passage matches; reference additionally says Article 8 is replaced. |
| G05 | S | 16 | P | 10 | Same study, year context and EUR 58000 maximum. |
| G05 | S | 17 | P | 10 | Matching binding/applicability boilerplate; agreement does not certify document cleanliness. |
| G05 | S | 18 | P | 10 | Same award rules and Article 91(1)(d). |
| G05 | S | 19 | P | 10 | Same budget line 17 04 02 01 and year 2008. |
| G05 | S | 20 | P | 10 | Same Brussels date. |
| G05 | T | 1 | P | 9 | Corresponding heading/legal basis; ends at first recital marker. |
| G05 | T | 2 | P | 10 | Same veterinary financial-participation provision. |
| G05 | T | 3 | F | 10 | Only the corresponding recital number 2. |
| G05 | T | 5 | P | 9 | Same study provision with protection/welfare wording caveat. |
| G05 | T | 6 | P | 9 | Same study categories/action plan; next recital marker included. |
| G05 | T | 8 | P | 7 | Duplicated protection wording; inherited source defect, not wrong passage. |
| G05 | T | 9 | P | 9 | Same journey-time/loading-density rule, plus next marker. |
| G05 | T | 11 | P | 8 | Same impact assessment; animal-health scope is less clearly attached. |
| G05 | T | 12 | F | 10 | Only the matching recital number 6. |
| G05 | T | 14 | P | 6 | Same policy study, but repeated health wording lacks explicit public-health distinction. |
| G05 | T | 15 | P | 9 | Same maximum-amount statement and next recital marker. |
| G05 | T | 17 | P | 10 | Procurement clause matches; reference-only replacement instruction is now unmatched separately. |
| G05 | T | 18 | F | 10 | Only the corresponding recital number 8. |
| G05 | T | 20 | P | 10 | Adoption passage matches; reference-only replacement instruction separated. |
| G05 | T | 21 | P | 10 | Same EUR 58000 maximum and study. |
| G05 | T | 22 | P | 10 | Matching boilerplate; inherited contamination still needs separate treatment. |
| G05 | T | 23 | P | 10 | Same procurement provision. |
| G05 | T | 24 | P | 10 | Same budget line and year. |
| G05 | T | 25 | P | 10 | Same Brussels date. |
| G06 | S | 1 | F | 10 | Matching regulation prefix, split at Nr. |
| G06 | S | 2 | F | 10 | Matching regulation identifier and incomplete date. |
| G06 | S | 3 | F | 10 | Matching title continuation ending at Nr. |
| G06 | S | 4 | F | 10 | Matching title/legal-basis continuation ending inside a citation. |
| G06 | S | 5 | F | 10 | Matching regulation identifier and incomplete date. |
| G06 | S | 6 | F | 9 | Matching legal-basis/recital continuation with marker variation. |
| G06 | S | 7 | F | 10 | Same national-jurisdiction rule, beginning with preceding citation's number. |
| G06 | S | 8 | P | 10 | Same Annex II courts/authorities and enforceability applications. |
| G06 | S | 9 | P | 10 | Same Annex III appeals and Annex IV final procedures. |
| G06 | S | 10 | F | 9 | Same recital/title fragment, ending inside regulation citation. |
| G06 | S | 11 | F | 10 | Matching amendment-history fragment ending at Nr. |
| G06 | S | 12 | F | 9 | Same Bulgarian/Romanian inclusion; begins with citation continuation. |
| G06 | S | 13 | P | 10 | Same Member State notifications and four annexes. |
| G06 | S | 14 | P | 10 | Same publication of consolidated lists. |
| G06 | S | 15 | P | 10 | Same Denmark exclusion, legal reference and non-applicability. |
| G06 | S | 16 | F | 9 | Same fifth recital fragment ending at Nr. |
| G06 | S | 17 | B | 5 | Reference overhang includes adoption and duplicate binding clause; generated adoption is in next link. |
| G06 | S | 18 | B | 8 | Generated adoption/Article 1 attached to annex fragment; adoption reference was in prior link. |
| G06 | S | 19 | F | 10 | Same annex replacement, beginning with preceding regulation number. |
| G06 | S | 21 | P | 9 | Same next-day commencement; Article 2 label present only in generated text. |
| G06 | S | 22 | P | 10 | Same final treaty-qualified binding/applicability provision. |
| G06 | S | 23 | F | 10 | Same Brussels/date fragment. |
| G06 | S | 24 | F | 10 | Same remaining date fragment. |
| G06 | T | 1 | F | 10 | Matching heading, still split inside the date. |
| G06 | T | 2 | F | 10 | Matching title/legal basis, still ends inside another date. |
| G06 | T | 3 | F | 9 | Same legal basis and jurisdiction rule, starting with date continuation. |
| G06 | T | 4 | P | 10 | Same Annex II courts and applications. |
| G06 | T | 5 | P | 10 | Same Annex III/IV appeals. |
| G06 | T | 7 | P | 9 | Same amendment history and Bulgarian/Romanian inclusion; marker offset. |
| G06 | T | 8 | P | 9 | Same Member State notifications; recital-marker formatting differs. |
| G06 | T | 9 | P | 10 | Same consolidated-list publication. |
| G06 | T | 10 | P | 9 | Correct merge of Denmark condition; marker formatting differs. |
| G06 | T | 11 | P | 9 | Same complete fifth recital; reference splits its number and retains the adoption dash. |
| G06 | T | 14 | B | 8 | Annex replacement matches, but generated adoption formula corresponds to unmatched reference link 12. |
| G06 | T | 16 | P | 9 | Same next-day commencement; Article 2 label only in generated text. |
| G06 | T | 17 | P | 10 | Same final treaty-qualified binding provision. |
| G06 | T | 18 | P | 10 | Correct complete Brussels date merge. |
| G07 | S | 1 | P | 8 | Whole paragraph corresponds; groove/liner attachment wording remains ambiguous. |
| G07 | T | 1 | P | 9 | Same holes, outer wall, ceramic liner and replaceable steel insert; wheel terminology varies. |
| G07 | T | 2 | P | 10 | Same and/or alternatives, annular chamber and seal relationship. |
| G07 | T | 3 | P | 8 | Same groove/liner region, but attachment and facing-surface wording is ambiguous on both sides. |
| G07 | T | 4 | P | 10 | Same elastic deformation without excessive stress transfer. |

## Interpretation And Next Action

No reviewed matched link clearly selects an entirely unrelated substantive
passage. That does not make every span correct: the budget list and adoption
boundaries are concrete grouping failures. Nor does it mean translation quality
is uniformly good: some content differences are inherited from the source, some
reference-only material is questionable, and terminology still needs expert review.

Do not rank these configurations by their raw link counts or unweighted mean
correspondence scores. They partition the same text differently, include different
matched material, and split off different numbers of trivial fragments. This set
is small, nonrandom and document-dependent, and excludes unmatched material from
the ratings. It cannot provide an alignment accuracy or translation-quality rate.

The most discriminating next regression case is G04's four-item budget list:
check equivalent-span grouping and explicit unmatched accounting, not just 100%
reference coverage. Preserve poor but correctly located translations for scoring;
do not discard them merely because semantic similarity is low. Handle inherited
source contamination and reference-only boilerplate separately from alignment.