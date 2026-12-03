# Generated Translation / Reference Target Alignment

Historical review. For current setup and usage, see the
[evaluation guide](../../evaluation-metrics.md).

Actual saved model translations, not source/reference pairs or self-controls.
Both aligned sides are in the target language. No translations were generated anew.
This runs the existing SentAlign candidate/reference pass, not three-field COMET.
All links and unmatched spans are shown without editing the input texts.
Similarity and paired coverage are not translation-quality or accuracy scores.
A poor translation may still be correctly located; unmatched does not prove omission.
Selection: first eligible record per input report/target language, at most two
records per target overall; skip blank and exact self-matches. No score selection.
Also skip source/reference near-copies (normalized character similarity >= 0.9).
This integrity guard is not a general language-identification guarantee.
This small targeted inspection is not an accuracy estimate.

Scope: German, English, French and Chinese targets. Spanish is excluded from
this initial selection after inspection found German references labeled Spanish
in the older patent report. The near-copy guard alone cannot detect all such cases.
No claim is made about all references in that report.

Raw src indices address references; raw trg indices address generated translations.
Displayed sentence numbers are 1-based; JSON indices and offsets are 0-based.

| Case | Direction | Variant | Paired links | Merged | Generated coverage | Reference coverage |
| --- | --- | --- | --- | --- | --- | --- |
| generated-01 | en-de | spacy_default | 2 | 1 | 100.0% | 100.0% |
| generated-01 | en-de | stanza_expanded_cap | 2 | 2 | 100.0% | 100.0% |
| generated-02 | de-en | spacy_default | 2 | 1 | 100.0% | 100.0% |
| generated-02 | de-en | stanza_expanded_cap | 2 | 2 | 100.0% | 100.0% |
| generated-03 | en-fr | spacy_default | 2 | 1 | 100.0% | 100.0% |
| generated-03 | en-fr | stanza_expanded_cap | 3 | 1 | 100.0% | 100.0% |
| generated-04 | de-en | spacy_default | 21 | 5 | 65.5% | 83.4% |
| generated-04 | de-en | stanza_expanded_cap | 24 | 4 | 75.5% | 100.0% |
| generated-05 | de-fr | spacy_default | 14 | 2 | 99.8% | 89.0% |
| generated-05 | de-fr | stanza_expanded_cap | 19 | 4 | 100.0% | 87.3% |
| generated-06 | en-de | spacy_default | 23 | 2 | 100.0% | 96.6% |
| generated-06 | en-de | stanza_expanded_cap | 14 | 2 | 100.0% | 91.9% |
| generated-07 | en-zh | spacy_default | 1 | 0 | 100.0% | 100.0% |
| generated-07 | en-zh | stanza_expanded_cap | 4 | 0 | 100.0% | 100.0% |

## generated-01: en-de

Model: `gpt-5.4-mini`; source ID: `EP-4635011-A1`.
Saved report: `reports/google-patents-multidirectional-60-gpt-5.4-mini-all-metrics-verified.jsonl`, line 1.
Input SHA-256: `5e9e317ebac55631858362444bbc36c109fb0126c348f1494abc649bebacf73d`.

### Original Source (Context Only, Not An Aligned Side)

~~~~text
Title: Electric contacting assembly for an electrochemical cell unit Abstract: The invention relates to an electric contacting assembly for an electrochemical cell unit (20), comprising a housing (1) which has a plurality of slot-shaped recesses (7), each of which is designed to receive a respective contacting lug (22) of the electrochemical cell unit (20), said housing (1) having a closed face (2). Each recess (7) is connected to the closed face (2) by means of a first bore (10) and a second bore (11), and each recess (7) is equipped with a contacting element (15) which has a first pin (16), a second pin (17), and a contacting section (18), wherein each of the pins (16; 17) is arranged in one of the bores (10; 11), and the contacting section (18) protrudes into the recess (7) such that a contacting lug (22) can be clamped between the contacting section (18) and the wall of the recess (7) in an electrically contacted manner.
~~~~

### spacy_default

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
Titel: Elektrische Kontaktierungsanordnung für eine elektrochemische Zelleinheit Abstract: Die Erfindung betrifft eine elektrische Kontaktierungsanordnung für eine elektrochemische Zelleinheit (20), umfassend ein Gehäuse (1), das eine Mehrzahl schlitzförmiger Ausnehmungen (7) aufweist, von denen jede dazu ausgebildet ist, jeweils einen Kontaktierungsfortsatz (22) der elektrochemischen Zelleinheit (20) aufzunehmen, wobei das Gehäuse (1) eine geschlossene Stirnfläche (2) aufweist.
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
Title: Elektrische kontaktierungsanordnung für eine elektrochemische zelleinheit Abstract: Elektrische Kontaktierungsanordnung für eine elektrochemischen Zelleinheit (20), mit einem Gehäuse (1), das eine Vielzahl von schlitzförmigen Ausnehmungen (7) zur Aufnahme jeweils einer Kontaktierungsfahne (22) der elektrochemischen Zelleinheit (20) aufweist, wobei weist das Gehäuse (1) eine geschlossene Seite (2) aufweist.
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
Jede Ausnehmung (7) ist mittels einer ersten Bohrung (10) und einer zweiten Bohrung (11) mit der geschlossenen Stirnfläche (2) verbunden, und jede Ausnehmung (7) ist mit einem Kontaktelement (15) versehen, das einen ersten Stift (16), einen zweiten Stift (17) und einen Kontaktierungsabschnitt (18) aufweist, wobei jeder der Stifte (16; 17) in einer der Bohrungen (10; 11) angeordnet ist und der Kontaktierungsabschnitt (18) in die Ausnehmung (7) hineinragt, so dass ein Kontaktierungsfortsatz (22) zwischen dem Kontaktierungsabschnitt (18) und der Wand der Ausnehmung (7) in elektrisch kontaktiertem Zustand geklemmt werden kann.
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
Jede Ausnehmung (7) ist durch eine erste Bohrung (10) und eine zweite Bohrung (11) mit der geschlossenen Seite (2) verbunden.
~~~~

Sentence 3:

~~~~text
In jeder Ausnehmung (7) ist ein Kontaktierungselement (15) angeordnet, das einen ersten Stift (16), einen zweiten Stift (17) und einen Kontaktierungsabschnitt (18) aufweist, wobei die Stifte (16; 17) in jeweils einer der Bohrungen (10; 11) angeordnet sind und der Kontaktierungsabschnitt (18) in die Ausnehmung (7) ragt, so dass eine Kontaktierungsfahne (22) zwischen dem Kontaktierungsabschnitt (18) und der Wand der Ausnehmung (7) elektrisch kontaktierend einklemmbar ist.
~~~~

### stanza_expanded_cap

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
Titel: Elektrische Kontaktierungsanordnung für eine elektrochemische Zelleinheit Abstract:
~~~~

Sentence 2:

~~~~text
Die Erfindung betrifft eine elektrische Kontaktierungsanordnung für eine elektrochemische Zelleinheit (20), umfassend ein Gehäuse (1), das eine Mehrzahl schlitzförmiger Ausnehmungen (7) aufweist, von denen jede dazu ausgebildet ist, jeweils einen Kontaktierungsfortsatz (22) der elektrochemischen Zelleinheit (20) aufzunehmen, wobei das Gehäuse (1) eine geschlossene Stirnfläche (2) aufweist.
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
Title: Elektrische kontaktierungsanordnung für eine elektrochemische zelleinheit Abstract: Elektrische Kontaktierungsanordnung für eine elektrochemischen Zelleinheit (20), mit einem Gehäuse (1), das eine Vielzahl von schlitzförmigen Ausnehmungen (7) zur Aufnahme jeweils einer Kontaktierungsfahne (22) der elektrochemischen Zelleinheit (20) aufweist, wobei weist das Gehäuse (1) eine geschlossene Seite (2) aufweist.
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 3:

~~~~text
Jede Ausnehmung (7) ist mittels einer ersten Bohrung (10) und einer zweiten Bohrung (11) mit der geschlossenen Stirnfläche (2) verbunden, und jede Ausnehmung (7) ist mit einem Kontaktelement (15) versehen, das einen ersten Stift (16), einen zweiten Stift (17) und einen Kontaktierungsabschnitt (18) aufweist, wobei jeder der Stifte (16; 17) in einer der Bohrungen (10; 11) angeordnet ist und der Kontaktierungsabschnitt (18) in die Ausnehmung (7) hineinragt, so dass ein Kontaktierungsfortsatz (22) zwischen dem Kontaktierungsabschnitt (18) und der Wand der Ausnehmung (7) in elektrisch kontaktiertem Zustand geklemmt werden kann.
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
Jede Ausnehmung (7) ist durch eine erste Bohrung (10) und eine zweite Bohrung (11) mit der geschlossenen Seite (2) verbunden.
~~~~

Sentence 3:

~~~~text
In jeder Ausnehmung (7) ist ein Kontaktierungselement (15) angeordnet, das einen ersten Stift (16), einen zweiten Stift (17) und einen Kontaktierungsabschnitt (18) aufweist, wobei die Stifte (16; 17) in jeweils einer der Bohrungen (10; 11) angeordnet sind und der Kontaktierungsabschnitt (18) in die Ausnehmung (7) ragt, so dass eine Kontaktierungsfahne (22) zwischen dem Kontaktierungsabschnitt (18) und der Wand der Ausnehmung (7) elektrisch kontaktierend einklemmbar ist.
~~~~


## generated-02: de-en

Model: `gpt-5.4-mini`; source ID: `EP-4635011-A1`.
Saved report: `reports/google-patents-multidirectional-60-gpt-5.4-mini-all-metrics-verified.jsonl`, line 11.
Input SHA-256: `5e9e317ebac55631858362444bbc36c109fb0126c348f1494abc649bebacf73d`.

### Original Source (Context Only, Not An Aligned Side)

~~~~text
Title: Elektrische kontaktierungsanordnung für eine elektrochemische zelleinheit Abstract: Elektrische Kontaktierungsanordnung für eine elektrochemischen Zelleinheit (20), mit einem Gehäuse (1), das eine Vielzahl von schlitzförmigen Ausnehmungen (7) zur Aufnahme jeweils einer Kontaktierungsfahne (22) der elektrochemischen Zelleinheit (20) aufweist, wobei weist das Gehäuse (1) eine geschlossene Seite (2) aufweist. Jede Ausnehmung (7) ist durch eine erste Bohrung (10) und eine zweite Bohrung (11) mit der geschlossenen Seite (2) verbunden. In jeder Ausnehmung (7) ist ein Kontaktierungselement (15) angeordnet, das einen ersten Stift (16), einen zweiten Stift (17) und einen Kontaktierungsabschnitt (18) aufweist, wobei die Stifte (16; 17) in jeweils einer der Bohrungen (10; 11) angeordnet sind und der Kontaktierungsabschnitt (18) in die Ausnehmung (7) ragt, so dass eine Kontaktierungsfahne (22) zwischen dem Kontaktierungsabschnitt (18) und der Wand der Ausnehmung (7) elektrisch kontaktierend einklemmbar ist.
~~~~

### spacy_default

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
Title: Electrical contacting arrangement for an electrochemical cell unit Abstract: Electrical contacting arrangement for an electrochemical cell unit (20), with a housing (1) having a plurality of slot-shaped recesses (7) for receiving in each case one contacting tab (22) of the electrochemical cell unit (20), wherein the housing (1) has a closed side (2).
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
Title: Electric contacting assembly for an electrochemical cell unit Abstract: The invention relates to an electric contacting assembly for an electrochemical cell unit (20), comprising a housing (1) which has a plurality of slot-shaped recesses (7), each of which is designed to receive a respective contacting lug (22) of the electrochemical cell unit (20), said housing (1) having a closed face (2).
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
Each recess (7) is connected to the closed side (2) by a first bore (10) and a second bore (11).
~~~~

Sentence 3:

~~~~text
In each recess (7), a contacting element (15) is arranged, which has a first pin (16), a second pin (17), and a contacting section (18), wherein the pins (16; 17) are arranged in each case in one of the bores (10; 11) and the contacting section (18) projects into the recess (7), so that a contacting tab (22) can be electrically contactingly clamped between the contacting section (18) and the wall of the recess (7).
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
Each recess (7) is connected to the closed face (2) by means of a first bore (10) and a second bore (11), and each recess (7) is equipped with a contacting element (15) which has a first pin (16), a second pin (17), and a contacting section (18), wherein each of the pins (16; 17) is arranged in one of the bores (10; 11), and the contacting section (18) protrudes into the recess (7) such that a contacting lug (22) can be clamped between the contacting section (18) and the wall of the recess (7) in an electrically contacted manner.
~~~~

### stanza_expanded_cap

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
Title: Electrical contacting arrangement for an electrochemical cell unit Abstract: Electrical contacting arrangement for an electrochemical cell unit (20), with a housing (1) having a plurality of slot-shaped recesses (7) for receiving in each case one contacting tab (22) of the electrochemical cell unit (20), wherein the housing (1) has a closed side (2).
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
Title: Electric contacting assembly for an electrochemical cell unit Abstract:
~~~~

