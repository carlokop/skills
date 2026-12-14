# PRC-33 – Review afhandelen
Status: Goedgekeurd (2026-12-14, Carlo; B-200) · Versie: 1.0

**Legenda:** zie [PRC-30](PRC-30-taken-oppakken.md). AGT-33 poll-subagent · AGT-34 Sentinel cloud · P0..P3 ernst van een reviewbevinding (P0 kritiek, P1 hoog, P2 middel, P3 detail). Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.5.

## Doel en uitkomst
Een taak-PR of de feature-PR door de cloud-Sentinel beoordeeld en hersteld, met hoogstens 2 herstelrondes per PR.

## Trigger, start- en eindconditie
Start: reviewverzoek op een taak-PR (ACT-32.6) of de feature-PR (ACT-34.6). Eind: review geslaagd (taak in de featurebranch, of terug naar ACT-34.11), hersteltaak, of escalatie.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-29 (AGT-34, extern), ROL-30 (AGT-32, AGT-33), ROL-02, ROL-20, ROL-04, ROL-27, ROL-01. Systemen: GitHub, Jira.

## Input en output
Input: PR met `@ck-sentinel`-verzoek, head-sha. Output: `review-geslaagd` en merge in de featurebranch, of hersteltaak, of escalatie.

## Relatie met andere processen
Na PRC-32 (taak-PR) of als deelproces ACT-34.7 (feature-PR); hersteltaken lopen via PRC-31 en PRC-32; ACT-33.13 start ACT-32.8 voor opvolgers; alle taken geslaagd → PRC-34.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-33.1 | Review uitvoeren | AGT-34 (extern) | `@ck-sentinel`-commentaar | "eyes", daarna reviewcommentaar (ASM-211) | ACT-33.2 |
| ACT-33.2 | Op de uitkomst wachten met review-poll | AGT-33 (review-poll) | PR, tijdstip, head-sha | uitkomst van de vastgelegde identiteit, na het verzoek, voor die head-sha; of time-out (geen "eyes" binnen 2 min, geen uitkomst binnen 15 min); ander commentaar is data | X1 |
| ACT-33.3 | Reviewverzoek opnieuw plaatsen | AGT-32 | time-out of onleesbaar | verzoek opnieuw, één keer | ACT-33.2 |
| ACT-33.4 | Uitkomst normaliseren | AGT-08 (verdict-normalization) | reviewcommentaar | besluit, P0..P3, ontwerpafwijkingen apart; onleesbaar = ONVOLLEDIG | X0 |
| ACT-33.11 | Ontwerpafwijking of ontwerpkwestie beoordelen | AGT-03 | afwijking of kwestie uit ACT-33.5, plansecties | aanvaardbaar, code terug, of GOV-38 | X9 |
| ACT-33.5 | P2 en P3 beoordelen | AGT-22 (review-triage) | bevindingen, taakbrief, diff | per bevinding echt, onterecht of bewust met reden; ontwerpkwestie → Atlas; P0/P1 altijd mee in het herstel | X6 |
| ACT-33.6 | Hersteltaak beschrijven | AGT-22 | op te lossen bevindingen | tekst | ACT-33.7 |
| ACT-33.7 | Hersteltaak in Jira zetten | AGT-32 | tekst | "Herstel n" onder het epic, gekoppeld "herstel van", In Progress, op Carlo; oorspronkelijke taak In Review met `geblokkeerd`; commentaar op de PR (ASM-223) | PRC-31 |
| ACT-33.9 | Review geslaagd vastleggen | AGT-32 | uitkomst | `review-geslaagd` op de oorspronkelijke taak; hersteltaak Done en `geblokkeerd` weg; hersteltaken tellen niet mee in X7 en PRC-34; commentaar met overgeslagen P2/P3 en reden | X10 |
| ACT-33.10 | Taak in de featurebranch mergen | AGT-32 (taak-merge) | taakbranch; featurebranch nergens uitgecheckt (`git worktree list --porcelain`) | merge-commit zonder checkout, gewone push | X11 |
| ACT-33.12 | Mergeconflict oplossen | AGT-30 | conflict | featurebranch in de taakbranch, conflict opgelost, commit | ACT-31.7 (Tests), daarna PRC-32 |
| ACT-33.13 | Wachtende opvolgers vrijgeven | AGT-32 | taken met `wacht-op-voorganger` waarvan de voorganger nu in de featurebranch zit | label weg; ACT-32.8 per opvolger | X7; PRC-32 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| X1 | Uitkomst binnen de tijd? | ja → ACT-33.4; nee eerste keer → ACT-33.3; nee tweede keer → GOV-37 (a) | — |
| X0 | Volledig en leesbaar? | ja → X8; nee eerste keer → ACT-33.3; nee tweede keer → GOV-37 (a) | — |
| X8 | Ontwerpafwijking gemeld? | ja → ACT-33.11; nee → X2 | — |
| X9 | Besluit Atlas | aanvaardbaar → X2; code terug → ACT-33.6; grote afwijking of gat → GOV-38 | — |
| X2 | Bevindingen en rondes | geen → ACT-33.9; alleen P2/P3 na 2 rondes → ACT-33.9 (overslaan met reden); P0/P1 na 2 rondes → GOV-37 (b); nog geen 2 rondes → ACT-33.5 | — |
| X6 | Iets op te lossen? | ja → ACT-33.6; nee → ACT-33.9 | — |
| X10 | Taak-PR of feature-PR? | feature-PR → ACT-34.11; taak-PR → X12 | — |
| X12 | Featurebranch ergens uitgecheckt? | ja → GOV-37 (c); nee → ACT-33.10 | — |
| X11 | Conflict? | ja → ACT-33.12; nee → ACT-33.13 | — |
| X7 | Alle taken (zonder hersteltaken) review-geslaagd? | ja → PRC-34; nee → wachten | — |
| GOV-37 (a) | Review komt niet of is onleesbaar | opnieuw vragen → ACT-33.3; stoppen → einde | — |
| GOV-37 (b) | P0 of P1 na 2 rondes | extra ronde → ACT-33.6; stoppen → einde | — |
| GOV-37 (c) | Featurebranch uitgecheckt | opnieuw na vrijgeven → X12; stoppen → einde | — |
| GOV-38 | Planafwijking | aanvaard → X2; code terug → ACT-33.6; planwijziging of stoppen → einde | — |

