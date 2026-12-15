# Voorstel CHG-082: model 1.0 volgt de dev-loop (statussen, labels, plan van Atlas, start van PRC-02, ritme vervalt)

| | |
| --- | --- |
| Status | Goedgekeurd (2026-12-14/15, Carlo, B-59), versie 1.0; verwerkt in `register.yaml` 1.0 (CHG-082). De tekst hieronder is de goedgekeurde tekst, met de antwoorden op vraag 5 en 6 (beide ja) verwerkt. |
| Antwoorden van ROL-01 (2026-12-14, doorgegeven door de hoofdsessie) | Vraag 1: ja. Vraag 4: ja. **Vraag 2, afwijkend**, letterlijk: "400 regels is voor de code review omdat een grotere hoeveelheid code niet goed reviewed kan worden. probeer daarom taken van ca 400 regels aan te houden of sentinel splitst daarna de taken". **Vraag 3, afwijkend en breder**, letterlijk: "De dagstart mag verwijderd worden. we starten alleen het backlog updaten wanneer daarom gevraagd wordt door mij of de backlogplannier". **Aanvullingen**, letterlijk: "ja backlogplanner is de backlog-manager." en "het weekmoment mag ook weg". Verwerkt in 0.3. **Vraag 5 en 6:** beide ja (2026-12-15, doorgegeven door de hoofdsessie). Met 1-4 is dat het akkoord op CHG-082. Nacontrole door socrates-licht: geen blokkades. |
| Aanleiding | Stap 3 van `docs/dev-loop/organisatie/doorvoerlijst.md` v0.9: de besluiten van ROL-01 over de dev-loop die model 1.0 raken, in een eigen CHG. Het gaat om B-200 (voorstel CHG-208 v0.4), B-201 (voorstel CHG-209 v0.3) en ADR-007 V15. Opdracht van de hoofdsessie (AGT-08) namens ROL-01, 2026-12-14. ROL-01 zei daarbij: Loop 1 (Socrates en Atlas zetten taken in het backlog, met zijn akkoord) blijft verder ongewijzigd. Met antwoord 3 en de aanvullingen vervallen ook de dagstart en het weekmoment. |
| Rust op | `register.yaml` versie 1.0 (conceptversie 1.0.28; laatste doorgevoerde CHG-081, B-58); `processen/PRC-02-backlog-vullen.md` v1.0.19; `processen/PRC-07-ritme.md` v1.0.11; `processen/PRC-03`, `PRC-04`, `PRC-06` (stand CHG-081); `communicatiemodel.md`, `ORGANISATIE.md`, `bevindingen.md`, `voorstellen.md`, `overzichten/` (stand CHG-081). Dev-loop: `docs/dev-loop/organisatie/register.yaml` 0.9 (ASM-209, ASM-223, ASM-224, ASM-229, ASM-232, ACT-30.4, ACT-30.8, ACT-33.7, D23); `processen/PRC-30-taken-oppakken.md` v1.0; ADR-007 en ADR-008 (geaccepteerd 2026-12-14). |
| Bron (gelezen 2026-12-14 en 2026-12-15) | De documenten hierboven; `voorstel-chg-208.md` §3, §6, §9, §11 en §13 (vraag 2-7 en 33); `voorstel-chg-209.md`; ADR-007 r.82-83, r.109, r.114 (V15), r.133 en r.169-176; `voorstel-model-chg080.md` en `voorstel-model-chg081.md`; `agents/atlas/skills/architect-implementation-plan/SKILL.md` r.150-171 en r.199; `agents/socrates/skills/regie/SKILL.md`; `agents/atlas/skills/regelbestanden-en-kwaliteitslat/SKILL.md` r.34. |
| Verwerkt | 0.2: controle door socrates-licht, feitencontrole door atlas-licht op deel B, en de ontwerpkeuze van Atlas voor ASM-130 en ASM-131 (2026-12-14). 0.3: antwoorden 1-4 en de aanvullingen van ROL-01 (2026-12-14). |
| Datum | 2026-12-14 (0.1, 0.2); 2026-12-15 (0.3) |

**Legenda.**
- **Codes:** CHG wijziging · B besluit van ROL-01 · D doel · PRC proces · ACT stap · G beslispunt · GOV akkoordmoment van ROL-01 · ROL rol · AGT agent · CAP capability · ASM aanname · OPEN open vraag · FND bevinding · PRP voorstel · K kanaal (communicatiemodel) · r. regelnummer.
- **Wie:** ROL-01 Carlo · ROL-02 regie · ROL-04 systeemarchitect · AGT-03 Atlas · AGT-08 hoofdsessie.
- **Loop 1** is de keten van dit model (PRC-01 t/m PRC-07).
- **Dev-loop** is Loop 2: de bouw. Die valt buiten de scope van dit model (B-29) en staat in `docs/dev-loop/organisatie/`. Een ID met "(dev-loop)" erachter komt uit dat register.
- **Dev-loop AGT-32** is de backlog-manager: de enige agent van de dev-loop die in Jira schrijft. Carlo noemt hem ook "backlogplanner".
- **Scherm:** een pagina met een paginabrief (ASM-102).
- **Frontendpakket:** werkpakket voor de frontend van een scherm, zoals het heet in `architect-implementation-plan` r.155 en r.171.
- **Backendpakket:** nieuw begrip (ASM-130).
- **Jira-statussen:** To Do, In Progress, Tests, In Review, Klaar voor merge, Done.
- **Melding bij openen:** het deel van de dagstart dat ROL-01 meldt wat op hem wacht (vraag 5).

## Lezing van de opdracht

- **Wat al beslist is** (geen vraag):
  - de statussen Tests, In Review en Klaar voor merge (B-200 vraag 2 en 3);
  - na de merge van ROL-01 zet de dev-loop taken en epic op Klaar voor merge en daarna op Done (vraag 4);
  - de dev-loop pakt alleen taken op die In Progress staan met het label `devloop` (vraag 5);
  - de labels uit ASM-224 en ASM-232 (dev-loop);
  - Atlas splitst in zijn plan elk scherm in een frontendtaak met mockdata en een backendtaak die erop wacht (vraag 33);
  - Atlas mikt op taken van circa 400 gewijzigde regels, zonder harde grens (ADR-007 V15);
  - het signaal "laatste epic uit To Do opgepakt" start de voorbereiding van de volgende slice, met keuze en akkoord van ROL-01 zoals nu (vraag 7; D23 en ACT-30.8, dev-loop).
- **Beslist in de antwoorden op dit voorstel:**
  - de afbakening van backendwerk per profiel (vraag 1);
  - geen reden bij een grotere taak, Sentinel splitst de review (vraag 2);
  - het koppeltype "herstel van" (vraag 4);
  - dagstart en weekmoment vervallen, en PRC-02 start alleen op verzoek van ROL-01 of op het signaal van de backlog-manager (antwoord 3 en de aanvullingen), of na PRC-01 voor slice 1 (vraag 6);
  - de melding bij openen blijft (vraag 5).
- **Lezing van de hoofdsessie bij antwoord 2:** "sentinel splitst daarna de taken" betekent dat Sentinel de review van een grotere taak in delen splitst (ADR-007 S7). De taak zelf wordt niet gesplitst.
- **Wat er overblijft van PRC-07** (ritme), zie deel D:
  - het weekmoment vervalt met alles wat het deed: de volgende slice starten, de volgorde nagaan, de wachttijd op Atlas melden (ASM-23), de cron-taak en de inhaalcheck;
  - de dagstart verliest de telling en de start van PRC-02;
  - over blijft alleen de melding van wat op ROL-01 wacht: open vragen, akkoorden, escalaties, blokkades en een doorloop die op Jira wacht, met een nieuwe poging. PRC-02, PRC-03, PRC-04, PRC-06 en GOV-07 rekenen op die melding als ROL-01 niet antwoordt. Ze landt nergens anders, want de stand wordt alleen gelezen, niet gemeld (ASM-80). Vraag 5: ja, deze melding blijft. PRC-07 heet voortaan "melding bij openen".