Sentence 2:

~~~~text
The invention relates to an electric contacting assembly for an electrochemical cell unit (20), comprising a housing (1) which has a plurality of slot-shaped recesses (7), each of which is designed to receive a respective contacting lug (22) of the electrochemical cell unit (20), said housing (1) having a closed face (2).
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
Each recess (7) is connected to the closed side (2) by a first bore (10) and a second bore (11).
~~~~

Sentence 3:

~~~~text
In each recess (7), a contacting element (15) is arranged, which has a first pin (16), a second pin (17), and a contacting section (18), wherein the pins (16; 17) are arranged in each case in one of the bores (10; 11) and the contacting section (18) projects into the recess (7), so that a contacting tab (22) can be electrically contactingly clamped between the contacting section (18) and the wall of the recess (7).
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
Each recess (7) is connected to the closed face (2) by means of a first bore (10) and a second bore (11), and each recess (7) is equipped with a contacting element (15) which has a first pin (16), a second pin (17), and a contacting section (18), wherein each of the pins (16; 17) is arranged in one of the bores (10; 11), and the contacting section (18) protrudes into the recess (7) such that a contacting lug (22) can be clamped between the contacting section (18) and the wall of the recess (7) in an electrically contacted manner.
~~~~


## generated-03: en-fr

Model: `gpt-5.4-mini`; source ID: `EP-4635011-A1`.
Saved report: `reports/google-patents-multidirectional-60-gpt-5.4-mini-all-metrics-verified.jsonl`, line 21.
Input SHA-256: `5e9e317ebac55631858362444bbc36c109fb0126c348f1494abc649bebacf73d`.

### Original Source (Context Only, Not An Aligned Side)

~~~~text
Title: Electric contacting assembly for an electrochemical cell unit Abstract: The invention relates to an electric contacting assembly for an electrochemical cell unit (20), comprising a housing (1) which has a plurality of slot-shaped recesses (7), each of which is designed to receive a respective contacting lug (22) of the electrochemical cell unit (20), said housing (1) having a closed face (2). Each recess (7) is connected to the closed face (2) by means of a first bore (10) and a second bore (11), and each recess (7) is equipped with a contacting element (15) which has a first pin (16), a second pin (17), and a contacting section (18), wherein each of the pins (16; 17) is arranged in one of the bores (10; 11), and the contacting section (18) protrudes into the recess (7) such that a contacting lug (22) can be clamped between the contacting section (18) and the wall of the recess (7) in an electrically contacted manner.
~~~~

### spacy_default

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
Titre : Ensemble de contact électrique pour une unité de cellule électrochimique Résumé : L’invention concerne un ensemble de contact électrique pour une unité de cellule électrochimique (20), comprenant un boîtier (1) qui comporte une pluralité d’évidements en forme de fente (7), chacun étant conçu pour recevoir une patte de contact respective (22) de l’unité de cellule électrochimique (20), ledit boîtier (1) ayant une face fermée (2).
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
Title: Dispositif de mise en contact électrique pour un ensemble cellule électrochimique Abstract: L'invention concerne un dispositif de mise en contact électrique conçu pour une unité de cellule électrochimique (20), comprenant un boîtier (1) qui présente une pluralité d'évidements (7) en forme de fentes pour recevoir respectivement une languette de contact (22) de l'unité de cellule électrochimique (20), le boîtier (1) présentant un côté fermé (2).
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
Chaque évidement (7) est relié à la face fermée (2) au moyen d’un premier alésage (10) et d’un second alésage (11), et chaque évidement (7) est équipé d’un élément de contact (15) qui comporte une première broche (16), une seconde broche (17) et une section de contact (18), chaque broche (16; 17) étant disposée dans l’un des alésages (10; 11), et la section de contact (18) faisant saillie dans l’évidement (7) de sorte qu’une patte de contact (22) peut être serrée entre la section de contact (18) et la paroi de l’évidement (7) de manière à être en contact électrique.
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
Chaque évidement (7) est relié au côté fermé (2) par un premier trou (10) et un deuxième trou (11).
~~~~

Sentence 3:

~~~~text
Dans chaque évidement (7) est disposé un élément de mise en contact (15) qui comporte une première broche (16), une deuxième broche (17) et une partie de mise en contact (18), les broches (16 ; 17) étant respectivement disposées dans l'un des trous (10 ; 11) et la partie de mise en contact (18) faisant saillie dans l'évidement (7), de sorte qu'une languette de mise en contact (22) puisse être serrée entre la partie de mise en contact (18) et la paroi de l'évidement (7) par établissement d'un contact électrique.
~~~~

### stanza_expanded_cap

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
Titre : Ensemble de contact électrique pour une unité de cellule électrochimique
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
Title: Dispositif de mise en contact électrique pour un ensemble cellule électrochimique Abstract:
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
Résumé : L’invention concerne un ensemble de contact électrique pour une unité de cellule électrochimique (20), comprenant un boîtier (1) qui comporte une pluralité d’évidements en forme de fente (7), chacun étant conçu pour recevoir une patte de contact respective (22) de l’unité de cellule électrochimique (20), ledit boîtier (1) ayant une face fermée (2).
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
L'invention concerne un dispositif de mise en contact électrique conçu pour une unité de cellule électrochimique (20), comprenant un boîtier (1) qui présente une pluralité d'évidements (7) en forme de fentes pour recevoir respectivement une languette de contact (22) de l'unité de cellule électrochimique (20), le boîtier (1) présentant un côté fermé (2).
~~~~

#### Link 3: paired

**Generated Translation**

Sentence 3:

~~~~text
Chaque évidement (7) est relié à la face fermée (2) au moyen d’un premier alésage (10) et d’un second alésage (11), et chaque évidement (7) est équipé d’un élément de contact (15) qui comporte une première broche (16), une seconde broche (17) et une section de contact (18), chaque broche (16; 17) étant disposée dans l’un des alésages (10; 11), et la section de contact (18) faisant saillie dans l’évidement (7) de sorte qu’une patte de contact (22) peut être serrée entre la section de contact (18) et la paroi de l’évidement (7) de manière à être en contact électrique.
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
Chaque évidement (7) est relié au côté fermé (2) par un premier trou (10) et un deuxième trou (11).
~~~~

Sentence 4:

~~~~text
Dans chaque évidement (7) est disposé un élément de mise en contact (15) qui comporte une première broche (16), une deuxième broche (17) et une partie de mise en contact (18), les broches (16 ; 17) étant respectivement disposées dans l'un des trous (10 ; 11) et la partie de mise en contact (18) faisant saillie dans l'évidement (7), de sorte qu'une languette de mise en contact (22) puisse être serrée entre la partie de mise en contact (18) et la paroi de l'évidement (7) par établissement d'un contact électrique.
~~~~


## generated-04: de-en

Model: `gpt-5.4-mini`; source ID: `within-document:eurolex:de-en:32006D0575`.
Saved report: `reports/eurolex-source-pairs-10-gpt-5.4-mini.jsonl`, line 1.
Input SHA-256: `e923548da7075f86762f0a9315afdf7a26ef61d3e69f53aa124fb65037eeace8`.

### Original Source (Context Only, Not An Aligned Side)

~~~~text
ENTSCHEIDUNG DER KOMMISSION vom 17. August 2006 über die Finanzierung der Ausgaben für EDV-Unterstützung und Kommunikationsmaßnahmen im Bereich Tiergesundheit und Tierschutz für 2006 (2006/575/EG) DIE KOMMISSION DER EUROPÄISCHEN GEMEINSCHAFTEN — gestützt auf den Vertrag zur Gründung der Europäischen Gemeinschaft, gestützt auf die Entscheidung 90/424/EWG des Rates vom 26. Juni 1990 über bestimmte Ausgaben im Veterinärbereich (1), insbesondere auf die Artikel 17, 37 und 37a, in Erwägung nachstehender Gründe: 1) Gemäß der Entscheidung 2004/292/EG der Kommission vom 30. März 2004 über die Einführung des Traces-Systems und zur Änderung der Entscheidung 92/486/EWG (2) sind die Mitgliedstaaten verpflichtet, sich ab 31. Dezember 2004 an dem System zu beteiligen. Es ist vorzusehen, dass die Ausgaben für die Aktualisierung des Systems im Einklang mit der Entwicklung der einschlägigen veterinärrechtlichen Vorschriften und der Entwicklung von Traces, insbesondere im Bereich der Risikobewertung, getätigt werden müssen. Angesichts der technischen Anforderungen an die Verfügbarkeit und Stabilität der Produktionsumgebung Traces sowie der Sicherheitsanforderungen müssen Computerausrüstungen erworben und ein speziell für das System eingerichtetes Überwachungs- und Wartungsteam eingerichtet werden. Die tägliche Nutzung des Systems erfordert auch eine verstärkte logistische Unterstützung unter Berücksichtigung der gewonnenen Erfahrungen. Die finanzielle Beteiligung der Gemeinschaft beruht auf den Artikeln 37 und 37a der Entscheidung 90/424/EWG. ( 2 ). Das mit der Entscheidung 2005/176/EG der Kommission vom 1. März 2005 zur Festlegung der kodifizierten Form und der Codes für die Meldung von Tierseuchen gemäß der Richtlinie 82/894/EWG (4) eingeführte Notifizierungssystem gemäß der Richtlinie 82/894/EWG des Rates vom 21. Dezember 1982 über die Mitteilung von Tierseuchen in der Gemeinschaft (3) muss technisch auf dem neuesten Stand gehalten werden. Die finanzielle Beteiligung der Gemeinschaft beruht auf Artikel 37 der Entscheidung 90/424/EWG. 3) Nur die Studie zur Erstellung von Spezifikationen für ein Navigationssystem gemäß der Entscheidung 2005/607/EG der Kommission vom 5. August 2005 über die Finanzierung der Ausgaben für Computerunterstützungs- und Kommunikationsmaßnahmen im Bereich Tiergesundheit und Tierschutz für 2005 (5) wurde eingeleitet. Daher ist es notwendig, die Studie über die Nutzung der Satellitennavigationstechnologie umzuprogrammieren, um den Tierschutz gemäß der Verordnung (EG) Nr. 1/2005 des Rates vom 22. Dezember 2004 über den Schutz von Tieren beim Transport und damit zusammenhängenden Tätigkeiten und zur Änderung der Richtlinien 64/432/EWG und 93/119/EWG und der Verordnung (EG) Nr. 1255/97 (6) zu verbessern. Die finanzielle Beteiligung der Gemeinschaft beruht auf Artikel 17 der Entscheidung 90/424/EWG. 4) Die Tierschutzinformationspolitik fordert auch die Kommunikation technischer und wissenschaftlicher Entwicklungen in diesem Bereich und verlangt, dass die Handelspartner der Europäischen Union stärker auf die Frage des Tierschutzes aufmerksam gemacht werden. Die finanzielle Beteiligung der Gemeinschaft beruht auf Artikel 17 der Entscheidung 90/424/EWG. 5). Die in dieser Entscheidung vorgesehenen Maßnahmen entsprechen der Stellungnahme des Ständigen Ausschusses für die Lebensmittelkette und Tiergesundheit — BESCHLIESST: Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat. Spuren Folgende Beträge und Ziele werden für die Aufrechterhaltung, Aktualisierung und Entwicklung des Traces-Systems gemäß der Entscheidung 2004/292/EG genehmigt: - Nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein. 500 000 EUR für spezielle Ausrüstung und technische Unterstützung, die für die Verfügbarkeit und Sicherheit des Systems unerlässlich sind; - Nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein. 450 000 EUR für logistische Unterstützung, die für die Unterstützung der Nutzer erforderlich ist, - Nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein. 200 000 EUR für die Unterstützung der Instandhaltung, die erforderlich ist, um das System mit den rechtlichen und technischen Entwicklungen in Einklang zu bringen; - Nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein, nein. 300 000 EUR für die im Zusammenhang mit der Schaffung eines Risikomanagementmoduls erforderlichen Entwicklungen in der Informationstechnologie. Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat. Meldesystem für Tierseuchen Für die Aufrechterhaltung des in der Entscheidung 2005/176/EG genannten Notifizierungssystems wird ein Betrag von 200 000 EUR genehmigt. Diese Verordnung tritt am zwanzigsten Tag nach ihrer Veröffentlichung im Amtsblatt der Europäischen Union in Kraft. Mitteilung über den Tierschutz 1. Für die Studie über die Entwicklung von Informations- und Kommunikationstechnologien im Zusammenhang mit Satellitennavigationssystemen wird ein Betrag von 200 000 EUR genehmigt, um die Wirksamkeit amtlicher Kontrollen im Tierschutzbereich zu erhöhen. 2. Es wird ein Betrag von 240 000 EUR für die Mitteilung von Informationen über die gemeinschaftlichen Tierschutzvorschriften an die Verbraucher durch die Kommission genehmigt. 3. Der Präsident. — Das Wort hat die Fraktion der Europäischen Volkspartei (Christlich-Demokratische Fraktion). Es wird ein Betrag von 230 000 EUR für die Mitteilung der Kommission an die Handelspartner über die Entwicklung der gemeinschaftlichen Tierschutzvorschriften genehmigt. Diese Verordnung tritt am zwanzigsten Tag nach ihrer Veröffentlichung im Amtsblatt der Europäischen Union in Kraft. Vergabeverfahren Die Auswahl der Auftragnehmer erfolgt auf der Grundlage von Ausschreibungen, die im Herbst 2006 durchgeführt werden sollen. Geschehen zu Brüssel am 17. August 2006.
~~~~

