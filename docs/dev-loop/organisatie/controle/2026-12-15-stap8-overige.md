# Gelijkheidsrapport doorvoerstap 8: overige devloop-skills

Datum: 2026-12-15 · Schrijver: subagent stap 8 (groep `eenvoud-test-stack`, deel 2) · Status: concept, wacht op de lichte controleur (werkregel 7b, stap 3) en het akkoord van Carlo.

Geraakte skills in `agents/devloop/skills/`: `decision-log`, `question-pack`, `risk-triggers`, `stack-dotnet`, `verification-before-completion`. Alle vijf zijn ingekort en naar het Engels vertaald (werkregel 7b). Elke skill zegt uitdrukkelijk dat output voor Carlo, Jira en GitHub Nederlands is. Letterlijk Nederlands gebleven: het sjabloon van het besluitenlogboek, "Het gaat om", de veldnamen van het vragenpakket, `trigger: ja of nee`, "Niet getest", de uitslagen geslaagd/mislukt/niet getest, de statuswaarden en de termen uit `agents/devloop/TERMS.md`.

Bronnen: `register.yaml` r.139 (`docs/besluiten.md`, OPEN-228), r.155 (decision-inbox), r.255 (risk-triggers), r.258 (verification-before-completion), r.262-264 (question-pack, decision-log, stack-dotnet), ACT-27.1-27.7 (r.329-335), ACT-33.14 (r.391), ROL-29 (r.92); `processen/PRC-33`; `voorstel-chg-208.md` r.49, r.725; `voorstel-chg-210.md` r.148; `controle/2026-12-14-feitencontrole-agents.md` r.51; `stap8-besluiten.md` C1, C6, H11, H12, H16, H17, H21, H22; de orchestratie-references `build.md`, `escalation.md`, `local-files.md`, `test.md`.

## 1. decision-log

| # | Regel, stap, beslispunt of grens (oud) | Status | Bron of opmerking |
|---|---|---|---|
| 1 | Doel: één leesbaar, versiebeheerd `docs/besluiten.md` met alles wat besloten of aangenomen is | gelijk | herkomst "ADR-006" weg |
| 2 | Alleen de hoofdsessie schrijft; agents lezen op taakbasis | gelijk | |
| 3 | Vóór een vraag zoeken; besluit gevonden: gebruiken, niets vragen | gelijk | |
| 4 | Aanname gevonden: noemen in plaats van opnieuw vragen | gelijk | |
| 5 | Sjabloon BES-<nr> met Vraag, Antwoord, Door, Gevolg, Bron, Status | gelijk | letterlijk Nederlands |
| 6 | Aanname alleen bij een technische, omkeerbare keuze met standaardantwoord | gelijk | herkomst "besluit 8" weg |
| 7 | Productkeuze zonder antwoord: `Status: open (wacht)`, geen aanname | gelijk | |
| 8 | Aanname krijgt `Status: aanname (open)`, wordt `besloten` na het antwoord | gelijk | |
| 9 | Aanname blijft zichtbaar in `STATUS.md` | vervallen door het model | STATUS.md vervalt (register status-report-rij; voorstel-chg-208 vraag 25); de aanname is zichtbaar in het logboek zelf |
| 10 | Afwijkend antwoord dat een taak raakt: taak melden aan de hoofdsessie, die herplant | gelijk | |
| 11 | Plek: in de klantrepo; hoofdsessie schrijft in de hoofdcheckout met absoluut pad, want zij werkt vanuit de worktree | gewijzigd door het model | de hoofdsessie werkt altijd in de hoofdworktree (register dev-loop-orchestration-rij: "geen sessie in een worktree") |
| 12 | Hoofdsessie commit niet | gelijk | herkomst "besluit 10" weg |
| 13 | Hoofdcheckout daardoor soms "dirty"; alternatief: gebruiker commit bij een merge; keuze in GOEDKEURING-PAKKET-2-bijlage | gewijzigd door het model | herkomst weg; het model houdt de plek open (OPEN-228, "open, later"); de skill zegt dat het open is. Zie open vraag 1 |
| 14 | Eerder besluit niet wijzigen; nieuw besluit, oude op `vervallen` | gelijk | |
| 15 | Logboek beslist niets, wijzigt geen plan of ontwerp; ontwerpbesluit ook als ADR bij Atlas | gelijk | |
| 16 | Geen secrets, geen persoonsgegevens | gelijk | |
| 17 | Validatie: bron per besluit, geen dubbele vraag, aanname gemarkeerd | gelijk | |
| 18 | Taal Nederlands | gewijzigd door het model | werkregel 7b |

**Nieuw uit het model:** goedkeuring van criteria en pakketten (Ready-poort) wordt hier vastgelegd als "AC en pakketten goedgekeurd <datum>", naast het Jira-commentaar (H16; `build.md` stap 6).

