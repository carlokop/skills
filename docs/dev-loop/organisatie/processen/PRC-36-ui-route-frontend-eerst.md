# PRC-36 – UI-route: frontend eerst met mockdata
Status: Goedgekeurd (2026-12-14, Carlo; B-200) · Versie: 1.0

**Legenda:** zie [PRC-30](PRC-30-taken-oppakken.md). Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.8.

## Doel en uitkomst
Geen backendwerk voor een scherm dat Carlo nog niet als werkende frontend met mockdata zag (zijn regel, wens 12).

## Trigger, start- en eindconditie
Start: frontendtaak in PRC-31 (X8). Eind: frontend goedgekeurd (GOV-48), backendtaak vrij en frontendtaak naar Tests (ACT-31.7); of de taak wacht met label `geblokkeerd`.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-01 (ontwerp van een nieuw soort scherm, GOV-48), ROL-02, ROL-27 (Neo met Impeccable), ROL-25 (Trace), ROL-30. Systemen: browser (UI-gates), Jira.

## Input en output
Input: taakbrief, paginabrief, design system, ontwerp of gelijkend goedgekeurd scherm. Output: frontend met mockdata, goedgekeurd; backendtaak vrij.

## Relatie met andere processen
Vanuit PRC-31; de frontendtaak gaat daarna door PRC-32 en PRC-33; de backendtaak (gekoppeld "wordt geblokkeerd door" de frontendtaak, uit het plan van Atlas, B-200 vraag C33) start in PRC-31.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-36.8 | Beoordelen of het scherm lijkt op een goedgekeurd scherm | AGT-08 | paginabrief, goedgekeurde schermen, design system | ja (zelfde soort pagina, zelfde onderdelen, andere inhoud), nee of twijfel; twijfel telt als nee (C31) | X1 |
| ACT-36.1 | Ontwerp vragen | AGT-08 | taak zonder ontwerp | label `geblokkeerd`; vraag aan Carlo (PRC-27); AGT-32 haalt het label weg zodra het ontwerp er is | ACT-36.2 |
| ACT-36.2 | Design system en paginaontwerp aanleveren | ROL-01 | vraag | design system, prototype of pagina's | ACT-36.8 |
| ACT-36.4 | Frontend bouwen met mockdata | AGT-30 | taakbrief, paginabrief, ontwerp of gelijkend scherm, design system | frontend met mockdata, commits; Impeccable verplicht | ACT-36.5 |
| ACT-36.5 | UI-gates draaien | AGT-08 (ui-gates) | gebouwd scherm | a11y, 3 viewports, console, budget | ACT-36.6 |
| ACT-36.6 | Design review | AGT-31 | paginabrief, ontwerp, design system, screenshots | PASS of FAIL | X2 |
| ACT-36.7 | Backendtaak vrijgeven | AGT-32 | akkoord GOV-48 | label `geblokkeerd` weg bij de backendtaak (al In Progress), commentaar | PRC-31 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| X1 | Design system en ontwerp aanwezig, of lijkt het scherm op een goedgekeurd scherm? | ja → ACT-36.4; nee of twijfel → ACT-36.1 | — |
| X2 | Design review geslaagd? | ja → GOV-48; nee (minder dan 3 keer) → ACT-36.4; nee 3 keer → GOV-37 | — |
| GOV-48 | Frontend met mockdata goedkeuren | akkoord → ACT-36.7 en frontendtaak naar ACT-31.7 | niet akkoord (minder dan 3 keer) → ACT-36.4; 3 keer → GOV-37 |
| GOV-37 | Escalatie | extra ronde → ACT-36.4 (teller opnieuw); stoppen → einde | — |

## Uitzonderingen en loops
Restrisico: een ontwerp van Carlo zelf krijgt geen onafhankelijke toets; alleen het gebouwde scherm wordt getoetst (FND-230).

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    A2["ACT-36.2 Design system en paginaontwerp aanleveren"]
    G48{{"GOV-48 Frontend met mockdata goedkeuren"}}
    G37{{"GOV-37 Escalatie beslissen"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A8["ACT-36.8 Beoordelen of het scherm lijkt op een goedgekeurd scherm"]
    A1["ACT-36.1 Ontwerp vragen"]
    A5["ACT-36.5 UI-gates draaien"]
  end
  subgraph neo["AGT-30 Neo met Impeccable"]
    A4["ACT-36.4 Frontend bouwen met mockdata"]
  end
  subgraph trace["AGT-31 Trace"]
    A6["ACT-36.6 Design review"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A7["ACT-36.7 Backendtaak vrijgeven"]
  end
  S(["Frontendtaak uit PRC-31"]) --> A8 --> X1{"design system aanwezig en ontwerp geleverd, of lijkt het scherm op een goedgekeurd scherm?"}
  X1 -->|"nee of twijfel"| A1 --> A2 --> A8
  X1 -->|"ja"| A4 --> A5 --> A6 --> X2{"design review geslaagd?"}
  X2 -.->|"nee, minder dan 3 keer"| A4
  X2 -->|"nee, 3 keer"| G37
  X2 -->|"ja"| G48
  G48 -->|"akkoord"| A7 --> E1(["Backendtaak in PRC-31, frontendtaak naar ACT-31.7"])
  G48 -.->|"niet akkoord, minder dan 3 keer"| A4
  G48 -->|"niet akkoord, 3 keer"| G37
  G37 -.->|"extra ronde"| A4
  G37 -->|"stoppen"| E3(["Taak gestopt"])
```

## Aannames en open vragen
ASM-224 (labels); FND-230 (restrisico), FND-258.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
