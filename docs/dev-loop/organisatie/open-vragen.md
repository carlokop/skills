# Besluitenlijst organisatiemodel dev-loop (was: open vragen)

**Status:** Goedgekeurd (2026-12-15, Carlo), versie 0.11: besluiten bij stap 8 (S8-C1..C9) en vragen van CHG-211 (G1-G8) beantwoord (B-203, onderaan). Versie 0.10: vragen van CHG-210 (E1, E2) en het besluit over de padhook (E3) beantwoord (B-202, onderaan); vraag 33 vervallen. Versie 0.9: F1 beantwoord; C18, C19 en C20 bijgesteld door ADR-007 en CHG-209; vragen van CHG-209 (D1, D2) beantwoord (B-201, onderaan). Versie 0.8: de 37 vragen van voorstel CHG-208 (hier C1..C37) beantwoord volgens het advies (B-200). Versie 0.7 (2026-12-10): Beantwoord door Carlo (ROL-01) op 2026-12-09, in de chat, doorgegeven door de aanroeper: de 40 vragen van versie 0.3 (vraag 4 in twee delen beantwoord, dus 41 rijen), vraag 32-34 (3 rijen) en vraag 35-38 (5 rijen): 49 beantwoorde rijen. Afwijkend van het advies: 4b, 11, 23, 32. Geen open vragen voor dit akkoord; OPEN-206 en OPEN-219 wachten op pakket 2. ASM-210 (GOV-07, 11 en 15 blijven vragen in de sessie) is bevestigd met het akkoord van Carlo op 2026-12-10.
**Legenda:** OPEN open vraag · PRP voorstel · FND bevinding · ASM aanname · CHG wijziging. Nummers volgens de hernummering van vraag 2. De vraagteksten van versie 0.3 staan in de vorige versie van dit bestand (CHG-202); hier staat per vraag de kern.

## Organisatieanalyse

| # | Vraag (kern) | Antwoord | Advies gevolgd | Raakt | Hangt aan |
|---|---|---|---|---|---|
| 1 | Model voorlopig apart in docs/dev-loop/organisatie/ | ja | ja | register, ASM-201 | OPEN-208 |
| 2 | Nieuwe nummers in eigen reeks, met verwijzing naar het oude nummer | ja | ja | hernummering in 0.4 (register `meta.hernummering_vraag_2`) | OPEN-210, FND-235 |
| 3 | Negen procesmodellen als vaste basis | ja | ja | ASM-200; procesmodellen; FND-228 blijft voor pakket 1 zelf | OPEN-200 |
| 4a | Slice-plan-akkoord = bestaand akkoord op het backlog, met de eenvoudscheck als één regel | ja | ja | GOV-31 = GOV-18; PRP-208 | PRP-208, FND-213 |
| 4b | Loop 1-wijziging en je lopende voorstel over het ritme samen | runway-variant (Loop 1-wijzigingsvoorstel), niet je voorstel CHG-080 | **nee** | PRP-225; FND-237, FND-238; model 1.0. CHG-080 vervalt en Carlo handelt het zelf af (vraag 38, ASM-209) | PRP-208, PRP-225 |
| 5a | Bedoeling van een eis: eerst lichte Socrates, anders Socrates | ja | ja | ACT-27.1; PRP-205 | PRP-205, FND-201 |
| 5b | Paginabrief: Socrates | ja | ja | ACT-27.1; PRP-205 | PRP-205, FND-233 |
| 5c | Ontwerp- of implementatievraag: Atlas | ja | ja | ACT-27.1, ACT-22.4; PRP-205 | PRP-205 |
| 6 | Hoofdsessie deelt een vraag in naar het document, bij twijfel product | ja | ja | ACT-27.1; ROL-02 | OPEN-213, FND-232 |

## Rollen- en skillmodel