### spacy_default

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
COMMISSION DECISION of 17 August 2006 on the financing of expenditure for computer support and communication measures in the field of animal health and animal welfare for 2006 (2006/575/EC)
~~~~

Sentence 2:

~~~~text
THE COMMISSION OF THE EUROPEAN COMMUNITIES —
~~~~

Sentence 3:

~~~~text
having regard to the Treaty establishing the European Community,
~~~~

Sentence 4:

~~~~text
having regard to Council Decision 90/424/EEC of 26 June 1990 on certain expenditure in the veterinary field (1), and in particular Articles 17, 37 and 37a thereof,
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
COMMISSION DECISION of 17 August 2006 on the financing of expenditure on computer support and communication measures in the field of animal health and welfare for 2006 (2006/575/EC) THE COMMISSION OF THE EUROPEAN COMMUNITIES, Having regard to the Treaty establishing the European Community, Having regard to Council Decision 90/424/EEC of 26 June 1990 on expenditure in the veterinary field (1), and in particular Articles 17, 37 and 37a thereof; Whereas: (1) Commission Decision 2004/292/EC of 30 March 2004 on the introduction of the Traces system and amending Decision 92/486/EEC (2) makes it compulsory for the Member States to participate in the system from 31 December 2004.
~~~~

#### Link 2: unmatched

**Generated Translation**

Sentence 5:

~~~~text
Whereas:
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 3: unmatched

**Generated Translation**

Sentence 6:

~~~~text
1) In accordance with Commission Decision 2004/292/EC of 30 March 2004 introducing the Traces system and amending Decision 92/486/EEC (2), the Member States are required to participate in the system as from 31 December 2004.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 4: paired

**Generated Translation**

Sentence 7:

~~~~text
Provision should be made for expenditure on updating the system in line with developments in the relevant veterinary legislation and the development of Traces, in particular in the area of risk assessment, to be incurred.
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
Provision must be made for the expenditure needed to update the system in line with the development of the relevant veterinary legislation and the development of Traces, especially in the field of risk assessment.
~~~~

#### Link 5: paired

**Generated Translation**

Sentence 8:

~~~~text
In view of the technical requirements for the availability and stability of the Traces production environment and the security requirements, computer equipment must be acquired and a monitoring and maintenance team specifically set up for the system.
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
Given the technical demands connected with the availability and stability of the Traces production environment as well as security requirements, computer equipment must be acquired and a dedicated monitoring and maintenance team must be put in place specifically for the system.
~~~~

#### Link 6: paired

**Generated Translation**

Sentence 9:

~~~~text
The daily use of the system also requires enhanced logistical support, taking account of the experience gained.
~~~~

**Real Reference Target**

Sentence 4:

~~~~text
The everyday use of the system also calls for reinforced logistical support to be made available, taking account of experience acquired.
~~~~

#### Link 7: paired

**Generated Translation**

Sentence 10:

~~~~text
The Community financial contribution is based on Articles 37 and 37a of Decision 90/424/EEC. (
~~~~

**Real Reference Target**

Sentence 5:

~~~~text
The Community’s financial participation is based on Articles 37 and 37a of Decision 90/424/EEC. (
~~~~

#### Link 8: paired

**Generated Translation**

Sentence 11:

~~~~text
2).
~~~~

Sentence 12:

~~~~text
The notification system introduced by Commission Decision 2005/176/EC of 1 March 2005 laying down the codified form and codes for the reporting of animal diseases pursuant to Directive 82/894/EEC (4), established under Council Directive 82/894/EEC of 21 December 1982 on the notification of animal diseases within the Community (3), must be kept technically up to date.
~~~~

**Real Reference Target**

Sentence 6:

~~~~text
2) The notification system introduced under Council Directive 82/894/EEC of 21 December 1982 on the notification of animal diseases within the Community (3) by Commission Decision 2005/176/EC of 1 March 2005 laying down the codified form and the codes for the notification of animal diseases pursuant to Directive 82/894/EEC (4) must be kept up to date technically.
~~~~

#### Link 9: paired

**Generated Translation**

Sentence 13:

~~~~text
The Community financial contribution is based on Article 37 of Decision 90/424/EEC.
~~~~

**Real Reference Target**

Sentence 7:

~~~~text
The Community’s financial participation is based on Article 37 of Decision 90/424/EEC. (
~~~~

#### Link 10: paired

**Generated Translation**

Sentence 14:

~~~~text
3) Only the study for drawing up specifications for a navigation system pursuant to Commission Decision 2005/607/EC of 5 August 2005 on the financing of expenditure on computer support and communication measures in the field of animal health and animal welfare for 2005 (5) has been initiated.
~~~~

**Real Reference Target**

Sentence 8:

~~~~text
3) Only the study to draw up specifications for a navigation system provided for by Commission Decision 2005/607/EC of 5 August 2005 on the financing of expenditure on computer support and communication measures in the field of animal health and welfare for 2005 (5) has been started.
~~~~

#### Link 11: paired

**Generated Translation**

Sentence 15:

~~~~text
It is therefore necessary to reschedule the study on the use of satellite navigation technology in order to improve animal welfare pursuant to Council Regulation (EC) No 1/2005 of 22 December 2004 on the protection of animals during transport and related operations and amending Directives 64/432/EEC and 93/119/EEC and Regulation (EC) No 1255/97 (6).
~~~~

**Real Reference Target**

Sentence 9:

~~~~text
It is therefore necessary to reprogramme the study on the use of satellitenavigation technology to improve animal protection in accordance with Council Regulation (EC) No 1/2005 of 22 December 2004 on the protection of animals during transport and related operations and amending Directives 64/432/EEC and 93/119/EEC and Regulation (EC) No 1255/97 (6).
~~~~

#### Link 12: paired

**Generated Translation**

Sentence 16:

~~~~text
The Community financial contribution is based on Article 17 of Decision 90/424/EEC.
~~~~

**Real Reference Target**

Sentence 10:

~~~~text
The Community’s financial participation is based on Article 17 of Decision 90/424/EEC. (
~~~~

#### Link 13: paired

**Generated Translation**

Sentence 17:

~~~~text
4) The animal welfare information policy also calls for communication of technical and scientific developments in this area and requires that the European Union’s trading partners be made more aware of the issue of animal welfare.
~~~~

**Real Reference Target**

Sentence 11:

~~~~text
4) The animalprotection information policy also calls for the communication of technical and scientific developments in this area and requires the European Union’s trading partners to be made more aware of the issue of livestock welfare.
~~~~

#### Link 14: paired

**Generated Translation**

Sentence 18:

~~~~text
The Community financial contribution is based on Article 17 of Decision 90/424/EEC.
~~~~

**Real Reference Target**

Sentence 12:

~~~~text
The Community’s financial participation is based on Article 17 of Decision 90/424/EEC. (
~~~~

#### Link 15: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 13:

~~~~text
5) The measures provided for in this Decision are in accordance with the opinion of the Standing Committee on the Food Chain and Animal Health, HAS DECIDED AS FOLLOWS: Article 1 Traces The following amounts and objectives are hereby authorised for the maintenance, updating and development of the Traces system referred to in Decision 2004/292/EC: - EUR 500 000 for dedicated equipment and technical support essential to the availability and security of the system, - EUR 450 000 for logistical support needed for assistance to users, - EUR 200 000 for maintenance support needed to bring the system into line with legal and technical developments, - EUR 300 000 for the information technology developments necessary in connection with the creation of a risk management module.
~~~~

#### Link 16: unmatched

**Generated Translation**

Sentence 19:

~~~~text
5).
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 17: unmatched

**Generated Translation**

Sentence 20:

~~~~text
The measures provided for in this Decision are in accordance with the opinion of the Standing Committee on the Food Chain and Animal Health —
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 18: unmatched

**Generated Translation**

Sentence 21:

~~~~text
HAS DECIDED:
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 19: unmatched

**Generated Translation**

Sentence 22:

~~~~text
This Regulation shall be binding in its entirety and directly applicable in all Member States.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 20: unmatched

**Generated Translation**

Sentence 23:

~~~~text
Traces
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 21: unmatched

**Generated Translation**

Sentence 24:

~~~~text
The following amounts and objectives are approved for the maintenance, updating and development of the Traces system pursuant to Decision 2004/292/EC:
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 22: unmatched

**Generated Translation**

Sentence 25:

~~~~text
- No, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 23: unmatched

**Generated Translation**

Sentence 26:

~~~~text
500 000 EUR for special equipment and technical support essential for the availability and security of the system;
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 24: unmatched

**Generated Translation**

Sentence 27:

~~~~text
- No, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 25: unmatched

**Generated Translation**

Sentence 28:

~~~~text
450 000 EUR for logistical support required for assisting users,
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 26: unmatched

**Generated Translation**

Sentence 29:

~~~~text
- No, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 27: unmatched

**Generated Translation**

Sentence 30:

~~~~text
200 000 EUR for support for maintenance required to bring the system into line with legal and technical developments;
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 28: unmatched

**Generated Translation**

Sentence 31:

~~~~text
- No, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 29: unmatched

**Generated Translation**

Sentence 32:

~~~~text
300 000 EUR for information technology developments required in connection with the creation of a risk management module.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 30: unmatched

**Generated Translation**

Sentence 33:

~~~~text
This Regulation shall be binding in its entirety and directly applicable in all Member States.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 31: paired

**Generated Translation**

Sentence 34:

~~~~text
Animal disease reporting system
~~~~

Sentence 35:

~~~~text
An amount of 200 000 EUR is approved for the maintenance of the notification system referred to in Decision 2005/176/EC.
~~~~

**Real Reference Target**

Sentence 14:

~~~~text
Article 2 Animal diseases notification system An amount of EUR 200 000 is hereby authorised for maintenance of the notification system referred to in Decision 2005/176/EC.
~~~~

#### Link 32: unmatched

**Generated Translation**

Sentence 36:

~~~~text
This Regulation shall enter into force on the twentieth day following that of its publication in the Official Journal of the European Union.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 33: paired

**Generated Translation**

Sentence 37:

~~~~text
Animal welfare communication
~~~~

Sentence 38:

~~~~text
1.
~~~~

**Real Reference Target**

Sentence 15:

~~~~text
Article 3 Communication relating to animal welfare 1.
~~~~

#### Link 34: paired

**Generated Translation**

Sentence 39:

~~~~text
An amount of 200 000 EUR is approved for the study on the development of information and communication technologies in connection with satellite navigation systems, in order to increase the effectiveness of official controls in the field of animal welfare.
~~~~

**Real Reference Target**

Sentence 16:

~~~~text
An amount of EUR 200 000 is hereby authorised for the study on developing information and communication technologies linked to satellite navigation systems to step up the effectiveness of official checks in the animal welfare area.
~~~~

#### Link 35: paired

**Generated Translation**

Sentence 40:

~~~~text
2.
~~~~

**Real Reference Target**

Sentence 17:

~~~~text
2.
~~~~

#### Link 36: paired

**Generated Translation**

Sentence 41:

~~~~text
An amount of 240 000 EUR is approved for the Commission’s communication of information on Community animal welfare rules to consumers.
~~~~

**Real Reference Target**

Sentence 18:

~~~~text
An amount of EUR 240 000 is hereby authorised for the communication by the Commission to consumers of information on Community animalprotection legislation.
~~~~

#### Link 37: paired

**Generated Translation**

Sentence 42:

~~~~text
3.
~~~~

**Real Reference Target**

Sentence 19:

~~~~text
3.
~~~~

#### Link 38: unmatched

**Generated Translation**

Sentence 43:

~~~~text
The President. —
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 39: unmatched

**Generated Translation**

Sentence 44:

~~~~text
The floor is given to the Group of the European People’s Party (Christian Democratic Group).
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 40: paired

**Generated Translation**

Sentence 45:

~~~~text
An amount of 230 000 EUR is approved for the Commission’s communication to trading partners on the development of Community animal welfare rules.
~~~~

**Real Reference Target**

Sentence 20:

~~~~text
An amount of EUR 230 000 is hereby authorised for the communication by the Commission to trading partners of developments in Community animalprotection legislation.
~~~~

#### Link 41: unmatched

**Generated Translation**

Sentence 46:

~~~~text
This Regulation shall enter into force on the twentieth day following that of its publication in the Official Journal of the European Union.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 42: paired

**Generated Translation**

Sentence 47:

~~~~text
Award procedure
~~~~

Sentence 48:

~~~~text
The selection of contractors shall be made on the basis of calls for tenders to be carried out in autumn 2006.
~~~~

**Real Reference Target**

Sentence 21:

~~~~text
Article 4 Contract award procedure Contractors will be selected on the basis of invitations to tender to be issued in autumn 2006.
~~~~