- **Einde van PRC-01** (slice 1 start direct na GOV-17, ASM-95): niet op verzoek en niet door de backlog-manager. Vraag 6: ja, dit blijft. PRC-02 start dus op verzoek, op het signaal, of na PRC-01 voor slice 1.
- **"Loop 1 verder ongewijzigd"** geldt nu voor de rest: G-02.8 (één doorloop tegelijk, ASM-33), G-02.1 en GOV-07 (alleen als het plan de volgende slice niet bepaalt), de toets door Atlas en GOV-18; de keten maakt items alleen in To Do, na GOV-18; Atlas maakt geen taken.
- **De splitsing gebeurt in het plan, niet in het backlog.** ACT-02.11, ACT-02.54 en ASM-102 veranderen niet.
- **Wat ik zelf afleidde, zonder vraag:**
  - ASM-100: de dev-loop maakt hersteltaken zonder GOV-18. Dat volgt uit ACT-33.7 en ASM-223 (dev-loop), maar is in model 1.0 een uitzondering op B-58.
  - ASM-129: komt het signaal terwijl er al een doorloop loopt, dan vervalt het (G-02.8). De lopende doorloop zet een epic in To Do, en als de dev-loop dat later als laatste oppakt, komt het signaal opnieuw. Anders start de volgende slice alleen op verzoek van ROL-01.
  - ASM-130: het mock-mechanisme (mock-adapter of mock-server volgens het OpenAPI-bestand). Ontwerpkeuze van Atlas.
  - ASM-131: de telregels, geteld zoals Sentinel. Ontwerpkeuze van Atlas.
  - Communicatiemodel rij 28: het signaal loopt zonder kanaal, binnen dezelfde hoofdsessie.

## Wat er nu staat

- **ASM-126:** het Jira-project kent Epic, Task, Sub-task en To Do, In Progress, Done.
- **Wie de status zet:** in ASM-100, ASM-89, ASM-101, ASM-118 regel 1, B-58, ROL-01, systemen Jira, K10 en communicatiemodel rij 14 en 22 staat dat na To Do "alleen ROL-01 (of zijn bouwsessie)" de status zet.
- **ACT-02.9, CAP-12, ROL-04, skill `architect-implementation-plan`:** er is geen splitsing in frontend en backend per scherm en geen omvang in regels.
- **PRC-02 start** bij het weekmoment (B-40), de dagstart bij 10 of minder open taken (B-41, B-42), een verzoek van ROL-01 of het einde van PRC-01 (ASM-95).
- **PRC-07 (ritme)**, B-33:
  - het weekmoment met cron (ACT-07.1, 07.2, CAP-38, K7);
  - de inhaalcheck (ACT-07.3, G-07.1, G-07.3, ASM-97);
  - de dagstart met telling, start van PRC-02 en een melding van wat wacht (ACT-07.4, G-07.2).

## Geraakte rijen

**Na akkoord:**
- Eerst het register, dan de procesbeschrijvingen en de weergaven (`bpmn-conventies`, stap 7).
- Elke gewijzigde rij in het register krijgt het veld `wijziging_chg082`.
- Een vervallen element blijft staan met `status: "vervallen (B-59, CHG-082)"`; zijn ID wordt niet hergebruikt.

**Nieuwe ID's:**
- Bij indiening te reserveren in `vrije_ids`: CHG-082, B-59, ASM-129, ASM-130, ASM-131. Niet hergebruiken, ook niet bij afwijzing.
- Daarna vrij: ASM-132, OPEN-56, FND-108, PRP-086, CHG-083, B-60.

### Deel A. Statussen, labels en wie de status zet