| # | Vraag (kern) | Antwoord | Advies gevolgd | Raakt | Hangt aan |
|---|---|---|---|---|---|
| 7 | Formeel voorstel in pakket 2 voor task-planner, simplicity-guard en 17 skills | ja | ja | PRP-200, PRP-202 | FND-227 |
| 8 | Standaardantwoord alleen bij technisch en omkeerbaar; productkeuze wacht | ja | ja | ACT-27.5; GOV-45; PRP-205 | FND-202 |
| 9 | Rework-taak door de hoofdsessie, eigen regel in de backlog-skill | ja | ja | ACT-23.8; PRP-210 | OPEN-209, FND-203 |
| 10 | Developers en Trace committen zelf; PR-stap alleen pushen, bijwerken, rebasen | ja | ja | ACT-22.12; PRP-212 | FND-204 |
| 11 | Rapporten door de hoofdsessie overschrijven | **nee: de agents schrijven zelf hun rapport** | **nee** | PRP-204 afgewezen; PRP-223 (wijzigingsvoorstel pakket 2, beschermde definities); FND-236 | FND-215, OPEN-219 |
| 12a | Sentinel P0/P1 blokkerend, P2 klein, P3 detail | ja | ja | PRP-203 | FND-207 |
| 12b | Onvolledig of met twijfel: één keer herhalen, dan naar jou | ja | ja | PRP-203; GOV-37 | OPEN-204 |
| 12c | Niet getest = niet geslaagd | ja | ja | PRP-203 | OPEN-204 |
| 13 | CI-regel van Sentinel gelijktrekken met zijn procedure | ja | ja | PRP-224 (wijzigingsvoorstel pakket 2, beschermd) | OPEN-212, FND-209 |
| 14 | PR en status door de hoofdsessie in de pilot | ja | ja | PRP-201; ACT-22.12, 23.6, 23.7, 26.4, 26.5 | FND-225 |
| 15 | Trace test de hele feature | ja | ja | PRP-207 | FND-212 |
| 16 | Atlas toetst op het afwijkingsrapport, geen code-review | ja | ja | PRP-206; atlas.md ongewijzigd op voorwaarde van het alternatief bij PRP-223 (FND-241) | OPEN-205, FND-205 |
| 17 | Eerst feature-review, dan Atlas | ja | ja | PRP-219 (wijzigingsvoorstel pakket 1); ACT-23.4 | OPEN-211, FND-231 |
| 18 | Eén securityaanroep bij een risicotaak | ja | ja | PRP-220; ACT-22.9 | FND-234 |
| 19a | Taakplanner kiest de developer-variant | ja | ja | PRP-215; ACT-22.1, 22.4 | OPEN-207, FND-219 |
| 19b | Ronde 3 naar Neo-diep | ja | ja | PRP-215; ACT-24.2 | FND-219 |
| 19c | Stop van de developer telt niet als herstelronde | ja | ja | PRP-215; ACT-24.3 | FND-219 |
| 20 | Jij beslist over open securityrisico en model boven de grens | ja | ja | GOV-46, GOV-47; PRP-209 | FND-220 |
| 21 | Technisch naar Atlas, rest naar jou; hoofdsessie kiest niet inhoudelijk | ja | ja | PRP-213; ROL-02 | FND-218 |
| 22a | Jij ontwerpt zelf in de pilot | ja | ja | ACT-28.2; ROL-24 | OPEN-202 |
| 22b | Paginabrief is de ontwerpbrief | ja | ja | ACT-28.1 | FND-211 |
| 22c | Trace en UI-controles toetsen het gebouwde scherm | ja | ja | ACT-28.4, 28.6; ROL-25 | FND-226 |
| 23 | Akkoord op je eigen ontwerp vervalt in de pilot | **nee: je keurt je eigen ontwerp wél apart goed** | **nee** | PRP-221 afgewezen; ASM-208; GOV-39 blijft; ACT-28.2, 28.3; FND-230 restrisico | OPEN-214 |
| 24a | Release buiten de pilot, jij rolt uit zoals nu | ja | ja | PRP-211; ACT-21.8, 29.x | OPEN-203 |
| 24b | Jij bent verantwoordelijk voor de releasestappen in de pilot | ja | ja | ROL-26 bezet door ROL-01; A = ROL-01 | OPEN-203 |
| 25 | Feature Brief met verwijzing per bewering, mechanische controle | ja | ja | PRP-217; ACT-23.7 | FND-217 |
| 26 | Inbox en status in .devloop/ | ja | ja | PRP-214 | OPEN-201 |
| 27 | Feature Brief volstaat als documentatie | ja | ja | PRP-218 | FND-222 |
| 28 | Diagrammen van pakket 1 rechtzetten (alleen weergave) | ja | ja | PRP-216 | FND-216 |
| 29 | Scripts zijn hulpmiddelen van de agent die de stap doet | ja | ja | ASM-203 bevestigd | OPEN-215 |
| 30 | Verantwoordelijke bij een toets: toetser, of hoofdsessie bij samenvoegen | ja | ja | ASM-207 bevestigd | OPEN-216 |
| 31 | Feature-review neemt testcode mee | ja | ja | PRP-222 | OPEN-217 |

