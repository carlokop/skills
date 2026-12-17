# PRC-27 – Vragenstroom
Status: Goedgekeurd (2026-12-17, Carlo; voorstel CHG-214, geldt vanaf de doorvoer) · Versie: 0.7

**Legenda:** zie [PRC-37](PRC-37-parallelle-taakstroom.md). XV = beslispunt in dit proces (eigen reeks). VR en BES: zie [PRC-38](PRC-38-vragenoverzicht-en-antwoordtaken.md). Harde vraag = een vraag waarop de loop niet op het advies mag doorgaan (ASM-239). Vraag n = vraag n in [voorstel-chg-214.md](../voorstel-chg-214.md) §7. Bron: voorstel v0.7; register 0.13 (PRC-27, ACT-27.1..27.7, GOV-45, ASM-235, ASM-236). Visueel: [eindontwerp-voorstel-chg-214.html](../eindontwerp-voorstel-chg-214.html) (loopt achter).

Eerste procesbeschrijving van PRC-27 (tot nu toe alleen register en `.bpmn` m07-vragenpakket), in de gewijzigde vorm van CHG-214.

## Doel en uitkomst
Een vraag van een agent tijdens de bouw houdt de loop niet tegen. Uitkomst: het antwoord uit de bronnen; of de aanbevolen keuze toegepast en vastgelegd; of bij een harde vraag alleen de taak (of het epic) geparkeerd. Niets wordt twee keer gevraagd. De regel uit 0.13 dat een "rode" vraag (blokkerend én risicovol of onomkeerbaar) meteen in de sessie wordt gesteld, vervalt (vraag 11).

## Trigger, start- en eindconditie
Start: een vraag bij een agent: bij de DoR (ACT-31.4), tijdens de bouw (PRC-37 XP7), een ontbrekend ontwerp (ACT-36.1), een eisvraag uit de review (ACT-33.16), Trace of Atlas tijdens een toets, of in PRC-34. Of Carlo start zelf een sessie.
Eind: de agent gaat door; of de taak of het epic is geparkeerd (PRC-38); of, bij een harde vraag zonder epic, staat de vraag als bericht in de sessie en wacht de loop.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: vragende agent (ROL-27, ROL-28, ROL-04; de review via AGT-08), ROL-03 en ROL-04 (geraadpleegd), ROL-02 (AGT-08), ROL-30 (AGT-32), ROL-01 (alleen in een eigen sessie, ACT-27.7). Systemen: Jira, `.devloop/besluiten.md` (enige schrijver AGT-08), de sessie.

## Input en output
Input: de vraag, met taak of epic. Output: BES `besloten` (antwoord); VR met status `aangenomen` en BES `aanname (open)` (toegepaste keuze; zonder epic alleen de BES en een bericht); geparkeerde taak of epic; of BES `open (wacht)` (harde vraag zonder epic).

## Relatie met andere processen
Aangeroepen vanuit PRC-31, PRC-36, PRC-37, PRC-32, PRC-33 en PRC-34. Parkeren via ACT-37.7. VR's en parkeringen naar PRC-38, dat ACT-27.6 ook gebruikt. ACT-25.1 stelt VR's met status `aangenomen` niet opnieuw en herstelt de VR- en BES-teller (hoogste nummer in Jira en `.devloop/besluiten.md` + 1).

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-27.1 | Zelf beantwoorden uit bronnen (ongewijzigd) | vragende agent; geraadpleegd: AGT-09 of AGT-02 (eisen), AGT-03 (ontwerp) | vraag; code, documenten, besluitenlogboek, open VR's | antwoord, of resterende vraag | XV1 |
| ACT-27.8 | Vraag beoordelen: hard of niet | AGT-08 (question-pack, risk-triggers) | resterende vraag; advies van AGT-02 of AGT-03 | hard (uitgangspunt §2a punt 3: onomkeerbaar of risicovol; productkeuze zonder advies; schema, contract of pakket buiten het plan) of aanbevolen keuze (vraag 10: ook een productkeuze met advies) | XV2 |
| ACT-27.9 | Aanbevolen keuze toepassen en vastleggen | AGT-08 (inhoud, VR-nummer), AGT-32 (VR op het epic, `wacht-op-carlo`) | vraag met advies, niet hard | VR-<nr> met status `aangenomen`; zonder epic geen VR maar een bericht in de sessie; de keuze in de opdracht aan de agent | ACT-27.6 |
| ACT-27.6 | Besluit vastleggen (gewijzigd) | AGT-08 (decision-log, BES-nummer), AGT-32 (Jira) | antwoord, toegepaste keuze, harde vraag zonder epic, of besluit uit een sessie of PRC-38 | BES: `besloten`, `aanname (open)` of `open (wacht)` (ASM-236) | XV4 |
| ACT-37.7 | Taak parkeren (PRC-37) | AGT-32 | harde vraag bij een taak of epic | `geparkeerd` op de taak, of op het epic als de vraag bij geen taak hoort | PRC-38 |
| ACT-27.7 | Interactief grillen (ongewijzigd) | ROL-01 met AGT-08 | sessie van Carlo | besluiten | ACT-27.6 |

