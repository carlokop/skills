# PRC-32 – Test en toets aan het plan per taak
Status: **Vervallen (CHG-219, akkoord 2026-12-21, B-210): vervangen door [PRC-39](PRC-39-slice-build.md).** Was Goedgekeurd (2026-12-15, Carlo; B-200, B-201, B-203, B-205) · Versie: 1.3

**Legenda:** zie [PRC-30](PRC-30-taken-oppakken.md). AGT-31 Trace. Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.4; [voorstel-chg-211.md](../voorstel-chg-211.md) v0.3.

## Doel en uitkomst
Elke taak getest, aan het plan getoetst en ter review aangeboden.

## Trigger, start- en eindconditie
Start: ACT-31.8, of een opvolger komt vrij (ACT-33.13). Eind: geen taken meer in Tests; terug naar ACT-30.5 (taken weer In Progress naar PRC-31).

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-28, ROL-30, ROL-04, ROL-01. Systemen: Jira, git, GitHub.

## Input en output
Input: taken in Tests. Output: In Review, taak-PR naar de featurebranch, klaar voor de codereview (PRC-33); of terug naar In Progress.

## Relatie met andere processen
Na PRC-31; start PRC-33 per taak; ontvangt opvolgers van ACT-33.13; conflict naar ACT-33.12.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-32.1 | Volgende taak in Tests ophalen | AGT-32 | Jira: Tests, op Carlo, `devloop`, lopende epic | taak, branch uitgecheckt | X1 |
| ACT-32.2 | Tests schrijven, draaien en committen | AGT-31 | taakbrief (criteria), geen redenering van Neo; eerst de rijen van het testplan uit de criteria, zonder de code van Neo te lezen; daarna de actie per rij, na het lezen van de code en de bestaande tests (C6) | testplan; testcommits; per criterium PASS, FAIL, SKIP (alleen met verwijzing naar een bestaande, groene test, C6) of NIET GETEST (telt als gezakt, besluit 12c van 0.7), met bewijs; commentaartekst | X2 |
| ACT-32.3 | Terugzetten naar In Progress met commentaar | AGT-32 | uitkomst | In Progress, commentaar met wat faalt en de ronde | X5 |
| ACT-32.7 | In Review zetten met testcommentaar | AGT-32 | geslaagde tests | In Review, commentaar met de testuitkomst | ACT-32.4 |
| ACT-32.4 | Taak aan het plan toetsen | AGT-31 | taakbrief, plansecties uit de basis, diff; eigen design-drift (klassen en modules buiten de testmappen, pakketten in alle manifesten) | conform (met Jira-commentaar via AGT-32) of afwijking; pakket of project dat Trace zelf toevoegde → Atlas | X3 |
| ACT-32.5 | Afwijking beoordelen | AGT-03 | bevindingen, plansecties | aanvaardbaar (geen of klein, binnen het plan), code terug, of GOV-38; verdict bij de lokale rapporten (buiten git), samenvatting in Jira via AGT-32 | X4 |
| ACT-32.9 | Label wacht-op-voorganger zetten | AGT-32 | taak met voorganger buiten de featurebranch | label en commentaar; Trace gaat door | ACT-32.1 |
| ACT-32.8 | Featurebranch in de taakbranch mergen | AGT-32 (checkt de taakbranch uit, `git merge --no-ff`), AGT-08 (gate-runner) | voorganger in de featurebranch (ACT-33.13) | merge-commit, gates op de merge-sha, sha en uitslag in Jira; conflict: merge afbreken, In Progress met commentaar "mergeconflict", ACT-33.12 (geen testronde), daarna ACT-31.7; gates rood: ACT-32.3 | X7 |
| ACT-32.6 | Pushen en taak-PR openen | AGT-32 | taak klaar | push; taak-PR naar de featurebranch met titel `<Jira-sleutel> <titel>` en tekst `Jira: <sleutel>` (C7) (hersteltaak: bestaande PR); gate-uitslag als PR-commentaar als de CI daar niet draait (spoor, ASM-222); commentaar in Jira | PRC-33 met type code (het verzoek plaatst ACT-33.15; een securityreview volgt bij een risicotaak na de geslaagde codereview, ACT-33.14); ACT-32.1 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| X1 | Taak in Tests? | ja → ACT-32.2; nee → einde (ACT-30.5) | — |
| X2 | Tests geslaagd? | ja → ACT-32.7; nee → ACT-32.3 | — |
| X5 | 3 keer gezakt? | nee → ACT-32.1; ja → GOV-37 | — |
| X3 | Conform? | ja → X6; nee of twijfel → ACT-32.5 | — |
| X4 | Besluit Atlas | aanvaardbaar → X6; code terug → ACT-32.3; grote afwijking of gat in het plan → GOV-38 | — |
| X6 | Wacht de taak op een voorganger buiten de featurebranch? | ja → ACT-32.9; nee → ACT-32.6 | — |
| X7 | Uitkomst merge en gates | conflict → ACT-33.12; rood → ACT-32.3; groen → ACT-32.6 | — |
| GOV-37 | Escalatie | extra ronde → ACT-32.3 (teller opnieuw); stoppen → einde | — |
| GOV-38 | Planafwijking | aanvaard → X6; code terug → ACT-32.3; planwijziging of stoppen → einde | — |