## Vervolgvragen 32-34 (beantwoord 2026-12-09)

| # | Vraag (kern) | Antwoord | Advies gevolgd | Raakt | Hangt aan |
|---|---|---|---|---|---|
| 32 | Status van taken: blijven de taakbestanden staan en verplaatst jij of je bouwsessie ze, of verplaatst de hoofdsessie ze zelf? | **nee: de hoofdsessie verplaatst de taakbestanden zelf (todo → in-progress → done)**; Carlo liet de alternatieve lezing ("de sessie van Loop 2 is zijn bouwsessie") staan zonder haar te kiezen | **nee** | PRP-226 (wijzigingsvoorstel model 1.0 en skills); FND-240; de status blijft alleen in de map | OPEN-218, FND-237 |
| 33 | Vragen van Socrates en Atlas bij het voorbereiden van een slice | ja: de productvragen en grill-vragen tijdens de voorbereiding gaan asynchroon via het vragenpakket; de akkoorden op documenten (GOV-06, 10, 17, 18) blijven vragen in de sessie | ja | PRP-225; skill vragen-en-akkoordrondes (uitbreiden). Niet gevraagd en niet gewijzigd: GOV-07, 11 en 15 blijven in de sessie (ASM-210, bevestigd) | OPEN-220, FND-238 |
| 34 | Sentinel schrijft alleen naar zijn eigen rapportbestand in de werkmap van de taak, met padcontrole | ja (akkoord op het voorstel; de beschermde definitie verandert pas in pakket 2 met apart akkoord) | ja | PRP-223; risico: een te ruime schrijfregel opent een gat (04 §5 r.88) en de padcontrole bestaat nog niet (FND-236); plek van de werkmap: FND-239 | OPEN-219, FND-236 |

Correctie op de tekst van vraag 32 in versie 0.4: het advies zei "dan blijft de bestaande regel van model 1.0 staan". Dat klopte niet: ook bij ja veranderde model 1.0 door de nieuwe map `draft/` uit het Loop 1-voorstel (ASM-100, ASM-102). Het antwoord is daardoor niet geraakt; de gevolgen staan in PRP-225 en PRP-226.

## Vervolgvragen 35-38 (beantwoord 2026-12-09)

| # | Vraag (kern) | Antwoord | Advies gevolgd | Raakt | Hangt aan |
|---|---|---|---|---|---|
| 35 | Slice 1 start nog direct na het akkoord op het voorlopige sliceplan | ja | ja | model 1.0 ASM-95 blijft; PRP-225 | OPEN-221, FND-237 |
| 36a | De hoofdsessie verplaatst een taak van draft/ naar todo/ na het akkoord op het backlog | ja | ja | PRP-225, PRP-226; ASM-100, ASM-102 | OPEN-222 |
| 36b | De hoofdsessie verplaatst ook het epic-bestand naar done/ | ja | ja | PRP-226; ASM-101 | OPEN-223 |
| 37 | Akkoord op het eigen ontwerp in de pilot alleen bij major | ja | ja | ASM-208; ACT-28.3; GOV-39 | OPEN-224, FND-230 |
| 38 | CHG-080 vervalt; Carlo handelt dat zelf af in organisatie/ | ja | ja | ASM-209 bevestigd; PRP-225 | OPEN-225 |

