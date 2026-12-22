# PRC-35 – Parallelle features met worktrees
Status: **Vervallen (CHG-219, akkoord 2026-12-21, B-210): parallelle slices in [PRC-39](PRC-39-slice-build.md).** Was Goedgekeurd (2026-12-14, Carlo; B-200, B-201) · Versie: 1.1

**Legenda:** zie [PRC-30](PRC-30-taken-oppakken.md). Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.7.

## Doel en uitkomst
Een tweede feature tegelijk zonder dat de features elkaar raken; de hoofdsessie blijft in de hoofdworktree en beantwoordt vragen over alle worktrees.

## Trigger, start- en eindconditie
Start: verzoek van Carlo (B-200 vraag C35), alleen na een geslaagde proef (C36), hoogstens twee features tegelijk (C37). Eind: tweede feature gemerged en de worktree opgeruimd, of niet gestart.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-02, ROL-30, ROL-04, ROL-01. Systemen: git (`.worktrees/<epic>` in `.gitignore`), Jira.

## Input en output
Input: verzoek, onafhankelijk epic. Output: worktree met eigen `.env`, poorten en testdatabase; feature via PRC-31..34.

## Relatie met andere processen
Gebruikt ACT-35.2/35.3 ook vanuit PRC-30 (ACT-30.9); voert PRC-31..34 uit in de worktree.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-35.1 | Kandidaat-feature kiezen | AGT-08 | regels van PRC-30 (via AGT-32) | volgend epic | ACT-35.2 |
| ACT-35.2 | Onafhankelijkheid toetsen | AGT-08 | Jira-koppelingen, verwachte bestanden | onafhankelijk, afhankelijk of twijfel (ASM-226) | X1 |
| ACT-35.3 | Afhankelijkheid beoordelen | AGT-03 (architect-implementation-plan) | beide epics (inhoud via AGT-08), plan | onafhankelijk of afhankelijk | X2 |
| ACT-35.4 | Worktree maken in .worktrees | AGT-32 (worktree-lifecycle) | epic, eerste taakbranch | `.worktrees/<epic>` op de eerste taakbranch (niet op de featurebranch), eigen `.env`, poorten, testdatabase | ACT-35.5 |
| ACT-35.5 | Feature uitvoeren in de worktree | AGT-08 | PRC-31..34, absoluut worktreepad in elke opdracht (`cd <wt> && ...`) | stap uitgevoerd (OPEN-229) | ACT-35.8 |
| ACT-35.8 | Beide mappen nacontroleren | AGT-08 | `git -C` op hoofdmap en worktree | elke map op de verwachte branch, alleen de verwachte nieuwe commits, geen andere wijzigingen | X10 |
| ACT-35.6 | Vragen over alle worktrees beantwoorden | AGT-08 | `git worktree list`, Jira | antwoord aan Carlo | einde |
| ACT-35.7 | Worktree opruimen | AGT-32 (worktree-lifecycle) | merge | worktree en branches weg | einde |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| X0 | Proef geslaagd en minder dan 2 features actief? | ja → ACT-35.1; nee → melding | — |
| X1 | Onafhankelijk? | ja → X9; nee → wachten; twijfel → ACT-35.3 | — |
| X2 | Oordeel Atlas | onafhankelijk → X9; afhankelijk → wachten | — |
| X9 | Geheugen genoeg? | ja → ACT-35.4; nee → melding | — |
| X10 | Beide mappen zoals verwacht? | ja → X3; nee → GOV-37 | — |
| X3 | Feature gemerged? | nee → volgende stap ACT-35.5; ja → ACT-35.7 | — |
| GOV-37 | Escalatie | herstellen en doorgaan → ACT-35.5; stoppen → einde | — |

## Uitzonderingen en loops
Terugval als subagents de worktree niet betrouwbaar gebruiken: de tweede feature in een eigen sessie in de worktree (OPEN-229). Testrunners mogen `.worktrees/` niet meenemen (FND-272). De twee features delen één Sentinel: hun reviewverzoeken gaan na elkaar (PRC-33 X15, ASM-232).

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    S(["Verzoek: tweede feature tegelijk"])
    V(["Vraag over een feature of worktree"])
    G37{{"GOV-37 Escalatie beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie (altijd in de hoofdworktree)"]
    X0{"proef geslaagd en minder dan 2 features actief?"}
    A1["ACT-35.1 Kandidaat-feature kiezen"]
    A2["ACT-35.2 Onafhankelijkheid toetsen"]
    X9{"geheugen genoeg?"}
    A5["ACT-35.5 Feature uitvoeren in de worktree"]
    A8["ACT-35.8 Beide mappen nacontroleren"]
    A6["ACT-35.6 Vragen over alle worktrees beantwoorden"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A3["ACT-35.3 Afhankelijkheid beoordelen"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A4["ACT-35.4 Worktree maken in .worktrees"]
    A7["ACT-35.7 Worktree opruimen"]
  end
  S --> X0
  X0 -->|"nee"| E0(["Niet parallel: melding aan Carlo"])
  X0 -->|"ja"| A1 --> A2 --> X1{"onafhankelijk?"}
  X1 -->|"twijfel"| A3 --> X2{"oordeel Atlas"}
  X2 -->|"onafhankelijk"| X9
  X2 -->|"afhankelijk"| E1(["Wachten tot de eerste feature Done is"])
  X1 -->|"nee"| E1
  X1 -->|"ja"| X9
  X9 -->|"nee"| E0
  X9 -->|"ja"| A4 --> A5 --> A8 --> X10{"beide mappen zoals verwacht?"}
  X10 -->|"nee"| G37
  X10 -->|"ja"| X3{"feature gemerged?"}
  X3 -.->|"nee, volgende stap"| A5
  X3 -->|"ja"| A7 --> E2(["Worktree weg"])
  G37 -.->|"herstellen en doorgaan"| A5
  G37 -->|"stoppen"| E3(["Tweede feature gestopt"])
  V --> A6 --> E6(["Antwoord aan Carlo"])
```

## Aannames en open vragen
ASM-226, ASM-228; OPEN-229 (proef nodig); FND-265, FND-272.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
| 1.1 | 2026-12-14 | Reviewverzoeken van twee features na elkaar (CHG-209, B-201) | Socrates (AGT-02) |
