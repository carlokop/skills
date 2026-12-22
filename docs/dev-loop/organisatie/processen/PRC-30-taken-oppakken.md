# PRC-30 – Taken oppakken in Jira
Status: **Vervallen (CHG-219, akkoord 2026-12-21, B-210): vervangen door [PRC-39](PRC-39-slice-build.md).** Was Goedgekeurd (2026-12-15, Carlo; B-200, B-203, B-204) · Versie: 1.2

**Legenda:** PRC proces · ACT stap · GOV akkoordmoment van Carlo (ROL-01) · ROL rol · AGT agent · ASM aanname · OPEN open vraag · AGT-08 hoofdsessie · AGT-32 backlog-manager · AGT-03 Atlas · epic = groep taken in Jira van één feature (slice). Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.2; register [../register.yaml](../register.yaml).

## Doel en uitkomst
De loop werkt aan één feature per werkmap, in de volgorde van wens 5. Uitkomst: een route naar PRC-31..34, wachten, of "niets te doen".

## Trigger, start- en eindconditie
Start: koude start door Carlo (GOV-32), of de vorige feature staat op Klaar voor merge of Done. Eind: route naar PRC-31, 32, 33 of 34; wachten; of melding "niets te doen".

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-01, ROL-02 (AGT-08), ROL-30 (AGT-32), ROL-04 (AGT-03 bij twijfel). Systemen: Jira, git, GitHub.

## Input en output
Input: Jira-project na GOV-18 (model 1.0). Output: feature op In Progress, featurebranch met basis-sha in het epic, route.

## Relatie met andere processen
Roept PRC-31..34 aan; start parallel PRC-02 van model 1.0 (Loop 1, ongewijzigd, B-200 vraag C7); deelt ACT-35.2/35.3 met PRC-35.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-30.1 | In Progress op Carlo met label devloop zoeken | AGT-32 | Jira, label `devloop`; eerst de epic van deze map (AGT-32 leidt het af uit de uitgecheckte branch: de featurebranch uit het branchcommentaar op het epic, of de basis van de uitgecheckte taakbranch; in `.worktrees/<epic>` uit het pad; C8), dan een hersteltaak van een feature die op merge wacht; ook taken op Klaar voor merge | taken per epic, met hun status | X1 |
| ACT-30.2 | In Progress zonder toewijzing zoeken | AGT-32 | Jira | taken zonder toewijzing | X2 |
| ACT-30.3 | Taken aan Carlo toewijzen | AGT-32 | gevonden taken | op Carlo, label `devloop`, commentaar | ACT-30.5 |
| ACT-30.4 | Eerste epic in To Do kiezen | AGT-32 | epics in To Do in Jira-volgorde, koppelingen | eerste epic waarvan de voorgangers Done zijn | X3 |
| ACT-30.5 | Feature en stap bepalen | AGT-08 | statussen en labels | De eerste regel die past: (1) open reviewverzoek (`review-bezig`) zonder lopende poll → poll hervatten (PRC-33); (2) taken op Klaar voor merge: eerst een open "Herstel feature n" van dat epic, via de route van zijn status; een "Herstel feature n" gemerged na de laatste reviewuitkomst van de feature-PR → PRC-34 vanaf ACT-34.1; gemerged → ACT-34.9; anders kijkt AGT-32 of de PR te mergen is (conflict met main → ACT-34.4) en pakt de loop de volgende feature (PRC-30); (3) alle taken `review-geslaagd` → PRC-34; (4) In Progress zonder `geblokkeerd` → PRC-31; (5) Tests → PRC-32; (6) In Review zonder `geblokkeerd`, `wacht-op-voorganger`, `review-geslaagd` of open verzoek → ACT-32.6 (nog geen taak-PR) of ACT-33.15 (geen review voor deze head); (7) anders de open vragen aan Carlo stellen (ACT-27.3; elke open VR hoogstens één keer per sessie) en wachten; Carlo melden wat verder wacht | PRC-31..34 |
| ACT-30.6 | Feature op In Progress zetten | AGT-32 | epic | epic en taken In Progress, op Carlo, `devloop`; backendtaak die op zijn frontendtaak wacht: `geblokkeerd` | ACT-30.7 |
| ACT-30.7 | Featurebranch maken en basis vastleggen | AGT-32 | main | featurebranch gepusht; naam en basis-sha in het epic (ASM-229) | X4 |
| ACT-30.8 | Volgende slice aanvragen in Loop 1 | AGT-08 | signaal "laatste epic" | start PRC-02 (model 1.0) met GOV-07 en GOV-18 | einde (parallel) |
| ACT-30.9 | Onafhankelijkheid toetsen | AGT-08 (zoals ACT-35.2) | beide epics | onafhankelijk, afhankelijk of twijfel (ASM-226) | X7 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| GOV-32 | Loop starten (koude start)? | ja → ACT-30.1 | niets start |
| X1, X2 | Gevonden? | ja → ACT-30.5 / ACT-30.3; nee → volgende zoekstap | — |
| X3 | Epic gevonden? | ja → X6; nee → einde met melding | — |
| X6 | Wacht een andere feature nog op merge? | nee → ACT-30.6; ja → ACT-30.9 | — |
| X7 | Onafhankelijk? | ja → ACT-30.6; nee → wachten; twijfel → ACT-35.3 (Atlas), X8 | afhankelijk → wachten |
| X4 | Laatste epic in To Do? | ja → parallel ACT-30.8 en ACT-30.5; nee → ACT-30.5 | — |
| GOV-37 | Jira 2 keer niet bereikbaar | opnieuw proberen → ACT-30.1; stoppen → einde | — |