#### Link 43: paired

**Generated Translation**

Sentence 49:

~~~~text
Done at Brussels, 17 August 2006.
~~~~

**Real Reference Target**

Sentence 22:

~~~~text
Done at Brussels, 17 August 2006.
~~~~

### stanza_expanded_cap

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
COMMISSION DECISION of 17 August 2006 on the financing of expenditure for computer support and communication measures in the field of animal health and animal welfare for 2006 (2006/575/EC)
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
COMMISSION DECISION of 17 August 2006 on the financing of expenditure on computer support and communication measures in the field of animal health and welfare for 2006 (2006/575/EC)
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
THE COMMISSION OF THE EUROPEAN COMMUNITIES —
~~~~

Sentence 3:

~~~~text
having regard to the Treaty establishing the European Community,
~~~~

Sentence 4:

~~~~text
having regard to Council Decision 90/424/EEC of 26 June 1990 on certain expenditure in the veterinary field (1), and in particular Articles 17, 37 and 37a thereof,
~~~~

Sentence 5:

~~~~text
Whereas:
~~~~

Sentence 6:

~~~~text
1) In accordance with Commission Decision 2004/292/EC of 30 March 2004 introducing the Traces system and amending Decision 92/486/EEC (2), the Member States are required to participate in the system as from 31 December 2004.
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
THE COMMISSION OF THE EUROPEAN COMMUNITIES, Having regard to the Treaty establishing the European Community, Having regard to Council Decision 90/424/EEC of 26 June 1990 on expenditure in the veterinary field (1), and in particular Articles 17, 37 and 37a thereof; Whereas: (1) Commission Decision 2004/292/EC of 30 March 2004 on the introduction of the Traces system and amending Decision 92/486/EEC (2) makes it compulsory for the Member States to participate in the system from 31 December 2004.
~~~~

#### Link 3: paired

**Generated Translation**

Sentence 7:

~~~~text
Provision should be made for expenditure on updating the system in line with developments in the relevant veterinary legislation and the development of Traces, in particular in the area of risk assessment, to be incurred.
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
Provision must be made for the expenditure needed to update the system in line with the development of the relevant veterinary legislation and the development of Traces, especially in the field of risk assessment.
~~~~

#### Link 4: paired

**Generated Translation**

Sentence 8:

~~~~text
In view of the technical requirements for the availability and stability of the Traces production environment and the security requirements, computer equipment must be acquired and a monitoring and maintenance team specifically set up for the system.
~~~~

**Real Reference Target**

Sentence 4:

~~~~text
Given the technical demands connected with the availability and stability of the Traces production environment as well as security requirements, computer equipment must be acquired and a dedicated monitoring and maintenance team must be put in place specifically for the system.
~~~~

#### Link 5: paired

**Generated Translation**

Sentence 9:

~~~~text
The daily use of the system also requires enhanced logistical support, taking account of the experience gained.
~~~~

**Real Reference Target**

Sentence 5:

~~~~text
The everyday use of the system also calls for reinforced logistical support to be made available, taking account of experience acquired.
~~~~

#### Link 6: paired

**Generated Translation**

Sentence 10:

~~~~text
The Community financial contribution is based on Articles 37 and 37a of Decision 90/424/EEC. (2).
~~~~

**Real Reference Target**

Sentence 6:

~~~~text
The Community’s financial participation is based on Articles 37 and 37a of Decision 90/424/EEC. (2)
~~~~

#### Link 7: paired

**Generated Translation**

Sentence 11:

~~~~text
The notification system introduced by Commission Decision 2005/176/EC of 1 March 2005 laying down the codified form and codes for the reporting of animal diseases pursuant to Directive 82/894/EEC (4), established under Council Directive 82/894/EEC of 21 December 1982 on the notification of animal diseases within the Community (3), must be kept technically up to date.
~~~~

**Real Reference Target**

Sentence 7:

~~~~text
The notification system introduced under Council Directive 82/894/EEC of 21 December 1982 on the notification of animal diseases within the Community (3) by Commission Decision 2005/176/EC of 1 March 2005 laying down the codified form and the codes for the notification of animal diseases pursuant to Directive 82/894/EEC (4) must be kept up to date technically.
~~~~

#### Link 8: paired

**Generated Translation**

Sentence 12:

~~~~text
The Community financial contribution is based on Article 37 of Decision 90/424/EEC.
~~~~

**Real Reference Target**

Sentence 8:

~~~~text
The Community’s financial participation is based on Article 37 of Decision 90/424/EEC. (3)
~~~~

#### Link 9: paired

**Generated Translation**

Sentence 13:

~~~~text
3) Only the study for drawing up specifications for a navigation system pursuant to Commission Decision 2005/607/EC of 5 August 2005 on the financing of expenditure on computer support and communication measures in the field of animal health and animal welfare for 2005 (5) has been initiated.
~~~~

**Real Reference Target**

Sentence 9:

~~~~text
Only the study to draw up specifications for a navigation system provided for by Commission Decision 2005/607/EC of 5 August 2005 on the financing of expenditure on computer support and communication measures in the field of animal health and welfare for 2005 (5) has been started.
~~~~

#### Link 10: paired

**Generated Translation**

Sentence 14:

~~~~text
It is therefore necessary to reschedule the study on the use of satellite navigation technology in order to improve animal welfare pursuant to Council Regulation (EC)
~~~~

**Real Reference Target**

Sentence 10:

~~~~text
It is therefore necessary to reprogramme the study on the use of satellitenavigation technology to improve animal protection in accordance with Council Regulation (EC)
~~~~

#### Link 11: paired

**Generated Translation**

Sentence 15:

~~~~text
No 1/2005 of 22 December 2004 on the protection of animals during transport and related operations and amending Directives 64/432/EEC and 93/119/EEC and Regulation (EC) No 1255/97 (6).
~~~~

**Real Reference Target**

Sentence 11:

~~~~text
No 1/2005 of 22 December 2004 on the protection of animals during transport and related operations and amending Directives 64/432/EEC and 93/119/EEC and Regulation (EC) No 1255/97 (6).
~~~~

#### Link 12: paired

**Generated Translation**

Sentence 16:

~~~~text
The Community financial contribution is based on Article 17 of Decision 90/424/EEC.
~~~~

**Real Reference Target**

Sentence 12:

~~~~text
The Community’s financial participation is based on Article 17 of Decision 90/424/EEC. (4)
~~~~

#### Link 13: paired

**Generated Translation**

Sentence 17:

~~~~text
4) The animal welfare information policy also calls for communication of technical and scientific developments in this area and requires that the European Union’s trading partners be made more aware of the issue of animal welfare.
~~~~

**Real Reference Target**

Sentence 13:

~~~~text
The animalprotection information policy also calls for the communication of technical and scientific developments in this area and requires the European Union’s trading partners to be made more aware of the issue of livestock welfare.
~~~~

#### Link 14: paired

**Generated Translation**

Sentence 18:

~~~~text
The Community financial contribution is based on Article 17 of Decision 90/424/EEC.
~~~~

Sentence 19:

~~~~text
5).
~~~~

**Real Reference Target**

Sentence 14:

~~~~text
The Community’s financial participation is based on Article 17 of Decision 90/424/EEC. (5)
~~~~

#### Link 15: paired

**Generated Translation**

Sentence 20:

~~~~text
The measures provided for in this Decision are in accordance with the opinion of the Standing Committee on the Food Chain and Animal Health —
~~~~

Sentence 21:

~~~~text
HAS DECIDED:
~~~~

**Real Reference Target**

Sentence 15:

~~~~text
The measures provided for in this Decision are in accordance with the opinion of the Standing Committee on the Food Chain and Animal Health, HAS DECIDED AS FOLLOWS: Article 1 Traces
~~~~

#### Link 16: unmatched

**Generated Translation**

Sentence 22:

~~~~text
This Regulation shall be binding in its entirety and directly applicable in all Member States.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 17: unmatched

**Generated Translation**

Sentence 23:

~~~~text
Traces
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 18: paired

**Generated Translation**

Sentence 24:

~~~~text
The following amounts and objectives are approved for the maintenance, updating and development of the Traces system pursuant to Decision 2004/292/EC:
~~~~

**Real Reference Target**

Sentence 16:

~~~~text
The following amounts and objectives are hereby authorised for the maintenance, updating and development of the Traces system referred to in Decision 2004/292/EC: - EUR 500 000 for dedicated equipment and technical support essential to the availability and security of the system, - EUR 450 000 for logistical support needed for assistance to users, - EUR 200 000 for maintenance support needed to bring the system into line with legal and technical developments, - EUR 300 000 for the information technology developments necessary in connection with the creation of a risk management module.
~~~~

#### Link 19: unmatched

**Generated Translation**

Sentence 25:

~~~~text
- No, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 20: unmatched

**Generated Translation**

Sentence 26:

~~~~text
500 000 EUR for special equipment and technical support essential for the availability and security of the system;
- No, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 21: unmatched

**Generated Translation**

Sentence 27:

~~~~text
450 000 EUR for logistical support required for assisting users,
- No, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 22: unmatched

**Generated Translation**

Sentence 28:

~~~~text
200 000 EUR for support for maintenance required to bring the system into line with legal and technical developments;
- No, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no, no.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 23: unmatched

**Generated Translation**

Sentence 29:

~~~~text
300 000 EUR for information technology developments required in connection with the creation of a risk management module.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 24: unmatched

**Generated Translation**

Sentence 30:

~~~~text
This Regulation shall be binding in its entirety and directly applicable in all Member States.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 25: paired

**Generated Translation**

Sentence 31:

~~~~text
Animal disease reporting system
~~~~

**Real Reference Target**

Sentence 17:

~~~~text
Article 2 Animal diseases notification system
~~~~

#### Link 26: paired

**Generated Translation**

Sentence 32:

~~~~text
An amount of 200 000 EUR is approved for the maintenance of the notification system referred to in Decision 2005/176/EC.
~~~~

**Real Reference Target**

Sentence 18:

~~~~text
An amount of EUR 200 000 is hereby authorised for maintenance of the notification system referred to in Decision 2005/176/EC.
~~~~

#### Link 27: unmatched

**Generated Translation**

Sentence 33:

~~~~text
This Regulation shall enter into force on the twentieth day following that of its publication in the Official Journal of the European Union.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 28: paired

**Generated Translation**

Sentence 34:

~~~~text
Animal welfare communication
~~~~

**Real Reference Target**

Sentence 19:

~~~~text
Article 3 Communication relating to animal welfare 1.
~~~~

#### Link 29: paired

**Generated Translation**

Sentence 35:

~~~~text
1. An amount of 200 000 EUR is approved for the study on the development of information and communication technologies in connection with satellite navigation systems, in order to increase the effectiveness of official controls in the field of animal welfare.
~~~~

**Real Reference Target**

Sentence 20:

~~~~text
An amount of EUR 200 000 is hereby authorised for the study on developing information and communication technologies linked to satellite navigation systems to step up the effectiveness of official checks in the animal welfare area.
~~~~

#### Link 30: paired

**Generated Translation**

Sentence 36:

~~~~text
2. An amount of 240 000 EUR is approved for the Commission’s communication of information on Community animal welfare rules to consumers.
~~~~

**Real Reference Target**

Sentence 21:

~~~~text
2. An amount of EUR 240 000 is hereby authorised for the communication by the Commission to consumers of information on Community animalprotection legislation.
~~~~

#### Link 31: unmatched

**Generated Translation**

Sentence 37:

~~~~text
3. The President. —
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 32: unmatched

**Generated Translation**

Sentence 38:

~~~~text
The floor is given to the Group of the European People’s Party (Christian Democratic Group).
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 33: paired

**Generated Translation**

Sentence 39:

~~~~text
An amount of 230 000 EUR is approved for the Commission’s communication to trading partners on the development of Community animal welfare rules.
~~~~

**Real Reference Target**

Sentence 22:

~~~~text
3. An amount of EUR 230 000 is hereby authorised for the communication by the Commission to trading partners of developments in Community animalprotection legislation.
~~~~

#### Link 34: unmatched

**Generated Translation**

Sentence 40:

~~~~text
This Regulation shall enter into force on the twentieth day following that of its publication in the Official Journal of the European Union.
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 35: paired

**Generated Translation**

Sentence 41:

~~~~text
Award procedure
~~~~

Sentence 42:

~~~~text
The selection of contractors shall be made on the basis of calls for tenders to be carried out in autumn 2006.
~~~~

**Real Reference Target**

Sentence 23:

~~~~text
Article 4 Contract award procedure Contractors will be selected on the basis of invitations to tender to be issued in autumn 2006.
~~~~

#### Link 36: paired

**Generated Translation**

Sentence 43:

~~~~text
Done at Brussels, 17 August 2006.
~~~~

**Real Reference Target**

Sentence 24:

~~~~text
Done at Brussels, 17 August 2006.
~~~~


## generated-05: de-fr

Model: `gpt-5.4-mini`; source ID: `within-document:eurolex:de-fr:32008D0694`.
Saved report: `reports/eurolex-source-pairs-10-gpt-5.4-mini.jsonl`, line 11.
Input SHA-256: `e923548da7075f86762f0a9315afdf7a26ef61d3e69f53aa124fb65037eeace8`.