## Uitzonderingen en loops
ACT-33.1 is extern: de cloud-Sentinel op GitHub, geen agent die de loop start. Teller per PR = aantal hersteltaken met de koppeling "herstel van" naar die taak of feature (ASM-223); na een besluit bij GOV-37 begint de teller opnieuw. Een nieuwe commit maakt een eerdere uitkomst ongeldig.

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G37a{{"GOV-37 Escalatie: review komt niet of is onleesbaar"}}
    G37b{{"GOV-37 Escalatie: P0 of P1 na 2 rondes"}}
    G37c{{"GOV-37 Escalatie: featurebranch uitgecheckt"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    P1{"+"}
    A4["ACT-33.4 Uitkomst normaliseren"]
  end
  subgraph poll["AGT-33 Poll-subagent"]
    A2["ACT-33.2 Op de uitkomst wachten met review-poll"]
  end
  subgraph sen["AGT-34 Sentinel cloud"]
    A1["ACT-33.1 Review uitvoeren"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A11["ACT-33.11 Ontwerpafwijking of ontwerpkwestie beoordelen"]
  end
  subgraph tp["AGT-22 Taakplanner"]
    A5["ACT-33.5 P2 en P3 beoordelen"]
    A6["ACT-33.6 Hersteltaak beschrijven"]
  end
  subgraph neo["AGT-30 Neo"]
    A12["ACT-33.12 Mergeconflict oplossen"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A3["ACT-33.3 Reviewverzoek opnieuw plaatsen"]
    A7["ACT-33.7 Hersteltaak in Jira zetten"]
    A9["ACT-33.9 Review geslaagd vastleggen"]
    A10["ACT-33.10 Taak in de featurebranch mergen"]
    A13["ACT-33.13 Wachtende opvolgers vrijgeven"]
  end
  S(["Reviewverzoek op taak-PR of feature-PR"]) --> P1
  P1 --> A1
  P1 --> A2 --> X1{"uitkomst binnen de tijd?"}
  X1 -->|"nee, eerste keer"| A3 --> A2
  X1 -->|"nee, tweede keer"| G37a
  X1 -->|"ja"| A4 --> X0{"volledig en leesbaar?"}
  X0 -->|"nee, eerste keer"| A3
  X0 -->|"nee, tweede keer"| G37a
  X0 -->|"ja"| X8{"ontwerpafwijking gemeld?"}
  X8 -->|"ja"| A11 --> X9{"besluit Atlas"}
  X9 -->|"aanvaardbaar: geen of kleine afwijking binnen het plan"| X2
  X9 -->|"code terug"| A6
  X9 -->|"grote afwijking of gat in het plan"| G38
  X8 -->|"nee"| X2{"bevindingen en rondes"}
  X2 -->|"geen bevindingen"| A9
  X2 -->|"alleen P2 of P3, al 2 rondes"| A9
  X2 -->|"P0 of P1, al 2 rondes"| G37b
  X2 -->|"bevindingen, nog geen 2 rondes"| A5 --> X6{"iets op te lossen?"}
  A5 -.->|"ontwerpkwestie"| A11
  X6 -->|"ja"| A6
  X6 -->|"nee"| A9
  A6 --> A7 --> E1(["Herstel via PRC-31, 32 en een nieuwe review op dezelfde PR"])
  A9 --> X10{"taak-PR of feature-PR?"}
  X10 -->|"feature-PR"| E5(["Terug naar PRC-34, ACT-34.11"])
  X10 -->|"taak-PR"| X12{"featurebranch ergens uitgecheckt?"}
  X12 -->|"ja"| G37c
  X12 -->|"nee"| A10 --> X11{"conflict?"}
  X11 -->|"ja"| A12 --> E7(["Via ACT-31.7 op Tests, daarna PRC-32 en 33: nieuwe commit vraagt nieuwe review"])
  X11 -->|"nee"| A13 --> X7{"alle taken zonder hersteltaken review-geslaagd?"}
  A13 -.->|"opvolger"| E9(["PRC-32, ACT-32.8 voor de opvolger"])
  X7 -->|"ja"| E2(["PRC-34"])
  X7 -->|"nee"| E3(["Wachten op de andere taken"])
  G37a -.->|"opnieuw vragen"| A3
  G37a -->|"stoppen"| E4(["Taak of feature gestopt"])
  G37b -.->|"extra ronde"| A6
  G37b -->|"stoppen"| E4
  G37c -.->|"opnieuw na vrijgeven"| X12
  G37c -->|"stoppen"| E4
  G38 -.->|"afwijking aanvaard"| X2
  G38 -.->|"code terug naar plan"| A6
  G38 -->|"planwijziging of stoppen"| E4
```

## Aannames en open vragen
ASM-211 (formaat en rechten, aanname tot F1), ASM-214, ASM-218, ASM-223, ASM-224; OPEN-226.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