## Uitzonderingen en loops
Jira niet bereikbaar: wachten, melden, na 2 mislukte pogingen GOV-37 (ASM-221). Na een besluit begint de teller opnieuw.

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G32{{"GOV-32 Loop starten (koude start)"}}
    G37{{"GOV-37 Escalatie beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A5["ACT-30.5 Feature en stap bepalen"]
    A8["ACT-30.8 Volgende slice aanvragen in Loop 1"]
    A9["ACT-30.9 Onafhankelijkheid toetsen (zoals ACT-35.2)"]
  end
  subgraph atlas["AGT-03 Atlas"]
    A10["ACT-35.3 Afhankelijkheid beoordelen"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A1["ACT-30.1 In Progress op Carlo met label devloop zoeken"]
    X1{"gevonden?"}
    A2["ACT-30.2 In Progress zonder toewijzing zoeken"]
    X2{"gevonden?"}
    A3["ACT-30.3 Taken aan Carlo toewijzen"]
    A4["ACT-30.4 Eerste epic in To Do kiezen"]
    X3{"epic gevonden?"}
    X6{"wacht een andere feature nog op merge?"}
    A6["ACT-30.6 Feature op In Progress zetten"]
    A7["ACT-30.7 Featurebranch maken en basis vastleggen"]
    X4{"laatste epic in To Do?"}
    P1{"+"}
  end
  subgraph jira["Jira"]
    J[("Jira-project")]
  end
  S1(["Koude start"]) --> G32 --> A1
  S2(["Vorige feature Klaar voor merge of Done"]) --> A1
  A1 --> X1
  X1 -->|"ja"| A5
  X1 -->|"nee"| A2 --> X2
  X2 -->|"ja"| A3 --> A5
  X2 -->|"nee"| A4 --> X3
  X3 -->|"nee"| E1(["Niets te doen: melding aan Carlo"])
  X3 -->|"ja"| X6
  X6 -->|"nee"| A6
  X6 -->|"ja"| A9 --> X7{"onafhankelijk?"}
  X7 -->|"ja"| A6
  X7 -->|"nee"| E4(["Wachten tot de andere feature Done is"])
  X7 -->|"twijfel"| A10 --> X8{"oordeel Atlas"}
  X8 -->|"onafhankelijk"| A6
  X8 -->|"afhankelijk"| E4
  A6 --> A7 --> X4
  X4 -->|"ja"| P1
  P1 --> A8 --> E3(["Loop 1 loopt parallel"])
  P1 --> A5
  X4 -->|"nee"| A5
  A5 --> E2(["PRC-31, 32, 33 of 34 volgens de status, bij Klaar voor merge wachten op GOV-42"])
  A1 -.->|"Jira 2 keer niet bereikbaar"| G37
  G37 -.->|"opnieuw proberen"| A1
  G37 -->|"stoppen"| E5(["Loop gestopt"])
  A1 -.- J
  A6 -.- J
```

## Aannames en open vragen
ASM-213, ASM-215, ASM-221, ASM-224, ASM-226, ASM-229; OPEN-227 (Jira in een subagent, proef).

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
| 1.1 | 2026-12-15 | C8: epic van de werkmap; voorrang in de routering, met de open 'Herstel feature n' (CHG-211, B-203) | Socrates (AGT-02) |
| 1.2 | 2026-12-15 | regel 7: eerst de open vragen aan Carlo (CHG-212, B-204) | Socrates (AGT-02) |
