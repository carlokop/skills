# PRC-33 – Review afhandelen
Status: **Vervallen (CHG-219, akkoord 2026-12-21, B-210): vervangen door [PRC-39](PRC-39-slice-build.md).** Was Goedgekeurd (2026-12-15, Carlo; B-200, B-201, B-203) · Versie: 1.2

**Legenda:** zie [PRC-30](PRC-30-taken-oppakken.md). AGT-33 poll-subagent · AGT-34 Sentinel cloud · 👀 = de "eyes"-reactie van Sentinel · marker = de verborgen regel `<!-- sentinel:... -->` aan het eind van een uitkomst · head = de laatste commit van de PR · P0..P3 ernst (P0 kritiek, P1 hoog, P2 middel, P3 detail). Bron: [voorstel-chg-208.md](../voorstel-chg-208.md) v0.4 §7.5, [voorstel-chg-209.md](../voorstel-chg-209.md) v0.3, [voorstel-chg-211.md](../voorstel-chg-211.md) v0.3; feiten over Sentinel: [ADR-007](../../10-adr/ADR-007-cloud-sentinel.md).

## Doel en uitkomst
Een taak-PR of de feature-PR door de cloud-Sentinel beoordeeld en hersteld, met hoogstens 2 herstelrondes per PR en nooit twee reviewverzoeken tegelijk.

## Trigger, start- en eindconditie
Start: PR klaar voor review: taak-PR met type code (ACT-32.6), risicotaak-PR met type security na een geslaagde codereview (ACT-33.14), feature-PR met type security (ACT-34.6). Eind: reviewuitkomst vastgelegd; bij een taak-PR na de laatste review `review-geslaagd` en merge in de featurebranch, of terug naar ACT-34.11; of hersteltaak, eisvraag of escalatie.

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02. Rollen: ROL-29 (AGT-34, extern), ROL-30 (AGT-32, AGT-33), ROL-22, ROL-02, ROL-20, ROL-04, ROL-03 (via PRC-27), ROL-27, ROL-01. Systemen: GitHub (Sentinel-App), Jira.

## Input en output
Input: PR, type (code of security), head. Output: reviewuitkomst per review in Jira; bij een taak-PR na de laatste review `review-geslaagd` en merge in de featurebranch; of hersteltaak, eisvraag of escalatie.

## Relatie met andere processen
Na PRC-32 (taak-PR) of als deelproces ACT-34.7 (feature-PR); hersteltaken via PRC-31 en PRC-32; eisvragen via PRC-27; ACT-33.13 start ACT-32.8 voor opvolgers; alle taken geslaagd → PRC-34. Twee features (PRC-35) delen één Sentinel (X15).

## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-33.18 | Oud reviewverzoek nalopen | AGT-32 | label `review-bezig` ouder dan 180 min | op GitHub: nog een job voor dat verzoek (👀, geen uitkomst)? Nee: label weg. Ja: GOV-37 (a) | X18 |
| ACT-33.15 | Reviewverzoek plaatsen | AGT-32 | PR, type, head; geen ander verzoek open (X15) | eigen regel `@<APP_SLUG> <type> review` (override: `parts=<n>`); label `review-bezig` op de taak (taak-PR) of het epic (feature-PR), met een commentaar met tijdstip, type, PR en head (ASM-232) | ACT-33.1, ACT-33.2 |
| ACT-33.1 | Review uitvoeren | AGT-34 (extern) | het verzoek | 👀 bij de wachtrij; één uitkomst met marker, in delen bij meer dan 400 regels (S7); bij een fout een commentaar met fout-marker (na S2) of "Sentinel: ..."; 👀 weg na afloop | ACT-33.2 |
| ACT-33.2 | Op de uitkomst wachten met review-poll | AGT-33 (review-poll) | PR, type, tijdstip van het eerste verzoek, head | per ronde van 30 s eerst uitkomst, skip of fout, dan 👀; meldt uitkomst, skip, `too_big`, fout, 👀 weg zonder uitkomst, geen 👀 binnen 5 min na het eerste verzoek (alleen vóór een nieuw verzoek), of 180 min na het eerste verzoek; na een nieuw verzoek wacht hij op uitkomst of fout, ook zonder 👀 | X1 |
| ACT-33.3 | Reviewverzoek opnieuw plaatsen | AGT-32 | eerste mislukking: geen 👀 binnen 5 min, 👀 weg zonder uitkomst, fout-marker (niet `too_big`) of ONVOLLEDIG | één nieuw verzoek per review; label blijft, tijdstip bijgewerkt | ACT-33.2 |
| ACT-33.4 | Uitkomst normaliseren | AGT-08 (verdict-normalization) | uitkomst met marker | verdict uit de marker; ernst critical = P0, high = P1, medium = P2, low en info = P3; "Open vragen" gesplitst; notities en delen voor Jira; ONVOLLEDIG = `incomplete` of geen geldige marker | X0 |
| ACT-33.17 | Reviewverzoek afsluiten | AGT-32 | einde van het verzoek: genormaliseerde uitkomst, skip met vorige `approved`, `too_big`, tweede mislukking of 180 min | label `review-bezig` weg; commentaar Reviewuitkomst: geslaagd, afgekeurd, onvolledig, overgeslagen, mislukt, tijd op of te groot | X17 |
| ACT-33.11 | Ontwerpafwijking of ontwerpkwestie beoordelen | AGT-03 | "Open vragen" over ontwerp of gewijzigde regel- en ontwerpbestanden, of kwestie uit ACT-33.5; plansecties | aanvaardbaar, code terug, of GOV-38 | X9 |
| ACT-33.16 | Eisvraag doorzetten | AGT-08 | "Open vraag" over eisen of acceptatiecriteria | vraag via PRC-27 naar Socrates; de taak wacht met label `geblokkeerd` (besluit 8 = vraag 8 van model 0.7: alleen de afhankelijke taak staat stil); AGT-32 haalt het label weg na het antwoord; wijkt de code af van een criterium, dan wordt dat een bevinding die altijd hersteld wordt (X2) | X19 |
| ACT-33.5 | P2 en P3 beoordelen | AGT-22 (review-triage) | bevindingen, taakbrief, diff | per bevinding echt, onterecht of bewust; ontwerpkwestie → Atlas; P0/P1 altijd mee in het herstel | X6 |
| ACT-33.6 | Hersteltaak beschrijven | AGT-22 | op te lossen bevindingen | tekst | ACT-33.7 |
| ACT-33.7 | Hersteltaak in Jira zetten | AGT-32 | tekst | taak-PR: "Herstel n" onder het epic, koppeltype `Herstel` naar de oorspronkelijke taak, In Progress, op Carlo; oorspronkelijke taak In Review met `geblokkeerd`. Feature-PR: "Herstel feature n" onder het epic, koppeltype `Herstel` naar het epic, zoals ACT-34.4 (C3). Commentaar op de PR (ASM-223) | PRC-31 |
| ACT-33.9 | Reviewuitkomst vastleggen | AGT-32 | uitkomst, of besluit GOV-37 (d) "doorgaan zonder deze review" | Jira-commentaar per review: type, head, geslaagd of bewust overgeslagen, overgeslagen P2/P3 met reden, notities en delen | X13 |
| ACT-33.14 | Securityreview vragen | AGT-32 | risicotaak; codereview voor deze head geslaagd of bewust overgeslagen; security voor deze head nog niet geslaagd of overgeslagen (ASM-233) | type security | X15 |
| ACT-33.19 | Taak review-geslaagd zetten | AGT-32 | alle reviews voor deze head geslaagd of bewust overgeslagen; taak-PR | `review-geslaagd` op de oorspronkelijke taak; hersteltaak Done en `geblokkeerd` weg; hersteltaken tellen niet mee in X7 en PRC-34 | X12 |
| ACT-33.10 | Taak in de featurebranch mergen | AGT-32 (taak-merge) | taakbranch; featurebranch nergens uitgecheckt (`git worktree list --porcelain`) | merge-commit zonder checkout, push met een expliciete refspec naar dezelfde branchnaam (ADR-008 besluit 7, C4) | X11 |
| ACT-33.12 | Mergeconflict oplossen | bouwer van de taak (AGT-30 of AGT-21), ook bij een risicotaak; bij een taak van Neo-licht AGT-30 | conflict | featurebranch in de taakbranch, conflict opgelost, commit | ACT-31.7 (Tests), daarna PRC-32 |
| ACT-33.13 | Wachtende opvolgers vrijgeven | AGT-32 | taken met `wacht-op-voorganger` waarvan de voorganger nu in de featurebranch zit | label weg; ACT-32.8 per opvolger | X7; PRC-32 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| X15 | Ander reviewverzoek open (label `review-bezig` in het Jira-project)? | nee → ACT-33.15; ja, jonger dan 180 min → wachten; ja, ouder → ACT-33.18 | — |
| X18 | Oud verzoek nog open op GitHub? | nee → label weg, X15; ja → GOV-37 (a) | — |
| X1 | Uitkomst van de poll | geen 👀 binnen 5 min na het eerste verzoek → ACT-33.3; fout of 👀 weg zonder uitkomst → X16; skip met vorige niet `approved` (onvolledig) → X16; skip met vorige `approved`, of `too_big`, of 180 min → ACT-33.17; geldige uitkomst → ACT-33.4; GitHub niet bereikbaar (gh_fout): de eerste keer blijft het label, wachten, Carlo melden en opnieuw pollen (ACT-33.2); de tweede keer → GOV-37 (a) | — |
| X16 | Al een nieuw verzoek gedaan? | nee → ACT-33.3; ja → ACT-33.17 (tweede mislukking) | — |
| X0 | Verdict | `incomplete` of geen geldige marker: nog geen nieuw verzoek → ACT-33.3, anders → ACT-33.17; `approved` of `changes` → ACT-33.17 | — |
| X17 | Waarom afgesloten? | tweede mislukking of 180 min → GOV-37 (a); `too_big` → GOV-37 (d); skip met vorige `approved` → ACT-33.9; `approved` of `changes` → X8 | — |
| X8 | Open vragen? | alleen ontwerp of regelbestanden → ACT-33.11; eisen (eventueel ook ontwerp) → ACT-33.16; geen → X2 | — |
| X19 | Ook ontwerpvragen? | ja → ACT-33.11; nee → X2 | — |
| X9 | Besluit Atlas | aanvaardbaar → X2; code terug → ACT-33.6; grote afwijking of gat → GOV-38 | — |
| X2 | Bevindingen en rondes | geen → ACT-33.9; alleen P2/P3 na 2 rondes → ACT-33.9 (overslaan met reden); P0/P1 na 2 rondes → GOV-37 (b); nog geen 2 rondes → ACT-33.5 | — |
| X6 | Iets op te lossen? | ja → ACT-33.6; nee → ACT-33.9 | — |
| X13 | Nog een review nodig voor deze head? | ja (risicotaak, security nog niet geslaagd of overgeslagen) → ACT-33.14; nee → X10 | — |
| X10 | Taak-PR of feature-PR? | feature-PR → ACT-34.11; taak-PR → ACT-33.19 | — |
| X12 | Featurebranch ergens uitgecheckt? | ja → GOV-37 (c); nee → ACT-33.10 | — |
| X11 | Uitkomst taak-merge | conflict → ACT-33.12; race → ACT-33.10 nog één keer, de tweede keer → GOV-37 (c); gemerged → ACT-33.13 | — |
| X7 | Alle taken (zonder hersteltaken) review-geslaagd? | ja → PRC-34; nee → wachten | — |
| GOV-37 (a) | Review mislukt, 180 min verstreken of oud verzoek loopt nog | opnieuw vragen → X15; stoppen → einde | — |
| GOV-37 (b) | P0 of P1 na 2 rondes | extra ronde, met Neo-diep (C1) → ACT-33.6; stoppen → einde; securitybevinding houden → GOV-47 | — |
| GOV-47 | Open securityrisico accepteren (vanuit GOV-37 b) | akkoord → ACT-33.9: de review telt voor deze head als overgeslagen met die reden | afwijzing → ACT-33.6 (herstel) |
| GOV-37 (c) | Featurebranch uitgecheckt, of taak-merge twee keer race | opnieuw → X12; stoppen → einde | — |
| GOV-37 (d) | Wijziging te groot (`too_big`, meer dan 4000 regels) | opsplitsen → Atlas en de loop delen de feature in twee feature-PR's; eenmalige override met meer delen → X15; doorgaan zonder deze review → ACT-33.9 (telt voor deze head als gedaan, risico voor Carlo) | — |
| GOV-38 | Planafwijking | aanvaard → X2; code terug → ACT-33.6; planwijziging of stoppen → einde | — |