### Original Source (Context Only, Not An Aligned Side)

~~~~text
ENTSCHEIDUNG DER KOMMISSION vom 18. August 2008 über den finanziellen Beitrag der Gemeinschaft für das Jahr 2008 zu einer Studie über den Bereich Tiertransport (2008/694/EG) DIE KOMMISSION DER EUROPÄISCHEN GEMEINSCHAFTEN — gestützt auf den Vertrag zur Gründung der Europäischen Gemeinschaft, gestützt auf die Entscheidung 90/424/EWG des Rates vom 26. Juni 1990 über bestimmte Ausgaben im Veterinärbereich (1), insbesondere auf Artikel 17, in Erwägung nachstehender Gründe: 1) Die Entscheidung 90/424/EWG regelt die finanzielle Beteiligung der Gemeinschaft an spezifischen veterinärrechtlichen Maßnahmen. ( 2 ). Insbesondere kann die Gemeinschaft Studien in Anspruch nehmen, die für die Entwicklung des gemeinschaftlichen Veterinärrechts im Bereich des Tierschutzes erforderlich sind. 3) Studien, Folgenabschätzungen und Bewertungen in den Bereichen Tiergesundheit, Tierschutz und Lebensmittelsicherheit werden auch die im Aktionsplan der Gemeinschaft für den Schutz und das Wohlergehen von Tieren 2006-2010 (2) genannten Maßnahmen unterstützen. 4) In diesem Aktionsplan wurden mehrere Aktionsbereiche festgelegt, insbesondere die Verbesserung der bestehenden Mindeststandards für Tierschutz und Tierschutz sowie die Einführung standardisierter Tierschutzindikatoren. Was den Tiertransport betrifft, so weisen wissenschaftliche Experten darauf hin, dass neue geeignete Vorschriften für die Fahrzeiten und die Ladedichte erforderlich sind. 5). Zur Durchführung einer Folgenabschätzung, insbesondere zur Bewertung des Tierschutzes und der Gesundheit, der öffentlichen Gesundheit, der wirtschaftlichen, sozialen, ökologischen oder administrativen Auswirkungen, die eine Änderung der Verordnung (EG) Nr. 1/2005 vom 22. Dezember 2004 über den Schutz von Tieren während des Transports und damit zusammenhängender Tätigkeiten sowie zur Änderung der Richtlinien 64/432/EWG und 93/119/EG und der Verordnung (EG) Nr. 1255/97 (3) hinsichtlich der Fahrzeiten und der Raumzuteilungen wahrscheinlich hervorrufen wird, ist eine Studie erforderlich. 6) Es ist daher angezeigt, dass die Gemeinschaft für das Jahr 2008 eine Studie finanziert, in der die verschiedenen politischen Optionen bewertet werden, die mit den ermittelten Szenarien in Bezug auf Fahrzeiten und Raumzuteilungen für die beförderten Tiere verknüpft sind, und ihre jeweiligen Tierschutz- und Gesundheits-, Gesundheits-, Wirtschafts-, Sozial-, Umwelt- und Verwaltungsfolgen bewertet werden. Der Höchstbetrag für diese Maßnahme sollte festgelegt werden. 7). Die Maßnahme wird im Einklang mit den Vergabeverfahren für Verhandlungsverfahren gemäß Artikel 91 Absatz 1 Buchstabe d der Verordnung (EG, Euratom) Nr. 1605/2002 des Rates vom 25. Juni 2002 über die Haushaltsordnung für den Gesamthaushaltsplan der Europäischen Gemeinschaften (4) und Artikel 126 und 129 Absatz 1 der Verordnung (EG, Euratom) Nr. 2342/2002 der Kommission vom 23. Dezember 2002 mit Durchführungsbestimmungen zur Verordnung (EG, Euratom) Nr. 1605/2002 des Rates über die Haushaltsordnung für den Gesamthaushaltsplan der Europäischen Gemeinschaften (5) durch einen Dienstleistungsauftrag durchgeführt. (8) Die in dieser Entscheidung vorgesehenen Maßnahmen entsprechen der Stellungnahme des Ständigen Ausschusses für die Lebensmittelkette und Tiergesundheit — BESCHLIESST: Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat. Es wird eine Finanzhilfe der Gemeinschaft für die Durchführung einer Studie über Fahrzeiten und Raumzulagen während der Tiertransporte bis zu einem Höchstbetrag von 58 000 EUR genehmigt. Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat. Die Gewährung des Beitrags gemäß Artikel 1 unterliegt den Vorschriften über die Vergabe öffentlicher Aufträge und erfolgt nach einem Verhandlungsverfahren gemäß Artikel 91 Absatz 1 Buchstabe d der Verordnung (EG, Euratom) Nr. 1605/2002 des Rates. Der finanzielle Beitrag gemäß Artikel 1 wird aus der Haushaltslinie 17 04 02 01 des Haushaltsplans der Europäischen Gemeinschaften für 2008 finanziert. Geschehen zu Brüssel am 18. August 2008.
~~~~

### spacy_default

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
DÉCISION DE LA COMMISSION du 18 août 2008 concernant la contribution financière de la Communauté pour l’année 2008 à une étude sur le domaine du transport des animaux (2008/694/CE) LA COMMISSION DES COMMUNAUTÉS EUROPÉENNES — vu le traité instituant la Communauté européenne, vu la décision 90/424/CEE du Conseil du 26 juin 1990 relative à certaines dépenses dans le domaine vétérinaire (1), et notamment son article 17, considérant ce qui suit : 1) La décision 90/424/CEE régit la participation financière de la Communauté à des mesures vétérinaires spécifiques. (
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
DÉCISION DE LA COMMISSION du 18 août 2008 concernant la participation financière de la Communauté, pour l'année 2008, à une étude portant sur le domaine des transports d'animaux (2008/694/CE) LA COMMISSION DES COMMUNAUTÉS EUROPÉENNES, vu le traité instituant la Communauté européenne, vu la décision 90/424/CEE du Conseil, du 26 juin 1990, relative à certaines dépenses dans le domaine vétérinaire (1), et notamment son article 17, considérant ce qui suit: (1) La décision 90/424/CEE fixe les modalités de la participation financière de la Communauté à des actions vétérinaires spécifiques.
~~~~

#### Link 2: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 2:

~~~~text
2) Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l'Union européenne.
~~~~

#### Link 3: unmatched

**Generated Translation**

Sentence 2:

~~~~text
2).
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 4: paired

**Generated Translation**

Sentence 3:

~~~~text
En particulier, la Communauté peut recourir à des études nécessaires au développement de la législation vétérinaire communautaire dans le domaine de la protection des animaux.
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
En particulier, la Communauté peut se prévaloir des études nécessaires au développement de la législation vétérinaire communautaire dans le domaine du bien-être des animaux. (
~~~~

#### Link 5: paired

**Generated Translation**

Sentence 4:

~~~~text
3) Les études, analyses d’impact et évaluations dans les domaines de la santé animale, du bien-être des animaux et de la sécurité alimentaire soutiendront également les mesures mentionnées dans le plan d’action communautaire pour la protection et le bien-être des animaux 2006-2010 (2).
~~~~

**Real Reference Target**

Sentence 4:

~~~~text
3) Des études, des analyses d'impact et des évaluations portant sur les domaines de la santé animale, du bien-être des animaux et de la sécurité alimentaire soutiendront également les actions identifiées dans le plan d'action communautaire pour la protection et le bien-être des animaux 2006-2010 (2).
~~~~

#### Link 6: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 5:

~~~~text
4) Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l'Union européenne.
~~~~

#### Link 7: paired

**Generated Translation**

Sentence 5:

~~~~text
4) Dans ce plan d’action, plusieurs domaines d’action ont été définis, notamment l’amélioration des normes minimales existantes en matière de protection des animaux et de protection des animaux ainsi que l’introduction d’indicateurs standardisés de bien-être animal.
~~~~

**Real Reference Target**

Sentence 6:

~~~~text
Ce plan d'action a identifié plusieurs domaines d'action, en particulier l'amélioration des normes minimales existantes en matière de protection et de bien-être des animaux et l'introduction d'indicateurs normalisés du bien-être des animaux.
~~~~

#### Link 8: paired

**Generated Translation**

Sentence 6:

~~~~text
En ce qui concerne le transport des animaux, des experts scientifiques indiquent que de nouvelles règles appropriées concernant les temps de trajet et la densité de chargement sont nécessaires.
~~~~

**Real Reference Target**

Sentence 7:

~~~~text
En ce qui concerne le transport des animaux, les avis d'experts scientifiques indiquent que de nouvelles règles appropriées sur les temps de déplacement et les densités de chargement sont nécessaires.
~~~~

#### Link 9: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 8:

~~~~text
5) Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l'Union européenne.
~~~~

#### Link 10: unmatched

**Generated Translation**

Sentence 7:

~~~~text
5).
~~~~

**Real Reference Target**

(No aligned span.)

#### Link 11: paired

**Generated Translation**

Sentence 8:

~~~~text
Afin de réaliser une analyse d’impact, notamment pour évaluer le bien-être des animaux et la santé, la santé publique, les incidences économiques, sociales, environnementales ou administratives qu’une modification du règlement (CE) n° 1/2005 du 22 décembre 2004 relatif à la protection des animaux pendant le transport et les opérations annexes, ainsi qu’à la modification des directives 64/432/CEE et 93/119/CE et du règlement (CE) n° 1255/97 (3) en ce qui concerne les temps de trajet et les allocations d’espace, est susceptible d’entraîner, une étude est nécessaire.
~~~~

**Real Reference Target**

Sentence 9:

~~~~text
Afin d'effectuer une analyse d'impact, et notamment d'évaluer le bien-être et la santé des animaux, la santé publique, les incidences économiques, sociales, environnementales ou administratives qu'une modification du règlement (CE) no 1/2005 du 22 décembre 2004 relatif à la protection des animaux pendant le transport et les opérations connexes et modifiant les directives 64/432/CEE et 93/119/CE et le règlement (CE) no 1255/97 (3) en ce qui concerne les temps de déplacement et les quotas d'espace est susceptible de provoquer, une étude est nécessaire.
~~~~

#### Link 12: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 10:

~~~~text
6) Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l'Union européenne.
~~~~

#### Link 13: paired

**Generated Translation**

Sentence 9:

~~~~text
6) Il convient donc que la Communauté finance pour l’année 2008 une étude évaluant les différentes options politiques liées aux scénarios identifiés en ce qui concerne les temps de trajet et les allocations d’espace pour les animaux transportés, et évaluant leurs incidences respectives sur le bien-être animal et sur la santé, la santé, l’économie, le social, l’environnement et l’administration.
~~~~

Sentence 10:

~~~~text
Le montant maximal de cette mesure devrait être fixé.
~~~~

**Real Reference Target**

Sentence 11:

~~~~text
Il convient donc que la Communauté finance pour l'année 2008 une étude qui évaluera les différentes options politiques liées aux scénarios identifiés en ce qui concerne les temps de déplacement et les quotas d'espace pour les animaux transportés et évaluera leurs incidences respectives sur le bien-être et la santé des animaux, la santé publique, l'économie, la société, l'environnement et l'administration.
~~~~

Sentence 12:

~~~~text
Il convient de préciser le montant maximal à allouer à cette action.
~~~~

#### Link 14: paired

**Generated Translation**

Sentence 11:

~~~~text
7).
~~~~

Sentence 12:

~~~~text
La mesure sera mise en œuvre conformément aux procédures de passation des marchés pour les procédures négociées, conformément à l’article 91, paragraphe 1, point d), du règlement (CE, Euratom) n° 1605/2002 du Conseil du 25 juin 2002 portant règlement financier applicable au budget général des Communautés européennes (4) et aux articles 126 et 129, paragraphe 1, du règlement (CE, Euratom) n° 2342/2002 de la Commission du 23 décembre 2002 établissant les modalités d’exécution du règlement (CE, Euratom) n° 1605/2002 du Conseil portant règlement financier applicable au budget général des Communautés européennes (5), au moyen d’un contrat de services. (
~~~~

**Real Reference Target**

Sentence 13:

~~~~text
7) L'article 7 est remplacé par le texte suivant: L'action sera exécutée par un marché de services conformément aux procédures de passation des marchés pour les procédures négociées prévues à l'article 91, paragraphe 1, point d), du règlement (CE, Euratom) no 1605/2002 du Conseil du 25 juin 2002 portant règlement financier applicable au budget général des Communautés européennes (4) et à l'article 126 et à l'article 129, paragraphe 1, du règlement (CE, Euratom) no 2342/2002 de la Commission du 23 décembre 2002 portant modalités d'application du règlement (CE, Euratom) no 1605/2002 du Conseil portant règlement financier applicable au budget général des Communautés européennes (5).
~~~~

#### Link 15: paired

**Generated Translation**

Sentence 13:

~~~~text
8) Les mesures prévues dans la présente décision sont conformes à l’avis du comité permanent de la chaîne alimentaire et de la santé animale — DÉCIDE : Le présent règlement est obligatoire dans tous ses éléments et directement applicable dans tout État membre.
~~~~

