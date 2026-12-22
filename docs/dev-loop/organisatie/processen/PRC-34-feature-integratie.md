# PRC-34 – Feature-integratie en securityreview tot Klaar voor merge
Status: **Vervallen (CHG-219, akkoord 2026-12-21, B-210): vervangen door [PRC-39](PRC-39-slice-build.md).** Was Goedgekeurd (2026-12-15, Carlo; B-200, B-201, B-203, B-204) · Versie: 1.3

**Legenda:** zie [PRC-30](PRC-30-taken-oppakken.md). Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.6; [voorstel-chg-211.md](../voorstel-chg-211.md) v0.3.

## Doel en uitkomst
Een geteste, getoetste en op security gereviewde feature-PR met groene CI bij Carlo; na zijn merge Done.

## Trigger, start- en eindconditie
Start: alle taken van de feature `review-geslaagd` (hersteltaken tellen niet mee). Eind: merge door Carlo en Done (ACT-34.9), of escalatie.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-30, ROL-28, ROL-04, ROL-27, ROL-22, ROL-23, ROL-01. Systemen: git, GitHub en CI, Jira.

## Input en output
Input: featurebranch met alle taken. Output: feature-PR naar main met Feature Brief, securityreview geslaagd, CI groen, taken op Klaar voor merge; na merge Done.

## Relatie met andere processen
Na PRC-33; ACT-34.7 is deelproces PRC-33; hersteltaken via PRC-31..33; na merge PRC-30 (volgende feature) en PRC-29 (release, buiten de loop).

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-34.1 | Featurebranch controleren | AGT-32 | taken met `review-geslaagd` | alle taken in de featurebranch | ACT-34.10 |
| ACT-34.10 | Main in de featurebranch mergen | AGT-32 (`git merge --no-ff` in de uitgecheckte featurebranch) | main | merge-commit, gepusht | X1 |
| ACT-34.2 | Mergeconflict oplossen | bouwer van de taak waarvan de code in het conflict zit (AGT-30 of AGT-21; bij een taak van Neo-licht AGT-30) | conflict met main; AGT-32 brak de merge af | de bouwer herhaalt de merge van `origin/<main>` op de featurebranch, lost op en commit; AGT-32 pusht | ACT-34.3 |
| ACT-34.3 | Feature testen en design-drift draaien | AGT-31 | featurebranch (alleen hier uitgecheckt), criteria van alle taken | featuretest met bewijs; design-drift voor Atlas; commentaar op het epic | X2 |
| ACT-34.4 | Hersteltaak in Jira zetten | AGT-32 | bevinding (test, Atlas, CI, conflict met main, Carlo) | "Herstel feature n" onder het epic, koppeltype `Herstel` naar het epic (C3), eigen branch van de featurebranch, PR naar de featurebranch (ASM-223); eerste commentaar `Bron: <…>`; geen tweede voor dezelfde bron zolang er één open is | X5 |
| ACT-34.5 | Feature aan het plan toetsen | AGT-03 | featurediff, design-drift van Trace, plansecties uit de basis | aanvaardbaar, code terug, of GOV-38 | X3 |
| ACT-34.6 | Feature-PR openen | AGT-32 | geslaagde feature | push, PR naar main met Feature Brief | ACT-34.7 |
| ACT-34.7 | Securityreview afhandelen | AGT-08, deelproces PRC-33 met type security (verzoek via X15 en ACT-33.15) | feature-PR | geslaagd, bewust overgeslagen (GOV-37 d) of hersteltaak | ACT-34.11 |
| ACT-34.11 | CI van het project lezen | AGT-32 | feature-PR | groen of rood (G-11, ASM-222) | X6 |
| ACT-34.8 | Klaar voor merge zetten en Carlo melden | AGT-32 (Jira-commentaar), AGT-08 (bericht in de sessie) | groene CI | taken op Klaar voor merge; vaste tekst met PR-link als commentaar op het epic en als bericht in de sessie | GOV-42 |
| ACT-34.9 | Done zetten en opruimen | AGT-32 | merge door Carlo | taken en epic Done; branches weg; worktree opgeruimd (PRC-35) | PRC-30 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| X1 | Conflict? | ja → ACT-34.2; nee → ACT-34.3 | — |
| X2 | Featuretest geslaagd? | ja → ACT-34.5; nee → ACT-34.4 | — |
| X3 | Uitkomst Atlas | aanvaardbaar → ACT-34.6; code terug → ACT-34.4; grote afwijking of gat → GOV-38 | — |
| X6 | CI groen? | ja → ACT-34.8; nee → ACT-34.4 | — |
| X5 | 3 keer gezakt (hersteltaken uit featuretest, Atlas, CI, conflict met main en Carlo samen, geteld uit `Bron:`)? | nee → hersteltaak via PRC-31..33, daarna ACT-34.1; ja → GOV-37 | — |
| GOV-42 | Feature-PR mergen | gemerged → ACT-34.9 | wijzigingen → ACT-34.4 |
| GOV-37 | Escalatie | extra ronde → hersteltaak (teller opnieuw); stoppen → einde | — |
| GOV-38 | Planafwijking | aanvaard → ACT-34.6; code terug → ACT-34.4; planwijziging of stoppen → einde | — |