## Uitzonderingen en loops
Een taak die terug naar In Progress gaat, komt via ACT-30.5 weer in PRC-31. Tests op een oude versie van de voorganger: de gate-runner draait alle tests opnieuw op de merge-sha; het bewijs geldt met sha en uitslag in Jira.

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G37{{"GOV-37 Escalatie beslissen"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A1["ACT-32.1 Volgende taak in Tests ophalen"]
    A3["ACT-32.3 Terugzetten naar In Progress met commentaar"]
    A7["ACT-32.7 In Review zetten met testcommentaar"]
    A9["ACT-32.9 Label wacht-op-voorganger zetten"]
    A8["ACT-32.8 Featurebranch in de taakbranch mergen"]
    A6["ACT-32.6 Pushen en taak-PR openen"]
  end
  subgraph trace["AGT-31 Trace"]
    A2["ACT-32.2 Tests schrijven, draaien en committen"]
    A4["ACT-32.4 Taak aan het plan toetsen (alleen conform vaststellen)"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A5["ACT-32.5 Afwijking beoordelen"]
  end
  subgraph gh["GitHub"]
    PR[("taak-PR")]
  end
  S(["Melding: taken klaar (ACT-31.8)"]) --> A1 --> X1{"taak in Tests?"}
  S2(["Opvolger vrij (ACT-33.13)"]) --> A8
  X1 -->|"nee"| E(["Geen taken in Tests: terug naar ACT-30.5, taken In Progress naar PRC-31"])
  X1 -->|"ja"| A2 --> X2{"tests geslaagd?"}
  X2 -->|"nee"| A3 --> X5{"3 keer gezakt?"}
  X5 -->|"nee"| A1
  X5 -->|"ja"| G37
  X2 -->|"ja"| A7 --> A4 --> X3{"conform?"}
  X3 -->|"nee of twijfel"| A5 --> X4{"besluit Atlas"}
  X4 -->|"aanvaardbaar: geen of kleine afwijking binnen het plan"| X6
  X4 -->|"code terug"| A3
  X4 -->|"grote afwijking of gat in het plan"| G38
  X3 -->|"ja"| X6{"wacht de taak op een voorganger buiten de featurebranch?"}
  X6 -->|"ja"| A9 --> A1
  X6 -->|"nee"| A6
  A8 --> X7{"uitkomst merge en gates"}
  X7 -->|"conflict"| E7(["Merge afgebroken, In Progress met commentaar mergeconflict: ACT-33.12, daarna via ACT-31.7 op Tests"])
  X7 -->|"gates rood"| A3
  X7 -->|"groen"| A6
  A6 --> PR
  A6 --> A1
  PR --> E2(["PRC-33 met type code"])
  G37 -.->|"extra ronde"| A3
  G37 -->|"stoppen"| E3(["Taak gestopt, plan via Loop 1"])
  G38 -.->|"afwijking aanvaard"| X6
  G38 -->|"code terug naar plan"| A3
  G38 -->|"planwijziging of stoppen"| E3
```

## Aannames en open vragen
ASM-222, ASM-223, ASM-225, ASM-228; FND-267, FND-271 (design-drift over plugins heen, te testen bij doorvoer).

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
| 1.1 | 2026-12-14 | ACT-32.6 opent alleen de PR; het reviewverzoek plaatst PRC-33 (CHG-209, B-201) | Socrates (AGT-02) |
| 1.2 | 2026-12-15 | C6 testplan in twee fasen, SKIP en NIET GETEST; C7 titel en tekst van de taak-PR (CHG-211, B-203) | Socrates (AGT-02) |
| 1.3 | 2026-12-15 | ACT-32.1 zonder geheugencheck (CHG-213, B-205) | Socrates (AGT-02) |