| Plek | Nu | Voorstel |
| --- | --- | --- |
| B-59 (nieuw; register `besluiten`; `ORGANISATIE.md` §2) | — | "Voorstel CHG-082 goedgekeurd: model 1.0 volgt de besluiten over de dev-loop (B-200, B-201, ADR-007 V15). Het Jira-project kent de statussen To Do, In Progress, Tests, In Review, Klaar voor merge en Done en het koppeltype 'herstel van' (ASM-126). Na To Do zetten alleen de dev-loop of ROL-01 de status; de dev-loop zet ook labels en maakt hersteltaken (ASM-100). Atlas splitst in zijn plan elk scherm met backendwerk in een frontendpakket met mockdata en een backendpakket dat erop wacht (ASM-130), en mikt op taken van circa 400 gewijzigde regels; een grotere review splitst Sentinel (ASM-131). PRC-02 start alleen op verzoek van ROL-01 of op het signaal van de backlog-manager van de dev-loop (ASM-129), en na PRC-01 voor slice 1 (ASM-95). Dagstart en weekmoment vervallen (B-33, B-40, B-41, B-42); alleen de melding bij openen blijft, en PRC-07 heet 'melding bij openen'. Verder verandert Loop 1 niet. Wijzigt B-58 (wie de status zet; de telling van de dagstart vervalt)." Bron: "antwoorden van ROL-01 op voorstel-model-chg082.md, doorgegeven door de hoofdsessie. 2026-12-14: 1 ja; 2 letterlijk '400 regels is voor de code review omdat een grotere hoeveelheid code niet goed reviewed kan worden. probeer daarom taken van ca 400 regels aan te houden of sentinel splitst daarna de taken'; 3 letterlijk 'De dagstart mag verwijderd worden. we starten alleen het backlog updaten wanneer daarom gevraagd wordt door mij of de backlogplannier'; 4 ja; aanvullingen letterlijk 'ja backlogplanner is de backlog-manager.' en 'het weekmoment mag ook weg'. 2026-12-15: 5 ja; 6 ja. Nacontrole socrates-licht op de afwijkende antwoorden 2 en 3: geen blokkades". Korte naam: "model 1.0 volgt de dev-loop". In `ORGANISATIE.md` §2 na de rij B-58. |
| B-58 (register r.56; `ORGANISATIE.md` r.95) | "... Daarna verandert alleen ROL-01 of zijn bouwsessie de status ... De dagstart telt de taken van de lopende slice met status To Do of In Progress ..." | Tekst blijft (historisch); erbij `gewijzigd_door: "B-59 (wie de status zet na To Do; de dagstart vervalt)"`. `ORGANISATIE.md` r.95: aan het eind "(gewijzigd door B-59)". |
| ASM-126 (register r.664) | "... Het project kent de typen Epic, Task en Sub-task en de statussen To Do, In Progress en Done. De hoofdsessie kijkt dat na ..." | "... Het project kent de typen Epic, Task en Sub-task, de statussen To Do, In Progress, Tests, In Review, Klaar voor merge en Done (B-200 vraag 2 en 3, dev-loop) en het koppeltype 'herstel van' (ASM-223, dev-loop; B-59 vraag 4). Klaar voor merge betekent: wacht op de merge door ROL-01, geen uitrol. De hoofdsessie kijkt dat na ..." (rest blijft). Status erbij: "aangevuld door B-59 (CHG-082)". Gevolg zonder eigen rij: G-02.15 en ACT-01.2 verwijzen al naar ASM-126. Een lopend project zonder de nieuwe statussen of het koppeltype is daar "niet bruikbaar" en volgt de bestaande route (ACT-02.59, na 2 pogingen GOV-08). |
| ASM-100 (register r.644; korte naam) | "Alleen ROL-01 (of zijn bouwsessie) zet een backlog-item in Jira op In Progress, als de bouw begint, en op Done; de keten maakt items alleen in To Do en verandert daarna niets (B-58)"; korte naam "Carlo zet items op In Progress" | "De keten maakt items alleen in To Do, na GOV-18, en verandert daarna niets. Na To Do zet de dev-loop (Loop 2, gestart door ROL-01; in Jira alleen via dev-loop AGT-32) de status: In Progress bij het oppakken, Tests na de bouw, In Review na geslaagde tests (anders terug naar In Progress), Klaar voor merge als de feature op de merge door ROL-01 wacht, en Done na die merge, ook voor het epic (B-200 vraag 2-4, dev-loop). De dev-loop zet ook de labels devloop, geblokkeerd, wacht-op-voorganger, review-geslaagd en review-bezig (ASM-224, ASM-232, dev-loop). Hij maakt hersteltaken 'Herstel n' in In Progress, gekoppeld 'herstel van', zonder GOV-18: een uitzondering op B-58, die volgt uit ACT-33.7 en ASM-223 (dev-loop); toegevoegd door Socrates. Een taak die ROL-01 op zijn eigen naam In Progress zet zonder label devloop, pakt de dev-loop niet op (B-200 vraag 5); dan zet ROL-01 zelf de status. De bouw valt buiten de scope (B-29); de regels staan in het dev-loop-model (B-59)". Korte naam: "dev-loop zet statussen na To Do". Status erbij: "gewijzigd door B-59 (CHG-082)". |
| ASM-89 (register r.630; korte naam) | "Een backlog-item telt als open zolang zijn status in Jira niet Done is. Klaar zetten is de status op Done zetten; dat doet ROL-01 (of zijn bouwsessie) na de merge. De dagstart telt de taken van de lopende slice met status To Do of In Progress, zonder subtaken en epic, en start PRC-02 bij 10 of minder (B-42)" | "Een backlog-item telt als open zolang zijn status in Jira niet Done is. Klaar zetten is de status op Done zetten; dat doet de dev-loop na de merge door ROL-01, of ROL-01 zelf bij werk buiten de dev-loop (ASM-100). Er is geen telling meer die PRC-02 start (B-59)". Korte naam blijft. Status erbij: "gewijzigd door B-59 (dagstart vervalt)". |
| ASM-101 (register r.645) | "... Het epic gaat op Done als al zijn taken Done zijn; dat doet ROL-01 (of zijn bouwsessie). De dagstart telt alleen taken, geen epic en geen subtaken (B-58)" | "... Het epic gaat op Done als al zijn taken Done zijn; dat doet de dev-loop na de merge door ROL-01 (B-200 vraag 4, dev-loop), of ROL-01 zelf (ASM-100)." De zin over de dagstart vervalt (B-59). |
| ASM-118, regel 1 (register r.672) | "(1) alleen ROL-01 of zijn bouwsessie zet een taak in Jira op In Progress en Done (B-58; tot CHG-081: verplaatst een taak naar in-progress en done)" | "(1) alleen ROL-01 of de backlog-manager van de dev-loop (AGT-32) verandert de status van een taak in Jira na To Do (B-59, ASM-100; tot CHG-082: 'zet een taak in Jira op In Progress en Done'; tot CHG-081: verplaatst een taak naar in-progress en done)" |
| ROL-01, verantwoordelijkheid (register r.88) | "... Zet een backlog-item op klaar als het gebouwd en gemerged is (ASM-89; sinds B-58 de status Done in Jira). Maakt per klantproject het Jira-project aan en geeft de sleutel (ASM-126). ..." | "... Na zijn merge zet de dev-loop de backlog-items op Done; bij werk buiten de dev-loop zet hij zelf de status (ASM-89, ASM-100; B-59). Maakt per klantproject het Jira-project aan, met de statussen en het koppeltype van ASM-126, en geeft de sleutel. Vraagt om de volgende slice of wens als hij die wil (ASM-129). ..." |
| `ORGANISATIE.md` r.69 (wat Carlo doet) | "een backlog-item op klaar zetten na de merge (ASM-89 – wanneer een backlog-item open is);" | "de merge van een feature; daarna zet de dev-loop de backlog-items op Done, en bij eigen werk zet hij zelf de status (ASM-89 – wanneer een backlog-item open is; ASM-100 – dev-loop zet statussen na To Do);" |
| `ORGANISATIE.md` r.103 | "... Jira-project per klant aanmaken (ASM-126), backlog-items op klaar in Jira, ..." | "... Jira-project per klant aanmaken met de statussen en het koppeltype van ASM-126, status zetten bij eigen werk (ASM-100), om de volgende slice vragen (ASM-129), ..." |
| systemen, Jira (register r.146; `ORGANISATIE.md` r.139) | gebruik "... De hoofdsessie maakt en leest items via een koppeling (K10); ROL-01 en zijn bouwsessie zetten de status"; label "besloten (B-58); de koppeling is open (OPEN-55)" | gebruik "... De hoofdsessie maakt en leest items via een koppeling (K10). Na To Do zetten de dev-loop en ROL-01 de status (To Do, In Progress, Tests, In Review, Klaar voor merge, Done; ASM-100, ASM-126). De dev-loop gebruikt Jira ook als zijn geheugen: labels, commentaar per stap, branch en basis-sha in het epic, en hersteltaken (ASM-223, ASM-224, ASM-229, ASM-232, dev-loop)"; label erbij: "statussen, labels en wie ze zet: besloten (B-59)". `ORGANISATIE.md` r.139: "...; Carlo maakt het project aan (ASM-126); na To Do zetten de dev-loop en Carlo de status (ASM-100)". |
| `ORGANISATIE.md` r.170 (§5) | "ROL-01 project owner · Jira · backlog-item op klaar (ASM-89); de sleutel van het Jira-project aan de hoofdsessie (ASM-126)" | "... · status bij eigen werk (ASM-89, ASM-100); de sleutel van het Jira-project aan de hoofdsessie (ASM-126)" |
| `communicatiemodel.md` K10 (r.28) | "... Carlo en zijn bouwsessie werken er rechtstreeks in (de bouw valt buiten de scope). ..." | "... Carlo en de dev-loop werken er rechtstreeks in; in de dev-loop alleen de backlog-manager (AGT-32, dev-loop). De bouw valt buiten de scope (B-29). ..." (rest blijft) |
| `communicatiemodel.md` §2 rij 14 (r.49), kolom "Wat wegvalt" | "toewijzing; de status staat in Jira, alleen Carlo verandert hem (ASM-100)" | "toewijzing door de keten; de status staat in Jira; na To Do verandert alleen Carlo of de dev-loop hem (ASM-100)" |
| `communicatiemodel.md` §2 rij 22 (r.57) | "Carlo → Jira (buiten de scope) · taak in uitvoering of klaar · na de keten · K10: Carlo of zijn bouwsessie zet de status op In Progress of Done (ASM-89, ASM-100, ASM-101; B-58)" | "dev-loop of Carlo → Jira (buiten de scope) · status, labels en hersteltaken na To Do · na de keten · K10: de dev-loop zet In Progress, Tests, In Review, Klaar voor merge en Done, met labels; Carlo de status bij eigen werk (ASM-89, ASM-100, ASM-101; B-59)" (kolommen "Vervangt" en "Wat wegvalt" blijven) |
| skill `regelbestanden-en-kwaliteitslat` (register r.480; `capabilities-en-skills.md` r.87) | status "bestaat" | status "uitbreiden"; erbij `uitbreiden_omdat_chg082`: "werkregel 1 in AGENTS.md (skill r.34) noemt nog de mappen; nieuwe tekst volgens ASM-118 regel 1 (CHG-081, CHG-082). Al op de doorvoerlijst (PRP-226); doorvoeren via PRC-08 met akkoord van ROL-01, samen met de dev-loop" |