**Real Reference Target**

Sentence 14:

~~~~text
8) L'article 8 est remplacé par le texte suivant: Les mesures prévues par la présente décision sont conformes à l'avis du comité permanent de la chaîne alimentaire et de la santé animale, DÉCIDE: Le présent règlement est obligatoire dans tous ses éléments et directement applicable dans tout État membre.
~~~~

#### Link 16: paired

**Generated Translation**

Sentence 14:

~~~~text
Une aide financière de la Communauté est approuvée pour la réalisation d’une étude sur les temps de trajet et les allocations d’espace pendant les transports d’animaux, jusqu’à un montant maximal de 58 000 EUR.
~~~~

**Real Reference Target**

Sentence 15:

~~~~text
Une contribution financière de la Communauté à la réalisation d'une étude sur les temps de déplacement et les quotas d'espace pendant le transport des animaux jusqu'à concurrence de 58 000 euros est approuvée.
~~~~

#### Link 17: paired

**Generated Translation**

Sentence 15:

~~~~text
Le présent règlement est obligatoire dans tous ses éléments et directement applicable dans tout État membre.
~~~~

**Real Reference Target**

Sentence 16:

~~~~text
Le présent règlement est obligatoire dans tous ses éléments et directement applicable dans tout État membre.
~~~~

#### Link 18: paired

**Generated Translation**

Sentence 16:

~~~~text
L’octroi de la contribution visée à l’article 1 est soumis aux règles relatives à la passation des marchés publics et intervient selon une procédure négociée conformément à l’article 91, paragraphe 1, point d), du règlement (CE, Euratom) n° 1605/2002 du Conseil.
~~~~

**Real Reference Target**

Sentence 17:

~~~~text
L'octroi de la contribution visée à l'article 1er est régi par les règles relatives aux marchés publics et est effectué selon une procédure négociée conformément à l'article 91, paragraphe 1, point d), du règlement (CE, Euratom) no 1605/2002 du Conseil.
~~~~

#### Link 19: paired

**Generated Translation**

Sentence 17:

~~~~text
La contribution financière visée à l’article 1 est financée sur la ligne budgétaire 17 04 02 01 du budget des Communautés européennes pour 2008.
~~~~

**Real Reference Target**

Sentence 18:

~~~~text
La participation financière prévue à l'article 1er est financée par la ligne budgétaire 17 04 02 01 du budget des Communautés européennes pour 2008.
~~~~

#### Link 20: paired

**Generated Translation**

Sentence 18:

~~~~text
Fait à Bruxelles, le 18 août 2008.
~~~~

**Real Reference Target**

Sentence 19:

~~~~text
Fait à Bruxelles, le 18 août 2008.
~~~~

### stanza_expanded_cap

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
DÉCISION DE LA COMMISSION du 18 août 2008 concernant la contribution financière de la Communauté pour l’année 2008 à une étude sur le domaine du transport des animaux (2008/694/CE) LA COMMISSION DES COMMUNAUTÉS EUROPÉENNES — vu le traité instituant la Communauté européenne, vu la décision 90/424/CEE du Conseil du 26 juin 1990 relative à certaines dépenses dans le domaine vétérinaire (1), et notamment son article 17, considérant ce qui suit : 1)
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
DÉCISION DE LA COMMISSION du 18 août 2008 concernant la participation financière de la Communauté, pour l'année 2008, à une étude portant sur le domaine des transports d'animaux (2008/694/CE) LA COMMISSION DES COMMUNAUTÉS EUROPÉENNES, vu le traité instituant la Communauté européenne, vu la décision 90/424/CEE du Conseil, du 26 juin 1990, relative à certaines dépenses dans le domaine vétérinaire (1), et notamment son article 17, considérant ce qui suit: (1)
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
La décision 90/424/CEE régit la participation financière de la Communauté à des mesures vétérinaires spécifiques.
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
La décision 90/424/CEE fixe les modalités de la participation financière de la Communauté à des actions vétérinaires spécifiques.
~~~~

#### Link 3: paired

**Generated Translation**

Sentence 3:

~~~~text
(2).
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
2)
~~~~

#### Link 4: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 4:

~~~~text
Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l'Union européenne.
~~~~

#### Link 5: paired

**Generated Translation**

Sentence 4:

~~~~text
En particulier, la Communauté peut recourir à des études nécessaires au développement de la législation vétérinaire communautaire dans le domaine de la protection des animaux.
~~~~

**Real Reference Target**

Sentence 5:

~~~~text
En particulier, la Communauté peut se prévaloir des études nécessaires au développement de la législation vétérinaire communautaire dans le domaine du bien-être des animaux.
~~~~

#### Link 6: paired

**Generated Translation**

Sentence 5:

~~~~text
3)
~~~~

Sentence 6:

~~~~text
Les études, analyses d’impact et évaluations dans les domaines de la santé animale, du bien-être des animaux et de la sécurité alimentaire soutiendront également les mesures mentionnées dans le plan d’action communautaire pour la protection et le bien-être des animaux 2006-2010 (2). 4)
~~~~

**Real Reference Target**

Sentence 6:

~~~~text
(3)
~~~~

Sentence 7:

~~~~text
Des études, des analyses d'impact et des évaluations portant sur les domaines de la santé animale, du bien-être des animaux et de la sécurité alimentaire soutiendront également les actions identifiées dans le plan d'action communautaire pour la protection et le bien-être des animaux 2006-2010 (2). 4)
~~~~

#### Link 7: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 8:

~~~~text
Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l'Union européenne.
~~~~

#### Link 8: paired

**Generated Translation**

Sentence 7:

~~~~text
Dans ce plan d’action, plusieurs domaines d’action ont été définis, notamment l’amélioration des normes minimales existantes en matière de protection des animaux et de protection des animaux ainsi que l’introduction d’indicateurs standardisés de bien-être animal.
~~~~

**Real Reference Target**

Sentence 9:

~~~~text
Ce plan d'action a identifié plusieurs domaines d'action, en particulier l'amélioration des normes minimales existantes en matière de protection et de bien-être des animaux et l'introduction d'indicateurs normalisés du bien-être des animaux.
~~~~

#### Link 9: paired

**Generated Translation**

Sentence 8:

~~~~text
En ce qui concerne le transport des animaux, des experts scientifiques indiquent que de nouvelles règles appropriées concernant les temps de trajet et la densité de chargement sont nécessaires. 5).
~~~~

**Real Reference Target**

Sentence 10:

~~~~text
En ce qui concerne le transport des animaux, les avis d'experts scientifiques indiquent que de nouvelles règles appropriées sur les temps de déplacement et les densités de chargement sont nécessaires.
~~~~

Sentence 11:

~~~~text
5)
~~~~

#### Link 10: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 12:

~~~~text
Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l'Union européenne.
~~~~

#### Link 11: paired

**Generated Translation**

Sentence 9:

~~~~text
Afin de réaliser une analyse d’impact, notamment pour évaluer le bien-être des animaux et la santé, la santé publique, les incidences économiques, sociales, environnementales ou administratives qu’une modification du règlement (CE) n° 1/2005 du 22 décembre 2004 relatif à la protection des animaux pendant le transport et les opérations annexes, ainsi qu’à la modification des directives 64/432/CEE et 93/119/CE et du règlement (CE) n° 1255/97 (3) en ce qui concerne les temps de trajet et les allocations d’espace, est susceptible d’entraîner, une étude est nécessaire.
~~~~

**Real Reference Target**

Sentence 13:

~~~~text
Afin d'effectuer une analyse d'impact, et notamment d'évaluer le bien-être et la santé des animaux, la santé publique, les incidences économiques, sociales, environnementales ou administratives qu'une modification du règlement (CE) no 1/2005 du 22 décembre 2004 relatif à la protection des animaux pendant le transport et les opérations connexes et modifiant les directives 64/432/CEE et 93/119/CE et le règlement (CE) no 1255/97 (3) en ce qui concerne les temps de déplacement et les quotas d'espace est susceptible de provoquer, une étude est nécessaire.
~~~~

#### Link 12: paired

**Generated Translation**

Sentence 10:

~~~~text
6)
~~~~

**Real Reference Target**

Sentence 14:

~~~~text
6)
~~~~

#### Link 13: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 15:

~~~~text
Le présent règlement entre en vigueur le vingtième jour suivant celui de sa publication au Journal officiel de l'Union européenne.
~~~~

#### Link 14: paired

**Generated Translation**

Sentence 11:

~~~~text
Il convient donc que la Communauté finance pour l’année 2008 une étude évaluant les différentes options politiques liées aux scénarios identifiés en ce qui concerne les temps de trajet et les allocations d’espace pour les animaux transportés, et évaluant leurs incidences respectives sur le bien-être animal et sur la santé, la santé, l’économie, le social, l’environnement et l’administration.
~~~~

**Real Reference Target**

Sentence 16:

~~~~text
Il convient donc que la Communauté finance pour l'année 2008 une étude qui évaluera les différentes options politiques liées aux scénarios identifiés en ce qui concerne les temps de déplacement et les quotas d'espace pour les animaux transportés et évaluera leurs incidences respectives sur le bien-être et la santé des animaux, la santé publique, l'économie, la société, l'environnement et l'administration.
~~~~

#### Link 15: paired

**Generated Translation**

Sentence 12:

~~~~text
Le montant maximal de cette mesure devrait être fixé. 7).
~~~~

**Real Reference Target**

Sentence 17:

~~~~text
Il convient de préciser le montant maximal à allouer à cette action.
~~~~

Sentence 18:

~~~~text
7)
~~~~

#### Link 16: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 19:

~~~~text
L'article 7 est remplacé par le texte suivant:
~~~~

#### Link 17: paired

**Generated Translation**

Sentence 13:

~~~~text
La mesure sera mise en œuvre conformément aux procédures de passation des marchés pour les procédures négociées, conformément à l’article 91, paragraphe 1, point d), du règlement (CE, Euratom) n° 1605/2002 du Conseil du 25 juin 2002 portant règlement financier applicable au budget général des Communautés européennes (4) et aux articles 126 et 129, paragraphe 1, du règlement (CE, Euratom) n° 2342/2002 de la Commission du 23 décembre 2002 établissant les modalités d’exécution du règlement (CE, Euratom) n° 1605/2002 du Conseil portant règlement financier applicable au budget général des Communautés européennes (5), au moyen d’un contrat de services.
~~~~

**Real Reference Target**

Sentence 20:

~~~~text
L'action sera exécutée par un marché de services conformément aux procédures de passation des marchés pour les procédures négociées prévues à l'article 91, paragraphe 1, point d), du règlement (CE, Euratom) no 1605/2002 du Conseil du 25 juin 2002 portant règlement financier applicable au budget général des Communautés européennes (4) et à l'article 126 et à l'article 129, paragraphe 1, du règlement (CE, Euratom) no 2342/2002 de la Commission du 23 décembre 2002 portant modalités d'application du règlement (CE, Euratom) no 1605/2002 du Conseil portant règlement financier applicable au budget général des Communautés européennes (5).
~~~~

#### Link 18: paired

**Generated Translation**

Sentence 14:

~~~~text
(8)
~~~~

**Real Reference Target**

Sentence 21:

~~~~text
8)
~~~~

#### Link 19: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 22:

~~~~text
L'article 8 est remplacé par le texte suivant:
~~~~

#### Link 20: paired

**Generated Translation**

Sentence 15:

~~~~text
Les mesures prévues dans la présente décision sont conformes à l’avis du comité permanent de la chaîne alimentaire et de la santé animale — DÉCIDE : Le présent règlement est obligatoire dans tous ses éléments et directement applicable dans tout État membre.
~~~~

**Real Reference Target**

Sentence 23:

~~~~text
Les mesures prévues par la présente décision sont conformes à l'avis du comité permanent de la chaîne alimentaire et de la santé animale, DÉCIDE:
~~~~

Sentence 24:

~~~~text
Le présent règlement est obligatoire dans tous ses éléments et directement applicable dans tout État membre.
~~~~

#### Link 21: paired

**Generated Translation**

Sentence 16:

~~~~text
Une aide financière de la Communauté est approuvée pour la réalisation d’une étude sur les temps de trajet et les allocations d’espace pendant les transports d’animaux, jusqu’à un montant maximal de 58 000 EUR.
~~~~

**Real Reference Target**

Sentence 25:

~~~~text
Une contribution financière de la Communauté à la réalisation d'une étude sur les temps de déplacement et les quotas d'espace pendant le transport des animaux jusqu'à concurrence de 58 000 euros est approuvée.
~~~~

#### Link 22: paired

**Generated Translation**

Sentence 17:

~~~~text
Le présent règlement est obligatoire dans tous ses éléments et directement applicable dans tout État membre.
~~~~

**Real Reference Target**

Sentence 26:

~~~~text
Le présent règlement est obligatoire dans tous ses éléments et directement applicable dans tout État membre.
~~~~

#### Link 23: paired

**Generated Translation**

Sentence 18:

~~~~text
L’octroi de la contribution visée à l’article 1 est soumis aux règles relatives à la passation des marchés publics et intervient selon une procédure négociée conformément à l’article 91, paragraphe 1, point d), du règlement (CE, Euratom) n° 1605/2002 du Conseil.
~~~~

**Real Reference Target**

Sentence 27:

~~~~text
L'octroi de la contribution visée à l'article 1er est régi par les règles relatives aux marchés publics et est effectué selon une procédure négociée conformément à l'article 91, paragraphe 1, point d), du règlement (CE, Euratom) no 1605/2002 du Conseil.
~~~~

#### Link 24: paired

**Generated Translation**

Sentence 19:

~~~~text
La contribution financière visée à l’article 1 est financée sur la ligne budgétaire 17 04 02 01 du budget des Communautés européennes pour 2008.
~~~~

**Real Reference Target**

Sentence 28:

~~~~text
La participation financière prévue à l'article 1er est financée par la ligne budgétaire 17 04 02 01 du budget des Communautés européennes pour 2008.
~~~~

#### Link 25: paired

**Generated Translation**

Sentence 20:

~~~~text
Fait à Bruxelles, le 18 août 2008.
~~~~

**Real Reference Target**

Sentence 29:

~~~~text
Fait à Bruxelles, le 18 août 2008.
~~~~


## generated-06: en-de

Model: `gpt-5.4-mini`; source ID: `within-document:eurolex:en-de:32009R0280`.
Saved report: `reports/eurolex-source-pairs-10-gpt-5.4-mini.jsonl`, line 31.
Input SHA-256: `e923548da7075f86762f0a9315afdf7a26ef61d3e69f53aa124fb65037eeace8`.

### Original Source (Context Only, Not An Aligned Side)

~~~~text
COMMISSION REGULATION (EC) No 280/2009 of 6 April 2009 amending Annexes I, II, III and IV to Council Regulation (EC) No 44/2001 on jurisdiction and the recognition and enforcement of judgments in civil and commercial matters THE COMMISSION OF THE EUROPEAN COMMUNITIES, Having regard to the Treaty establishing the European Community, Having regard to Council Regulation (EC) No 44/2001 of 22 December 2000 on jurisdiction and the recognition and enforcement of judgments in civil and commercial matters (1), and in particular Article 74 thereof, Whereas: (1) Annex I to Regulation (EC) No 44/2001 lists the rules of national jurisdiction referred to in Articles 3(2) and 4(2) of the Regulation. Annex II contains the lists of courts or competent authorities that have jurisdiction in the Member States to deal with applications for a declaration of enforceability. Annex III lists the courts with which appeals may be lodged against decisions on a declaration of enforceability, and Annex IV enumerates the final appeal procedures against such decisions. (2) Annexes I, II, III and IV to Regulation (EC) No 44/2001 were amended on several occasions, lastly by Council Regulation (EC) No 1791/2006 (2) so as to include the rules of national jurisdiction, the lists of courts or competent authorities and the redress procedures of Bulgaria and Romania. (3) Member States have notified the Commission of additional amendments to the lists set out in Annexes I, II, III and IV. It therefore appears appropriate to publish consolidated versions of the lists contained in these annexes. (4) Denmark, in accordance with Article 3 of the Agreement between the European Community and the Kingdom of Denmark on jurisdiction and the recognition and enforcement of judgments in civil and commercial matters (3), should not take part in the adoption of amendments to the Brussels I Regulation and no such amendments should be binding upon or applicable in Denmark. (5) Regulation (EC) No 44/2001 should therefore be amended accordingly, HAS ADOPTED THIS REGULATION: Article 1 Annexes I to IV to Regulation (EC) No 44/2001 are replaced by the corresponding Annexes to this Regulation. Article 2 This Regulation shall enter into force on the day following its publication in the Official Journal of the European Union. This Regulation shall be binding in its entirety and directly applicable in all Member States in accordance with the Treaty establishing the European Community. Done at Brussels, 6 April 2009.
~~~~

### spacy_default

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
VERORDNUNG (EG) Nr.
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
VERORDNUNG (EG) Nr.
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
280/2009 DER KOMMISSION vom 6.
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
280/2009 DER KOMMISSION vom 6.
~~~~

#### Link 3: paired

**Generated Translation**

Sentence 3:

~~~~text
April 2009 zur Änderung der Anhänge I, II, III und IV der Verordnung (EG) Nr.
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
April 2009 zur Änderung der Anhänge I, II, III und IV der Verordnung (EG) Nr.
~~~~

#### Link 4: paired

**Generated Translation**

Sentence 4:

~~~~text
44/2001 des Rates über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen DIE KOMMISSION DER EUROPÄISCHEN GEMEINSCHAFTEN — gestützt auf den Vertrag zur Gründung der Europäischen Gemeinschaft, gestützt auf die Verordnung (EG) Nr.
~~~~

**Real Reference Target**

Sentence 4:

~~~~text
44/2001 des Rates über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen DIE KOMMISSION DER EUROPÄISCHEN GEMEINSCHAFTEN — gestützt auf den Vertrag zur Gründung der Europäischen Gemeinschaft, gestützt auf die Verordnung (EG) Nr.
~~~~

#### Link 5: paired

**Generated Translation**

Sentence 5:

~~~~text
44/2001 des Rates vom 22.
~~~~

**Real Reference Target**

Sentence 5:

~~~~text
44/2001 des Rates vom 22.
~~~~

#### Link 6: paired

**Generated Translation**

Sentence 6:

~~~~text
Dezember 2000 über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen (1), insbesondere auf Artikel 74, in Erwägung nachstehender Gründe: (1) Anhang I der Verordnung (EG) Nr.
~~~~

**Real Reference Target**

Sentence 6:

~~~~text
Dezember 2000 über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen (1), insbesondere auf Artikel 74, in Erwägung nachstehender Gründe: 1) In Anhang I der Verordnung (EG) Nr.
~~~~

#### Link 7: paired

**Generated Translation**

Sentence 7:

~~~~text
44/2001 enthält die in den Artikeln 3 Absatz 2 und 4 Absatz 2 der Verordnung genannten Vorschriften über die nationale Zuständigkeit.
~~~~

**Real Reference Target**

Sentence 7:

~~~~text
44/2001 sind die in Artikel 3 Absatz 2 und Artikel 4 Absatz 2 der Verordnung genannten innerstaatlichen Zuständigkeitsvorschriften aufgeführt.
~~~~

#### Link 8: paired

**Generated Translation**

Sentence 8:

~~~~text
Anhang II enthält die Listen der Gerichte oder zuständigen Behörden, die in den Mitgliedstaaten für Anträge auf Vollstreckbarerklärung zuständig sind.
~~~~

**Real Reference Target**

Sentence 8:

~~~~text
Anhang II enthält die Listen der Gerichte oder zuständigen Behörden, die in den Mitgliedstaaten für die Bearbeitung von Anträgen auf Vollstreckbarerklärung zuständig sind.
~~~~

#### Link 9: paired

**Generated Translation**

Sentence 9:

~~~~text
Anhang III enthält die Gerichte, bei denen gegen Entscheidungen über eine Vollstreckbarerklärung Rechtsmittel eingelegt werden können, und Anhang IV zählt die endgültigen Rechtsbehelfsverfahren gegen solche Entscheidungen auf. (
~~~~

**Real Reference Target**

Sentence 9:

~~~~text
In Anhang III sind die Gerichte aufgeführt, bei denen Rechtsmittel gegen Entscheidungen über die Vollstreckbarerklärung eingelegt werden können, und in Anhang IV sind die abschließenden Beschwerdeverfahren gegen solche Entscheidungen aufgeführt. (
~~~~

#### Link 10: paired

**Generated Translation**

Sentence 10:

~~~~text
2) Die Anhänge I, II, III und IV der Verordnung (EG) Nr.
~~~~

**Real Reference Target**

Sentence 10:

~~~~text
2 ).
~~~~

Sentence 11:

~~~~text
Die Anhänge I, II, III und IV der Verordnung (EG) Nr.
~~~~

#### Link 11: paired

**Generated Translation**

Sentence 11:

~~~~text
44/2001 wurden mehrfach geändert, zuletzt durch die Verordnung (EG) Nr.
~~~~

**Real Reference Target**

Sentence 12:

~~~~text
44/2001 wurden mehrfach geändert, zuletzt durch die Verordnung (EG) Nr.
~~~~

#### Link 12: paired

**Generated Translation**

Sentence 12:

~~~~text
1791/2006 des Rates (2), um die Vorschriften über die nationale Zuständigkeit, die Listen der Gerichte oder zuständigen Behörden sowie die Rechtsbehelfsverfahren Bulgariens und Rumäniens aufzunehmen. (
~~~~

**Real Reference Target**

Sentence 13:

~~~~text
1791/2006 des Rates (2), um die nationalen Zuständigkeitsregeln, die Listen der Gerichte oder zuständigen Behörden und die Rechtsbehelfsverfahren Bulgariens und Rumäniens aufzunehmen.
~~~~

#### Link 13: paired

**Generated Translation**

Sentence 13:

~~~~text
3) Die Mitgliedstaaten haben der Kommission weitere Änderungen der in den Anhängen I, II, III und IV aufgeführten Listen mitgeteilt.
~~~~

**Real Reference Target**

Sentence 14:

~~~~text
3) Die Mitgliedstaaten haben der Kommission zusätzliche Änderungen der Listen in den Anhängen I, II, III und IV mitgeteilt.
~~~~

#### Link 14: paired

**Generated Translation**

Sentence 14:

~~~~text
Es erscheint daher zweckmäßig, konsolidierte Fassungen der in diesen Anhängen enthaltenen Listen zu veröffentlichen. (
~~~~

**Real Reference Target**

Sentence 15:

~~~~text
Daher erscheint es angebracht, konsolidierte Fassungen der in diesen Anhängen enthaltenen Listen zu veröffentlichen.
~~~~

#### Link 15: paired

**Generated Translation**

Sentence 15:

~~~~text
4) Dänemark sollte gemäß Artikel 3 des Abkommens zwischen der Europäischen Gemeinschaft und dem Königreich Dänemark über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen (3) nicht an der Annahme von Änderungen der Brüssel-I-Verordnung teilnehmen; solche Änderungen sollten in Dänemark weder verbindlich noch anwendbar sein. (
~~~~

**Real Reference Target**

Sentence 16:

~~~~text
4) Dänemark sollte sich gemäß Artikel 3 des Abkommens zwischen der Europäischen Gemeinschaft und dem Königreich Dänemark über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen (3) nicht an der Annahme von Änderungen der Brüssel-I-Verordnung beteiligen, und diese Änderungen sollten in Dänemark nicht bindend oder anwendbar sein.
~~~~

#### Link 16: paired

**Generated Translation**

Sentence 16:

~~~~text
5) Die Verordnung (EG) Nr.
~~~~

**Real Reference Target**

Sentence 17:

~~~~text
5).
~~~~

Sentence 18:

~~~~text
Die Verordnung (EG) Nr.
~~~~

#### Link 17: paired

**Generated Translation**

Sentence 17:

~~~~text
44/2001 sollte daher entsprechend geändert werden.
~~~~

**Real Reference Target**

Sentence 19:

~~~~text
44/2001 sollte daher entsprechend geändert werden — HAT FOLGENDE VERORDNUNG ERLASSEN: Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat.
~~~~

#### Link 18: paired

**Generated Translation**

Sentence 18:

~~~~text
HAT FOLGENDE VERORDNUNG ERLASSEN: Artikel 1 Die Anhänge I bis IV der Verordnung (EG) Nr.
~~~~

**Real Reference Target**

Sentence 20:

~~~~text
Die Anhänge I bis IV der Verordnung (EG) Nr.
~~~~

#### Link 19: paired

**Generated Translation**

Sentence 19:

~~~~text
44/2001 werden durch die entsprechenden Anhänge dieser Verordnung ersetzt.
~~~~

**Real Reference Target**

Sentence 21:

~~~~text
44/2001 werden durch die entsprechenden Anhänge der vorliegenden Verordnung ersetzt.
~~~~

#### Link 20: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 22:

~~~~text
Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat.
~~~~

#### Link 21: paired

**Generated Translation**

Sentence 20:

~~~~text
Artikel 2 Diese Verordnung tritt am Tag nach ihrer Veröffentlichung im Amtsblatt der Europäischen Union in Kraft.
~~~~

**Real Reference Target**

Sentence 23:

~~~~text
Diese Verordnung tritt am Tag nach ihrer Veröffentlichung im Amtsblatt der Europäischen Union in Kraft.
~~~~

#### Link 22: paired

**Generated Translation**

Sentence 21:

~~~~text
Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat gemäß dem Vertrag zur Gründung der Europäischen Gemeinschaft.
~~~~

**Real Reference Target**

Sentence 24:

~~~~text
Diese Verordnung ist in allen ihren Teilen verbindlich und gilt gemäß dem Vertrag zur Gründung der Europäischen Gemeinschaft unmittelbar in jedem Mitgliedstaat.
~~~~

#### Link 23: paired

**Generated Translation**

Sentence 22:

~~~~text
Geschehen zu Brüssel am 6.
~~~~