## Uitzonderingen en loops
Per review hoogstens één nieuw verzoek. De eerste mislukking (geen 👀 binnen 5 min na het eerste verzoek, 👀 weg zonder uitkomst, een fout-marker of ONVOLLEDIG) geeft dat ene nieuwe verzoek. Daarna is een ontbrekende 👀 geen mislukking: het nieuwe verzoek kan stil genegeerd zijn omdat de eerste job nog loopt; de loop wacht op een uitkomst of fout. Een tweede fout-marker, 👀 weg zonder uitkomst of ONVOLLEDIG geeft GOV-37 (a). Geen uitkomst 180 min na het eerste verzoek: GOV-37 (a). Nooit twee verzoeken tegelijk, ook niet over features heen (X15, ASM-232); een label `review-bezig` ouder dan 180 min wordt op GitHub nagelopen (ACT-33.18), zodat X15 niet eeuwig wacht. Elk pad waarop het verzoek eindigt, loopt via ACT-33.17 (label weg); bij een nieuw verzoek binnen dezelfde review (ACT-33.3) blijft het label staan; een nieuw verzoek na een escalatie of override gaat weer via X15. Na `changes` reviewt Sentinel de hele PR opnieuw als er van dat type nog geen `approved` is, anders vanaf de laatste geslaagde review. "Gedaan" geldt per head: een nieuwe commit maakt eerdere uitkomsten ongeldig. ACT-33.1 is extern (de cloud-Sentinel, geen agent die de loop start). Er is geen terugval op de lokale Sentinel. Teller per taak-PR = aantal hersteltaken met de koppeling `Herstel` ("is herstel van"); bij de feature-PR alleen de hersteltaken met `Bron: securityreview` (ASM-223); na een besluit bij GOV-37 begint de teller opnieuw.

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G37a{{"GOV-37 Escalatie: review mislukt, 180 min verstreken of oud verzoek loopt nog"}}
    G37b{{"GOV-37 Escalatie: P0 of P1 na 2 rondes"}}
    G37c{{"GOV-37 Escalatie: featurebranch uitgecheckt of taak-merge twee keer race"}}
    G37d{{"GOV-37 Escalatie: wijziging te groot voor de review"}}
    G38{{"GOV-38 Planafwijking beslissen"}}
    G47{{"GOV-47 Open securityrisico accepteren"}}
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A4["ACT-33.4 Uitkomst normaliseren"]
    A16["ACT-33.16 Eisvraag doorzetten (PRC-27)"]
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
  subgraph neo["AGT-30 Neo of AGT-21 Neo-diep (bouwer van de taak)"]
    A12["ACT-33.12 Mergeconflict oplossen"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A18["ACT-33.18 Oud reviewverzoek nalopen"]
    A15["ACT-33.15 Reviewverzoek plaatsen"]
    P1{"+"}
    A3["ACT-33.3 Reviewverzoek opnieuw plaatsen"]
    A17["ACT-33.17 Reviewverzoek afsluiten"]
    A7["ACT-33.7 Hersteltaak in Jira zetten"]
    A9["ACT-33.9 Reviewuitkomst vastleggen"]
    A14["ACT-33.14 Securityreview vragen"]
    A19["ACT-33.19 Taak review-geslaagd zetten"]
    A10["ACT-33.10 Taak in de featurebranch mergen"]
    A13["ACT-33.13 Wachtende opvolgers vrijgeven"]
  end
  S(["PR klaar voor review, met type code of security"]) --> X15{"ander reviewverzoek open (label review-bezig)?"}
  X15 -.->|"ja, jonger dan 180 min: wachten"| X15
  X15 -->|"ja, ouder dan 180 min"| A18 --> X18{"oud verzoek nog open op GitHub?"}
  X18 -->|"nee: label weg"| X15
  X18 -->|"ja"| G37a
  X15 -->|"nee"| A15 --> P1
  P1 --> A1
  P1 --> A2 --> X1{"uitkomst van de poll"}
  X1 -->|"geen 👀 binnen 5 min na het eerste verzoek"| A3
  X1 -->|"fout of 👀 weg zonder uitkomst"| X16{"al een nieuw verzoek gedaan?"}
  X1 -->|"geen nieuwe commits, vorige niet approved: onvolledig"| X16
  X16 -->|"nee"| A3 --> A2
  X16 -->|"ja"| A17
  X1 -->|"geen nieuwe commits met vorige approved, of te groot"| A17
  X1 -->|"180 min na het eerste verzoek"| A17
  X1 -.->|"GitHub niet bereikbaar, eerste keer: wachten en melden"| A2
  X1 -->|"GitHub niet bereikbaar, tweede keer"| G37a
  X1 -->|"geldige uitkomst"| A4 --> X0{"verdict"}
  X0 -->|"incomplete of geen geldige marker, nog geen nieuw verzoek"| A3
  X0 -->|"incomplete of geen geldige marker, al een nieuw verzoek"| A17
  X0 -->|"approved of changes"| A17
  A17 --> X17{"waarom afgesloten?"}
  X17 -->|"tweede mislukking of 180 min"| G37a
  X17 -->|"te groot: too_big"| G37d
  X17 -->|"geen nieuwe commits, vorige approved"| A9
  X17 -->|"approved of changes"| X8{"open vragen?"}
  X8 -->|"alleen ontwerp of regelbestanden"| A11 --> X9{"besluit Atlas"}
  X8 -->|"eisen, eventueel ook ontwerp"| A16
  A16 -.->|"antwoord"| X19{"ook ontwerpvragen?"}
  X19 -->|"ja"| A11
  X19 -->|"nee"| X2
  X8 -->|"geen"| X2
  X9 -->|"aanvaardbaar: geen of kleine afwijking binnen het plan"| X2
  X9 -->|"code terug"| A6
  X9 -->|"grote afwijking of gat in het plan"| G38
  X2{"bevindingen en rondes"}
  X2 -->|"geen bevindingen"| A9
  X2 -->|"alleen P2 of P3, al 2 rondes"| A9
  X2 -->|"P0 of P1, al 2 rondes"| G37b
  X2 -->|"bevindingen, nog geen 2 rondes"| A5 --> X6{"iets op te lossen?"}
  A5 -.->|"ontwerpkwestie"| A11
  X6 -->|"ja"| A6
  X6 -->|"nee"| A9
  A6 --> A7 --> E1(["Herstel via PRC-31, 32 en een nieuwe review op dezelfde PR"])
  A9 --> X13{"nog een review nodig voor deze head?"}
  X13 -->|"ja: risicotaak, security nog niet geslaagd of overgeslagen"| A14 --> X15
  X13 -->|"nee"| X10{"taak-PR of feature-PR?"}
  X10 -->|"feature-PR"| E5(["Terug naar PRC-34, ACT-34.11"])
  X10 -->|"taak-PR"| A19 --> X12{"featurebranch ergens uitgecheckt?"}
  X12 -->|"ja"| G37c
  X12 -->|"nee"| A10 --> X11{"uitkomst taak-merge"}
  X11 -->|"conflict"| A12 --> E7(["Via ACT-31.7 op Tests, daarna PRC-32 en 33: nieuwe commit vraagt nieuwe review"])
  X11 -.->|"race, eerste keer: opnieuw"| A10
  X11 -->|"race, tweede keer"| G37c
  X11 -->|"gemerged"| A13 --> X7{"alle taken zonder hersteltaken review-geslaagd?"}
  A13 -.->|"opvolger"| E9(["PRC-32, ACT-32.8 voor de opvolger"])
  X7 -->|"ja"| E2(["PRC-34"])
  X7 -->|"nee"| E3(["Wachten op de andere taken"])
  G37a -.->|"opnieuw vragen"| X15
  G37a -->|"stoppen"| E4(["Taak of feature gestopt"])
  G37b -.->|"extra ronde, met Neo-diep"| A6
  G37b -->|"stoppen"| E4
  G37b -->|"securitybevinding houden"| G47
  G47 -->|"akkoord: telt als overgeslagen"| A9
  G47 -.->|"afwijzing: herstel"| A6
  G37c -.->|"opnieuw na vrijgeven"| X12
  G37c -->|"stoppen"| E4
  G37d -->|"opsplitsen"| E10(["Atlas en de loop delen de feature in twee feature-PR's"])
  G37d -.->|"eenmalige override met meer delen"| X15
  G37d -->|"doorgaan zonder deze review, telt voor deze head als gedaan"| A9
  G38 -.->|"afwijking aanvaard"| X2
  G38 -.->|"code terug naar plan"| A6
  G38 -->|"planwijziging of stoppen"| E4
```

Opmerkingen bij het diagram:
- Bij G37a "stoppen" is het label `review-bezig` al weg (ACT-33.17). Bij een oud verzoek dat nog loopt (X18) blijft het staan tot Carlo kiest; dan is alleen "stoppen" of "wachten tot de job klaar is" zinvol ("opnieuw vragen" wordt stil genegeerd zolang die job loopt). Bij "stoppen" haalt AGT-32 het label weg.
- Een skip-melding ("geen nieuwe commits") terwijl de vorige marker voor die head niet `approved` is, telt als ONVOLLEDIG (X1 → X16).
- Antwoordt Socrates op een eisvraag (ACT-33.16) dat de code afwijkt van een acceptatiecriterium, dan komt dat als bevinding in X2 en wordt het altijd hersteld, zoals P0/P1 (een niet gehaald criterium is niet geslaagd, besluit 12c van 0.7).

## Aannames en open vragen
ASM-214, ASM-218, ASM-223, ASM-224, ASM-232, ASM-233; OPEN-230 (slug en account). Feiten over Sentinel: ADR-007.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0 | 2026-12-14 | Opgenomen uit voorstel CHG-208 v0.4 na akkoord (B-200) | Socrates (AGT-02) |
| 1.1 | 2026-12-14 | Rechtzetting volgens ADR-007 en ADR-008 (CHG-209, B-201): verzoek plaatsen en afsluiten in PRC-33, één verzoek tegelijk, 👀 binnen 5 min, wachten tot 180 min, securityreview na geslaagde codereview, ONVOLLEDIG, too_big, Open vragen gesplitst | Socrates (AGT-02) |
| 1.2 | 2026-12-15 | C3 hersteltaak van de feature-PR; C1 Neo-diep na GOV-37 (b); C4 refspec bij taak-merge; Reviewuitkomst; teller per bron; GOV-47 bij GOV-37 (b), GitHub niet bereikbaar, race bij taak-merge; de bouwer lost het conflict op (CHG-211, B-203) | Socrates (AGT-02) |