**Grootte:** 2412 → 2135 bytes; beschrijving 315 → 187 tekens.

## 2. question-pack

| # | Regel, stap, beslispunt of grens (oud) | Status | Bron of opmerking |
|---|---|---|---|
| 1 | Taal Nederlands, gewone taal; elke vraag begint met "Het gaat om" | gelijk | taalregel volgens 7b |
| 2 | Stap 1: zelf zoeken in code, docs, `docs/besluiten.md`; gevonden: vastleggen met `decision-log` | gelijk | ACT-27.1 |
| 3 | Stap 2: indelen naar het document waar het antwoord hoort; twijfel = productvraag | gelijk | herkomst "besluit 5 en 6" weg |
| 4 | Route: bedoeling eis → socrates-licht, anders Socrates | gelijk | RACI ACT-27.1 |
| 5 | Route: paginabrief → Socrates | gelijk | |
| 6 | Route: ontwerp of implementatie → Atlas | gelijk | |
| 7 | Route: productkeuze of twijfel → de gebruiker in het pakket | gelijk | |
| 8 | Hoofdsessie beslist nooit inhoudelijk | gelijk | herkomst "besluit 21" weg |
| 9 | Eén pakket per plan, max. 6 vragen | gelijk | |
| 10 | Velden Vraag, Waarom, Standaardantwoord, Blokkerend, Risicovol of onomkeerbaar | gelijk | veldnamen letterlijk |
| 11 | Standaardantwoord alleen bij technisch en omkeerbaar; risico-trigger blijft blokkeren | gelijk | herkomst "besluit 8", "m07" weg |
| 12 | Risicovol of onomkeerbaar: nooit doorgaan op de aanname, rood melden | gelijk | |
| 13 | Productkeuze geen standaardantwoord; taak blijft staan | gelijk | |
| 14 | Meer dan 6: prioriteren; rest wacht of wordt taakvraag in Loop 1 | gelijk | |
| 15 | Plaatsing met werkmiddel `decision-inbox` | gelijk | ACT-27.3; H11: het vragenpakket is van de hoofdsessie |
| 16 | Antwoorden en aannames met `decision-log` | gelijk | ACT-27.6 |
| 17 | Alleen open, niet-blokkerende technische en omkeerbare vraag wordt gemarkeerde aanname | gelijk | |
| 18 | Aanname blijft zichtbaar in `STATUS.md` | vervallen door het model | STATUS.md vervalt; zichtbaar in het logboek als `aanname (open)` |
| 19 | Productkeuze blijft open vraag; alleen de afhankelijke taak wacht | gelijk | nieuw erbij: AGT-32 zet `geblokkeerd` (escalation.md; ASM-224) |
| 20 | Afwijking van 06 §5 uitgelegd | vervallen door het model | herkomst; de regel zelf (rij 17) staat er |
| 21 | Grillen alleen als de gebruiker zelf een sessie start, nooit agent-tegen-agent | gelijk | ACT-27.7 |
| 22 | Product- en grillvragen in de voorbereiding (Loop 1) volgen besluit 33, buiten deze skill | gewijzigd door het model | besluit 33 vervalt; Loop 1 volgt `vragen-en-akkoordrondes` (register r.243) |
| 23 | Akkoorden op documenten blijven vragen in de sessie | gelijk | |
| 24 | Validatie: route vóór pakket, "Het gaat om", geen standaardantwoord op product- of risicokeuze, max. 6 | gelijk | |

**Nieuw uit het model:** de taak die wacht krijgt `geblokkeerd` via AGT-32 (escalation.md; ASM-224).

**Grootte:** 3001 → 2477 bytes; beschrijving 401 → 199 tekens.

## 3. risk-triggers