**Real Reference Target**

Sentence 25:

~~~~text
Geschehen zu Brüssel am 6.
~~~~

#### Link 24: paired

**Generated Translation**

Sentence 23:

~~~~text
April 2009.
~~~~

**Real Reference Target**

Sentence 26:

~~~~text
April 2009.
~~~~

### stanza_expanded_cap

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
VERORDNUNG (EG) Nr. 280/2009 DER KOMMISSION vom 6.
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
VERORDNUNG (EG) Nr. 280/2009 DER KOMMISSION vom 6.
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
April 2009 zur Änderung der Anhänge I, II, III und IV der Verordnung (EG) Nr. 44/2001 des Rates über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen DIE KOMMISSION DER EUROPÄISCHEN GEMEINSCHAFTEN — gestützt auf den Vertrag zur Gründung der Europäischen Gemeinschaft, gestützt auf die Verordnung (EG) Nr. 44/2001 des Rates vom 22.
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
April 2009 zur Änderung der Anhänge I, II, III und IV der Verordnung (EG) Nr. 44/2001 des Rates über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen DIE KOMMISSION DER EUROPÄISCHEN GEMEINSCHAFTEN — gestützt auf den Vertrag zur Gründung der Europäischen Gemeinschaft, gestützt auf die Verordnung (EG) Nr. 44/2001 des Rates vom 22.
~~~~

#### Link 3: paired

**Generated Translation**

Sentence 3:

~~~~text
Dezember 2000 über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen (1), insbesondere auf Artikel 74, in Erwägung nachstehender Gründe: (1) Anhang I der Verordnung (EG) Nr. 44/2001 enthält die in den Artikeln 3 Absatz 2 und 4 Absatz 2 der Verordnung genannten Vorschriften über die nationale Zuständigkeit.
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
Dezember 2000 über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen (1), insbesondere auf Artikel 74, in Erwägung nachstehender Gründe: 1) In Anhang I der Verordnung (EG) Nr. 44/2001 sind die in Artikel 3 Absatz 2 und Artikel 4 Absatz 2 der Verordnung genannten innerstaatlichen Zuständigkeitsvorschriften aufgeführt.
~~~~

#### Link 4: paired

**Generated Translation**

Sentence 4:

~~~~text
Anhang II enthält die Listen der Gerichte oder zuständigen Behörden, die in den Mitgliedstaaten für Anträge auf Vollstreckbarerklärung zuständig sind.
~~~~

**Real Reference Target**

Sentence 4:

~~~~text
Anhang II enthält die Listen der Gerichte oder zuständigen Behörden, die in den Mitgliedstaaten für die Bearbeitung von Anträgen auf Vollstreckbarerklärung zuständig sind.
~~~~

#### Link 5: paired

**Generated Translation**

Sentence 5:

~~~~text
Anhang III enthält die Gerichte, bei denen gegen Entscheidungen über eine Vollstreckbarerklärung Rechtsmittel eingelegt werden können, und Anhang IV zählt die endgültigen Rechtsbehelfsverfahren gegen solche Entscheidungen auf.
~~~~

**Real Reference Target**

Sentence 5:

~~~~text
In Anhang III sind die Gerichte aufgeführt, bei denen Rechtsmittel gegen Entscheidungen über die Vollstreckbarerklärung eingelegt werden können, und in Anhang IV sind die abschließenden Beschwerdeverfahren gegen solche Entscheidungen aufgeführt.
~~~~

#### Link 6: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 6:

~~~~text
( 2 ).
~~~~

#### Link 7: paired

**Generated Translation**

Sentence 6:

~~~~text
(2) Die Anhänge I, II, III und IV der Verordnung (EG) Nr. 44/2001 wurden mehrfach geändert, zuletzt durch die Verordnung (EG) Nr. 1791/2006 des Rates (2), um die Vorschriften über die nationale Zuständigkeit, die Listen der Gerichte oder zuständigen Behörden sowie die Rechtsbehelfsverfahren Bulgariens und Rumäniens aufzunehmen.
~~~~

**Real Reference Target**

Sentence 7:

~~~~text
Die Anhänge I, II, III und IV der Verordnung (EG) Nr. 44/2001 wurden mehrfach geändert, zuletzt durch die Verordnung (EG) Nr. 1791/2006 des Rates (2), um die nationalen Zuständigkeitsregeln, die Listen der Gerichte oder zuständigen Behörden und die Rechtsbehelfsverfahren Bulgariens und Rumäniens aufzunehmen.
~~~~

#### Link 8: paired

**Generated Translation**

Sentence 7:

~~~~text
(3) Die Mitgliedstaaten haben der Kommission weitere Änderungen der in den Anhängen I, II, III und IV aufgeführten Listen mitgeteilt.
~~~~

**Real Reference Target**

Sentence 8:

~~~~text
3) Die Mitgliedstaaten haben der Kommission zusätzliche Änderungen der Listen in den Anhängen I, II, III und IV mitgeteilt.
~~~~

#### Link 9: paired

**Generated Translation**

Sentence 8:

~~~~text
Es erscheint daher zweckmäßig, konsolidierte Fassungen der in diesen Anhängen enthaltenen Listen zu veröffentlichen.
~~~~

**Real Reference Target**

Sentence 9:

~~~~text
Daher erscheint es angebracht, konsolidierte Fassungen der in diesen Anhängen enthaltenen Listen zu veröffentlichen.
~~~~

#### Link 10: paired

**Generated Translation**

Sentence 9:

~~~~text
(4) Dänemark sollte gemäß Artikel 3 des Abkommens zwischen der Europäischen Gemeinschaft und dem Königreich Dänemark über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen (3) nicht an der Annahme von Änderungen der Brüssel-I-Verordnung teilnehmen;
~~~~

Sentence 10:

~~~~text
solche Änderungen sollten in Dänemark weder verbindlich noch anwendbar sein.
~~~~

**Real Reference Target**

Sentence 10:

~~~~text
4) Dänemark sollte sich gemäß Artikel 3 des Abkommens zwischen der Europäischen Gemeinschaft und dem Königreich Dänemark über die gerichtliche Zuständigkeit und die Anerkennung und Vollstreckung von Entscheidungen in Zivil- und Handelssachen (3) nicht an der Annahme von Änderungen der Brüssel-I-Verordnung beteiligen, und diese Änderungen sollten in Dänemark nicht bindend oder anwendbar sein.
~~~~

#### Link 11: paired

**Generated Translation**

Sentence 11:

~~~~text
(5) Die Verordnung (EG) Nr. 44/2001 sollte daher entsprechend geändert werden.
~~~~

**Real Reference Target**

Sentence 11:

~~~~text
5).
~~~~

Sentence 12:

~~~~text
Die Verordnung (EG) Nr. 44/2001 sollte daher entsprechend geändert werden —
~~~~

#### Link 12: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 13:

~~~~text
HAT FOLGENDE VERORDNUNG ERLASSEN:
~~~~

#### Link 13: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 14:

~~~~text
Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat.
~~~~

#### Link 14: paired

**Generated Translation**

Sentence 12:

~~~~text
HAT FOLGENDE VERORDNUNG ERLASSEN: Artikel 1 Die Anhänge I bis IV der Verordnung (EG) Nr. 44/2001 werden durch die entsprechenden Anhänge dieser Verordnung ersetzt.
~~~~

**Real Reference Target**

Sentence 15:

~~~~text
Die Anhänge I bis IV der Verordnung (EG) Nr. 44/2001 werden durch die entsprechenden Anhänge der vorliegenden Verordnung ersetzt.
~~~~

#### Link 15: unmatched

**Generated Translation**

(No aligned span.)

**Real Reference Target**

Sentence 16:

~~~~text
Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat.
~~~~

#### Link 16: paired

**Generated Translation**

Sentence 13:

~~~~text
Artikel 2 Diese Verordnung tritt am Tag nach ihrer Veröffentlichung im Amtsblatt der Europäischen Union in Kraft.
~~~~

**Real Reference Target**

Sentence 17:

~~~~text
Diese Verordnung tritt am Tag nach ihrer Veröffentlichung im Amtsblatt der Europäischen Union in Kraft.
~~~~

#### Link 17: paired

**Generated Translation**

Sentence 14:

~~~~text
Diese Verordnung ist in allen ihren Teilen verbindlich und gilt unmittelbar in jedem Mitgliedstaat gemäß dem Vertrag zur Gründung der Europäischen Gemeinschaft.
~~~~

**Real Reference Target**

Sentence 18:

~~~~text
Diese Verordnung ist in allen ihren Teilen verbindlich und gilt gemäß dem Vertrag zur Gründung der Europäischen Gemeinschaft unmittelbar in jedem Mitgliedstaat.
~~~~

#### Link 18: paired

**Generated Translation**

Sentence 15:

~~~~text
Geschehen zu Brüssel am 6. April 2009.
~~~~

**Real Reference Target**

Sentence 19:

~~~~text
Geschehen zu Brüssel am 6. April 2009.
~~~~


## generated-07: en-zh

Model: `gpt-5.4-mini`; source ID: `within-document:abstract:en-zh:CN-1003004-B`.
Saved report: `reports/google-patents-source-pairs-10-gpt-5.4-mini.jsonl`, line 51.
Input SHA-256: `a6f197dc634eba0e26a765d8c4d3e14f575b5f8d42519334649a0f916c38f2fd`.

### Original Source (Context Only, Not An Aligned Side)

~~~~text
A group of jet holes are arranged around the outer wall (3) of the spraying rotating wheel, and a wear-resistant ceramic lining (7) in each hole is assembled through a replaceable steel lining tile (8). The steel lining tile (8) and/or the bush (7) slightly extend into the annular chamber of the spraying rotating wheel, and the lining tile (8) is sealed by abutting against the outer wall (3) through a sealing ring (11). The inner surfaces of the respective sleeves (7) facing the respective outer wall (3) are provided with a lining tile having shallow recesses (13) extending to each side of the inner surface of the outer wall. So that the steel lining tile (8) can be elastically deformed without transmitting excessive stress to the lining (7).
~~~~

### spacy_default

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
在喷射旋转轮的外壁（3）周围布置有一组喷孔，每个孔内的耐磨陶瓷衬套（7）通过可更换的钢衬瓦（8）装配。钢衬瓦（8）和/或衬套（7）略微伸入喷射旋转轮的环形腔室中，且衬瓦（8）通过借助密封圈（11）与外壁（3）相抵接而实现密封。各衬套（7）朝向各自外壁（3）的内表面设有衬瓦，其具有向外壁内表面两侧延伸的浅凹槽（13）。从而钢衬瓦（8）能够发生弹性变形，而不会将过大的应力传递给衬套（7）。
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
该喷雾转轮的外璧（３）的四周配置有一组喷射孔，孔内的耐磨陶瓷衬套（７）通过可更换的钢衬瓦（８）配装。钢衬瓦（８）和／或衬套（７）略微伸入喷雾转轮的环形室内，衬瓦（８）用密封环（１１）贴靠在外壁（３）密封。在对着具有浅凹槽（１３）的相配衬套（７）的内表面均配置有衬瓦，浅凹槽伸到外壁（３）内表面的每一侧。从而钢衬瓦（８）可呈弹性变形又不使过大的应力传到衬套（７）。
~~~~

### stanza_expanded_cap

#### Link 1: paired

**Generated Translation**

Sentence 1:

~~~~text
在喷射旋转轮的外壁（3）周围布置有一组喷孔，每个孔内的耐磨陶瓷衬套（7）通过可更换的钢衬瓦（8）装配。
~~~~

**Real Reference Target**

Sentence 1:

~~~~text
该喷雾转轮的外璧（３）的四周配置有一组喷射孔，孔内的耐磨陶瓷衬套（７）通过可更换的钢衬瓦（８）配装。
~~~~

#### Link 2: paired

**Generated Translation**

Sentence 2:

~~~~text
钢衬瓦（8）和/或衬套（7）略微伸入喷射旋转轮的环形腔室中，且衬瓦（8）通过借助密封圈（11）与外壁（3）相抵接而实现密封。
~~~~

**Real Reference Target**

Sentence 2:

~~~~text
钢衬瓦（８）和／或衬套（７）略微伸入喷雾转轮的环形室内，衬瓦（８）用密封环（１１）贴靠在外壁（３）密封。
~~~~

#### Link 3: paired

**Generated Translation**

Sentence 3:

~~~~text
各衬套（7）朝向各自外壁（3）的内表面设有衬瓦，其具有向外壁内表面两侧延伸的浅凹槽（13）。
~~~~

**Real Reference Target**

Sentence 3:

~~~~text
在对着具有浅凹槽（１３）的相配衬套（７）的内表面均配置有衬瓦，浅凹槽伸到外壁（３）内表面的每一侧。
~~~~

#### Link 4: paired

**Generated Translation**

Sentence 4:

~~~~text
从而钢衬瓦（8）能够发生弹性变形，而不会将过大的应力传递给衬套（7）。
~~~~

**Real Reference Target**

Sentence 4:

~~~~text
从而钢衬瓦（８）可呈弹性变形又不使过大的应力传到衬套（７）。
~~~~