### Deel B. Het implementatieplan van Atlas (vraag 1 ja, vraag 2 afwijkend)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| ASM-130 (nieuw; register `aannames`) | — | "Atlas maakt in zijn implementatieplan voor elk scherm met backendwerk twee werkpakketten: een frontendpakket dat het scherm bouwt met mockdata (met paginabrief en paginatype) en een backendpakket dat ervan afhangt. Backendwerk is het werk achter het OpenAPI-deel van het bouwcontract: bij P2 en P3 API-routes of serveracties, services, gegevenstoegang, database en migraties, autorisatie en koppelingen; bij P1 alleen eigen endpoints of plugincode, koppelingen en de API van een headless CMS. Bij P1 zonder OpenAPI-deel is er geen backendwerk: template, blokken en de configuratie van het contentmodel vormen één frontendpakket, gebouwd met voorbeeldcontent volgens het templatecontract. Gebruikt een backendpakket meer schermen, dan hangt het af van al hun frontendpakketten; backendwerk dat bij geen scherm hoort, is een eigen pakket zonder die afhankelijkheid. Zo komen in Jira twee taken, de backendtaak met de koppeling 'wordt geblokkeerd door' de frontendtaak (ASM-102). De dev-loop begint de backendtaak pas na het akkoord van ROL-01 op de werkende frontend (GOV-48; label geblokkeerd in ACT-30.6, weg in ACT-36.7; dev-loop). Een scherm zonder backendwerk blijft één frontendpakket. Aanname, feitencontrole Atlas: de mockdata volgen het goedgekeurde bouwcontract en zitten achter dezelfde aanroep als de echte gegevens (mock-adapter of mock-server volgens het OpenAPI-bestand), zodat het backendpakket alleen de databron omzet en de schermen niet wijzigt." Status: "besloten (B-200 vraag 33, dev-loop); afbakening per profiel bevestigd (B-59 vraag 1); ontwerpkeuze van Atlas (2026-12-14)". Bron: "voorstel-chg-208.md vraag 33; FND-258 en PRP-239 (dev-loop); Atlas 2026-12-14". Korte naam: "frontend en backend apart per scherm". |
| ASM-131 (nieuw; register `aannames`) | — | "Atlas mikt in zijn plan op taken van circa 400 gewijzigde regels. Geen harde grens, en bij een grotere taak noemt hij geen reden: Sentinel splitst de review dan zelf in delen (ADR-007 S7). ROL-01, letterlijk: '400 regels is voor de code review omdat een grotere hoeveelheid code niet goed reviewed kan worden. probeer daarom taken van ca 400 regels aan te houden of sentinel splitst daarna de taken'. Atlas schat per werkpakket de omvang, geteld zoals Sentinel (S7): `git diff --numstat` met de uitsluitingen van Sentinel (`limits.excludeGlobs`; nu npm-, pnpm- en yarn-lockfiles, `dist/**`, `*.min.js`, `*.min.css`). Tests, migraties, documentatie en gegenereerde code buiten `dist/**` (bijvoorbeeld EF Core designer- en snapshotbestanden, gegenereerde API-clients) tellen mee. Bij P1 tellen configuratie en content in de CMS-database niet mee. Of S7 toegevoegde en verwijderde regels optelt, is nog niet vastgesteld." Status: "besloten (ADR-007 V15; B-59 vraag 2, afwijkend van het advies: geen reden bij een grotere taak); 'sentinel splitst de taken' gelezen als: Sentinel splitst de review (lezing hoofdsessie, 2026-12-14); telling volgens Atlas (2026-12-14)". Bron: "ADR-007 r.114, r.133, r.169; B-59". Korte naam: "taken van circa 400 regels". |
| ACT-02.9, output (register r.253; `PRC-02` r.64) | "werkpakketten met AC-verwijzingen en afhankelijkheden; sectie Breaking changes" | "werkpakketten met AC-verwijzingen en afhankelijkheden; per scherm met backendwerk een frontendpakket met mockdata en een backendpakket dat ervan afhangt (ASM-130); werkpakketten waarvan de taak naar de schatting van Atlas circa 400 gewijzigde regels heeft (ASM-131); sectie Breaking changes". `PRC-02` r.64 volgt. Naam en vervolg blijven. |
| `PRC-02` r.334 (interactiediagram, Note bij ACT-02.9) | "Document: implementatieplan met werkpakketten, AC-verwijzingen, afhankelijkheden en de sectie Breaking changes (...)" | "Document: implementatieplan met werkpakketten (per scherm met backendwerk frontend en backend apart, taken van circa 400 regels; ASM-130, ASM-131), AC-verwijzingen, afhankelijkheden en de sectie Breaking changes (...)" |
| CAP-12 (register r.429; `capabilities-en-skills.md` r.37) | omschrijving "werkpakketten met AC-verwijzingen, afhankelijkheden en breaking changes" | "werkpakketten met AC-verwijzingen, afhankelijkheden en breaking changes; per scherm frontend en backend apart (ASM-130) en taken van circa 400 regels (ASM-131)" |
| ROL-04, verantwoordelijkheid (register r.119) | "... het implementatieplan met werkpakketten (r.43) en het API-contract als bouwcontract (r.41). ..." | "... het implementatieplan met werkpakketten (r.43), met per scherm met backendwerk een frontendpakket met mockdata en een backendpakket dat erop wacht, en taken van circa 400 gewijzigde regels (besloten, B-59; ASM-130, ASM-131; nog niet in de skills), en het API-contract als bouwcontract (r.41). ..." "Maakt geen taken, issues of backlog-items (r.43)" blijft. |
| skill `architect-implementation-plan` (register r.481; `capabilities-en-skills.md` r.88) | status "bestaat" | status "uitbreiden"; erbij `uitbreiden_omdat_chg082`: "frontendpakket met mockdata en backendpakket dat erop wacht, per scherm met backendwerk, met de afbakening per profiel (ASM-130; r.150-159, r.171, r.199); taken van circa 400 gewijzigde regels (ASM-131; r.159 'in één sessie af'); toets en voorbeeld nalopen (r.196, r.200). Doorvoeren via PRC-08 met akkoord van ROL-01, samen met de dev-loop (doorvoerlijst stap 8 en 9)". `doorgevoerd` blijft. |
| skill `ontwerp-controle` (register r.484; `capabilities-en-skills.md`) | status "bestaat" | status "uitbreiden"; erbij `uitbreiden_omdat_chg082`: "de rij Implementatieplan controleert niet op de splitsing per scherm met backendwerk en de afhankelijkheid van het backendpakket (ASM-130; feitencontrole atlas-licht 2026-12-14)" |
| RACI ACT-02.9 (register r.561; `verantwoordelijkheden.md`) | skills "architect-implementation-plan (bestaat, doorgevoerd in fase 2 en 3: PRP-082), ..." | "architect-implementation-plan (uitbreiden sinds CHG-082; eerder doorgevoerd in fase 2 en 3: PRP-082), ..." |
| `activiteit-skillmatrix.md` r.51, r.53, r.56, r.57, r.72; `agent-skillmatrix.md` r.78, r.93, r.96 | `architect-implementation-plan` b bij ACT-02.7, 02.9 en 03.6; `regelbestanden-en-kwaliteitslat` b bij ACT-02.6, 02.7 en 02.57; `ontwerp-controle` b bij ACT-03.6 en 03.14 | die drie skills op u (CHG-082) bij hun stappen; `agent-skillmatrix.md` r.78 en r.93 "uitbreiden (CHG-082)", r.96 noemt de uitbreiding. Tellingen: deel E. |

### Deel C. Wanneer PRC-02 start (antwoord 3 en aanvullingen; vraag 6 ja)