Vraag 35, 36a, 36b en 38 horen bij het akkoord op de organisatieanalyse, vraag 37 bij het rollen- en skillmodel.

## Vragen bij voorstel CHG-208 (B-200, beantwoord 2026-12-14)

Vraagteksten: [voorstel-chg-208.md](voorstel-chg-208.md) §13 (v0.4). Nummer C1..C37 = vraag 1..37 daar. Vraag C3, C17 en C23 beantwoordde Carlo expliciet in de dialoog; de overige met "alles volgens advies". Alle 37 vormen samen het akkoord op CHG-208.

| # | Vraag (kern) | Antwoord | Advies gevolgd | Raakt |
|---|---|---|---|---|
| C1 | Feature = epic in Jira, taken = bouwstukken | ja | ja | PRC-30; FND-245 |
| C2 | Statussen Tests, In Review, Klaar voor merge toevoegen | ja | ja | systemen Jira; PRP-240 |
| C3 | Laatste status heet "Klaar voor merge" i.p.v. "Staging" | ja | ja | FND-274; PRP-240 |
| C4 | Taken op Klaar voor merge; na merge taken en epic Done | ja | ja | ACT-34.8, 34.9 |
| C5 | Alleen taken met label devloop | ja | ja | ACT-30.1; ASM-224 |
| C6 | Starten van de loop is de go, geen go per feature | ja | ja | GOV-32 |
| C7 | Laatste epic start Loop 1 met akkoord zoals nu; voorraadmeting vervalt | ja; Carlo bevestigde: "De loop van socrates en atlas zorgen ervoor dat taken in het backlog komen. Deze loop hoeft niet te veranderen." Loop 1 blijft ongewijzigd | ja | ACT-30.8; PRC-26, GOV-44 vervallen |
| C8 | Nieuwe lichte agent backlog-manager (ook Jira-commentaar namens Neo en Trace) | ja | ja | AGT-32, ROL-30; ASM-220; PRP-227, PRP-245 |
| C9 | Eerst proef Jira-koppeling, script als terugval | ja | ja | OPEN-227; PRP-246 |
| C10 | Taken in de featurebranch: optie A | A | ja | §4.2 voorstel; ASM-225; PRP-232, 243, 244 |
| C11 | Loop pusht, opent PR's en plaatst @ck-sentinel zonder vragen; "commit" = pushen | ja | ja | ASM-212; PRP-241 |
| C12 | Neo en Trace na elkaar in de hoofdmap; Carlo werkt daar niet tegelijk | ja | ja | ASM-230 |
| C13 | Padcontrole en integriteitscontrole los | ja | ja | PRP-242; FND-243 |
| C14 | Trace stelt conform vast, elke afwijking naar Atlas | ja | ja | ACT-32.4, 32.5; PRP-234 |
| C15 | Securityreview op taak-PR bij risico | ja | ja | ACT-32.6 |
| C16 | CI ook op PR's naar een featurebranch, waar mogelijk | ja | ja | ASM-222 |
| C17 | Wachten op Sentinel via script, gestart door subagent | ja | ja | AGT-33, review-poll |
| C18 | Verzoek één keer opnieuw na 2 of 15 minuten, daarna bericht | ja | ja | ACT-33.2, 33.3 |
| C19 | Cloud-Sentinel geeft besluit plus P0..P3 | ja (aanname tot F1) | ja | ASM-211; OPEN-226 |
| C20 | Cloud-Sentinel alleen lezen en commentaar | ja (aanname tot F1) | ja | AGT-34; ASM-211; OPEN-226 |
| C21 | Taakplanner beoordeelt P2/P3, Atlas bij ontwerpkwestie | ja | ja | ACT-33.5; ASM-214 |
| C22 | Escalatie bij P0/P1 na 2 herstelrondes | ja | ja | GOV-37 |
| C23 | Escalatie na 3 keer gezakt; securityreview feature 2 rondes | ja | ja | GOV-37; PRC-34 |
| C24 | Featuretest door Trace naast Atlas | ja | ja | ACT-34.3 |
| C25 | Jira enige geheugen; state.json en STATUS.md vervallen | ja | ja | systemen; state-and-event-log vervalt |
| C26 | Testplan vóór de bouw vervalt | ja | ja | ROL-21; simplicity-review |
| C27 | Eenvoudscontrole per taak vervalt | ja | ja | FND-270 (restrisico); D22 |
| C28 | Ponytail installeren, Neo op niveau full | ja | ja | skill ponytail; PRP-238 |
| C29 | Overige ponytail-skills alleen op verzoek | ja | ja | register skills (opmerking) |
| C30 | Neo met Impeccable bouwt de frontend | ja | ja | AGT-30; impeccable |
| C31 | Neo ontwerpt een scherm dat lijkt op een goedgekeurd scherm; hoofdsessie beslist | ja | ja | ACT-36.8 |
| C32 | GOV-48 voor elke frontend; GOV-39 vervalt | ja | ja | GOV-48; ASM-208 vervalt |
| C33 | Atlas splitst schermen in frontend- en backendtaak | ja | ja | PRP-239 (model 1.0) |
| C34 | Volgende feature terwijl de vorige wacht, als onafhankelijk | ja | ja | PRC-30 X6 |
| C35 | Tweede feature in .worktrees alleen op verzoek | ja | ja | PRC-35 |
| C36 | Pas na een geslaagde proef | ja | ja | PRP-247 |
| C37 | Hoogstens twee tegelijk, nacontrole na elke stap | ja | ja | ACT-35.8 |