## Uitzonderingen en loops
Gaat main verder terwijl de PR wacht: bij elke run van PRC-30 kijkt AGT-32 of de PR nog te mergen is (ACT-30.5); een conflict wordt een hersteltaak via ACT-34.4. Een feature boven 4000 gewijzigde regels is te groot voor de securityreview: GOV-37 (d) in PRC-33, met de keuzes opsplitsen, eenmalige override of doorgaan zonder deze review. Na het akkoord bij GOV-38 volgt buiten de loop een wijzigingsverzoek van Atlas voor het plan. Hersteltaken uit de securityreview van de feature-PR tellen apart (hoogstens 2, PRC-33 X2). Een open "Herstel feature n" gaat bij de volgende run vóór het wachten op de merge (ACT-30.5).

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G42{{"GOV-42 Feature-PR beoordelen en mergen"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
    G37{{"GOV-37 Escalatie beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    C1["ACT-34.7 Securityreview afhandelen (PRC-33, type security)"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A1["ACT-34.1 Featurebranch controleren"]
    A10["ACT-34.10 Main in de featurebranch mergen"]
    A6["ACT-34.6 Feature-PR openen"]
    A11["ACT-34.11 CI van het project lezen"]
    A8["ACT-34.8 Klaar voor merge zetten en Carlo melden"]
    A9["ACT-34.9 Done zetten en opruimen"]
    A4["ACT-34.4 Hersteltaak in Jira zetten"]
  end
  subgraph neo["AGT-30 Neo of AGT-21 Neo-diep (bouwer van de taak)"]
    A2["ACT-34.2 Mergeconflict oplossen"]
  end
  subgraph trace["AGT-31 Trace"]
    A3["ACT-34.3 Feature testen en design-drift draaien"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A5["ACT-34.5 Feature aan het plan toetsen"]
  end
  S(["Alle taken zonder hersteltaken review-geslaagd"]) --> A1 --> A10 --> X1{"conflict?"}
  X1 -->|"ja"| A2 -->|"AGT-32 pusht"| A3
  X1 -->|"nee"| A3 --> X2{"featuretest geslaagd?"}
  X2 -->|"nee"| A4
  X2 -->|"ja"| A5 --> X3{"uitkomst Atlas"}
  X3 -->|"aanvaardbaar: geen of kleine afwijking binnen het plan"| A6
  X3 -->|"code terug"| A4
  X3 -->|"grote afwijking of gat in het plan"| G38
  A6 --> C1
  C1 -->|"geslaagd"| A11 --> X6{"CI groen?"}
  C1 -.->|"herstel nodig, hersteltaak gemaakt in PRC-33"| E1
  X6 -->|"nee"| A4
  X6 -->|"ja"| A8 --> G42
  A4 --> X5{"3 keer gezakt?"}
  X5 -->|"nee"| E1(["PRC-31 tot 33 voor de hersteltaak, daarna opnieuw ACT-34.1"])
  X5 -->|"ja"| G37
  G42 -->|"gemerged"| A9 --> E2(["Feature klaar: PRC-30"])
  G42 -.->|"wijzigingen gevraagd"| A4
  G37 -.->|"extra ronde"| E1
  G37 -->|"stoppen"| E3(["Feature gestopt, plan via Loop 1"])
  G38 -.->|"afwijking aanvaard"| A6
  G38 -.->|"code terug naar plan"| A4
  G38 -->|"planwijziging of stoppen"| E3
```

## Aannames en open vragen
ASM-219 (agent-account, V8 niet geverifieerd), ASM-222, ASM-223; FND-264.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
| 1.1 | 2026-12-14 | ACT-34.6 opent alleen de PR; securityreview via PRC-33 met type security; te grote feature naar GOV-37 (d) (CHG-209, B-201) | Socrates (AGT-02) |
| 1.2 | 2026-12-15 | C3 koppeling naar het epic; telling per bron; de bouwer lost het conflict met main op, daarna push en featuretest (CHG-211, B-203) | Socrates (AGT-02) |
| 1.3 | 2026-12-15 | ACT-34.8 zonder notify: Jira-commentaar en bericht in de sessie (CHG-212, B-204) | Socrates (AGT-02) |
