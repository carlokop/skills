# PRC-31 – Bouw per taak
Status: Goedgekeurd (2026-12-14, Carlo; B-200) · Versie: 1.0

**Legenda:** zie [PRC-30](PRC-30-taken-oppakken.md). AGT-22 taakplanner · AGT-30 Neo (AGT-20 Neo-licht, AGT-21 Neo-diep). Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.3.

## Doel en uitkomst
Elke taak gebouwd, gecommit (niet gepusht) en op Tests.

## Trigger, start- en eindconditie
Start: taken In Progress (ACT-30.5). Eind: alle bouwbare taken op Tests en melding aan PRC-32, of escalatie.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-02, ROL-20, ROL-27, ROL-30, ROL-01 (GOV-37, GOV-38). Systemen: Jira, git (hoofdworktree).

## Input en output
Input: Jira-taak, subtaken als checklist (ASM-227), plan-uittreksel uit de basis. Output: commits op de taakbranch, status Tests met commentaar.

## Relatie met andere processen
Na PRC-30; frontendtaken via PRC-36; daarna PRC-32. Vragen via PRC-27.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-31.1 | Volgende taak kiezen en geheugen controleren | AGT-08 (memory-check) | taken In Progress, Jira-volgorde, labels (ASM-213, ASM-228) | volgende taak, of alle bouwbare taken gebouwd | X1 |
| ACT-31.2 | Taakbranch maken en in Jira zetten | AGT-32 | featurebranch of branch van de voorganger (ASM-225) | taakbranch uitgecheckt; naam in Jira; hersteltaak vóór merge: branch van de oorspronkelijke taak (ASM-223) | ACT-31.3 |
| ACT-31.3 | Taakbrief schrijven | AGT-22 | Jira-taak via AGT-32, subtaken, commentaar, plan-uittreksel | `task-brief.md` (lokaal) | X2 |
| ACT-31.4 | Vraag via vragenstroom | AGT-08 | open punt | antwoord (PRC-27); label `geblokkeerd` zolang hij wacht; AGT-32 haalt het weg zodra het antwoord er is | ACT-31.3 |
| ACT-31.5 | Bouwen met TDD en committen | AGT-30/20/21 | taakbrief | commits op de taakbranch, niet gepusht; commentaartekst in het eindbericht | X9 |
| ACT-31.6 | Gate-runner draaien | AGT-08 (gate-runner) | taakbranch | groen of rood | X3 |
| ACT-31.7 | Status Tests zetten met commentaar | AGT-32 | eindbericht Neo, gates | Tests, op Carlo, commentaar (branch, commit, samenvatting) | ACT-31.1 |
| ACT-31.8 | Trace melden dat taken klaarstaan | AGT-08 | alle bouwbare taken gebouwd | start PRC-32 | einde |
| ACT-31.10 | Herplannen met andere variant | AGT-08 | stop, crash of time-out (storing, 19c) | Neo-licht → Neo → Neo-diep; Neo-diep stopt → GOV-37; boven de modelgrens → GOV-46 | X10 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| X1 | Taak In Progress zonder `geblokkeerd`? | ja → ACT-31.2; nee → ACT-31.8 | — |
| X2 | DoR in orde? | ja → X8; nee → ACT-31.4 | — |
| X8 | Frontendtaak? | ja → PRC-36, daarna ACT-31.7; nee → ACT-31.5 | — |
| X9 | Gestopt? | schema, contract of pakket buiten het plan → GOV-38; andere reden → ACT-31.10; nee → ACT-31.6 | — |
| X10 | 3 keer herpland? | ja → GOV-37; nee → ACT-31.5 | — |
| X3 | Gates groen? | groen → ACT-31.7; rood (minder dan 3 keer) → ACT-31.5; rood 3 keer → GOV-37 | — |
| GOV-37 | Escalatie | extra ronde → ACT-31.5 (teller opnieuw); stoppen of planwijziging → einde | — |
| GOV-38 | Planafwijking | aanvaard of code terug → ACT-31.5; planwijziging of stoppen → einde | — |

## Uitzonderingen en loops
Elke terugloop is begrensd (3 keer, daarna GOV-37). Carlo's eigen niet-gecommitte wijzigingen laten het uitchecken mislukken: de loop stopt en meldt het (ASM-230).

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G37{{"GOV-37 Escalatie beslissen"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A1["ACT-31.1 Volgende taak kiezen en geheugen controleren"]
    X1{"taak In Progress zonder label geblokkeerd?"}
    X2{"DoR in orde?"}
    A4["ACT-31.4 Vraag via vragenstroom (PRC-27)"]
    X8{"frontendtaak?"}
    A6["ACT-31.6 Gate-runner draaien"]
    X3{"gates groen?"}
    A10["ACT-31.10 Herplannen met andere variant"]
    A8["ACT-31.8 Trace melden dat taken klaarstaan"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A2["ACT-31.2 Taakbranch maken en in Jira zetten"]
    A7["ACT-31.7 Status Tests zetten met commentaar"]
  end
  subgraph tp["AGT-22 Taakplanner"]
    A3["ACT-31.3 Taakbrief schrijven"]
  end
  subgraph neo["AGT-30 Neo, Neo-licht of Neo-diep"]
    A5["ACT-31.5 Bouwen met TDD en committen"]
    X9{"gestopt?"}
  end
  S(["Taken In Progress (ACT-30.5)"]) --> A1 --> X1
  X1 -->|"nee"| A8 --> E(["PRC-32"])
  X1 -->|"ja"| A2 --> A3 --> X2
  X2 -->|"nee"| A4
  A4 -.->|"antwoord"| A3
  X2 -->|"ja"| X8
  X8 -->|"ja"| E6(["PRC-36, daarna ACT-31.7"])
  X8 -->|"nee"| A5 --> X9
  X9 -->|"ja, schema, contract of pakket buiten het plan"| G38
  X9 -->|"ja, andere reden"| A10 --> X10{"3 keer herpland?"}
  X10 -->|"nee"| A5
  X10 -->|"ja"| G37
  X9 -->|"nee"| A6 --> X3
  X3 -->|"groen"| A7 --> A1
  X3 -.->|"rood, minder dan 3 keer"| A5
  X3 -->|"rood, 3 keer"| G37
  G37 -.->|"extra ronde"| A5
  G37 -->|"stoppen of planwijziging"| E2(["Taak gestopt, plan via Loop 1"])
  G38 -.->|"afwijking aanvaard"| A5
  G38 -.->|"code terug naar plan"| A5
  G38 -->|"planwijziging of stoppen"| E2
```

## Aannames en open vragen
ASM-213, ASM-223, ASM-225, ASM-227, ASM-228, ASM-230.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