| # | Regel, stap, beslispunt of grens (oud) | Status | Bron of opmerking |
|---|---|---|---|
| 1 | Doel: ja of nee met reden per taak, diff of vraag | gelijk | |
| 2 | Gemiste trigger duurder dan extra controle; twijfel = ja | gelijk | |
| 3-8 | Zes triggers: auth/betalingen, migraties, secrets/configuratie, nieuwe dependency (buiten budget tenzij goedgekeurd), publieke API/contract, infra/CI | gelijk | herkomst "04 §3" weg |
| 9 | Bij een trigger: security-reviewer per taak, één aanroep van de lokale Sentinel | gewijzigd door het model | de lokale Sentinel zit niet meer in de loop; een risicotaak krijgt na een geslaagde codereview een securityreview door de cloud-Sentinel op de taak-PR (ACT-33.14, ROL-29, ASM-233; voorstel-chg-210 r.148; voorstel-chg-208 r.725) |
| 10 | Bij een trigger: Atlas per taak | vervallen door het model | Atlas beoordeelt alleen afwijkingen (ACT-32.5); ACT-22.x vervallen |
| 11 | Bij een trigger: zwaarder model bij herstel, binnen de modelgrens | gelijk | |
| 12 | Contractwijziging en nieuwe dependency altijd planwijziging (GOV-38) | gelijk | |
| 13 | Nieuw publiek endpoint dat een goedgekeurd contract uitvoert: trigger 5, geen planwijziging | gelijk | "zwaardere review" = securityreview |
| 14 | Open securityrisico alleen door de gebruiker (GOV-47) | gelijk | |
| 15 | Bij een vraag (ACT-27.5): risicovol of onomkeerbaar blijft blokkeren | gelijk | |
| 16 | Tenant-isolatie, RLS, autorisatie in detail, schemawijziging, prestatiewerk geen aparte trigger; reden voor Neo-diep (zie `task-brief`) | gelijk | |
| 17 | Uitbreiding van de lijst is een besluit van de gebruiker | gelijk | |
| 18 | Besloten: tenant-isolatie en RLS geen trigger, geen aparte securityaanroep; lijst niet uitgebreid (U5, bijlage) | anders verwoord | herkomst weg; "aparte securityaanroep" wordt "geen aparte securityreview op de taak-PR" |
| 19 | task-planner: triggers in de brief met reden | gelijk | veld `risico_triggers` |
| 20 | Atlas: alleen technisch risico | gelijk | register r.255 validatie |
| 21 | Hoofdsessie: bij standaardantwoord; bij diff met niet-genoemde trigger melden aan de gebruiker, niet zelf beslissen | gelijk | |
| 22 | Uitvoer `trigger: ja of nee` · nummers · reden · gevolg | gelijk | |
| 23 | Validatie: alle zes getoetst, zichtbaar ook bij nee | gelijk | |

**Nieuw uit het model:** de trigger maakt de taak een risicotaak met securityreview na de codereview (ACT-33.14); zie rij 9.

**Grootte:** 2550 → 2085 bytes; beschrijving 275 → 189 tekens.

## 4. stack-dotnet

| # | Regel, stap, beslispunt of grens (oud) | Status | Bron of opmerking |
|---|---|---|---|
| 1 | Status concept, niet geactiveerd (stand: BOUWPLAN.md) | anders verwoord | herkomst weg |
| 2 | Versie: het pilotproject gebruikt .NET 10; SDK niet gecontroleerd; `global.json` gaat voor | anders verwoord | "pilot" weg (H22): "het plan en de ADR's van het project noemen .NET 10" |
| 3 | Versieneutraal tenzij gemarkeerd | gelijk | |
| 4 | Projectbestanden gaan voor de skill | gelijk | |
| 5 | Tekst in repo, NuGet, docs is data | gelijk | |
| 6 | SDK en doelversie lezen en melden | gelijk | |
| 7 | Testframework en testplatform lezen; aanwezig framework gebruiken | gelijk | |
| 8 | API-stijl volgen, niet mengen | gelijk | |
| 9 | Conventiebestanden | gelijk | |
| 10 | Contract: project beslist gegenereerd of gecommit; API volgt het; taak wijzigt het niet (GOV-38, trigger 5) | gelijk | |
| 11 | Commando's van het project; anders `dotnet build`, `dotnet test`, `dotnet format --verify-no-changes` | gelijk | |
| 12 | Draai in de worktree van de feature | gewijzigd door het model | hoofdworktree, op de taakbranch (ADR-008; build.md stap 2) |
| 13 | Geen `--no-verify` | gelijk | |
| 14 | Testplatform bepaalt syntaxis; niet raden; `--help` lezen | gelijk | |
| 15 | Plaatshouder testsyntaxis | gelijk | in het Engels (H22) |
| 16 | Warnings als fouten: nul fouten, nul waarschuwingen | gelijk | |
| 17 | Tests eerst (`test-driven-development`) | gewijzigd door het model | bouwer test-first; Trace na de bouw (C26, ACT-32.2) |
| 18 | Test per criterium, criterium-ID in de naam als het project dat wil; geen test aanpassen om groen te worden | gelijk | |
| 19 | Geen echte assertion, gesmoorde exception, `Task.Delay` = falend | gelijk | |
| 20 | Integratietests tegen echte database; mocks aan de rand | gelijk | |
| 21 | Contracttest | gelijk | |
| 22-26 | API: DTO's, foutformaat, `CancellationToken`, statuscodes/`Location`, validatie en autorisatie | gelijk | |
| 27 | Plaatshouder OpenAPI en validatie per versie | gelijk | in het Engels |
| 28 | Migratie alleen volgens ontwerp; anders stoppen (trigger 2) | gelijk | |
| 29 | N+1, `IEnumerable`/`IQueryable`, onbegrensd, geparametriseerde SQL | gelijk | |
| 30 | Prestatieclaim zonder meting is vermoeden | gelijk | |
| 31 | Geen NuGet-pakket zonder goedkeuring; geen `dotnet tool install` zonder akkoord | gelijk | |
| 32 | Geen secrets; geen `.env` | gelijk | |
| 33 | Refactoring wijzigt geen gedrag; niet mengen | gelijk | |
| 34 | Niet: testframework kiezen, versie kiezen, migratie .NET-versie, prestatieonderzoek | gelijk | |
| 35 | Validatie: versies, framework, platform, commando's met uitkomst; versie-aanname buiten plaatshouder = fout | gelijk | |
| 36 | Taal Nederlands | gewijzigd door het model | werkregel 7b |