| Plek | Nu | Voorstel |
| --- | --- | --- |
| ASM-129 (nieuw; register `aannames`) | — | "PRC-02 start alleen op verzoek van ROL-01 of op het signaal van de backlog-manager van de dev-loop: pakt die het laatste epic in To Do op, dan start de hoofdsessie PRC-02 voor de volgende slice (ACT-30.4 en ACT-30.8, D23, dev-loop; B-200 vraag 7), en na PRC-01 voor slice 1 (ASM-95; B-59 vraag 6). Weekmoment en dagstart starten PRC-02 niet meer (B-59). PRC-02 loopt daarna zoals nu: GOV-07 alleen als het plan de volgende slice niet bepaalt (G-02.1); toets door Atlas en GOV-18; de items komen pas na GOV-18 in To Do. Loopt er al een doorloop, dan geen tweede start en vervalt het signaal (G-02.8, ASM-33). De lopende doorloop zet een epic in To Do; pakt de dev-loop dat later als laatste op, dan komt het signaal opnieuw. Anders start de volgende slice alleen op verzoek." Status: "besloten (B-200 vraag 7, dev-loop; B-59 antwoord 3: 'alleen wanneer daarom gevraagd wordt door mij of de backlogplannier', en 'backlogplanner is de backlog-manager', ROL-01 2026-12-14; B-59 vraag 6, 2026-12-15); aanname van Socrates, afgeleid uit G-02.8 en ASM-33: het signaal vervalt bij een lopende doorloop". Korte naam: "PRC-02 op verzoek of signaal". |
| PRC-02, aanleiding (register r.187) | "Weekmoment of dagstart van PRC-07 dat een doorloop nodig vindt, een verzoek van ROL-01, of het einde van PRC-01 (slice 1)" | "Een verzoek van ROL-01, het signaal van de backlog-manager van de dev-loop dat het laatste epic uit To Do is opgepakt (ASM-129), of het einde van PRC-01 (slice 1)" |
| PRC-02, afhankelijkheden (register r.200) | "start uit PRC-07 of op verzoek; ..." | "start op verzoek, op het signaal van de dev-loop (ASM-129) of na PRC-01; ..." |
| `proces-catalogus.md` r.16 (startconditie PRC-02) | "Weekmoment of dagstart van PRC-07, verzoek van Carlo, of einde van PRC-01 (slice 1); ..." | "Verzoek van Carlo, signaal van de backlog-manager (ASM-129 – PRC-02 op verzoek of signaal), of einde van PRC-01 (slice 1); ..." |
| `PRC-02` r.13-17 (Triggers) en r.43 (Gestart door) | weekmoment (r.14), dagstart (r.15), verzoek (r.16), einde PRC-01 (r.17); "Gestart door: PRC-07, ROL-01 of PRC-01." | r.14 en r.15 vervallen; nieuwe trigger: "het signaal van de backlog-manager van de dev-loop: hij pakt het laatste epic in To Do op (ACT-30.8, dev-loop; ASM-129)"; r.17 blijft; r.43: "Gestart door: ROL-01, de dev-loop (PRC-30, dev-loop) of PRC-01." |
| `PRC-02` r.100 (Trigger tijdens een lopende doorloop) | "er komt geen tweede start (G-02.8). Komen weekmoment en dagstart samen, dan start alleen de eerste een doorloop (ASM-84)." | "er komt geen tweede start (G-02.8); ook het signaal van de dev-loop start dan niets en vervalt (ASM-129)." |
| `PRC-02` r.118 (Flowlimiet) | "vervalt (ASM-93 – flowlimiet vervalt). Het weekmoment kan daardoor een slice toevoegen terwijl er meer dan 10 items open staan; Carlo houdt de controle via GOV-18." | "vervalt (ASM-93 – flowlimiet vervalt). Het backlog groeit alleen op verzoek, op het signaal van de dev-loop (ASM-129) of na PRC-01 voor slice 1 (ASM-95); Carlo houdt de controle via GOV-18." |
| `PRC-02` r.178 (tussendiagram, startknoop) en r.251 (interactiediagram, Note) | `S(["Weekmoment, dagstart, verzoek of einde PRC-01"])`; "start bij het weekmoment of de dagstart (PRC-07), een verzoek van Carlo (K6) of het einde van PRC-01" | `S(["Verzoek, signaal backlog-manager of einde PRC-01"])`; "start bij een verzoek van Carlo (K6), het signaal van de backlog-manager (ASM-129) of het einde van PRC-01" |
| ASM-93 (register r.635) | "... Gevolg: de dagstart start pas bij 10 of minder open items (B-42), maar het weekmoment start een slice ongeacht het aantal (B-40, ASM-84). Het backlog kan dan per weekmoment met één slice groeien ..." | Tekst blijft (historisch); erbij `gewijzigd_door: "B-59: de gevolgzin over dagstart en weekmoment vervalt; het backlog groeit alleen op verzoek, op het signaal van de dev-loop (ASM-129) of na PRC-01 voor slice 1 (ASM-95); ROL-01 houdt de controle via GOV-18"` |
| ASM-95 (register r.637), bron | "B-35; zonder deze start begint slice 1 pas bij de volgende opening, het weekmoment of een verzoek" | "B-35; zonder deze start begint slice 1 pas op een verzoek van ROL-01 (sinds B-59; tot CHG-082: 'bij de volgende opening, het weekmoment of een verzoek')"; status erbij "bevestigd in B-59 (vraag 6)" |
| `communicatiemodel.md` §2 rij 28 (nieuw) | — | "dev-loop → hoofdsessie · signaal: laatste epic uit To Do opgepakt · aanleiding PRC-02 (ACT-30.8, dev-loop) · geen kanaal: dezelfde hoofdsessie (AGT-08) draait de dev-loop en de keten · — (nieuw) · —". Label: besloten (B-59). |
| `ORGANISATIE.md` r.54-56 (Mate van automatisering) | "Het ritme (PRC-07) start de volgende slice zonder dat Carlo erom vraagt (B-33 – ...). Dat gebeurt op twee momenten: het weekmoment ...; de dagstart ..." | "PRC-02 start alleen op verzoek van Carlo, op het signaal van de backlog-manager van de dev-loop (ASM-129 – PRC-02 op verzoek of signaal; B-59), of na PRC-01 voor slice 1 (ASM-95). Er is geen ritme meer dat de volgende slice zelf start." |
| `ORGANISATIE.md` r.183 | "PRC-07 (ritme: weekmoment en dagstart) start PRC-02. ..." | "PRC-07 (melding bij openen) meldt bij het openen wat op Carlo wacht en probeert een wachtende PRC-02-stap opnieuw. PRC-02 start op verzoek van Carlo, op het signaal van de dev-loop (ASM-129) of na PRC-01 voor slice 1 (ASM-95)." |
| skill `regie` (register r.466) | status "bestaat" | blijft "bestaat": `regie` noemt geen aanleidingen van een doorloop (gelezen 2026-12-14). Het ritme staat in `backlog-regie` (ASM-105); de start uit de dev-loop staat in `dev-loop-orchestration` (doorvoerlijst stap 8). |

### Deel D. Het ritme (PRC-07) vervalt; de melding bij openen blijft (antwoord 3, "het weekmoment mag ook weg"; vraag 5 ja)