**F1 (OPEN-226):** beantwoord op 2026-12-14: de cloud-Sentinel is de zelfgehoste GitHub App in `/home/carlo/Development/docker/sentinel` (ADR-007).

**Bijgesteld door ADR-007 en CHG-209 (B-201):** C18: 👀 binnen 5 min na het eerste verzoek (besluit Carlo 2026-12-14, was 2 min); daarna wacht de loop op uitkomst of fout tot 180 min na het eerste verzoek (ADR-007 vraag 9); de vaste 15 min vervalt. C19: het formaat is de marker van Sentinel (verdict approved, changes, na S8 incomplete; ernst critical..info, omgezet naar P0..P3). C20: rechten na S4 (Pull requests read); tot S4 kan de App technisch goedkeuren (FND-277).

## Vragen bij voorstel CHG-209 (B-201, beantwoord 2026-12-14)

Vraagteksten: [voorstel-chg-209.md](voorstel-chg-209.md) §6 (v0.2/v0.3). D1, D2 = vraag 1, 2 daar. Samen het akkoord op CHG-209.

| # | Vraag (kern) | Antwoord | Advies gevolgd | Raakt |
|---|---|---|---|---|
| D1 | Label `review-bezig` in Jira, met tijdstip en controle op GitHub na 180 min | ja | ja | ASM-232; ACT-33.15, 33.17, 33.18; X15 |
| D2 | Securityreview pas als de codereview geslaagd is (na herstelrondes) | ja | ja | ASM-233; ACT-33.14; X13 |

**Open:** OPEN-230: is `APP_SLUG` gelijk aan `ck-sentinel`, en staat het account van de loop in `ALLOWED_USERS` en is het collaborator? (na te lopen door Carlo).

## Vragen bij voorstel CHG-210 (B-202, beantwoord 2026-12-15)

