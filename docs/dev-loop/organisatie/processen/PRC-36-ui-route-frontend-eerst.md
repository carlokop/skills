# PRC-36 – UI-route: frontend eerst met mockdata
Status: **Vervallen (CHG-219, akkoord 2026-12-21, B-210): Impeccable bij de bouw en scherm goedkeuren bij de slice-PR in [PRC-39](PRC-39-slice-build.md).** Was Goedgekeurd (2026-12-15, Carlo; B-200, B-203, B-205) · Versie: 1.2

**Legenda:** zie [PRC-30](PRC-30-taken-oppakken.md). Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.8; [voorstel-chg-211.md](../voorstel-chg-211.md) v0.3.

## Doel en uitkomst
Geen backendwerk voor een scherm dat Carlo nog niet als werkende frontend met mockdata zag (zijn regel, wens 12).

## Trigger, start- en eindconditie
Start: frontendtaak in PRC-31 (X8), of een backendtaak na akkoord frontend die het scherm raakt (PRC-31 X11; C5). Eind: frontend goedgekeurd (GOV-48), backendtaak vrij en frontendtaak naar Tests (ACT-31.7); backendtaak na geslaagde design review naar Tests (ACT-31.7) of terug naar de bouwer (ACT-31.5); of de taak wacht met label `geblokkeerd`.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-01 (ontwerp van een nieuw soort scherm, GOV-48), ROL-02, ROL-27 (Neo met Impeccable), ROL-25 (Trace), ROL-30. Systemen: browser (UI-gates), Jira.

## Input en output
Input: taakbrief, paginabrief, design system, ontwerp of gelijkend goedgekeurd scherm. Output: frontend met mockdata, goedgekeurd; backendtaak vrij.

## Relatie met andere processen
Vanuit PRC-31; de frontendtaak gaat daarna door PRC-32 en PRC-33; de backendtaak (gekoppeld "wordt geblokkeerd door" de frontendtaak, uit het plan van Atlas, B-200 vraag C33) start in PRC-31. Raakt de backendtaak na GOV-48 het scherm (een kleine aanpassing mag, C5), dan doorloopt hij vanuit PRC-31 X11 ACT-36.5 en ACT-36.6, met Impeccable, zonder tweede GOV-48.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-36.8 | Beoordelen of het scherm lijkt op een goedgekeurd scherm | AGT-08 | paginabrief, goedgekeurde schermen, design system | ja (zelfde soort pagina, zelfde onderdelen, andere inhoud), nee of twijfel; twijfel telt als nee (C31) | X1 |
| ACT-36.1 | Ontwerp vragen | AGT-08 | taak zonder ontwerp | label `geblokkeerd`; vraag aan Carlo (PRC-27); AGT-32 haalt het label weg zodra het ontwerp er is | ACT-36.2 |
| ACT-36.2 | Design system en paginaontwerp aanleveren | ROL-01 | vraag | design system, prototype of pagina's | ACT-36.8 |
| ACT-36.4 | Frontend bouwen met mockdata | AGT-30 | taakbrief, paginabrief, ontwerp of gelijkend scherm, design system | frontend met mockdata, commits; Impeccable verplicht | ACT-36.5 |
| ACT-36.5 | UI-gates draaien | AGT-08 (browser-testing-with-devtools, `--isolated`, alleen localhost) | gebouwd scherm, paginabrief, CONSTRAINTS.md; dev-server met het goedgekeurde commando uit de allowlist van het project | screenshots per viewport (3), consolefouten, a11y via toegankelijkheidsboom en Lighthouse-a11y; budget alleen bij een grens in CONSTRAINTS.md, anders 'niet gemeten' | ACT-36.6 |
| ACT-36.6 | Design review | AGT-31 | paginabrief, ontwerp, design system, screenshots | PASS of FAIL | X3 |
| ACT-36.7 | Backendtaak vrijgeven | AGT-32 | akkoord GOV-48 | label `geblokkeerd` weg bij de backendtaak (al In Progress), commentaar | PRC-31 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| X1 | Design system en ontwerp aanwezig, of lijkt het scherm op een goedgekeurd scherm? | ja → ACT-36.4; nee of twijfel → ACT-36.1 | — |
| X2 | Design review geslaagd? | ja → GOV-48; nee (minder dan 3 keer) → ACT-36.4; nee 3 keer → GOV-37 | — |
| X3 | Backendtaak na akkoord frontend? | nee → X2; ja → X4 | — |
| X4 | Design review geslaagd (backendtaak)? | ja → ACT-31.7 (PRC-31); nee (minder dan 3 keer) → ACT-31.5 (PRC-31); nee 3 keer → GOV-37 | — |
| GOV-48 | Frontend met mockdata goedkeuren | akkoord → ACT-36.7 en frontendtaak naar ACT-31.7 | niet akkoord (minder dan 3 keer) → ACT-36.4; 3 keer → GOV-37 |
| GOV-37 | Escalatie | extra ronde → ACT-36.4, bij een backendtaak ACT-31.5 (teller opnieuw); stoppen → einde | — |

## Uitzonderingen en loops
Een backendtaak na GOV-48 mag het goedgekeurde scherm een beetje aanpassen; de design review van Trace vangt afwijkingen (C5). Restrisico: een ontwerp van Carlo zelf krijgt geen onafhankelijke toets; alleen het gebouwde scherm wordt getoetst (FND-230).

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
    X3{"backendtaak na akkoord frontend?"}
    X4{"design review geslaagd? (backendtaak)"}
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
  S2(["Backendtaak na akkoord frontend die het scherm raakt (PRC-31 X11)"]) --> A5
  X1 -->|"nee of twijfel"| A1 --> A2 --> A8
  X1 -->|"ja"| A4 --> A5 --> A6 --> X3
  X3 -->|"nee"| X2{"design review geslaagd?"}
  X3 -->|"ja"| X4
  X4 -->|"ja"| E4(["PRC-31, ACT-31.7: backendtaak naar Tests"])
  X4 -.->|"nee, minder dan 3 keer"| E5(["PRC-31, ACT-31.5: terug naar de bouwer"])
  X4 -->|"nee, 3 keer"| G37
  X2 -.->|"nee, minder dan 3 keer"| A4
  X2 -->|"nee, 3 keer"| G37
  X2 -->|"ja"| G48
  G48 -->|"akkoord"| A7 --> E1(["Backendtaak in PRC-31, frontendtaak naar ACT-31.7"])
  G48 -.->|"niet akkoord, minder dan 3 keer"| A4
  G48 -->|"niet akkoord, 3 keer"| G37
  G37 -.->|"extra ronde"| A4
  G37 -.->|"extra ronde, backendtaak"| E5
  G37 -->|"stoppen"| E3(["Taak gestopt"])
```

## Aannames en open vragen
ASM-224 (labels); FND-230 (restrisico), FND-258.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
| 1.1 | 2026-12-15 | C5 backendtaak die het scherm raakt: UI-gates en design review zonder tweede GOV-48 (X3, X4; CHG-211, B-203) | Socrates (AGT-02) |
| 1.2 | 2026-12-15 | ACT-36.5 zonder werkmiddel ui-gates: browsercontrole door de hoofdsessie (CHG-213, B-205) | Socrates (AGT-02) |