Vervallen: ACT-27.2, 27.3, 27.4, 27.5 en GOV-45.

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| XV1 | Antwoord gevonden? | ja → ACT-27.6; nee → ACT-27.8 | — |
| XV2 | Harde vraag? | nee → ACT-27.9 (met of zonder epic); ja → XV3 | — |
| XV3 | Hoort de harde vraag bij een taak of een epic? | taak → ACT-37.7; epic zonder taak → ACT-37.7 (epic geparkeerd, vraag 30); geen epic → ACT-27.6 met `open (wacht)` | — |
| XV4 | Harde vraag zonder epic? | nee → agent gaat door; ja → bericht in de sessie, de loop wacht (ASM-236) | — |

Geen GOV in dit proces; het akkoord van Carlo valt onder GOV-49 (PRC-38).

## Uitzonderingen en loops
1. **Dezelfde vraag uit twee banen.** AGT-08 beoordeelt vragen één voor één; de tweede krijgt de bestaande VR.
2. **Aanbevolen keuze blijkt fout.** Antwoordtaak via PRC-38.
3. **Eisvraag uit de review.** Socrates antwoordt; `geblokkeerd` zolang dat duurt; ACT-37.7 haalt het weg bij parkeren.
4. **Jira onbereikbaar.** VR alleen in de sessie en `.devloop/besluiten.md` (ASM-236); na 2 pogingen GOV-37 (ASM-221).
5. Geen terugloop: elke vraag eindigt in één doorgang.

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    S2(["Carlo start een sessie"])
  end
  subgraph vq["Vragende agent (Neo, Trace, Atlas, of de review via AGT-08)"]
    A1["ACT-27.1 Zelf beantwoorden uit bronnen"]
    XV1{"XV1 antwoord gevonden?"}
  end
  subgraph adv["AGT-02 Socrates of AGT-03 Atlas (geraadpleegd)"]
    C1[("antwoord of advies")]
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A8["ACT-27.8 Vraag beoordelen: hard of niet"]
    XV2{"XV2 harde vraag?"}
    XV3{"XV3 bij een taak of epic?"}
    A9["ACT-27.9 Aanbevolen keuze toepassen en vastleggen"]
    A6["ACT-27.6 Besluit vastleggen"]
    XV4{"XV4 harde vraag zonder epic?"}
    A7["ACT-27.7 Interactief grillen"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    AP["ACT-37.7 Taak parkeren"]
  end
  S1(["Vraag of onduidelijkheid bij een agent"]) --> A1
  A1 -.- C1
  A8 -.- C1
  A1 --> XV1
  XV1 -->|"ja"| A6
  XV1 -->|"nee: resterende vraag"| A8 --> XV2
  XV2 -->|"nee"| A9 --> A6
  XV2 -->|"ja"| XV3
  XV3 -->|"taak of epic"| AP --> E2(["Taak of epic geparkeerd: PRC-38; de rest gaat door"])
  XV3 -->|"geen epic"| A6
  A6 --> XV4
  XV4 -->|"nee"| E(["Agent gaat door met het antwoord of de toegepaste keuze"])
  XV4 -->|"ja"| E3(["Bericht in de sessie; de loop wacht"])
  S2 --> A7 --> A6
```

## Aannames en open vragen
- ASM-239: harde grens (uitgangspunt §2a punt 3; vraag 10 voor de productkeuze met advies; vraag 11 voor "rood").
- Een agentstart in dit proces (Socrates of Atlas raadplegen) gaat door de limiet-poort (PRC-37 werkregel 8).
- ASM-242: één schrijver; AGT-08 deelt VR- en BES-nummers uit; ACT-25.1 herstelt de teller.
- ASM-235 vervalt; ASM-236 blijft.
- Uitvoerder van ACT-27.1: register zegt vragende agent, question-pack de hoofdsessie (ongewijzigd uit 0.13).

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-16 | Eerste procesbeschrijving in de vorm van voorstel CHG-214 v0.2 | Socrates (AGT-02) |
| 0.2 | 2026-12-16 | XV-reeks; XV4; "rood meteen" vervalt; ACT-36.1 als bron; epic geparkeerd | Socrates (AGT-02) |
| 0.3 | 2026-12-16 | Vraagnummers van voorstel v0.4 | Socrates (AGT-02) |
| 0.4 | 2026-12-16 | XV2 "nee" ook zonder epic naar ACT-27.9 (agent gaat door); XV4 alleen voor een harde vraag zonder epic; "rood" uitgelegd; harde grens deels uitgangspunt; teller herstellen bij ACT-25.1 | Socrates (AGT-02) |
| 0.5 | 2026-12-16 | Schema, contract of pakket buiten het plan is uitgangspunt (vraag 9 vervalt); agentstarts via de limiet-poort | Socrates (AGT-02) |
| 0.6 | 2026-12-16 | Bron naar voorstel v0.7; `wacht-op-carlo` staat nu in de labeltabel (ASM-244); verder ongewijzigd | Socrates (AGT-02) |
| 0.7 | 2026-12-16 | Status Ter goedkeuring, samen met voorstel v0.11; inhoud ongewijzigd | Socrates (AGT-02) |
| 0.7 | 2026-12-17 | Akkoord van Carlo op voorstel CHG-214 v0.11, status Goedgekeurd; inhoud ongewijzigd | Socrates (AGT-02) |