Vraagteksten: [voorstel-chg-210.md](voorstel-chg-210.md) §4 (v0.3). E1, E2 = vraag 1, 2 daar. Samen het akkoord op CHG-210.

| # | Vraag (kern) | Antwoord | Advies gevolgd | Raakt |
|---|---|---|---|---|
| E1 | Ook model 1.0 op "nog uit te breiden" voor de vraagwerkwijze van Socrates, zodat vragen over paginabrieven eronder vallen | ja | ja | skill requirements-clarification; model 1.0 CHG-083 (B-60) |
| E2 | Vervalt besluit 33 (vragen bij het voorbereiden van een slice gebundeld via het vragenpakket)? | ja: de vragen blijven in de sessie | ja | vraag 33; OPEN-220; ASM-210; skill vragen-en-akkoordrondes (bestaat) |
| E3 | Padhook uitzetten (voorstel §5; besluit buiten de vragen van het voorstel) | ja: de hoofdsessie haalde de PreToolUse-regel uit `~/.claude/settings.json`; de bestanden in `~/.config/devloop/` blijven | — | werkmiddel padhook; `as_is` |

## Besluiten bij stap 8 en vragen bij voorstel CHG-211 (B-203, 2026-12-15)

Besluiten van Carlo bij doorvoerstap 8 (S8-C1 t/m S8-C9; in het register "B-203 C1" enz.): [controle/2026-12-15-stap8-besluiten.md](controle/2026-12-15-stap8-besluiten.md). Ze zijn al genomen en waren geen vraag in het voorstel. Niet te verwarren met C1..C37 hierboven (vragen van CHG-208).

Vraagteksten: [voorstel-chg-211.md](voorstel-chg-211.md) §4 (v0.3). G1-G8 = vraag 1-8 daar (F1 is al gebruikt). Samen het akkoord op CHG-211.

| # | Vraag (kern) | Antwoord | Advies gevolgd | Raakt |
|---|---|---|---|---|
| G1 | Hersteltaken van een feature: open hersteltaak eerst, per oorzaak hoogstens één open, rondes per oorzaak tellen (securityreview 2, rest samen 3) | ja | ja | ACT-30.5, ACT-34.4, ASM-223; PRC-30, 33, 34 |
| G2 | Backendtaak die het scherm raakt: ook UI-gates en Impeccable, zonder tweede GOV-48 | ja | ja | PRC-31 X11, PRC-36 X3/X4; skill impeccable; ACT-31.5 |
| G3 | Nieuwe taakbrief bij elke nieuwe poging (rode controles, andere Neo, extra ronde) | ja | ja | PRC-31 X3, X10, GOV-37 |
| G4 | Jira-instellingen en naam van de Sentinel-app in `.devloop/jira.json`; naam één keer vragen bij de eerste start | ja | ja | systemen `.devloop/`; GOV-32; OPEN-230 |
| G5 | Zeven vaste reviewuitkomsten; rondenummer loopt door; onvolledig lokaal rapport na één nieuwe vraag naar Carlo | ja | ja | ACT-33.17; GOV-37; skillrij jira-taakstroom |
| G6 | Zes werkafspraken uit de skills (GOV-47 bij GOV-37 b, GitHub niet bereikbaar, `geblokkeerd` na stop of planwijziging, race, voorrang in de routering, inbox-items door de backlog-manager) | ja | ja | GOV-37, 38, 47; ASM-224; ROL-02, ROL-23; ACT-27.3, 30.5, 33.2; PRC-30, 33 |
| G7 | `pr` en `git-workflow-and-versioning` weg bij de backlog-manager | ja | ja | skillrijen pr, git-workflow-and-versioning; ASM-231; RACI AGT-32 |
| G8 | De bouwer lost een mergeconflict op (Neo bij Neo-licht); na een conflict met main push en featuretest | ja | ja | ACT-33.12, ACT-34.2; PRC-33, 34 |

Geen nacontrole nodig: alle antwoorden volgens het advies.