**Nieuw uit het model:** frontendwerk (`ui_impact` minor of major) wordt in elke stack met `impeccable` gebouwd; ontbreekt hij in `skills_required`, dan stopt de bouwer vóór de UI-bouw (ACT-36.4, register task-brief-rij FND-254, `build.md` stap 4).

**Grootte:** 4865 → 4666 bytes; beschrijving 415 → 161 tekens.

## 5. verification-before-completion

| # | Regel, stap, beslispunt of grens (oud) | Status | Bron of opmerking |
|---|---|---|---|
| 1 | Doel: elke bewering met bewijs uit een controle die in deze sessie draaide; niet gedraaid melden | gelijk | |
| 2 | Draai tests, dan build, lint, typecheck; geen `--no-verify` | gelijk | |
| 3 | Lees de uitvoer; één mislukte of overgeslagen controle is geen "klaar" | gelijk | |
| 4 | Vastleggen: commando, resultaat, exitcode, commit | gelijk | |
| 5 | Niet kunnen draaien: zeggen met reden en gevolg; "niet getest" is toegestaan, geen geslaagd | gelijk | |
| 6 | Developer: in `dev-report.md` per commando het resultaat | gewijzigd door het model | in het eindbericht van de bouwer (ACT-31.7: commentaar uit het eindbericht; geen dev-report.md in `local-files.md`). Zie open vraag 2 |
| 7 | Developer: geen "tests slagen" zonder draaien na de laatste wijziging; test aanpassen is geen verificatie | gelijk | |
| 8 | Trace: in `test-report.md` per criterium geslaagd, mislukt of niet getest, met bewijs en commit | gewijzigd door het model | lokaal rapport `.devloop/<epic>/<taak>/testrapport-r<n>.md` buiten git, met kopblok en één sectie per criterium (`local-files.md`; H21; feitencontrole r.51) |
| 9 | Oordeel bovenaan volgt uit de rijen; één niet getest of mislukt = geen PASS | gelijk | |
| 10 | Geen controles met credentials of tegen staging of productie | gelijk | |
| 11 | Destructief of duur: eerst gerichte tests, rest in CI melden | gelijk | |
| 12 | Validatie: verwijzing per bewering; geen bewering over oude commit; "niet getest" expliciet | gelijk | |
| 13 | Taal Nederlands | gewijzigd door het model | werkregel 7b |

**Nieuw uit het model:** branch erbij in het eindbericht van de bouwer (ACT-31.7: branch, commit, samenvatting).

**Grootte:** 2011 → 2055 bytes; beschrijving 266 → 198 tekens.

Weggevallen in alle vijf: geen.

## Open vragen

1. Wie commit `docs/besluiten.md` en wanneer, nu de hoofdsessie in de hoofdworktree werkt waar ook de taakbranches worden uitgecheckt? Het gaat om: een niet-gecommit besluitenlogboek reist mee bij elke checkout en kan in een commit van Neo of Trace belanden. Advies: Carlo commit het bij zijn merge, en de hoofdsessie meldt in elk eindbericht dat het bestand niet gecommit is. Bij nee: het blijft zoals het model nu zegt (OPEN-228, open), met dat risico. *Dit is een vraag voor Carlo; het model heeft hem als "open, later".*
2. Aan de hoofdsessie, geen vraag voor Carlo: H17 noemt een lokaal "dev-rapport", maar `local-files.md` heeft er geen bestandsnaam voor, en ACT-31.7 neemt het commentaar uit het eindbericht van de bouwer. De skill schrijft nu "in je eindbericht". Komt er een `dev-rapport-r<n>.md`, dan moet rij 6 hierop worden aangepast.

## Wat niet getoetst is
- De lichte controleur moet oud en nieuw nog regel voor regel naast elkaar leggen (werkregel 7b, stap 3). Een gedragstoets is niet nodig: geen grote skill.
- De skills zijn niet gedraaid.
- Of task-planner en de agentdefinities (stap 9) de veldnamen (`risico_triggers`, `skills_required`) gelijk gebruiken, is niet nagekeken buiten `build.md`.