**D1. Vervalt** (ID's blijven met status vervallen):

| Plek | Nu | Voorstel |
| --- | --- | --- |
| B-33 (register r.46; `ORGANISATIE.md` r.83) | "Er komt een vast ritme met een wekmechanisme. ..." | Tekst blijft; erbij `gewijzigd_door: "B-59: geen ritme en geen wekmechanisme meer"`. `ORGANISATIE.md` r.83: "(vervallen door B-59)". |
| B-44 (register r.69) | "... vraag 10 (nee: de inhaalcheck meldt alleen, ROL-01 beslist) ..."; `gewijzigd_door: "B-58 (antwoord 13 en 14 ...)"` | `gewijzigd_door` erbij: "; B-59 (antwoord 10: de inhaalcheck vervalt)" |
| B-40, B-41, B-42 (register r.53-55; `ORGANISATIE.md` r.90-92) | weekmoment maandag 12:00; dagstart bij openen; drempel 10 | teksten blijven; elk `gewijzigd_door: "B-59: vervallen"`; `ORGANISATIE.md` elk "(vervallen door B-59)" |
| ACT-07.1, ACT-07.2, ACT-07.3 (register r.305-307); G-07.1, G-07.2, G-07.3 (r.345-347); RACI ACT-07.1 t/m 07.3 (r.608-610) | weekmoment, cron-taak, gemist weekmoment; beslispunten gemist?, drempel, alsnog? | `status: "vervallen (B-59, CHG-082)"`. Bij ACT-07.1 vervallen ook de volgorde nagaan en de melding van de wachttijd op Atlas (ASM-23; OPEN-13 blijft open als vraag uit 0.18). |
| ACT-07.4 (register r.308; RACI r.611) | "Dagstart uitvoeren"; output met telling, drempel en melding; vervolg G-07.2; RACI besl "ROL-02 (G-07.2)" | telling, drempel en vervolg G-07.2 vervallen; de rest staat in D2 |
| GOV-07 (register r.400), processen | [PRC-02, PRC-07] | [PRC-02] |
| ASM-84, ASM-85, ASM-97 (register r.625, 626, 639) | tijden van het ritme; cron in de hoofdsessie; gemist weekmoment alleen melden | status erbij "vervallen (B-59, CHG-082)" |
| ASM-23 (register `aannames_0_18_stapniveau` r.718, stap ACT-07.1) | stap ACT-07.1 | erbij: "vervallen met ACT-07.1 (B-59)" |
| ASM-104 (register r.649) | "... en de datum van het laatste weekmoment ..." | die woorden vervallen (B-59) |
| ASM-105 (register r.650) | "Het ritme (weekmoment, cron-taak, inhaalcheck en dagstart) staat in de nieuwe skill backlog-regie, niet in regie" | tekst blijft; erbij `gewijzigd_door: "B-59: weekmoment, cron-taak, inhaalcheck en dagstart vervallen; de melding bij openen staat in backlog-regie"` |
| OPEN-31, OPEN-38, OPEN-40, OPEN-41 (register r.681, 688, 690, 691) | vragen over geplande taken en cron | status erbij "vervallen (B-59: de keten gebruikt geen geplande taken meer)" |
| CAP-38 (register r.448; `capabilities-en-skills.md` r.56) | "Wekmechanisme beheren" | `status: "vervallen (B-59)"` |
| CAP-20 (register r.437; `capabilities-en-skills.md` r.45) | "volgende slice of wens bepalen, uitbreidingslijst bijhouden, weekmoment en dagstart" | "volgende slice of wens bepalen, uitbreidingslijst bijhouden, melding bij openen"; stappen zonder ACT-07.1, 07.3 |
| CAP-37 (register r.447) | "... lopende doorloop, datum weekmoment (ASM-80)" | "... lopende doorloop (ASM-80)" |
| systemen, Claude Code (register r.143; `ORGANISATIE.md` r.136) | gebruik "... geplande taken (cron, /loop), hooks, plugins"; "cron en `/loop`" | erbij: "; geplande taken gebruikt de keten niet meer (B-59)"; `ORGANISATIE.md` r.136: "cron en `/loop` (niet meer gebruikt door de keten, B-59)" |
| `ORGANISATIE.md` r.145 (grenzen uit de feiten) | "Een cron-taak vuurt alleen als ... (OPEN-38 – verloopt een cron-taak?)." | erbij: "De keten gebruikt geen cron meer (B-59); OPEN-38 is vervallen." |
| `communicatiemodel.md` §6 r.105 | "Of een herhalende cron-taak verloopt (OPEN-38), hoe lang het transcript van de hoofdsessie blijft (OPEN-39), of cron in de VS Code-extensie werkt (OPEN-40) en wat cron doet als Claude bezig is (OPEN-41)." | "Hoe lang het transcript van de hoofdsessie blijft (OPEN-39). De vragen over cron (OPEN-38, 40, 41) zijn vervallen met B-59." |
| `proefdoorloop.md` r.24 | "OPEN-31, 38, 40, 41 · Het weekmoment (cron, maandag 12:00): ..." | "OPEN-31, 38, 40, 41 · vervallen: het weekmoment bestaat niet meer (B-59, CHG-082)" |
| register `meta.openstaand_chg081` (r.14) | "... skill backlog-regie (beschrijving, bestanden, stand, bij openen, dagstart, ...)" | "dagstart" wordt "melding bij openen (sinds B-59 zonder telling)" |
| skill `backlog-regie` (register r.500; `capabilities-en-skills.md` r.92) | capability met CAP-38; ondersteunt "... 07.1 t/m 07.4"; output "... telling voor de dagstart; melding aan ROL-01 van wat wacht; cron-taak van het weekmoment aanwezig"; validatie "... de telling volgt ASM-89 ..." | CAP-38 eruit; ondersteunt "... 07.4"; output zonder telling en cron-taak, met "melding bij openen"; validatie zonder "de telling volgt ASM-89"; `uitbreiden_omdat` erbij "weekmoment, cron-taak, inhaalcheck en dagstart eruit (B-59)" |
| `skills_niet_in_1_0` weekmoment, delivery-management (register r.505, 507; `capabilities-en-skills.md` r.115, 117) | "weekmoment in backlog-regie ..."; "telling voor de dagstart (ASM-89) naar backlog-regie ..." | "weekmoment vervalt ook in 1.0 (B-59) ..."; "telling voor de dagstart vervalt (B-59); bord, limieten en budget vallen weg" |
| `stappen_0_18_niet_overgenomen` ACT-02.51 (register r.366) | "het tellen van open items is de dagstart in PRC-07 (ACT-07.4, B-41)" | erbij: "; vervallen met B-59" |
| D2 (register r.74; `ORGANISATIE.md` r.48) | gedekt_door [PRC-02, PRC-07] | [PRC-02] |
| ROL-02 (register r.98; `ORGANISATIE.md` r.104) | "... draait het ritme (PRC-07); ..."; "... , ritme" | "... meldt bij het openen van de sessie wat op ROL-01 wacht (PRC-07); ..."; "... , melding bij openen" |
| FND-013 (`bevindingen.md` r.18; register PRC-02 en PRC-07 `risicos`) | open, kleiner door B-40 en B-41 | stand: "vervallen met B-59: er is geen ritme of cron meer dat momenten kan missen. PRC-02 start op verzoek of op het signaal van de dev-loop; dat werkt alleen in een open sessie, net als de rest van de keten (feiten, afleiding 3)" |
| `bevindingen.md` r.62 (tabel per proces, PRC-07) | "PRC-07 ritme: weekmoment en dagstart · ... ritme mist momenten (FND-013) · ... dit proces is de automatisering · GOV-07" | "PRC-07 melding bij openen · skill voor het ritme (FND-094) · — · — · — · hoofdsessie (FND-096) · meldt alleen, start niets (B-59) · —" |
| PRP-076 (`voorstellen.md` r.18, r.103-114) | cron herstellen en inhaalcheck bij openen | status erbij "vervallen door B-59 (CHG-082)" |
| `communicatiemodel.md` K7 (r.25), rij 16 (r.51) | cron-taak; weekmoment maandag 12:00 | "vervallen (B-59)" |
| `communicatiemodel.md` §3 Doorloop (r.73) | "... datum van het laatste weekmoment; ... · de dagstart en het weekmoment" | zonder "datum van het laatste weekmoment"; gelezen door "de melding bij openen; de hoofdsessie" |
| `communicatiemodel.md` §5 r.89, r.92 | "Het weekmoment hangt aan cron (K7), de rest aan het openen van de sessie (K8). Restrisico: FND-013."; "Het weekmoment van 1.0 gaat de volgorde na en start PRC-02 ..." | "Er is geen weekmoment of cron meer (B-59); alles in de keten hangt aan een open sessie (K8) of een verzoek van Carlo."; "Het weekmoment vervalt ook in 1.0 (B-59)." |
| `ORGANISATIE.md` r.224, r.227 | "... en voor het weekmoment OPEN-31, OPEN-38, OPEN-40 en OPEN-41 (cron)"; "Voorstel CHG-080 (Concept): ..." | het deel over het weekmoment vervalt; r.227 wordt: "**Voorstel CHG-080:** achterhaald door B-59 (in het dev-loop-model: vervalt door besluit 4b, ASM-209)." |
| CHG-080 elders: register `meta.status_model` (r.13), korte naam (r.1021), OPEN-11 `waarneming_chg080` (r.677), B-56 `stand_chg080` (r.57); `wijzigingen.md` r.50-51; `communicatiemodel.md` r.60 (rij 27); `ORGANISATIE.md` r.94, r.213 | "Concept" of "voorstel" | overal erbij: "achterhaald door B-59 (dev-loop: vervalt door besluit 4b)"; korte naam "voorstel: ritme vraagt, start de volgende slice niet zelf (achterhaald door B-59)" |
| `overzichten/activiteit-skillmatrix.md` r.9, r.125, r.129-132; `verantwoordelijkheden.md` r.138-145; `agent-skillmatrix.md` r.119, r.129 | "Alle 88 stappen"; "PRC-07 ritme: weekmoment en dagstart (4 stappen)"; rijen ACT-07.1 t/m 07.4; "backlog en ritme" | "Alle 85 stappen ... (88 tot CHG-082)"; "PRC-07 melding bij openen (1 stap; 4 tot CHG-082)"; ACT-07.1 t/m 07.3 "vervallen (B-59)"; ACT-07.4 met de nieuwe naam; "backlog en melding bij openen" |
| `afbouwlijst-paperclip.md` r.29, r.39 | routines Weekmoment en Dagstart van Paperclip | blijven: dit gaat over Paperclip, niet over 1.0 |

**D2. Wat overblijft: de melding bij openen** (vraag 5 ja)

De dagstart deed naast tellen en starten ook dit: ROL-01 melden wat op hem wacht (open vragen, akkoorden, escalaties, blokkades) en een doorloop die op Jira wacht opnieuw proberen. Andere processen rekenen daarop als ROL-01 niet antwoordt: G-02.1, G-02.15, GOV-07, ASM-98, PRC-02 (uitzondering "Jira niet bereikbaar"), `PRC-03` r.82, `PRC-04` r.81, `PRC-06` r.46 en communicatiemodel rij 9.

| Plek | Voorstel |
| --- | --- |
| PRC-07 (register r.208; `processen/PRC-07-ritme.md`; `proces-catalogus.md` r.21, r.34, r.54, r.67) | naam "Melding bij openen" (vorige naam "Ritme: weekmoment en dagstart"); doel "Bij het openen of hervatten van de sessie ROL-01 melden wat op hem wacht, en een stap van PRC-02 die op Jira wacht opnieuw proberen"; start "sessie geopend of hervat (K8)"; einde "melding gedaan; een wachtende PRC-02-stap opnieuw geprobeerd"; roept_aan [PRC-02] (alleen de wachtende stap, geen nieuwe doorloop); open [OPEN-55]; risicos zonder FND-013; label "besloten (B-59)". Eén stap (ACT-07.4), geen beslispunten. Het bestand blijft `PRC-07-ritme.md` (de procesbeschrijving noemt de nieuwe naam). |
| ACT-07.4 (register r.308; RACI r.611; `PRC-07` r.50) | naam "Melding bij openen uitvoeren" (vorige naam "Dagstart uitvoeren"); input "stand (K5)"; output "melding van wat op ROL-01 wacht: open vragen, akkoorden, escalaties, blokkades, en een doorloop die op Jira wacht (ASM-104). Voor die doorloop probeert de hoofdsessie de wachtende stap van PRC-02 opnieuw (G-02.15, ACT-02.60 of ACT-02.61; PRC-02, uitzondering 'Jira niet bereikbaar'). Geen telling en geen start van een nieuwe doorloop (B-59)"; vervolg "einde; of de wachtende stap in PRC-02"; RACI besl "—", cap [CAP-20, CAP-37], skills backlog-regie (uitbreiden) |
| G-02.1, G-02.15 (`afwijkend`), GOV-07 (`bij_afwijzing`), ASM-98 (register r.317, 328, 412, 641); `PRC-02` r.79, r.94; `verantwoordelijkheden.md` r.173 | "de dagstart noemt de vraag" wordt "de melding bij openen noemt de vraag (ACT-07.4)" |
| `PRC-02` uitzondering "Jira niet bereikbaar" (r.116) en r.383 | "bij elke opening noemt de dagstart het" wordt "bij elke opening noemt de melding bij openen het (ACT-07.4)" |
| `PRC-03` r.82, `PRC-04` r.81, `PRC-06` r.46 | "de dagstart noemt ..." wordt "de melding bij openen noemt ... (PRC-07)" |
| `communicatiemodel.md` K8 (r.27), rij 9 (r.44), rij 17 (r.52), rij 18 (r.53) | K8: "bij elke opening draait de melding bij openen (B-59)"; rij 9: "nu noemt de melding bij openen open vragen"; rij 17: "opening → hoofdsessie · melding bij openen · ACT-07.4 · K8; K10 voor een doorloop die op Jira wacht"; rij 18 blijft |
| ASM-110 (register r.655); `verantwoordelijkheden.md` r.188 | "... de stand en het ritme (ROL-01 ziet ze via de dagstart)" wordt "de stand (ROL-01 ziet wat wacht via de melding bij openen)" |
| D3, D5 (register r.75, r.76; `ORGANISATIE.md` r.49) | gedekt_door blijft met PRC-07 |
| korte namen PRC-07, ACT-07.4 | "melding bij openen"; "Melding bij openen uitvoeren" |

### Deel E. Administratie bij het doorvoeren

| Plek | Voorstel |
| --- | --- |
| register `meta` | versie volgens de versieregel. `status_model` krijgt een zin over CHG-082 (B-59). Nieuw veld `openstaand_chg082`: "door te voeren via PRC-08, met akkoord van ROL-01, samen met de dev-loop (doorvoerlijst stap 8 en 9): `architect-implementation-plan` (ASM-130, ASM-131); `ontwerp-controle` (rij Implementatieplan); `backlog-regie` (de statussen en het koppeltype van ASM-126 nalopen bij ACT-01.2 en G-02.15; weekmoment, cron-taak, inhaalcheck en dagstart eruit; melding bij openen met de nieuwe poging van een wachtende PRC-02-stap; aanleiding van PRC-02 volgens ASM-129); `regelbestanden-en-kwaliteitslat` (werkregel 1, ASM-118) en AGENTS.md van lopende klantprojecten; de cron-taak van het weekmoment in lopende klantprojecten weghalen". `vrije_ids` bijgewerkt. |
| register `korte_namen`; `overzichten/namen-stappen-en-beslispunten.md` | CHG-082 en B-59 "model 1.0 volgt de dev-loop"; ASM-100 "dev-loop zet statussen na To Do" (was "Carlo zet items op In Progress"); ASM-129, ASM-130 en ASM-131 zoals hierboven; PRC-07 "melding bij openen" en ACT-07.4 "Melding bij openen uitvoeren"; ACT-07.1 t/m 07.3 en G-07.1 t/m G-07.3 met "(vervallen, B-59)" |
| Tellingen (`proces-catalogus.md` r.34, r.36; `activiteit-skillmatrix.md` r.125-137; `verantwoordelijkheden.md` r.138-145, r.153-154, r.205) | stappen 88 → 85; beslispunten 37 → 34; stappen met een skill op u: 14 → 17 (14 met `backlog-regie` min ACT-07.1, 07.2 en 07.3, plus ACT-02.6, 02.7, 02.9, 02.57, 03.6 en 03.14); G-07.1 en G-07.2 uit de beslissers van ROL-02, G-07.3 uit die van ROL-01 |
| `wijzigingen.md` | één regel CHG-082 |
| `ORGANISATIE.md` r.5 (kop) | erbij: "; in 1.0 (CHG-082, B-59) de statussen en de rol van de dev-loop in Jira, de splitsing en omvang in het plan van Atlas, PRC-02 op verzoek, op het signaal van de dev-loop of na PRC-01 voor slice 1, en het ritme vervalt (PRC-07 wordt de melding bij openen)" |
| `ORGANISATIE.md` §10 (na r.226) | nieuwe regel: "**CHG-082:** model 1.0 volgt de dev-loop (B-59): zes statussen, de dev-loop zet de status na To Do, frontend en backend apart per scherm met backendwerk, taken van circa 400 regels, PRC-02 alleen op verzoek, op het signaal van de backlog-manager of na PRC-01 voor slice 1, weekmoment en dagstart vervallen, alleen de melding bij openen blijft. Doorvoeren in de skills samen met de dev-loop (`meta.openstaand_chg082`)." |
| `proces-catalogus.md` r.5 (kop) | erbij: "PRC-02 en PRC-07 bijgewerkt met CHG-082 (B-59): aanleiding van PRC-02, plan van Atlas, het ritme vervalt" |
| `PRC-02` aannames (r.408) | "ASM-100: Carlo zet items op In Progress (...)" wordt "ASM-100: dev-loop zet statussen na To Do (vraag 18; gewijzigd door B-58 en B-59)"; erbij ASM-129, ASM-130 en ASM-131; ASM-84 eruit |
| `PRC-07-ritme.md` | herschreven naar één stap (doel, trigger, systemen zonder cron, input en output, tabellen, uitzonderingen, beide diagrammen, aannames zonder ASM-84, 85, 97 en OPEN-31, 38, 40, 41) |
| Versies | `PRC-02` 1.0.19 → 1.0.20; `PRC-07` 1.0.11 → 1.0.12; `PRC-03`, `PRC-04`, `PRC-06` elk +1 (alleen de regel over de dagstart); elk met een regel in de wijzigingshistorie |
| `eindontwerp.html` | data en bronblokken van PRC-02 en PRC-07, de skillstatus, de aannames, K7, K8 en K10. Niet in deze doorvoer: volgt in stap 6a van de dev-loop, één artifact voor Loop 1 en de dev-loop (opdracht hoofdsessie, 2026-12-15) |

## Niet geraakt (gecontroleerd)

- **ASM-102, ACT-02.11, ACT-02.54, ACT-02.60, ACT-02.61:** één taak per werkpakket blijft, de splitsing zit in het plan en de keten maakt alleen To Do.
- **Labels in Loop 1:** de keten zet geen labels. Het label `devloop` zet de dev-loop bij het oppakken (ACT-30.3, ACT-30.6, dev-loop), en `geblokkeerd` op de backendtaak ook (ACT-30.6). De labels richt ROL-01 in (doorvoerlijst stap 6). Of de hoofdsessie ze moet nalopen, heb ik niet vastgesteld, en ik stel het niet voor.
- **G-02.15, ACT-01.2, ACT-02.59:** verwijzen naar ASM-126; de tekst blijft, behalve de zin over de dagstart (D2).
- **G-02.8, ASM-33:** ongewijzigd; ze gelden ook voor het signaal.
- **PRC-05, GOV-18, ASM-83 (toets door Atlas):** ongewijzigd.
- **`atlas.md`:** hoeft niet te veranderen. Het plan met werkpakketten staat in r.43 en de inhoud in de skill (feitencontrole atlas-licht, 2026-12-14).
- **OPEN-13** (drempel voor een aparte agent naast Atlas): blijft open als vraag uit 0.18; alleen de melding in ACT-07.1 vervalt.

## Overlap met CHG-080 (Concept)

- **Wat overlapt:** CHG-080 adviseerde dat weekmoment en dagstart de volgende slice niet meer zelf starten maar vragen of melden. B-59 gaat verder: beide vervallen, en PRC-02 start alleen op verzoek of op het signaal.
- **Gevolg:** CHG-080 is daarmee achterhaald.
- **Stand van CHG-080:** in model 1.0 krijgt CHG-080 overal "achterhaald door B-59" (deel D1). In het dev-loop-model "vervalt door besluit 4b" (ASM-209, OPEN-225, dev-loop).

## Later geraakt: agents en skills (alleen genoemd, niet gewijzigd)

- `architect-implementation-plan`:
  - r.150-159: werkpakketten en omvang;
  - r.171: frontendpakket;
  - r.196: de toets;
  - r.199: kwaliteitscriteria;
  - r.200: voorbeeld.
- `ontwerp-controle`: de rij Implementatieplan.
- `backlog-regie`: Jira-project nalopen; weekmoment, cron, inhaalcheck en dagstart eruit; de melding bij openen; de aanleiding van PRC-02.
- `regelbestanden-en-kwaliteitslat` r.34: werkregel 1.
- Lopende klantprojecten: een eventuele cron-taak voor het weekmoment weghalen.

## Signaal voor de dev-loop (niet in dit voorstel; voor de doorvoerlijst van model 0.9)

Dit voorstel wijzigt de dev-loop niet.
- ACT-36.7 (dev-loop) haalt het label `geblokkeerd` van de backendtaak weg na één GOV-48. Hangt een backendpakket van meer frontendpakketten af (ASM-130), dan mag dat pas na de laatste GOV-48.
- Het runway-deel en de ritme-rijen van PRP-225 (`docs/dev-loop/organisatie/voorstellen.md` r.98-108), `doorvoerlijst.md` r.50 (backlog-regie: runway in plaats van weekmoment, inhaalcheck en dagstart) en het dev-loop-register r.121 gaan nog uit van het ritme in model 1.0. Met B-59 bestaat dat ritme niet meer; alleen de melding bij openen blijft.

## Vragen aan Carlo

Alle zes beantwoord; de antwoorden staan in de kop. Samen zijn ze het akkoord op dit voorstel (B-59).
- Vraag 1 (alleen bij serverwerk twee taken): ja.
- Vraag 2 (reden bij meer dan circa 400 regels): afwijkend; geen reden, Sentinel splitst de review.
- Vraag 3 (telling van de dagstart): afwijkend en breder; dagstart en weekmoment vervallen.
- Vraag 4 (koppeltype "herstel van" nalopen): ja.
- Vraag 5 (melding bij openen): ja.
- Vraag 6 (slice 1 direct na het akkoord op het voorlopige sliceplan): ja.

## Koppeltabel (alleen voor de controle, niet voor Carlo)

| Vraag | Element |
| --- | --- |
| 1 (ja) | ASM-130, ACT-02.9, CAP-12, ROL-04, skillrijen `architect-implementation-plan` en `ontwerp-controle` |
| 2 (afwijkend) | ASM-131 (geen reden, citaat, lezing), ACT-02.9, `PRC-02` r.334, CAP-12, ROL-04, skillrij `architect-implementation-plan`; de reden is uit `ontwerp-controle` gehaald |
| 3 (afwijkend en breder) en aanvullingen | deel C; deel D1; ASM-89, ASM-101 en B-58 in deel A; B-59 |
| 4 (ja) | ASM-126 (koppeltype), ROL-01, `openstaand_chg082` |
| 5 (ja) | deel D2; ASM-105, CAP-20, `backlog-regie`, ROL-02 en §3 Doorloop in D1; deel E (korte namen, tellingen, `PRC-07-ritme.md`) |
| 6 (ja) | ASM-129, ASM-95, PRC-02 aanleiding en afhankelijkheden, `proces-catalogus.md` r.16, `PRC-02` r.17, r.43, r.118, r.178, r.251, `ORGANISATIE.md` r.5, r.54-56, r.183, §10, B-59 |

## Wijzigingshistorie

| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-14 | Voorstel aangemaakt | Socrates (AGT-02) |
| 0.2 | 2026-12-14 | Controle door socrates-licht en feitencontrole door atlas-licht verwerkt. Nieuw: ASM-130 en ASM-131 volgens Atlas, met vraag 1 van Atlas. Nieuwe rijen: B-58 (gewijzigd door B-59), `ORGANISATIE.md` r.5, r.69, r.95 en r.226, `proces-catalogus.md` r.5 en r.16, `PRC-02` r.334. `regelbestanden-en-kwaliteitslat` en `ontwerp-controle` op uitbreiden; `regie` blijft "bestaat", met reden. ASM-118 regel 1 noemt AGT-32. Eigen toevoegingen in ASM-100 en ASM-129 gemarkeerd. Signaal over ACT-36.7 voor de dev-loop. Vragen 2-4 herschreven; "ook hersteltaken" uit de telling gehaald. | Socrates (AGT-02) |
| 0.3 | 2026-12-15 | Antwoorden van ROL-01 van 2026-12-14 verwerkt: 1 en 4 ja; 2 afwijkend (geen reden, Sentinel splitst de review; ASM-131 met citaat); 3 afwijkend en breder, met de aanvullingen "backlogplanner is de backlog-manager" en "het weekmoment mag ook weg". Gevolg: oud deel D (telling) vervalt; deel C herschreven (PRC-02 alleen op verzoek of signaal); nieuw deel D (ritme vervalt: B-33, B-40 t/m B-42, ACT-07.1 t/m 07.3, G-07.1 t/m 07.3, ASM-84, 85, 97, OPEN-31, 38, 40, 41, CAP-38, K7, FND-013, PRP-076). Nieuwe vraag 5 (melding bij openen) en vraag 6 (slice 1 na PRC-01). | Socrates (AGT-02) |
| 1.0 | 2026-12-15 | Vraag 5 en 6 ja: varianten weggehaald. Nacontrole socrates-licht verwerkt: vraag 6 doorgetrokken (r.118, `ORGANISATIE.md` r.5, r.183, §10); rijen erbij voor B-44, GOV-07, ASM-95, `openstaand_chg081`, `ORGANISATIE.md` r.136 en r.145, `communicatiemodel.md` r.105, `proefdoorloop.md` r.24, de overzichten en CHG-080; ACT-07.4 probeert een wachtende PRC-02-stap opnieuw (PRC-07 roept PRC-02 aan); eigen aannames gemarkeerd. Goedgekeurd (Carlo, B-59) en doorgevoerd in CHG-082. | Socrates (AGT-02) |
