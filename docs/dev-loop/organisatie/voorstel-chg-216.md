# Voorstel CHG-216 – Testen op drie niveaus: per taak, tussen taak en voorganger, en de DoD van de feature bij het afsluiten

Status: Goedgekeurd (2026-12-18, Carlo) · Versie: 0.3 · Datum: 2026-12-17 · Door: Socrates (AGT-02)
Bouwt op (Goedgekeurd, nog niet doorgevoerd): [voorstel-chg-215.md](voorstel-chg-215.md) v0.9 en [voorstel-chg-214.md](voorstel-chg-214.md) v0.11. Raakt verder: `processen/PRC-34-feature-integratie.md` v1.3, `processen/PRC-32-test-en-plantoets.md` v1.3 (ACT-32.2, 32.5, 32.8, op de tekst van CHG-214 en CHG-215 §9.1), `register.yaml` 0.13, model 1.0 `organisatie/processen/PRC-02-backlog-vullen.md` v1.0.20 (met de rijen van CHG-215 §7.3), [ADR-010](../10-adr/ADR-010-itemplan-en-jira-als-bron.md) (Geaccepteerd) en de bouwspecificatie `werkmiddelen-staging/itemplan/SPEC.md`, ADR-007, ADR-008 en ADR-009, [voorstel-chg-213.md](voorstel-chg-213.md) §4 punt 8 (Goedgekeurd). In model 1.0 wordt dit CHG-085 (= dev-loop CHG-216).

