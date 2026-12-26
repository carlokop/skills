# PRC-27 – Vragenstroom
Status: Goedgekeurd (2026-12-21, Carlo; B-210, B-211; voorstellen CHG-219, CHG-220); CHG-227 goedgekeurd (2026-12-26, Carlo; B-222) · Versie: 1.0

**Legenda:** ACT stap · XV beslispunt in dit proces · GOV akkoord van een mens (solo Carlo; team per rol) · AGT agent · ROL rol · ASM aanname. Wie: ROL-01 Carlo · ROL-32 developer · AGT-02 Socrates · AGT-03 Atlas · AGT-08 hoofdsessie · AGT-09 Socrates-licht. Bron: register 0.15 (PRC-27, ACT-27.1..27.7, GOV-45, ASM-235, ASM-236); voorstel-chg-219.md v1.0; voorstel-chg-220.md v1.0.

Versie 0.7 beschreef de vorm van CHG-214 (aanbevolen keuze toepassen en doorgaan, parkeren, VR in Jira). Die vorm is nooit doorgevoerd en vervalt met CHG-219: in slice-build stopt een productvraag de run, en vragen komen gebundeld na de run.

## Doel en uitkomst
Vragen gebundeld en asynchroon; niets twee keer gevraagd. Uitkomst: het antwoord uit de bronnen, of een besluit van Carlo, vastgelegd in `.devloop/besluiten.md`; daarna een vervolgrun (PRC-39 ACT-39.19) of de merge.

## Trigger, start- en eindconditie
Start: een slice-run stopt met een productvraag (`WACHT_OP_CARLO`, PRC-39 XS5, XS8, XS12), of de uitkomst van een run bevat vragen, open P2/P3 of wijzigingsverzoeken van Atlas (ACT-39.17); of Carlo start zelf een sessie.
Eind: elk punt beantwoord en vastgelegd; of de vraag blijft open in de sessie en als `open (wacht)`.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-02 (AGT-08), ROL-03 en ROL-04 (geraadpleegd), ROL-01. Systemen: de sessie, `.devloop/besluiten.md` (enige schrijver AGT-08). Geen Jira (B-210 vraag 10).

## Input en output
Input: de vragen van de run, met advies per punt. Output: regel in `.devloop/besluiten.md` met status besloten, aanname (open) of open (wacht); het antwoord in de args van de vervolgrun.

## Relatie met andere processen
Aangeroepen vanuit PRC-39 (ACT-39.17, GOV-45); het antwoord gaat naar PRC-39 XS16. ACT-25.1 (PRC-25) stelt open vragen bij het hervatten opnieuw.

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-27.1 | Zelf beantwoorden uit bronnen | AGT-08 (in slice-build stopt de agent met de vraag; B-211 vraag 53); geraadpleegd AGT-09 of AGT-02 (eisen), AGT-03 (ontwerp) | vraag; spec, documenten, besluitenlogboek | antwoord, of resterende vraag | XV1 |
| ACT-27.2 | Vragenpakket maken | AGT-08 (question-pack) | resterende vragen, open P2/P3, wijzigingsverzoeken van Atlas | één bundel per run met advies per punt | ACT-27.3 |
| ACT-27.3 | Vragenpakket aan Carlo stellen | AGT-08 | bundel | vragen in de sessie in de vaste vraagvorm; rood (blokkerend én risicovol of onomkeerbaar) meteen, behalve bij doorlopen in de nacht (B-223) | ACT-27.4 |
| ACT-27.4 | Vragenpakket beantwoorden | solo: ROL-01; team: de toegewezen developer (technisch, open P2/P3, eerste escalatie) en ROL-01 (product, planwijziging, stoppen) (GOV-45; B-211 vraag 48) | bundel | antwoorden of geen reactie | XV2 |
| ACT-27.5 | Doorgaan op standaardantwoord | AGT-08 | geen reactie, technisch en omkeerbaar | gemarkeerde aanname | ACT-27.6 |
| ACT-27.6 | Besluit vastleggen | AGT-08 (decision-log) | antwoord of aanname | regel in `.devloop/besluiten.md`; geen Jira | einde (PRC-39 XS16) |
| ACT-27.7 | Interactief grillen | ROL-01 met AGT-08 | sessie van Carlo | besluiten | ACT-27.6 |