**Legenda:**
- **Agents:** AGT-03 Atlas; AGT-08 hoofdsessie; AGT-31 Trace (model 1.0 AGT-07); AGT-22 Morpheus, tech lead (model 1.0 AGT-11); AGT-32 backlog-manager (model 1.0 AGT-12); AGT-30 Neo.
- **Rollen:** ROL-01 Carlo; ROL-02 regie; ROL-04 systeemarchitect; ROL-28 tester (model 1.0 ROL-07); ROL-20 tech lead (model 1.0 ROL-10); ROL-30 backlog- en integratiebeheer (model 1.0 ROL-11).
- **Stappen:** ACT-02.x en G-02.x: stap en beslispunt in PRC-02 van model 1.0 (Loop 1); ACT-3x.x en X/XP: stap en beslispunt in de dev-loop (Loop 2). GOV-18 akkoord backlog per slice; GOV-37 escalatie; GOV-38 planafwijking; GOV-42 merge van de feature.
- **Termen:**
  - **voorgangerstest** = integratietest waarin een taak de echte code van een voorganger uit "Afhankelijk van" gebruikt, zonder mock;
  - **inhoudelijke afhankelijkheid** = de taak gebruikt code of contract van de voorganger (tegenover een afhankelijkheid op gedeelde bestanden, of de volgorde frontend vóór backend van PRC-36);
  - **featurecriterium** = criterium dat pas te toetsen is als meer dan één taak van de feature gemerged is; ID `<slice>-F<n>`; samen de **DoD van de feature**, in het epic;
  - **featuretest** = test van Trace voor een featurecriterium, op de featurebranch;
  - **epic-item** = het epic als item voor `itemplan`, met item-ID `<slice>-EPIC`;
  - **snelle set** en **volledige set** = de gates (commando's van het project) die de gate-runner draait (§6.3); **e2e-test** = test die de hele app via de browser doorloopt;
  - deel A / deel B = de twee delen van het testplan van `testplan-economy` (CHG-215 legenda);
  - vingerafdruk, itemconcept, epicconcept: zoals in CHG-215 en ADR-010.
- ASM aanname, OPEN open vraag, CHG wijziging, B besluit van Carlo, FND bevinding.

## 1. Aanleiding
Wens van Carlo (2026-12-17, letterlijk):
1. "Wat ik zou willen is, we hebben een feature. Daarvoor hebben we in principe een epic met daarin de definition of done. Dat zijn in principe denk ik de integratietests. Daaronder hangen zeg maar meerdere taken die allemaal aparte testen hebben, maar die vallen niet onder de integratietest voor de hele feature. Dit zouden we in principe pas kunnen testen als alle taken van de feature geïmplementeerd zijn."
2. "in principe zou dit moeten op het moment dat alle taken geïmplementeerd zijn en wij de feature willen afsluiten en daardoor moeten wij trace nog een keer laten controleren of de definition of done voor de hele feature gedaan is."
3. Vraag van Carlo (weergegeven door de hoofdsessie): zijn integratietests tussendoor, na elke merge, wel nodig zolang nog niet alle taken klaar zijn? "Laat Socrates hier even over nadenken."
4. Beeld van Carlo (letterlijk, deel): "Vervolgens beginnen we overnieuw en we kunnen dan de taken doen die afhankelijk zijn van de taken die we net geïmplementeerd hebben. […] Maar op dit moment zouden we ook een integratietest kunnen doen tussen twee taken. […] totdat we uiteindelijk helemaal klaar zijn met de hele feature en dan doen we de integratietest voor de hele feature." Besluit: "ja, neem de voorgangerstest op in versie 0.2".

Samengevat: per taak testen (zoals nu), tussen een taak en haar voorgangers zodra ze samen bestaan, en de hele feature bij het afsluiten.

## 2. Analyse
### 2.1 Het gat (feiten)
| Wat | Waar | Gevolg |
| --- | --- | --- |
| Trace test per taak, tegen de criteria van die taak | ACT-02.63 (deel A per item), ACT-32.2 | een AC dat over meerdere taken loopt, test niemand als geheel; of een taak de echte code van haar voorganger goed gebruikt, staat in geen testplan |
| Na elke merge draaien gates op de featurebranch | ACT-37.11 (CHG-214) | alleen bestaande tests; er komt geen test bij |
| De featuretest toetst "criteria van alle taken" | ACT-34.3, `references/feature.md` r.7 | herhaling van de taakcriteria; geen criteria van de feature zelf |
| Het epic heeft alleen het doel van de slice | ASM-101 (model 1.0), CHG-215 §8 | geen DoD van de feature |
| Atlas schrijft per use case een testplan (scenario's van de use case als geheel, foutgevallen, NFR) | `architect-implementation-plan` §8; CHG-215 §4 en §6 (eigenaar Atlas) | dat plan voert in Loop 2 niemand uit (FND-281) |
| Morpheus splitst per werkpakket, vaak per laag | CHG-215 §4, ASM-102 | het gat is reëel: een use case loopt bijna altijd over meerdere taken |
| Een opvolger start pas na de merge van zijn voorganger | CHG-214 §2a punt 1 ("opvolger pas na merge") | bij de test van een taak staat de code van haar voorgangers al in haar taakbranch: een voorgangerstest kost geen extra stap of wachttijd |

### 2.2 Wat draait er nu na elke merge (bij Carlo's vraag 3)
- De gate-runner draait geen eigen lijst. Hij draait de regels `controlecommando:` uit de taakbrief en de opties `--gate` (`gate-runner.py` r.220-236). De allowlist (`~/.config/devloop/allowlist-<project>.json`) keurt commando's alleen goed (`exact`); ze bepaalt niet wat draait (CHG-213 §4 punt 8).
- Per taak (ACT-31.6, ACT-32.8) komt de set uit de taakbrief. Dat blijft.
- Voor ACT-30.10 (basis toetsen) en ACT-37.11 (na elke merge, ook na ACT-30.12) zegt CHG-214 niet welke commando's draaien (FND-280). Dit voorstel vult dat gat (§6.3).
- Wat daar draait, is een **regressiecontrole** (bouwt het, slagen de bestaande tests), geen integratietest van de feature. Die is nodig: XP16 laat opvolgers pas starten op een groene basis, en je ziet direct welke merge iets brak. Ze kost geen agent.
- Wel zonde: e2e-tests na elke merge. De volgende merge wacht op de uitslag van de vorige (XP15, M4), dus een trage set houdt de hele taakstroom op.
- De UI-controles in de browser (ACT-36.5, PRC-36) lopen niet via de gate-runner en vallen hier buiten.

**Oordeel:** na elke merge een snelle set, bij het afsluiten de volledige set. Drie aanscherpingen op het advies van de hoofdsessie:
1. De snelle set bevat **alle** bestaande tests die geen browser nodig hebben, ook de voorgangerstests van eerder gemergde taken; anders ziet XP16 een regressie in een ander deel pas aan het eind.
2. Kan een project geen onderscheid maken, dan is de volledige set gelijk aan de snelle. Dat is het gedrag van nu.
3. De lijsten staan in de allowlist van het project buiten de repo, met de letterlijke commando's door Carlo goedgekeurd, zoals `dev_server` (CHG-213 §4 punt 8). Een bouwer kan ze niet wijzigen.

### 2.3 Niet gekozen
- **Featuretests tussendoor**, zodra de taken van één featurecriterium gemerged zijn: meer Trace-starts en een featureworktree tijdens de taakstroom. De voorgangerstest dekt het paarsgewijze deel; de rest wil Carlo bij het afsluiten (wens 2).
- **Een aparte taak "featuretests" in het backlog**, gebouwd door Neo: de bouwer zou dan zijn eigen werk testen. Trace schrijft de tests (wens 2).
- **Voorgangerstest als aparte stap na de merge van de opvolger**: kost een extra Trace-start per koppeling. In ACT-32.2 staat de voorganger er al.

## 3. Kern
| # | Nu (CHG-214 + CHG-215) | Straks (CHG-216) |
| --- | --- | --- |
| 1 | Deel A per taak: alleen de criteria van de taak | Erbij: per inhoudelijke voorganger één voorgangerstest, met de echte code van de voorganger, geen mock; per andere afhankelijkheid een rij "n.v.t." met reden |
| 2 | ACT-32.2 test de taak | Erbij: de voorgangerstests, in dezelfde testronde. Wijkt de voorganger af van zijn eigen plan: een hersteltaak, de taak wacht en neemt daarna de herstelde code over (ACT-32.8) |
| 3 | Epic: doel van de slice | Epic: ook de DoD van de feature: featurecriteria met bron (AC-ID, of een scenario uit §8 van het plan dat Atlas als `feature` markeert) en per criterium een rij deel A van Trace; onder de vingerafdruk. De loop schrijft niets meer in de beschrijving van het epic |
| 4 | ACT-02.54 controleert criteria per taak | Erbij: elk AC van de use cases van de slice hoort bij een taak óf bij het epic; elke afhankelijkheid heeft precies één rij (test of "n.v.t.") |
| 5 | GOV-18 keurt de items goed | Erbij: de DoD van de feature en de voorgangersrijen |
| 6 | ACT-34.3: Trace test de criteria van alle taken | ACT-34.3: Trace schrijft de featuretests, de volledige set draait, dezelfde Trace toetst elk featurecriterium. Zakt iets: de bestaande route (ACT-34.4, X5) |
| 7 | Na elke merge: gates, set niet vastgelegd | Na elke merge en bij basis toetsen: de snelle set (met de voorgangerstests). Bij het afsluiten: de volledige set |

## 4. Loop 1 (model 1.0, PRC-02, op de rijen van CHG-215 §7.3)
| ID | Stap | Wie | Na CHG-215 | Straks |
| --- | --- | --- | --- | --- |
| ACT-02.9 | Implementatieplan opstellen | AGT-03 | werkpakketten, klassediagram | erbij: in §8 van het plan (per use case) krijgt elk scenario een nummer `S<n>` en een markering: `WP-<n>` (getest in een taak) of `feature` (pas te toetsen na meer taken) (ASM-156) |
| ACT-02.63 | Testplan deel A opstellen | AGT-07 Trace, één run per slice, na alle ACT-02.62 | per criterium van elk item | **Invoer erbij:** de use cases van de slice, §8 van het plan, en per taak "Afhankelijk van" met het contract en het klassediagram (bij een voorganger in een andere slice ook het contract en het klassediagram van die slice). **Erbij:** (a) per taak, per regel "Afhankelijk van: <item-ID>" precies één rij met bron `voorganger <item-ID>` (ASM-157): bij een inhoudelijke afhankelijkheid een voorgangersrij (niveau integratie, case-type, één regel scenario waarin de taak de echte code van de voorganger gebruikt, afgeleid uit de reden en de gebruikte signatuur; bij een frontendtaak die van haar backendtaak afhangt een contracttest zonder browser); bij een afhankelijkheid op gedeelde bestanden of de volgorde van PRC-36 een rij "n.v.t." met reden; (b) één rij per bron van een featurecriterium: elk AC van de use cases van de slice dat geen taakcriterium is, en elk scenario in §8 met de markering `feature`; bron AC-ID of `<UC-NN> §8 S<n>`. Zelfde run en eindbericht; geen bestanden of tests (ASM-135 blijft) |
| ACT-02.11 | Backlog-items maken | AGT-11 Morpheus | itemconcepten en epicconcept | erbij: de rijen van (a) letterlijk in deel A van de taak; het epicconcept als epic-item `.devloop/plan-<slice>/<slice>-EPIC.md`, met de sectie "DoD van de feature" (§5): Morpheus koppelt elke rij van (b) aan een featurecriterium `<slice>-F<n>`, met bron, criterium en de taken die het samen leveren |
| ACT-02.54 | Backlog gereed controleren | AGT-08 | met `itemplan` over de concepten van het hele epic | erbij: elke regel "Afhankelijk van: <item-ID>" (niet "geen") heeft precies één rij met bron `voorganger <item-ID>`: niveau integratie, of "n.v.t." met reden; "Mag parallel met" heeft geen rij; elk AC van de use cases van de slice staat bij een taak óf als featurecriterium; elk scenario met `feature` staat als featurecriterium; elk featurecriterium heeft een rij deel A; het epic-item is machineleesbaar en onder de tekengrens |
| G-02.17 | Backlog gereed? | AGT-08 | routes per soort | erbij: ontbrekende of dubbele rij voor een afhankelijkheid, ontbrekende rij of bron → ACT-02.63; ontbrekend of verkeerd featurecriterium → ACT-02.11; een AC zonder taak dat een taak nodig heeft, of een scenario zonder markering → ACT-02.9 |
| PRC-03 | Toets door Atlas | AGT-03 | concepten van items en epic | erbij: de voorgangersrijen tegen het contract en het klassediagram, en elke rij "n.v.t." op haar reden (is de afhankelijkheid echt niet inhoudelijk?); de featurecriteria tegen §8 van het plan en de use cases; het epic-item |
| GOV-18 | Akkoord backlog per slice | ROL-01 | items, pakketten, afgeleide criteria, model | erbij: de DoD van de feature (ASM-154); de voorgangersrijen staan in deel A en vallen onder het bestaande akkoord |
| ACT-02.60 | Items in Jira zetten | AGT-12 | epic met de naam van de planbranch (CHG-215 §7.1 punt 4) | het epic met de beschrijving uit het epic-item, titel `<slice>-EPIC – <doel>`; de naam van de planbranch als commentaar `Planbranch: <naam>`, niet in de beschrijving (ASM-155) |
| ACT-02.61 | Terugleescontrole en vingerafdruk | AGT-08 | over alle items van het epic | erbij: het epic-item, met `itemplan vergelijk`; vingerafdruk over de hele beschrijving, in een GOV-18-commentaar op het epic en een lokale kopie, zoals bij items (ADR-010 besluit 2) |
| ASM-101 | Epic per slice | — | titel `<slice> <korte titel>`, doel van de slice in de beschrijving | titel `<slice>-EPIC – <doel>`; in de beschrijving erbij de sectie "DoD van de feature" (§5) |

Bij een planwijziging (CHG-215 §7.4) geldt hetzelfde: verandert een featurecriterium, dan is het epic-item een geraakt item (GOV-18 voor het epic, nieuwe vingerafdruk); verandert een voorganger, dan krijgt de taak een nieuwe rij.

## 5. Epic in Jira: sectie "DoD van de feature"
| Veld | Eigenaar | Inhoud |
| --- | --- | --- |
| ID | Morpheus | `<slice>-F<n>` |
| Bron | Trace (ACT-02.63) | AC-ID uit de use case, of `<UC-NN> §8 S<n>` |
| Criterium | Morpheus | letterlijk uit de bron |
| Taken | Morpheus | de item-ID's die samen het criterium leveren |
| Deel A | Trace | niveau, case-type, één regel scenario |

- Machineleesbaar zoals de items (ADR-010 besluit 4): één yaml-blok met `item: <slice>-EPIC` en `soort: epic`. Het formaat is een doorvoereis.
- **De loop schrijft niets in de beschrijving van het epic** (ASM-155, ASM-273): planbranch als commentaar `Planbranch: <naam>`, basis-sha als commentaar `Basis: <sha>` (het laatste geldt), "vrijgave open" als label `vrijgave-open`. Zo dekt de vingerafdruk de hele beschrijving.

## 6. Loop 2
### 6.1 PRC-32 en PRC-37: voorgangerstest in de testronde (op de tekst van CHG-214 en CHG-215 §9.1)
| ID | Na CHG-214/215 | Straks |
| --- | --- | --- |
| ACT-32.2 | deel A uit de taakbrief van Trace; deel B na het lezen van de code; tests schrijven en draaien; in dezelfde Trace-sessie als ACT-32.4 | erbij: Trace schrijft en draait per voorgangersrij een voorgangerstest in de taakworktree, in dezelfde testronde. De voorganger is al gemerged (opvolger pas na merge, CHG-214 §2a punt 1). Een voorganger in een ander epic telt alleen als zijn code in de basis van de featurebranch zit (vraag 8); staat ze er niet in, dan start de taak niet en wacht ze volgens de bestaande regel PRC-30 X7 ("opvolger pas na merge"); er is dan geen FAIL-VOORGANGER. Geen mock van de voorganger. Per voorganger: **PASS**; **FAIL** (fout in de taak); **FAIL-VOORGANGER** (strikt: de voorganger wijkt af van zijn eigen AC, contract of klassediagram); **SKIP** (alleen met verwijzing naar een bestaande groene test die de echte code van de voorganger zonder mock gebruikt); **NIET GETEST** (door de omgeving: storingsroute; anders telt het als gezakt). Bij FAIL-VOORGANGER commit Trace de falende voorgangerstest op de taakbranch, vóór `wacht-op-voorganger`. Rapportkop `## voorganger <item-ID>` |
| XP11 (PRC-37) | uitkomst test: geslaagd → ACT-32.4; gezakt → ACT-37.6 | geslaagd → ACT-32.4 (zoals nu). FAIL, of NIET GETEST anders dan door de omgeving → ACT-37.6 (zoals nu). NIET GETEST door de omgeving → de storingsroute van de test (telt bij "Trace-uitval 3", werkregel 7). **FAIL-VOORGANGER** (alleen) → de route van ASM-275 hieronder. **Twijfel** (beide volgen het plan en het werkt toch niet, of niet te zeggen waar de fout zit) → ACT-32.5 met de bevinding. **Gemengd** (FAIL én FAIL-VOORGANGER in één ronde) → AGT-32 maakt de hersteltaak voor de voorganger meteen aan (ACT-34.4), en de taak gaat eerst voor haar eigen fout naar ACT-37.6; vóór de volgende testronde (XP6) wacht ze op de hersteltaak, zoals hieronder |
| Route FAIL-VOORGANGER (ASM-275, vraag 7) | — | (1) AGT-32 haalt `in-test` weg (eigen opdracht, zoals bij XP12 nee); de taak blijft op status Tests en krijgt `wacht-op-voorganger`; ACT-37.13 kiest haar niet. (2) ACT-34.4: hersteltaak "Herstel feature n" met `Bron: voorgangerstest <voorganger-item-ID>`, `herstel-voorrang`, en als criterium het testpad, het commando en de uitvoer van de falende test; de hersteltaak wijzigt geen publiek contract zonder Atlas. Is er al een open hersteltaak met die bron, dan geen tweede: de taak krijgt een koppeling naar de open hersteltaak. (3) AGT-32 zet de koppeling "taak wordt geblokkeerd door hersteltaak"; ACT-30.11 leest en accepteert haar. (4) Na de merge van de hersteltaak en groene gates haalt ACT-33.13 `wacht-op-voorganger` weg. (5) **ACT-32.8**: AGT-32 merget de featurebranch in de taakbranch, in de bestaande taakworktree; de gates draaien met `--basis <merge-sha>^2` (ADR-008 punt 5); X7: conflict → ACT-33.12; rood → ACT-32.3; groen → ACT-32.1 (na XP6) en opnieuw ACT-32.2. (6) De ronde met FAIL-VOORGANGER telt niet mee voor "tests 3". Grens: die van het integratieherstel (ASM-247), daarna epic geparkeerd |
| ACT-32.5 | afwijking beoordelen (Atlas) | invoer erbij: de bevinding van een voorgangerstest |
| XP13 | aanvaardbaar, code terug, grote afwijking (CHG-215 §9.1) | vierde uitkomst: **fout in de voorganger** → de route FAIL-VOORGANGER vanaf (1). Volgen taak en voorganger allebei het plan en werkt het toch niet, dan is het een grote afwijking (ACT-37.7 en planwijziging, GOV-38), geen hersteltaak. Bij een zakkende test is "aanvaardbaar" gelijk aan "code terug" (→ ACT-37.6) |
| ACT-30.11 (ASM-257) | geen nieuwe afhankelijkheid, behalve een herstel- of antwoordtaak naar haar brontaak | erbij: de koppeling van een wachtende taak naar de hersteltaak van een voorgangerstest |

### 6.2 PRC-34 (v1.3, met de rijen van CHG-214 §4.2)
| ID | Na CHG-214 | Straks |
| --- | --- | --- |
| Trigger | alle taken gemerged en integratie groen | ongewijzigd |
| ACT-34.1 | `in-eindcontrole` op het epic | erbij: AGT-32 exporteert de beschrijving van het epic naar `.devloop/<epic>/<epic>/item.md` en meldt de sha uit het laatste commentaar met een vingerafdruk (of `geen`) |
| **PRC-34 X8** (nieuw) | — | **DoD van de feature geldig?** AGT-08 draait `itemplan vergelijk --controleer <item.md> --commentaar <sha of geen>`. Vingerafdruk klopt met commentaar en lokale kopie → ACT-34.10. Geen commentaar met vingerafdruk op het epic **én** geen lokale kopie (epic van vóór CHG-216) → ACT-34.10, en ACT-34.3 werkt zoals nu (ASM-272, vraag 6). Elk ander geval (afwijking, of één van beide ontbreekt) → epic naar ACT-37.7 met een harde vraag; in PRC-38 de drie keuzes van CHG-215 vraag 18 (planwijziging, stoppen, huidige tekst accepteren) (vraag 5) |
| ACT-34.10, ACT-34.2, X1 | ongewijzigd | ongewijzigd |
| ACT-34.3 | `in-test` op het epic; Trace test de feature tegen de criteria van alle taken; design-drift; na de featuretest laat AGT-32 de featureworktree los; daarna ACT-37.3 | **Feature afsluiten: featuretests en DoD van de feature toetsen.** `in-test` op het epic, het loslaten van de featureworktree en ACT-37.3 blijven, ook bij X2 nee (ADR-008: een taak-merge alleen als de featurebranch nergens uitgecheckt is). Stappen (ASM-268): (1) **Trace, run 1** (featureworktree; invoer `.devloop/<epic>/<epic>/item.md`): deel B per featurecriterium (uitbreiden, nieuw of SKIP met verwijzing naar een bestaande groene test), featuretests schrijven, de delen zonder browser lokaal draaien, alleen testbestanden committen (ASM-271); AGT-32 pusht. (2) **AGT-08** draait de volledige set met de gate-runner (§6.3). (3) **Dezelfde Trace, hervat met SendMessage**: eerst testfout of appfout; een eigen testfout herstelt Trace zelf, hoogstens één keer, daarna opnieuw (2); dan per featurecriterium PASS, FAIL, SKIP of NIET GETEST, met de uitvoer van de gate-runner (pad en sha) als bewijs; `conformity-check` in Trace-modus met de DoD van de feature; design-drift zoals nu. Rapportkoppen `## <slice>-F<n>` (oud epic: `## AC-n`). SendMessage gaat door de limiet-poort (werkregel 8); is de Trace niet te hervatten, dan een nieuwe Trace alleen voor (3), zoals CHG-215 §9.6. Commentaar op het epic via AGT-32 |
| X2 | Featuretest geslaagd? | **DoD van de feature gehaald?** ja (elk featurecriterium PASS of SKIP, en de volledige set GROEN) → ACT-34.5. Appfout (FAIL) → ACT-34.4 (bron `featuretest`), X5 zoals nu. Storing van de volledige set (exit 3), of NIET GETEST door de omgeving, eerste keer → opnieuw (2); tweede keer, of exit 2 → epic naar ACT-37.7 (zoals XP16). NIET GETEST om een andere reden telt als gezakt (C6) |
| ACT-34.4, X5 | hersteltaak, telling 3 | erbij: bron `voorgangerstest <voorganger-item-ID>` (§6.1; telt bij het integratieherstel, niet bij X5). Na de merge van een hersteltaak uit PRC-34 begint PRC-34 opnieuw bij ACT-34.1. ACT-34.3 draait dan de bestaande featuretests opnieuw; aanpassen mag alleen als de hersteltaak het gedrag bewust veranderde, met de reden in het rapport |
| ACT-34.5 en verder | Atlas, feature-PR, securityreview, CI, Carlo | ongewijzigd; de featuretests zitten in de feature-PR |

### 6.3 Snelle en volledige set (dev-loop, PRC-30 en PRC-37)
| ID | Na CHG-214/215 | Straks | `--basis` |
| --- | --- | --- | --- |
| ACT-30.10 | basis toetsen; set niet vastgelegd | de snelle set (de basis bevat nog geen werk van deze feature) | de geteste head |
| ACT-37.11 (ook na ACT-30.12) | gates op de featurebranch; set niet vastgelegd | de snelle set | de geteste head |
| ACT-34.3 | — | de volledige set (§6.2) | de head van de featurebranch vóór de commits van Trace |
| ACT-31.6, ACT-32.8 | `controlecommando` uit de taakbrief | ongewijzigd (ACT-32.8 in de route FAIL-VOORGANGER: `--basis <merge-sha>^2`) | ongewijzigd |
| ACT-36.5 | UI-controle in de browser | ongewijzigd; valt buiten beide sets | — |

Regels (ASM-270):
1. **Snelle set:** build, lint of format, en alle bestaande tests die geen browser nodig hebben (unit-, component- en voorgangerstests).
2. **Volledige set:** de snelle set plus de e2e-tests van het project, en daarmee de featuretests.
3. **Secret-scan:** blijft apart via `secret_scan` als `--gate secret-scan=…` (CHG-213 §4 punt 9), niet in `gates_snel`.
4. **Plek:** twee sleutels in de allowlist van het project buiten de repo, `gates_snel` en `gates_volledig`, elk een lijst `"<label>=<commando>"`, naast `exact`, `secret_scan` en `dev_server`. De hoofdsessie schrijft ze pas na het akkoord van Carlo op de letterlijke commando's (CHG-213 §4 punt 8). AGT-08 geeft ze als `--gate` mee; elk commando moet ook door de controle van de gate-runner. Geen `npm …` of `pnpm …` in `exact`. Bij dotnet scheidt de set per testproject, niet met `--filter`. De gate-runner verandert niet (toets Atlas).
5. **Geen onderscheid:** ontbreekt `gates_volledig`, dan is de volledige set gelijk aan de snelle. Ontbreekt `gates_snel` (of de allowlist), dan geldt de standaardset van de stack-skill (tabel hieronder). Is er geen bruikbare set, dan geeft de gate-runner exit 2 en volgt de bestaande route (ACT-30.10: epic geparkeerd).

**Standaardset per stack** (toets Atlas; alleen scripts die in `package.json` op de basis staan):
| Stack | Snelle set | Volledige set |
| --- | --- | --- |
| dotnet | `build=dotnet build -warnaserror`, `format=dotnet format --verify-no-changes`, `suite=dotnet test` | gelijk aan de snelle set |
| nextjs | `lint=npm run lint`, `build=npm run build`, `suite=npm test`; `typecheck` als dat script bestaat | de snelle set plus `e2e=npm run test:e2e` als dat script bestaat |

### 6.4 PRC-30 en PRC-37, overig
- ACT-37.11 en ACT-30.10: alleen de set en `--basis` (§6.3). De momenten M1..M5 en hun telling veranderen niet; de snelle set maakt M5 eerder klaar.
- ACT-30.7 en ACT-30.12: de basis-sha als commentaar `Basis: <sha>` op het epic; "vrijgave open" als label `vrijgave-open` (zetten in ACT-30.12, lezen in X11 en XP16, weghalen in ACT-30.13) (ASM-273).

## 7. Diagrammen (alleen de geraakte delen)
**7a Loop 1 (PRC-02)**
```mermaid
flowchart LR
  subgraph atlas["AGT-03 Atlas"]
    A9["ACT-02.9 Plan, §8 per use case met S-nummer en markering"]
    P03["PRC-03 Toets (ook voorgangersrijen, n.v.t.-redenen en featurecriteria)"]
  end
  subgraph trace["AGT-07 Trace (geen bestanden)"]
    A63["ACT-02.63 Deel A per item, één rij per afhankelijkheid, per AC zonder taak en per §8-scenario 'feature'"]
  end
  subgraph mor["AGT-11 Morpheus"]
    A11["ACT-02.11 Itemconcepten en epic-item: featurerijen gekoppeld aan F-ID's"]
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A54["ACT-02.54 Backlog gereed (elk AC bij een taak of het epic; elke afhankelijkheid één rij)"]
    G17{"G-02.17 backlog gereed?"}
    A61["ACT-02.61 Terugleescontrole en vingerafdruk (items en epic)"]
  end
  subgraph carlo["ROL-01 Carlo"]
    G18{{"GOV-18 Akkoord backlog en DoD van de feature"}}
  end
  A9 -.-> A62(["ACT-02.62 (ongewijzigd)"])
  A62 --> A63 --> A11 --> A54 --> G17
  G17 -->|"ja"| P03 --> G18
  G17 -.->|"featurecriterium"| A11
  G17 -.->|"rij voor een afhankelijkheid, rij of bron deel A"| A63
  G17 -.->|"AC zonder taak dat een taak nodig heeft, scenario zonder markering"| A9
  G18 -->|"akkoord: ACT-02.64, ACT-02.60"| A61
```
De volgorde ACT-02.62 → ACT-02.63 → ACT-02.11 en de overige routes zijn die van CHG-215 §7.5.

**7b Voorgangerstest in de testronde (PRC-32 en PRC-37, geraakt deel)**
```mermaid
flowchart TB
  subgraph trace["AGT-31 Trace"]
    A322["ACT-32.2 Tests per criterium en per voorganger (geen mock)"]
    XP11{"XP11 uitkomst test"}
  end
  subgraph atlas["AGT-03 Atlas"]
    A325["ACT-32.5 Afwijking beoordelen"]
    XP13{"XP13 besluit Atlas"}
  end
  subgraph bm["AGT-32 Backlog-manager"]
    W["in-test weg, wacht-op-voorganger, status Tests"]
    A344["ACT-34.4 Hersteltaak (Bron: voorgangerstest, of koppeling naar de open)"]
    A3313["ACT-33.13 Wachtende taken vrijgeven"]
    A328["ACT-32.8 Featurebranch in de taakbranch mergen (gates, basis merge-sha^2)"]
    X7{"X7 uitkomst merge en gates"}
  end
  A322 --> XP11
  XP11 -->|"geslaagd"| A324(["ACT-32.4 zoals nu"])
  XP11 -.->|"FAIL in de taak, of NIET GETEST niet door de omgeving"| A376(["ACT-37.6 zoals nu"])
  XP11 -.->|"NIET GETEST door de omgeving"| ST(["Storingsroute, Trace-uitval 3"])
  XP11 -.->|"twijfel"| A325 --> XP13
  XP11 -->|"FAIL-VOORGANGER: falende test gecommit"| W --> A344
  XP11 -.->|"gemengd: eerst eigen fout"| A376
  XP11 -.->|"gemengd: hersteltaak meteen"| A344
  XP13 -->|"fout in de voorganger"| W
  XP13 -.->|"aanvaardbaar, code terug"| A376
  XP13 -.->|"grote afwijking"| GP(["ACT-37.7 en planwijziging (GOV-38)"])
  A344 -->|"gemerged, gates groen"| A3313 --> A328 --> X7
  X7 -->|"groen: ACT-32.1 na XP6"| A322
  X7 -.->|"conflict"| A3312(["ACT-33.12"])
  X7 -.->|"rood"| A323(["ACT-32.3"])
  A344 -.->|"grens integratieherstel"| P(["Epic geparkeerd"])
```

**7c PRC-34 (geraakt deel)**
```mermaid
flowchart TB
  subgraph bm["AGT-32 Backlog-manager"]
    A1["ACT-34.1 Featurebranch controleren, epic exporteren"]
    A10["ACT-34.10 Main in de featurebranch mergen"]
    PU["Push van de featuretests"]
    LO["Featureworktree loslaten, in-test weg"]
    A4["ACT-34.4 Hersteltaak in Jira zetten"]
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    X8{"X8 DoD van de feature geldig?"}
    GR["Volledige set (gate-runner)"]
  end
  subgraph trace["AGT-31 Trace (één sessie, hervat met SendMessage)"]
    T1["ACT-34.3 run 1: deel B, featuretests schrijven en committen"]
    T2["ACT-34.3 hervat: oordeel per featurecriterium"]
  end
  S(["Alle taken gemerged, integratie groen"]) --> A1 --> X8
  X8 -->|"klopt, of oud epic (geen commentaar en geen kopie)"| A10
  X8 -->|"anders: harde vraag"| AP(["ACT-37.7 Epic parkeren, PRC-38"])
  A10 -->|"X1 en ACT-34.2 ongewijzigd; in-test op het epic"| T1 --> PU --> GR --> T2
  T2 -.->|"eigen testfout, hoogstens één keer"| T1
  T2 --> X2{"X2 DoD van de feature gehaald?"}
  X2 -->|"ja"| LO
  X2 -->|"appfout"| LO
  X2 -.->|"storing of NIET GETEST door omgeving, eerste keer"| GR
  X2 -.->|"tweede keer of exit 2"| AP
  LO -->|"was ja"| A5(["ACT-34.5 Atlas, daarna zoals nu"])
  LO -->|"was appfout"| A4 --> X5(["X5 3 keer gezakt? zoals nu"])
  LO --> A373(["ACT-37.3"])
```

## 8. RACI (alleen gewijzigde rijen)
| Stap | R | A | Besluit | Controle | C | I | Skills |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ACT-02.9 (markering §8) | AGT-03 | ROL-04 | ROL-01 (GOV-06) | AGT-10 | AGT-11 | AGT-08 | `architect-implementation-plan` (uitbreiden) |
| ACT-02.63 (rijen per afhankelijkheid, featurerijen) | AGT-07 | ROL-07 | ROL-01 (GOV-18) | AGT-08 (ACT-02.54), AGT-03 (PRC-03, ook de n.v.t.-redenen) | — | AGT-11 | `testplan-economy` (uitbreiden) |
| ACT-02.11 (epic-item) | AGT-11 | ROL-10 | ROL-01 (GOV-18) | AGT-08 (ACT-02.54), AGT-03 (PRC-03) | AGT-03 | AGT-08 | `task-allocation` (nieuw, CHG-215; erbij: DoD van de feature) |
| ACT-02.54, 02.61 | AGT-08 | ROL-02 | ROL-01 (GOV-18) | — | — | ROL-01 | `backlog-regie`, `regie` (uitbreiden) |
| ACT-02.60 (epic, commentaar planbranch) | AGT-12 | ROL-11 | ROL-01 (GOV-18) | AGT-08 (ACT-02.61) | — | ROL-01 | `jira-taakstroom` (uitbreiden) |
| ACT-32.2 (voorgangerstests) | AGT-31 | ROL-28 | ROL-28; bij twijfel ROL-04 (ACT-32.5) | testcode in de review (PRC-33) | AGT-03 | AGT-08 | `testplan-economy` (uitbreiden: voorgangerstest, FAIL-VOORGANGER) |
| XP11, route FAIL-VOORGANGER (ACT-34.4, ACT-33.13) | AGT-08 (route); AGT-32 (labels, hersteltaak, koppeling) | ROL-02 | — (vraag 7 legt de route vast) | XP16 op de hersteltaak | — | ROL-01 | `dev-loop-orchestration`, `jira-taakstroom` (uitbreiden) |
| ACT-32.5, XP13 (vierde uitkomst) | AGT-03 | ROL-04 | ROL-04 | — | — | AGT-08 | `conformity-check` (uitbreiden) |
| ACT-32.8 (alleen in de route FAIL-VOORGANGER) | AGT-32 (`taak-merge`); AGT-08 (gate-runner) | ROL-30 | — | gate-runner (X7) | — | — | `jira-taakstroom`, `dev-loop-orchestration` (uitbreiden) |
| ACT-34.1 (export) | AGT-32 | ROL-30 | — | AGT-08 (X8) | — | — | `jira-taakstroom` (uitbreiden) |
| PRC-34 X8 | AGT-08 (`itemplan`) | ROL-02 | ROL-01 bij een harde vraag (PRC-38) | vingerafdruk | — | ROL-01 | `dev-loop-orchestration` (uitbreiden) |
| ACT-34.3 | AGT-31; AGT-08 (volledige set); AGT-32 (push, labels, worktree, commentaar) | ROL-28 | ROL-28 (geslaagd of gezakt) | gate-runner; AGT-03 (ACT-34.5); securityreview van de feature-PR (ASM-271) | — | AGT-08 | `testplan-economy`, `verification-before-completion`, `conformity-check`, `design-drift`, `dev-loop-orchestration` (uitbreiden) |
| ACT-30.10, ACT-37.11 | ongewijzigd | ongewijzigd | — | gate-runner | — | — | `dev-loop-orchestration` (uitbreiden: snelle set, `--basis`) |

Capabilities: ongewijzigd (CAP-12, CAP-40, CAP-41 in model 1.0; CAP-83, CAP-60 in de dev-loop), met een bredere omschrijving bij CAP-41 (ook rijen per afhankelijkheid en featurecriteria).

## 9. Aannames en open vragen
Model 1.0:
- **ASM-154** (wens Carlo): het epic bevat de DoD van de feature (§5); GOV-18 keurt die mee goed; bij een planwijziging is het epic-item een geraakt item als een featurecriterium verandert.
- **ASM-155** (toets Atlas): de vingerafdruk van het epic dekt de hele beschrijving. AGT-12 zet de naam van de planbranch als commentaar `Planbranch: <naam>`; niemand schrijft na GOV-18 in de beschrijving.
- **ASM-156** (vraag 1; toets Atlas): §8 van het plan staat per use case; elk scenario heeft een nummer `S<n>` en de markering `WP-<n>` of `feature`. Alleen `feature` wordt een featurecriterium, met bron `<UC-NN> §8 S<n>`. Samen met de AC's die geen taakcriterium zijn, vormen ze de DoD van de feature.
- **ASM-157** (besluit Carlo 2026-12-17; uitbreiding naar een ander epic: eigen invulling, vraag 8): elke regel "Afhankelijk van: <item-ID>" krijgt in deel A precies één rij met bron `voorganger <item-ID>`.
  - Een inhoudelijke afhankelijkheid krijgt een voorgangersrij: een integratiescenario met de echte code van de voorganger, geen mock, afgeleid uit de reden en het contract of klassediagram. Een frontendtaak die van haar backendtaak afhangt, krijgt een contracttest zonder browser (correctie van Atlas en Trace op v0.2).
  - Een afhankelijkheid op gedeelde bestanden, of de backendtaak die volgens PRC-36 op haar frontendtaak wacht, krijgt een rij "n.v.t." met reden (correctie van Atlas en Trace op v0.2); Atlas toetst die reden in PRC-03.
  - Ook voor een voorganger in een andere slice of een ander epic die op main staat (vraag 8).
  - "Mag parallel met" is geen afhankelijkheid en krijgt geen rij (mechanisch).

Dev-loop:
- **ASM-268** (wens Carlo; toets Trace): de featuretests komen pas bij het afsluiten (ACT-34.3), in één Trace-sessie met twee delen (schrijven; na de volledige set het oordeel, hervat met SendMessage). De uitvoer van de gate-runner (pad en sha) telt als bewijs. Een eigen testfout herstelt Trace hoogstens één keer zelf; alleen een appfout wordt een hersteltaak.
- **ASM-269** (vraag 2): elk featurecriterium is geautomatiseerd te toetsen. Een criterium dat dat niet is, valt al in Loop 1 op (ACT-02.54, rij deel A) en gaat via G-02.17 naar ACT-02.9.
- **ASM-270** (vraag 4): snelle en volledige set volgens §6.3; de voorgangerstests zitten in de snelle set.
- **ASM-271** (vraag 3): Trace commit in ACT-34.3 alleen testbestanden direct op de featurebranch, in de featureworktree; geen `package.json`, `.npmrc`, `*.csproj`, `global.json` of serie-hotspot (anders een hersteltaak). Er is geen taak-PR en geen codereview; de testcode valt onder de securityreview van de feature-PR. Niemand controleert of de featuretests ook kunnen falen.
- **ASM-272** (vraag 6): een epic zonder commentaar met vingerafdruk en zonder lokale kopie is van vóór CHG-216; ACT-34.3 werkt dan zoals nu (criteria van alle taken).
- **ASM-273** (toets Atlas): de loop schrijft niets in de beschrijving van het epic: basis-sha als commentaar `Basis: <sha>` (het laatste geldt), "vrijgave open" als label `vrijgave-open`.
- **ASM-275** (vraag 7; toets Atlas en Trace): FAIL-VOORGANGER alleen als de voorganger afwijkt van zijn eigen AC, contract of klassediagram; anders ACT-32.5. De route staat in §6.1: falende test gecommit, `in-test` weg, de taak wacht op status Tests, één hersteltaak per voorganger (`Bron: voorgangerstest <voorganger-item-ID>`) met de test als criterium, koppeling naar de hersteltaak, na de merge ACT-32.8 en opnieuw ACT-32.2. De ronde telt niet mee voor "tests 3"; de grens is die van het integratieherstel (ASM-247). Bij een gemengde uitkomst eerst de eigen fout (ACT-37.6), de hersteltaak meteen.
- **OPEN-238**: proef van het epicsjabloon in Jira heen en terug, samen met de proef van het itemsjabloon die ADR-010 al vraagt ("Sjabloon niet in Jira geproefd"), vóór de eerste echte slice.

## 10. Wijziging van goedgekeurd werk
| Besluit of element | Oud | Nieuw | Via |
| --- | --- | --- | --- |
| ASM-101 (model 1.0) | titel `<slice> <korte titel>`; doel van de slice | titel `<slice>-EPIC – <doel>`; erbij de DoD van de feature | wens Carlo; toets Atlas |
| GOV-18 (model 1.0), ASM-136 | items, pakketten, afgeleide criteria, model | erbij: de DoD van de feature | wens Carlo |
| CHG-215 §7.3 (ACT-02.9, 02.11, 02.54, 02.60, 02.61, 02.63, G-02.17, PRC-03), §8, §6, ASM-135 | deel A per criterium van de taak | §4, §5; deel A ook per afhankelijkheid en per featurecriterium | wens en besluit Carlo; vragen 1, 2, 8 |
| CHG-215 §7.1 punt 4 | "de naam van de planbranch op het epic" | "de naam van de planbranch als commentaar `Planbranch: <naam>` op het epic" | toets Atlas (ASM-155) |
| ASM-229, ACT-30.7 (dev-loop) | basis-sha in het epic | als commentaar `Basis: <sha>`; het laatste geldt | toets Atlas (ASM-273) |
| CHG-215 §9.1 (ACT-30.12, X11, XP16, ACT-30.13), §13 punt 4 | merkteken "vrijgave open" | label `vrijgave-open` | toets Atlas (ASM-273) |
| ACT-32.2, XP11, ACT-32.5, XP13 (CHG-215 §9.1), ACT-30.11 en ASM-257 | test per criterium van de taak; XP11 geslaagd of gezakt; XP13 drie uitkomsten; geen nieuwe afhankelijkheid behalve herstel- of antwoordtaak | §6.1: voorgangerstests; FAIL-VOORGANGER, twijfel en gemengd in XP11; invoer van ACT-32.5; vierde uitkomst van XP13; koppeling naar de hersteltaak | besluit Carlo; vragen 7, 8 |
| ACT-32.8 (vervallen in CHG-214 §2a punt 1, "alleen via een nieuw voorstel") | vervallen | terug, alleen in de route FAIL-VOORGANGER: featurebranch in de taakbranch van een wachtende taak, in de bestaande taakworktree, `--basis <merge-sha>^2`, X7 | toets Atlas; vraag 7 |
| ACT-34.1, ACT-34.3, ACT-34.4, X2 (PRC-34 v1.3, CHG-214 §4.2) | featuretest tegen de criteria van alle taken | §6.2; nieuw X8; bron `voorgangerstest` | wens Carlo; vragen 1-3, 5-7 |
| ACT-30.10, ACT-37.11 (CHG-214, CHG-215) | set niet vastgelegd | snelle set; `--basis` per moment | vraag 4 |
| CHG-213 §4 punt 8 (allowlist) | sleutels `exact`, `secret_scan`, `dev_server` | erbij `gates_snel`, `gates_volledig` | vraag 4 |
| ADR-010 (Geaccepteerd, Atlas), besluit 5 en SPEC §4.4 | items; elke koppeling moet in de tekst staan | ook het epic-item: vergelijk, vingerafdruk, lokale kopie, export bij ACT-34.1, controle bij X8. Besluit 5: een extra koppeling van een planitem naar een taak zonder item-ID in de titel (herstel- of antwoordtaak) geeft geen bevinding `tekst_koppeling`, maar telt wel in `wacht_op` en de kringcontrole; een ontbrekende koppeling, of een extra koppeling naar een planitem, blijft een bevinding. SPEC §4.4: rij per afhankelijkheid (§12 punt 3) | toets Atlas; vragen 7, 8 |
| ADR-007 besluit 1 (Atlas) | codereview op de taak-PR | featuretests zonder taak-PR; alleen in de securityreview van de feature-PR | vraag 3 |
| ADR-008 (Atlas) | commits op de featurebranch alleen via taak-merge of de bouwer bij een conflict; besluit 2: basis-sha in het epic | uitzondering ACT-34.3: Trace commit alleen testbestanden in de featureworktree (ASM-271); basis-sha als commentaar `Basis: <sha>` (ASM-273); besluit 5 (ACT-32.8) geldt ook in de route FAIL-VOORGANGER | vragen 3, 7; toets Atlas |
| ADR-009 (nog te schrijven, Atlas) | — | commits van Trace in de featureworktree meenemen | vraag 3 |
| ROL-28 (dev-loop) | test per taak en de feature | erbij: voorgangerstests per taak; featuretests bij het afsluiten | wens en besluit Carlo |

## 11. Risico's
| # | Risico | Maatregel |
| --- | --- | --- |
| 1 | Een featuretest vindt pas aan het eind een fout, met een hersteltaak laat in de feature | De voorgangerstests vangen fouten tussen twee taken al tijdens de taakstroom; de taaktests blijven; de featurecriteria staan al in Loop 1 vast; X5 begrenst het herstel |
| 2 | Trace schrijft tests met de code voor zich en past ze aan de code aan | Deel A (scenario, ook per voorganger) staat vóór de bouw vast en is goedgekeurd (GOV-18); deel B volgt na de bouw, zoals per taak |
| 3 | Testcode zonder codereview; niemand controleert of de featuretests kunnen falen (vraag 3) | Securityreview van de feature-PR; ACT-34.5 Atlas; bij nee op vraag 3 een eigen review. Voorgangerstests zitten in de taak-PR en krijgen wel een codereview |
| 4 | Een regressie in e2e-tests blijft tussendoor onopgemerkt | Elke taak draait haar eigen tests en voorgangerstests (ACT-31.6, ACT-32.2); de volledige set bij het afsluiten vangt de rest |
| 5 | Een stap van de loop schrijft toch in de beschrijving van het epic, en de feature wordt aan het eind geparkeerd | ASM-155 en ASM-273; X8 met de keuze "huidige tekst accepteren" |
| 6 | Na een hersteltaak passen featuretests niet meer, of Trace past ze te makkelijk aan | De bestaande featuretests draaien opnieuw; aanpassen alleen bij een bewust veranderd gedrag, met de reden in het rapport |
| 7 | ACT-34.3 duurt langer; de featureworktree blijft langer uitgecheckt en een hersteltaak-merge wacht (XP15) | Eén Trace-sessie; de featureworktree wordt na X2 altijd losgelaten |
| 8 | Een project kan snel en volledig niet scheiden | Volledig = snel (§6.3 regel 5); gelijk aan nu |
| 9 | Het epic komt boven de tekengrens | ACT-02.54 telt het epic-item mee (ADR-010 besluit 7) |
| 10 | Trace wijst een fout ten onrechte aan de voorganger toe, en de taak wacht op een onnodige hersteltaak | FAIL-VOORGANGER alleen bij een afwijking van het eigen plan van de voorganger; bij twijfel beslist Atlas (ACT-32.5); de hersteltaak gaat door de gewone review |
| 11 | Een voorgangerstest gebruikt toch een mock, en test dus niets tussen de taken | Deel A zegt "geen mock"; SKIP alleen met een test zonder mock; `conformity-check` en de codereview van de taak-PR toetsen het |
| 12 | De testronde per taak wordt langer, en de snelle set groeit met elke koppeling | Eén rij per afhankelijkheid, "n.v.t." waar ze niet inhoudelijk is; geen browser; de proef meet de tijd per fase (CHG-215 §13 punt 6) |
| 13 | Een voorgangerstest met een voorganger in een ander epic zakt door een fout in werk dat al op main staat | Dezelfde route: een hersteltaak in deze feature; de fix gaat met de feature-PR naar main (vraag 8) |
| 14 | Een wachtende taak houdt haar taakworktree, database en poortblok vast tot de hersteltaak gemerged is | De hersteltaak krijgt `herstel-voorrang`; één hersteltaak per voorganger; de grens van het integratieherstel |
| 15 | Twee taken vinden dezelfde fout in een voorganger, en er komen twee hersteltaken | Ontdubbelen op `Bron: voorgangerstest <voorganger-item-ID>`; de tweede taak krijgt een koppeling naar de open hersteltaak |

## 12. Doorvoer (na akkoord; samen met CHG-214 en CHG-215)
1. **Model 1.0 (CHG-085):** ASM-101, ASM-135, ASM-136, GOV-18; de rijen van §4 in PRC-02 en PRC-03; nieuw ASM-154..157; `wijzigingen.md`.
2. **Dev-loop (CHG-216):** register (ROL-28, ACT-30.7, ACT-30.11, ACT-32.2, ACT-32.5, ACT-32.8, ACT-34.1, ACT-34.3, ACT-34.4, ACT-30.10, ACT-37.11, XP11, XP13, PRC-34 X2 en X8, ASM-229, ASM-257, ASM-268..273, ASM-275, OPEN-238, FND-280, FND-281, `korte_namen`); `processen/PRC-32` (ACT-32.2, ACT-32.5, ACT-32.8 en X7 in de route FAIL-VOORGANGER); `processen/PRC-34` (activiteiten, beslissingen, diagram); PRC-30 en PRC-37 (XP11, XP13, set, `--basis`, commentaar `Basis:`, label `vrijgave-open`); PRC-38 (reden "DoD van de feature ongeldig (PRC-34 X8)" met de drie keuzes); `bevindingen.md`, overzichten, `wijzigingen.md`, het artifact.
3. **Werkmiddelen (eisen; uitwerking bij de bouw, met Sentinel-review):**
   - `itemplan` (toets Atlas a-e en B3):
     - het epic als item: titel `<slice>-EPIC – <doel>`, yaml `item: <slice>-EPIC` en `soort: epic`, concept `.devloop/plan-<slice>/<slice>-EPIC.md`, lokale kopie zoals bij items;
     - exportpad bij ACT-34.1: `.devloop/<epic>/<epic>/item.md`;
     - een optioneel veld `epic_item` in `graaf.json`;
     - `vergelijk --controleer <item.md> --commentaar <sha|geen>` voor X8, met de regel van ASM-272;
     - de AC-dekking bij ACT-02.54 door AGT-08, of met `--acs <pad>`;
     - SPEC §4.4: AC-id `voorganger <item-ID>` toegestaan als die voorganger in "Afhankelijk van" staat, met niveau integratie of "n.v.t." met reden; precies één rij per afhankelijkheid, anders `item_ongeldig` met veld "Testplan deel A"; "Mag parallel met" geen rij;
     - `graaf` (ADR-010 besluit 5): een extra koppeling van een planitem naar een taak zonder item-ID in de titel geeft geen bevinding `tekst_koppeling`, maar telt in `wacht_op` en de kringcontrole; een ontbrekende koppeling, of een extra koppeling naar een planitem, blijft een bevinding;
   - het epicsjabloon (sectie "DoD van de feature") en de rij per afhankelijkheid in het itemsjabloon;
   - de allowlist: `gates_snel` en `gates_volledig` als lijsten `"<label>=<commando>"`; de gate-runner ongewijzigd; de standaardset per stack van §6.3 in `stack-dotnet` en `stack-nextjs`; bij dotnet per testproject.
4. **ADR's (Atlas):** ADR-010 aanvullen (epic-item, X8, geen loopgegevens in de beschrijving, rijen per afhankelijkheid, besluit 5); ADR-007 aanvullen (featuretests zonder taak-PR, bij ja op vraag 3); ADR-008 aanvullen (uitzondering ACT-34.3, ASM-271; ACT-32.8 in de route FAIL-VOORGANGER); ADR-009 (nog te schrijven): commits van Trace in de featureworktree meenemen.
5. **Skills en agents:**
   - `architect-implementation-plan`: §8 per use case met `S<n>` en de markering `WP-<n>` of `feature`; de toets van het epic-item en van de n.v.t.-redenen in PRC-03;
   - `task-allocation`: het epic-item met de DoD van de feature; de rijen per afhankelijkheid letterlijk in deel A;
   - `testplan-economy`: rijen per afhankelijkheid in deel A (When, Validation) met "geen mock" en "n.v.t. met reden"; voorgangerstest, FAIL-VOORGANGER, twijfel en gemengd in ACT-32.2; NIET GETEST door de omgeving; SKIP alleen met een groene test zonder mock; featurecriteria in deel A; featuretests bij het afsluiten;
   - `verification-before-completion`: uitzondering: de uitvoer van de gate-runner (pad en sha) telt als bewijs in ACT-34.3;
   - `conformity-check`: Trace-modus met de DoD van de feature (nu een gat: de Trace-modus kent geen criteria van de feature); controle op "geen mock" in voorgangerstests; Atlas-modus met de vierde uitkomst van XP13;
   - `dev-loop-orchestration` (`references/feature.md`: ACT-34.3 in twee delen, X8, X2; `references/test.md`: XP11 en de route FAIL-VOORGANGER met ACT-32.8; snelle set en `--basis` bij ACT-30.10 en ACT-37.11);
   - `jira-taakstroom` (epic exporteren, commentaren `Planbranch:` en `Basis:`, label `vrijgave-open`, GOV-18-commentaar op het epic, hersteltaak met `Bron: voorgangerstest <voorganger-item-ID>` en de test als criterium, ontdubbelen, koppeling van de wachtende taak, ACT-32.8 in de bestaande taakworktree);
   - `backlog-regie`, `regie` (ACT-02.54);
   - `stack-dotnet`, `stack-nextjs` (standaardset);
   - Trace-agent: §1 (deel A vóór de bouw, ook per afhankelijkheid en per featurecriterium); voorgangerstests in ACT-32.2 met de falende test gecommit bij FAIL-VOORGANGER; featuretests in ACT-34.3; rapportkoppen `## voorganger <item-ID>` en `## <slice>-F<n>`.
6. **Proef:** OPEN-238; de tijd van de testronde met voorgangerstests (risico 12) in de meting van CHG-215 §13 punt 6.

## 13. Vragen aan Carlo
1. Het gaat om de definition of done van de feature in het epic: bevat die, naast de acceptatiecriteria die geen enkele taak helemaal dekt, ook de testscenario's die Atlas in zijn plan als "feature" markeert? Advies: ja. Bij nee bevat ze alleen die acceptatiecriteria, en de testscenario's van Atlas voor de hele feature blijven in de loop ongetest.
2. Het gaat om de criteria in de definition of done van de feature: moet elk criterium automatisch te testen zijn, zodat een criterium dat dat niet is al bij de planning terug gaat naar Atlas? Advies: ja. Bij nee mag een criterium handmatig blijven, en controleer je dat zelf bij de merge.
3. Het gaat om de featuretests die Trace bij het afsluiten schrijft: komen die direct op de featurebranch, zonder eigen codereview (dus zonder controle of die tests ook kunnen falen), maar wel in de securityreview van de feature-PR? Advies: ja. Bij nee krijgen ze een eigen pull request met codereview, wat per feature één reviewronde extra kost.
4. Het gaat om de controles na elke merge in de featurebranch: draaien daar alleen build, lint en alle bestaande tests die geen browser nodig hebben (ook de tests tussen taken), en pas bij het afsluiten van de feature ook de e2e-tests, die de hele app via de browser doorlopen? Advies: ja. Bij nee draaien na elke merge ook de e2e-tests, en wacht elke volgende merge daarop.
5. Het gaat om de definition of done in het epic die na jouw akkoord in Jira is gewijzigd: parkeert de loop dan bij het afsluiten de hele feature, met dezelfde drie keuzes als bij een gewijzigde taak (planwijziging, stoppen, huidige tekst accepteren)? Advies: ja. Bij nee test Trace tegen de huidige tekst, en kan een wijziging na je akkoord onopgemerkt blijven.
6. Het gaat om een epic van vóór deze wijziging, zonder definition of done van de feature: wordt dat afgesloten zoals nu, met een test tegen de criteria van alle taken? Advies: ja. Bij nee krijgt zo'n epic eerst alsnog een definition of done via de planning, en wacht de feature daarop.
7. Het gaat om een test tussen een taak en haar voorganger die zakt omdat de voorganger, die al gemerged is, afwijkt van zijn eigen plan: maakt de loop dan een hersteltaak voor die fout, en wacht de taak tot die gemerged is, waarna ze de herstelde code overneemt en opnieuw getest wordt (bij twijfel over waar de fout zit, beslist Atlas)? Advies: ja. Bij nee gaat de taak terug naar haar bouwer, die de fout in de voorganger binnen zijn eigen taak herstelt; die taak wordt dan groter dan gepland, en de toets aan het plan meldt een afwijking.
8. Het gaat om voorgangers in een ander epic die al op main staan: krijgt de taak ook daarvoor een test zonder mock, ook als de fix dan met deze feature mee moet? Advies: ja. Bij nee alleen voorgangers binnen dezelfde feature.

Vragen 1 tot en met 8 samen zijn het akkoord op dit voorstel.

**Antwoorden Carlo (2026-12-18):** vragen 1 tot en met 8: ja (volgens advies). Daarmee is CHG-216 goedgekeurd.

## 14. Gereserveerde ID's
- **Dev-loop:** CHG-216, B-208 (akkoord), PRC-34 X8, ASM-268..273, ASM-275, OPEN-238, FND-280 en FND-281 (modelcontrole, naar `bevindingen.md` bij de doorvoer), label `vrijgave-open`, uitkomst FAIL-VOORGANGER, CHG-216 vragen 1-8. ASM-274 kwam alleen in concept 0.2 voor en is vervallen (nu ASM-157 in model 1.0); niet hergebruiken.
- **Model 1.0:** CHG-085, B-62 (akkoord), ASM-154..157.
- **Formaten:** `<slice>-F<n>` (featurecriterium), `<slice>-EPIC` (epic-item), `<UC-NN> §8 S<n>` (scenario in het plan), bron `voorganger <item-ID>` (rij per afhankelijkheid), `Bron: voorgangerstest <voorganger-item-ID>` (hersteltaak), rapportkoppen `## voorganger <item-ID>` en `## <slice>-F<n>`.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-17 | Eerste uitwerking van de wens van Carlo (DoD van de feature, featuretests bij het afsluiten) en van zijn vraag over de gates na elke merge (snelle en volledige set); modelcontrole; status Ter goedkeuring | Socrates (AGT-02) |
| 0.2 | 2026-12-17 | **Besluit Carlo:** voorgangerstest opgenomen (deel A per voorganger in ACT-02.63, tests in ACT-32.2, FAIL-VOORGANGER in XP11, hersteltaak met koppeling, snelle set; vraag 5, risico's 10-13, diagram 7b). **Toets Trace, toets Atlas en controle socrates-licht op 0.1 verwerkt:** volgorde Loop 1; ACT-34.3 in twee delen met SendMessage; `in-test`, loslaten van de featureworktree en ACT-37.3 blijven; X8 "oud"; `--basis` per moment; loopgegevens buiten de beschrijving van het epic; eisen `itemplan` a-e; gates als lijsten; snelle set zonder browser; §8 per use case met markering; ADR-007, 008, 010; Trace-punten 2 en 4-9 | Socrates (AGT-02) |
| 0.3 | 2026-12-17 | **Toets Trace, toets Atlas en controle socrates-licht op 0.2 verwerkt.** Blokkerend: ACT-32.5, XP13 (vierde uitkomst) en XP11 uitgeschreven, met twijfel, gemengde uitkomst, `in-test` en status bij het wachten, en ACT-32.8 met ADR-008 punt 5 voor de herstelde code; rij per afhankelijkheid: alleen inhoudelijke afhankelijkheden een test, anders "n.v.t." met reden (Atlas toetst in PRC-03), contracttest zonder browser bij frontend en backend; voorganger in een ander epic als eigen invulling met vraag 8; `itemplan` besluit 5 (extra koppeling naar een hersteltaak). Verder: voorganger in een ander epic alleen als de code in de basis zit; falende test gecommit en als criterium van de hersteltaak; ontdubbelen op de voorganger; NIET GETEST en SKIP bij voorgangerstests; SPEC §4.4; standaardset per stack; ADR-009; toets van het epic-item in PRC-03; ASM-274 wordt ASM-157 (model 1.0); vragen 1 en 4 van 0.2 elk in twee vragen; e2e uitgelegd; risico's 14 en 15 | Socrates (AGT-02) |
| 0.3 | 2026-12-17 | Correcties na de controle van socrates-licht (geen blokkades, blijft 0.3): een voorganger in een ander epic die nog niet in de basis zit, laat de taak wachten volgens PRC-30 X7 (ACT-34.10-variant geschrapt); XP13: bij een zakkende test is "aanvaardbaar" gelijk aan "code terug" (→ ACT-37.6); ASM-157: contracttest zonder browser voor een frontendtaak die van haar backendtaak afhangt, "n.v.t." voor de backendtaak die volgens PRC-36 op haar frontendtaak wacht | Socrates (AGT-02) |
| 0.3 | 2026-12-18 | Antwoorden Carlo: ja op vragen 1-4 (volgens advies); vragen 5-8 open. Inhoud ongewijzigd | Socrates (AGT-02) |
| 0.3 | 2026-12-18 | Antwoorden Carlo: ja op vragen 5-8 (volgens advies); alle acht vragen ja, akkoord op het voorstel; status Goedgekeurd; inhoud ongewijzigd. Doorvoer samen met CHG-214 en CHG-215 | Socrates (AGT-02) |