Vervallen vóór de doorvoer (CHG-219): ACT-27.8, ACT-27.9 en ACT-37.7 uit versie 0.7.

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| XV1 | Antwoord gevonden in de bronnen? | ja → ACT-27.6; nee → ACT-27.2 | — |
| XV2 | Reactie van Carlo? | antwoord → ACT-27.6; geen reactie en technisch, omkeerbaar, niet blokkerend → ACT-27.5 | anders: vraag blijft open (`open (wacht)`), de slice wacht; geen aanname bij een productkeuze of P0/P1 |
| GOV-45 | Vragen en open punten beantwoorden | per punt | zie XV2 |

## Uitzonderingen en loops
- CHG-227 (B-222): vragen die vóór de start bekend zijn, komen in één bundel met plakblok. Een open vraag houdt alleen tegen wat ervan afhangt.
- Een open vraag wordt bij het hervatten één keer opnieuw gesteld (ACT-25.1, ASM-235).
- Geen terugloop binnen dit proces; een antwoord dat code of spec raakt, gaat via PRC-39 XS16 naar een vervolgrun.

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G45{{"GOV-45 / ACT-27.4 Vragenpakket beantwoorden"}}
    S2(["Carlo start een sessie"])
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A1["ACT-27.1 Zelf beantwoorden uit bronnen"]
    XV1{"XV1 Antwoord gevonden?"}
    A2["ACT-27.2 Vragenpakket maken"]
    A3["ACT-27.3 Vragenpakket aan Carlo stellen"]
    XV2{"XV2 Reactie?"}
    A5["ACT-27.5 Doorgaan op standaardantwoord"]
    A6["ACT-27.6 Besluit vastleggen"]
    A7["ACT-27.7 Interactief grillen"]
  end
  S1(["Stop of uitkomst van een slice-run (PRC-39)"]) --> A1 --> XV1
  XV1 -- ja --> A6
  XV1 -- nee --> A2 --> A3 --> G45 --> XV2
  XV2 -- antwoord --> A6
  XV2 -- geen reactie, technisch en omkeerbaar --> A5 --> A6
  XV2 -- geen reactie, anders --> E2(["Vraag blijft open; de slice wacht"])
  A6 --> E(["Naar PRC-39 XS16"])
  S2 --> A7 --> A6
```

## Aannames en open vragen
- ASM-235 en ASM-236 gewijzigd (CHG-219): geen VR; een open vraag staat in de sessie en als `open (wacht)` in `.devloop/besluiten.md`.
- Uitvoerder van ACT-27.1: AGT-08 (B-211 vraag 53).
- In een team gaan de vragen naar de toegewezen mens of de product owner; het besluitenlogboek blijft per machine in `.devloop/` (B-211 vraag 42).

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1-0.7 | 2026-12-16/17 | Procesbeschrijving in de vorm van voorstel CHG-214 (Goedgekeurd 2026-12-17, niet doorgevoerd); zie git | Socrates (AGT-02) |
| 0.8 | 2026-12-21 | Herschreven volgens CHG-219 (voorstel, akkoord 2026-12-21, B-210): vragen bij een stop of na de run, één bundel per run (GOV-45), geen Jira; ACT-27.8, 27.9 en ACT-37.7 vervallen; ACT-27.2..27.5 terug zoals in register 0.13 | Socrates (AGT-02) |
| 0.9 | 2026-12-21 | CHG-220 (voorstel, akkoord 2026-12-21, B-211): ACT-27.1 door AGT-08 (vraag 53); ACT-27.4 per profiel (vraag 48) | Socrates (AGT-02) |
| 1.0 | 2026-12-26 | CHG-227 (akkoord B-222, B-223): één bundel vóór de start; een open vraag houdt alleen tegen wat ervan afhangt; bij doorlopen in de nacht één ochtendbundel | hoofdsessie (AGT-08) |
