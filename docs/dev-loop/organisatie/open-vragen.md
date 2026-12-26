# Besluitenlijst organisatiemodel dev-loop (was: open vragen)

**Status:** Goedgekeurd (2026-12-26, Carlo), versie 0.26: antwoorden van 2026-12-26 (B-224) onderaan. Daarvoor versie 0.25: vragen van CHG-227 (H172-H176, B-222) beantwoord, alle volgens het advies (onderaan). Daarvoor versie 0.24: vragen van CHG-226 (H159-H171, B-221) beantwoord, alle volgens het advies; OPEN-271 nieuw en deels beantwoord (onderaan). Versie 0.23: vragen van CHG-225 (H153-H158, B-219) beantwoord, alle volgens het advies; OPEN-267..270 beantwoord (onderaan). Versie 0.22: doorvoer CHG-224: OPEN-266 beantwoord (Atlas), OPEN-258 gesloten, OPEN-255 open (v2-endpoint; vraag 137 gedeeltelijk doorgevoerd), OPEN-267..270 nieuw en open (onderaan). Versie 0.21: vragen van CHG-224 (H128-H146, H148-H152, B-218) beantwoord, alle volgens het advies; H147 vervallen; OPEN-262 beantwoord; OPEN-264 en OPEN-265 beantwoord; OPEN-263 en OPEN-266 open (onderaan). Versie 0.20: vragen van CHG-223 (H106-H110, H121-H127, B-217) beantwoord, alle volgens het advies; na de rooktest (2026-12-22): OPEN-259 en OPEN-261 gesloten, OPEN-262 en OPEN-263 open voor later (onderaan). Versie 0.19: vragen van CHG-221 (H91-H95, B-215) en CHG-222 (H96-H104, B-216) beantwoord, alle volgens het advies; geen open vragen (onderaan). Versie 0.17: vragen van CHG-220b (H65-H90) beantwoord (B-212, B-213; H68 omgedraaid, H86 vervallen, H85 met 180 min; onderaan); H41 bevestigd; eindontwerp 0.17 goedgekeurd (B-214); geen open vragen. Versie 0.15: vragen van CHG-220 (H38-H64) en H37 (nee) beantwoord (B-211). Versie 0.14: vragen van CHG-219 (H1-H36) beantwoord (B-210; H17 afwijkend). Versie 0.11: besluiten bij stap 8 (S8-C1..C9) en vragen van CHG-211 (G1-G8) beantwoord (B-203, onderaan). Versie 0.10: vragen van CHG-210 (E1, E2) en het besluit over de padhook (E3) beantwoord (B-202, onderaan); vraag 33 vervallen. Versie 0.9: F1 beantwoord; C18, C19 en C20 bijgesteld door ADR-007 en CHG-209; vragen van CHG-209 (D1, D2) beantwoord (B-201, onderaan). Versie 0.8: de 37 vragen van voorstel CHG-208 (hier C1..C37) beantwoord volgens het advies (B-200). Versie 0.7 (2026-12-10): Beantwoord door Carlo (ROL-01) op 2026-12-09, in de chat, doorgegeven door de aanroeper: de 40 vragen van versie 0.3 (vraag 4 in twee delen beantwoord, dus 41 rijen), vraag 32-34 (3 rijen) en vraag 35-38 (5 rijen): 49 beantwoorde rijen. Afwijkend van het advies: 4b, 11, 23, 32. Geen open vragen voor dit akkoord; OPEN-206 en OPEN-219 wachten op pakket 2. ASM-210 (GOV-07, 11 en 15 blijven vragen in de sessie) is bevestigd met het akkoord van Carlo op 2026-12-10.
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

## Vragen bij voorstel CHG-219 (B-210, beantwoord 2026-12-21)

Volledige vraagteksten: [voorstel-chg-219.md](voorstel-chg-219.md) §13. Hier H1..H37 = vraag 1..37 van dat voorstel. Antwoorden van Carlo in de sessie, doorgegeven door de hoofdsessie.

| Nr | Kern | Advies | Antwoord | Verwerkt in |
|---|---|---|---|---|
| H1 | Atlas eigenaar van de vaste vorm van de slice-spec | ja | ja | AGT-03, skill slice-spec, ACT-21.1 |
| H2 | Spec is de enige uitvoer van Loop 1 per slice | ja | ja | ACT-21.1; model 1.0 (apart voorstel) |
| H3 | Merge van de spec-PR is het akkoord op contract en spec (GOV-06 valt samen) | ja | ja | GOV-31, ACT-21.3 |
| H4 | Apart voorstel in model 1.0 voor Loop 1 | ja | ja | doorvoerlijst CHG-219 |
| H5 | Van CHG-214..218 alleen doorvoeren wat blijft | ja | ja | meta, ASM-250, ASM-255, PRC-37, 38, GOV-49 |
| H6 | Taakstroom vervalt; doelen herschreven; branchmodel in nieuw ADR | ja | ja | PRC-30..34, D20..D25, doorvoerlijst |
| H7 | Vragenoverzicht met antwoordtaken vervalt | ja | ja | PRC-38, GOV-49, GOV-45 |
| H8 | Planafwijking als los akkoord vervalt | ja | ja | GOV-38, XS8 |
| H9 | Elke slice-run alleen op verzoek | ja | ja | GOV-32, ACT-21.4, D23, automatisering |
| H10 | Jira vervalt voor de loop | ja | ja | systemen, CAP-87, jira-taakstroom, ASM-213..236 |
| H11 | Backlog-manager vervalt in Loop 2 | ja | ja | AGT-32, ROL-30 |
| H12 | Hulpagents als één workflow-agent | ja | ja | AGT-35, ASM-277 |
| H13 | Afzwakcontrole met constraint-driven-development | ja | ja | skill, ACT-39.10 |
| H14 | Rode tests vóór de bouw (vervangt C26) | ja | ja | ROL-28, CAP-83, ACT-39.7, FND-295 |
| H15 | Controlevolgorde gates eerst, INFRA stopt | ja | ja | XS6, XS9, XS10 |
| H16 | P0/P1 nooit door | ja | ja | XS13 |
| H17 | AC-verificatie op Opus tot een proef | ja | **nee: "dit kan al naar sonnet medium"** | ACT-39.11, AGT-31, OPEN-245 (meetpunt) |
| H18 | Ontwerptrouw in de AC-verificatie | ja | ja | ACT-39.11, conformity-check |
| H19 | Atlas beslist "code terug" zelf | ja | ja | ACT-39.18, ROL-04 |
| H20 | P2/P3 niet fixen, als open punt | ja | ja | XS13, CAP-89, review-triage |
| H21 | Vervolgrun na elk besluit, langs ruimtecheck en preflight, hoogstens 3 | ja | ja | ACT-39.19, XS3, XS5, XS16 |
| H22 | Frontend-eerst vervalt; scherm bij de slice-PR | ja | ja | PRC-36, GOV-48 |
| H23 | Mergevoorwaarden | ja | ja | GOV-42 |
| H24 | Boven 10 werkpakketten stopt de run | ja | ja | XS5 |
| H25 | Boven circa 4000 regels "toch bouwen"; 2000 vervalt | ja | ja | XS5 |
| H26 | Altijd een eigen slice-werkmap | ja | ja | ACT-39.3, systemen |
| H27 | Hoogstens 3 slices tegelijk | ja | ja | ASM-278 |
| H28 | Eerst één slice alleen, dan 2, dan het maximum | ja | ja | ASM-278, OPEN-240, OPEN-244 |
| H29 | Geheugenregel bij de start; tot een piek één run | ja | ja | ASM-279, CAP-74 |
| H30 | Zware controles één tegelijk over alle slices | ja | ja | ASM-279, gate-runner |
| H31 | Geen bewaking tijdens de run | ja | ja | ASM-279; herstel na OOM OPEN-247 |
| H32 | Limiet-poort zacht of hard: melding, geen start | ja | ja | XS3 |
| H33 | Main bijwerken vóór de eerste review | ja | ja | XS17, ACT-39.22 |
| H34 | Na een goedgekeurde review alleen bij conflict | ja | ja | GOV-42, XS17 |
| H35 | Hoogstens 2 slices in de reviewfase tot bewezen | ja | ja; **vervallen** door H55 (CHG-220, B-211): geen aparte reviewgrens, Sentinel 5 tegelijk | ASM-278, CAP-88 |
| H36 | Carlo bevestigt de Sentinel-versie vóór de eerste echte run | ja | ja; **nog niet bevestigd** | OPEN-242 open (voorwaarde vóór de eerste echte run); OPEN-243: Carlo zet CONCURRENCY op 5, daarna is de eerste echte run met reviews de proef (CHG-220) |
| H37 | Eén lock rond alle zware npm-processen, ook voor Neo en Trace (na Carlo's melding: meer dan 5 gaf OOM) | ja | **nee** (2026-12-21, B-211): "een harde lock lijkt mij niet nodig. Ik wil dit eerst zonder lock uitproberen" | PRP-254 en ASM-282 afgewezen; FND-299 open met meetpunt OPEN-240 |

Nacontrole: vraag 17 week af van het advies; de verwerking (ACT-39.11, AGT-31, OPEN-245) gaat mee in de modelcontrole van 2026-12-21.

## Vragen bij voorstel CHG-220 (B-211, beantwoord 2026-12-21)

Volledige teksten: [voorstel-chg-220.md](voorstel-chg-220.md) §8. H38..H64 = vraag 38..64. Afwijkend of met eigen tekst: H39, H45, H49, H54, H55; H63 en H64 nieuw. H41: Carlo typte "ja3"; op 2026-12-21 bevestigd: "ja3 betekent ja" (B-213).

| Nr | Kern | Antwoord | Verwerkt in |
|---|---|---|---|
| H38 | apart voorstel CHG-220 | ja | voorstel-chg-220.md |
| H39 | Jira voor elk project | ja, met toewijzingsregel | ASM-283, systemen Jira |
| H40 | epic en taak per slice met koppelingen | ja | §3.2, ACT-21.1 |
| H41 | epic per slice in het sliceplan | ja ("ja3", bevestigd als ja) | PRP-256, skills architect-vertical-slices, ontwerp-controle |
| H42 | alleen planning, status, korte regel in Jira | ja | ASM-284 |
| H43 | backlog-manager licht, met endpoint-overstap | ja | AGT-32, PRP-255, OPEN-255 |
| H44 | statusdefinitie | ja | §3.2, ACT-39.23 |
| H45 | toewijzen | ja, eigen tekst: taak op een ander niet oppakken; zonder toewijzing aan Carlo; developer mag zelf toewijzen | ACT-39.24, ASM-283 |
| H46 | andere werkwijze | ja | ASM-286 |
| H47 | toegewezen developer start zelf | ja | GOV-32 |
| H48 | vragen na de run per rol | ja | GOV-45, GOV-37, ACT-27.4 |
| H49 | merge in een team | ja, eigen tekst: geen harde eisen, nooit een agent, Carlo of een andere developer | GOV-42, ACT-39.20, OPEN-254 |
| H50 | product owner merget spec-PR | ja | GOV-31 |
| H51 | grenzen per machine | ja | ASM-278, ASM-279, ASM-285 |
| H52 | Loop 1 maakt epic en taken | ja | ACT-21.1, backlog-regie |
| H53 | hoofdsessie zoekt het antwoord (ACT-27.1) | ja | RACI ACT-27.1, PRC-27 0.9 |
| H54 | start-marker en grens op wachten | ja, nodig zodra meer dan 5 verzoeken wachten | PRP-257, review-poll |
| H55 | reviewgrens | ja, eigen tekst: geen limiet per slice; Sentinel 5 tegelijk; codereview pas na herstel, security na code | ASM-278, CAP-88, XS3, XS13 |
| H56 | toewijzing als afspraak | ja | ASM-287, XS1 |
| H57 | status alleen op de grenzen van een run | ja | ACT-39.23 |
| H58 | overige akkoorden bij de product owner | ja | GOV-43, 46, 47, 48 |
| H59 | reviews op Carlo's abonnement | ja | ASM-285, FND-305 |
| H60 | onderbouwing CHG-219 §7 rechtzetten | ja | voorstel-chg-219.md §7, FND-304 |
| H61 | onafhankelijkheid over alle developers | ja | XS4, ASM-226 |
| H62 | Done na de merge | ja | ACT-25.1, ACT-39.23, FND-306 |
| H63 | Carlo zet CONCURRENCY direct op 5; eerste echte run is de proef | ja (nieuw) | OPEN-243, AGT-34 |
| H64 | codereview na gecontroleerd herstel, securityreview na de codereview | ja ("klopt zo") | ACT-39.14, XS13, ASM-233 |

Stand na CHG-220: geen open vragen. Daarna kwam CHG-220b (hieronder).

## Vragen bij de aanvulling CHG-220b (2026-12-21)

| # | Vraag (kort) | Antwoord | Waar |
|---|---|---|---|
| H65 | geen maximum aantal delen of reviews; geen regelgrens | besluit Carlo (B-212) | XS5, XS13, ASM-255, OPEN-239, GOV-31, GOV-37 |
| H66 | criteriacontrole parallel | ja (B-212) | ACT-39.11, ASM-288 |
| H67 | hoogstens 3 Trace-agents, groepering | ja (B-212) | ACT-39.11, ASM-288, OPEN-245 |
| H68 | volgorde code → security | **omgedraaid** (B-213): de volgorde ligt in de workflow (codereview eerst goedgekeurd, dan security); Sentinel voert elke aanvraag los uit; geen gecombineerd verzoek | ACT-39.14, 39.15; ASM-291 vervallen |
| H69 | grens van 10 werkpakketten (CHG-218) blijft tot de eerste echte slice | ja (B-213) | XS5 |
| H70 | CI vóór de reviews | ja (B-213) | ACT-39.16, XS18, ASM-289 |
| H71 | rode CI als fixronde | ja (B-213) | XS18, XS11 |
| H72 | flaky checks één keer herhalen | ja (B-213) | ACT-39.16, XS18, OPEN-256 |
| H73 | tijdelijke fout van Sentinel: één nieuw verzoek | ja (B-213) | XS19, ASM-290 |
| H74 | tweede too_big: escalatie met melding | ja (B-213) | XS19 |
| H75 | per review wachten na de startmarker: verwachte duur + 15 min | ja (B-213) | ACT-39.14, PRP-260 |
| H76 | wachtende slice telt niet mee (met voorwaarden) | ja (B-213) | XS3, ASM-278 |
| H77 | Jira als een run stopt vóór de slice-PR | ja (B-213) | ACT-39.23, XS15 |
| H82 | hangende of niet gestarte CI: één herstart | ja (B-213) | ACT-39.16, XS18 |
| H83 | limietfout: vervolgrun zonder escalatie | ja (B-213) | XS19, XS15 |
| H84 | weigering of gesloten PR: direct escalatie | ja (B-213) | XS19 |
| H85 | rijgrens | ja, met **180 min** in plaats van 300 (Carlo, B-213) | ACT-39.14, PRP-260 |
| H86 | beide fases in één job bij Sentinel | **vervallen** (gevolg van H68) | — |
| H87 | startmarker per review met aantal delen en verwachte duur i.p.v. vaste grens van 24 delen en 180 min | ja (B-213) | ASM-255, ASM-290, PRP-260 |
| H88 | 3 Trace-agents per machine | ja (B-213) | ACT-39.11, ASM-278, ASM-279 |
| H89 | vaste controles vóór de spec-PR | ja (B-213) | Loop 1 (PRC-02, ACT-02.53) |
| H90 | richtlijn 400 regels per werkpakket vervalt | ja (B-213) | Loop 1 (ACT-02.9) |
| H78 | Jira: epic en alle slice-taken na het akkoord op het sliceplan | ja (B-213) | Loop 1 (PRC-01, PRC-02) |
| H79 | spec-PR: Atlas maakt de spec, de hoofdsessie opent de PR, atlas-licht controleert | ja (B-213) | Loop 1 (PRC-02, GOV-31) |
| H80 | Loop 1 alleen op verzoek, melding als alle slice-taken van een epic zijn opgepakt | ja (B-213) | Loop 1 (PRC-02), ACT-25.1 |
| H81 | akkoord op het eindontwerp geldt ook voor de Loop 1-wijzigingen in model 1.0 | ja (B-213) | doorvoerlijst deel CHG-219 stap 2 |

Geen open vragen. Het eindontwerp 0.17 is goedgekeurd: "Ik keur het eindontwerp goed" (Carlo, 2026-12-21, B-214); het is nu eindontwerp.html. Volgende stap: de doorvoer (doorvoerlijst.md), met een aparte go van Carlo.

## Vragen bij voorstel CHG-221 (B-215, beantwoord 2026-12-22)

| # | Vraag (kort) | Antwoord | Waar |
|---|---|---|---|
| H91 | Atlas zet per werkpakket verplicht `standaard` of `oordeel` met reden; de merge van de spec-PR is ook het akkoord op de aanpak | ja (advies) | ACT-39.5, ACT-39.8, XS5, GOV-31; architect-implementation-plan, slice-spec |
| H92 | wat Neo-diep vooraf mag bouwen zonder akkoord per werkpakket: (a) gelijktijdige toegang, (b) extern systeem, (c) voortbouwende werkpakketten | alle drie (advies) | GOV-46 (criteria), criterium punt 4-6 |
| H93 | elke fixronde op Neo-diep | ja (advies) | ACT-39.12, ACT-39.22, ACT-39.16 |
| H94 | vangnet: één herstart met Neo-diep na een stop van Neo | ja (advies) | XS8, ASM-293 |
| H95 | meting per werkpakket in de eerste echte slice | ja (advies) | OPEN-257, ASM-292, XS5 (`vanaf_wp`) |

## Vragen bij voorstel CHG-222 (B-216, beantwoord 2026-12-22)

| # | Vraag (kort) | Antwoord | Waar |
|---|---|---|---|
| H96 | Neo-licht, Morpheus en simplicity-guard uit het model; bestanden blijven tot een go per bestand | ja (advies) | AGT-20, AGT-22, AGT-23, ROL-20 |
| H97 | atlas-licht doet de eenvoudscheck | ja (advies) | ACT-21.2, ROL-21, AGT-10, ASM-294..296, ASM-299 |
| H98 | de werkinstructie van simplicity-guard in de controlelijst van atlas-licht | ja (advies) | ontwerp-controle, simplicity-review |
| H99 | de drie niet-gebruikte werkinstructies van Morpheus samen met hem verwijderen | ja (advies) | task-allocation, task-brief, review-triage |
| H100 | verwijzingen naar Neo-licht in neo.md en skill-router aanpassen bij het verwijderen, met go per bestand | ja (advies) | AGT-30, doorvoerlijst deel CHG-222 stap 7 |
| H101 | Morpheus-teksten mee in de Loop 1-doorvoer; Morpheus daarna weg | ja (advies) | regie, backlog-regie, Atlas-skills, atlas.md |
| H102 | oudere documenten niet herschrijven | ja (advies) | ASM-298 |
| H103 | hulpscripts ongewijzigd | ja (advies) | ASM-297 |
| H104 | plugin-versies omhoog | ja (advies) | doorvoerlijst deel CHG-222 stap 9, OPEN-258 |

Geen open vragen. Het model is doorgevoerd in register 0.18 (CHG-221) en 0.19 (CHG-222); de rest van de doorvoer staat in de doorvoerlijst (delen CHG-221 en CHG-222) en vraagt een aparte go, beschermde bestanden per bestand.

## Vragen bij voorstel CHG-223 (B-217, beantwoord 2026-12-22)

Bron: [voorstel-chg-223.md](voorstel-chg-223.md) v1.1 §7; de volledige vraagteksten staan daar. Vragen 111-120 zijn in CHG-222 vervallen en worden niet hergebruikt. Samen het akkoord op het voorstel; H107, H108, H109, H110 en H121 zijn elk het akkoord op één plugin.

| # | Vraag (kort) | Antwoord | Waar |
|---|---|---|---|
| H106 | vertaalregel: werkinstructies Engels; vaste zinnen, sjablonen, statussen, akkoordnamen en verwezen koppen en veldnamen Nederlands; taalregel per skill (niet skill-router); alleen de hoofdtekst | ja (advies) | PRP-269, ASM-306 |
| H107 | 23 skills van Atlas Engels en kleiner (akkoord op de plugin atlas) | ja (advies) | PRP-269 |
| H108 | 19 skills van Socrates Engels en kleiner (akkoord op de plugin socrates); dode verwijzing in regie pas bij de Loop 1-doorvoer | ja (advies) | PRP-269, FND-326 |
| H109 | 5 skills van Sentinel in deze repo Engels en kleiner (akkoord op de plugin sentinel); NAS-Sentinel niet aangeraakt | ja (advies) | PRP-269, ASM-305 |
| H110 | skill-router Engels (akkoord op de plugin neo) | ja (advies) | PRP-269 |
| H121 | 12 skills van de dev-loop Engels (akkoord op de plugin devloop); Neo en Neo-diep houden al hun skills | ja (advies) | PRP-269, ASM-303 |
| H122 | gedeelde skills in beide plugins, steeds gelijk | ja (advies) | PRP-276 |
| H123 | verdict-normalization verwijderen | ja (advies) | PRP-274, FND-328; skill verdict-normalization |
| H124 | skill-router bewaren tot de Loop 1-doorvoer | ja (advies) | PRP-275, FND-329, ASM-303; skill skill-router |
| H125 | volgorde: eerst de goedgekeurde inhoud in het Nederlands, dan de vertaling per plugin | ja (advies) | PRP-277 |
| H126 | oudere stukken en regelnummers niet herschrijven; verwezen koppen blijven Nederlands | ja (advies) | PRP-277, ASM-304, ASM-307, FND-330 |
| H127 | versies per plugin één keer omhoog per commit (atlas en socrates 0.3.0, sentinel 0.5.0, neo 0.2.0, devloop 0.5.0) | ja (advies) | PRP-278 |

## Open vragen bij CHG-223 (na de rooktest, 2026-12-22)

Bron: voorstel-chg-223.md v1.1 §4 (stand) en §6. Vragen 106-110 en 121-127 zijn beantwoord (B-217, alle ja volgens het advies); zie de tabel hierboven.

| ID | Vraag (kort) | Stand | Wie |
|---|---|---|---|
| OPEN-259 | kiest Claude Code bij een Nederlands verzoek de juiste Engelse skill? | **gesloten** (rooktest 2026-12-22, besluit van Carlo): 5 van 7 juist; de twee afwijkingen komen niet door de vertaling (overlap regie/requirements-analysis → OPEN-262; skilllijst ingekort door het budget, ook bij sentinel-review en architect-architecture-choice → OPEN-263); niet terugdraaien, geen kernwoorden toevoegen | ROL-01 |
| OPEN-261 | plugins bijwerken in de installatie van Carlo | **gesloten** (2026-12-22): rooktest liep met atlas en socrates 0.3.0, sentinel 0.5.0, neo 0.2.0, devloop 0.5.0 | ROL-01 |
| OPEN-262 | overlap in de beschrijvingen van socrates:regie en socrates:requirements-analysis; voorstel: in de beschrijving van regie de zin over "een nieuwe wens uitwerken" vervangen door "als de gebruiker Loop 1 van begin tot eind wil laten lopen" | **beantwoord** (B-218 vraag 130): nieuwe beschrijving van regie; doorgevoerd in 8e3002c; rooktest in een nieuwe sessie nog te doen | ROL-01 |
| OPEN-263 | skilllijstbudget: `skillListingBudgetFraction` in `~/.claude/settings.json` van 0,01 naar bijv. 0,015, zodat beschrijvingen niet tot de naam worden ingekort | open; instelling van Carlo, alleen met zijn go | ROL-01 |

## Vragen bij voorstel CHG-224 (B-218, beantwoord 2026-12-22)

Bron: [voorstel-chg-224.md](voorstel-chg-224.md) v1.0 §8; de volledige vraagteksten staan daar. Alle 24 ja (128-146 en 148-152), volgens het advies; geen nacontrole nodig. Vraag 147 is vervallen en wordt niet hergebruikt. H136-H144 zijn elk de go op één agentbestand.

| # | Vraag (kort) | Antwoord | Waar |
|---|---|---|---|
| H128 | wat de doorvoer omvat: Loop 1-werkinstructies naar de goedgekeurde werkwijze, Morpheus, Neo-licht en simplicity-guard eruit, epic en slice-taken maken | ja (advies) | PRP-279, ASM-309..313, ASM-316, ASM-317 |
| H129 | de spec-PR bevat alle documenten van de ronde, uit een eigen werkmap | ja (advies) | PRP-280, OPEN-264, ASM-315, ASM-318, FND-332, FND-338 |
| H130 | nieuwe omschrijving van regie | ja (advies) | PRP-281, OPEN-262 |
| H131 | eenvoudscheck en vaste controles na elke wijziging van de spec, uitkomstregel in de PR-tekst | ja (advies) | PRP-282, ASM-314 |
| H132 | eindontwerp bijwerken zonder nieuw akkoord | ja (advies) | PRP-283, FND-333 |
| H133 | skill-router bewaren | ja (advies) | PRP-284, PRP-275 |
| H134 | model 1.0 aanpassen na de werkinstructies | ja (advies) | PRP-285 |
| H135 | versie ook omhoog bij alleen een agentbestand (trace 0.2.0) | ja (advies) | PRP-286 |
| H136 | go atlas.md (wijzigen) | ja, go (advies) | PRP-286, FND-327 |
| H137 | go backlog-manager.md (wijzigen, met de endpoint-overstap) | ja, go (advies) | PRP-286, OPEN-255 |
| H138 | go neo.md (wijzigen, alleen Neo-licht) | ja, go (advies) | PRP-286 |
| H139 | go neo-licht.md (verwijderen) | ja, verwijderen (advies) | PRP-286 |
| H140 | neo-diep.md niet wijzigen | ja (advies) | PRP-286 |
| H141 | go trace.md (wijzigen, alleen §0) | ja, go (advies) | PRP-286 |
| H142 | sentinel.md niet wijzigen | ja (advies) | PRP-286 |
| H143 | go morpheus.md (verwijderen) | ja, verwijderen (advies) | PRP-286, FND-335 |
| H144 | go simplicity-guard.md (verwijderen) | ja, verwijderen (advies) | PRP-286, FND-335 |
| H145 | oude begrippen in Loop 2-teksten later | ja (advies) | FND-331 |
| H146 | volgorde: model, per plugin één vastlegging, ADR-011 apart, tests, terugdraaien in omgekeerde volgorde | ja (advies) | PRP-286 |
| H147 | *vervallen* (tweede werkmap; later PRP-287) | — | PRP-287 |
| H148 | vervolgrun na een nieuwe spec-PR als eigen voorstel; tot dan wacht een specwijziging van een slice in de bouw | ja (advies) | PRP-288, FND-339 |
| H149 | inhoudshash als revisie van het contract | ja (advies) | PRP-289, FND-340 |
| H150 | uitbreidingslijst buiten git (`.devloop/`) | ja (advies) | PRP-290, ASM-315 |
| H151 | keuze "niets": PR met alleen al goedgekeurde documenten | ja (advies) | PRP-291, OPEN-265 |
| H152 | alleen merge commits per klantrepo | ja (advies) | PRP-292, FND-340 |

## Open vragen bij CHG-224

| ID | Vraag (kort) | Stand | Wie |
|---|---|---|---|
| OPEN-264 | plek van de Loop 1-documenten en de inhoud van de spec-PR | **beantwoord** (B-218 vraag 129): PRP-280 | ROL-01 |
| OPEN-265 | route bij de keuze "niets" | **beantwoord** (B-218 vraag 151): PRP-291 | ROL-01 |
| OPEN-266 | wie leest de S<n>-markering in §8 van het implementatieplan nog? | **beantwoord** (Atlas, vóór commit A): de markering WP-<n> of feature/slice vervalt in `ontwerp-controle` r.41 en `architect-implementation-plan` r.176; scenario's houden S<n>; §8 gaat niet naar Trace. Doorgevoerd in 8e3002c | AGT-03 (Atlas) |
| OPEN-255 | overstap naar het nieuwe Atlassian-endpoint vóór 2027-03-01 | open: vraag 137 is gedeeltelijk doorgevoerd: `backlog-manager.md` is in 4efd0e0 licht gemaakt, de overstap naar het v2-endpoint nog niet | hoofdsessie |
| OPEN-258 | plugins bijwerken in de installatie | **gesloten** (2026-12-22): atlas 0.4.0, socrates 0.4.0, neo 0.3.0, devloop 0.6.0, trace 0.2.0 | ROL-01 |
| OPEN-267 | `jira-taakstroom` "First time" haalt de statusovergangen uit een bestaand issue; in een leeg Jira-project maakt Create het eerste epic vóór `.devloop/jira.json` bestaat | **beantwoord** (B-219 vraag 153, 157): PRP-293 | hoofdsessie, ROL-01 |
| OPEN-268 | Create in `jira-taakstroom` noemt geen issuetype voor epic en slice-taak | **beantwoord** (B-219 vraag 154): PRP-294 | hoofdsessie, ROL-01 |
| OPEN-269 | het signaal `niets te doen` van de backlog-manager heeft geen lezer meer | **beantwoord** (B-219 vraag 155, 157): PRP-295 | hoofdsessie, ROL-01 |
| OPEN-270 | bij "niets" zonder goedgekeurde documenten blijft de lokale planbranch staan; een latere `maak-plan` met dezelfde naam weigert (`bestaat_lokaal`) | **beantwoord** (B-219 vraag 156): PRP-296 | hoofdsessie, ROL-01 |

## Vragen bij voorstel CHG-225 (B-219, beantwoord 2026-12-22)

Bron: [voorstel-chg-225.md](voorstel-chg-225.md) v1.0 §8; de volledige vraagteksten staan daar. Alle zes ja, volgens het advies; geen nacontrole nodig. H157 is de go op één agentbestand.

| # | Vraag (kort) | Antwoord | Waar |
|---|---|---|---|
| H153 | leeg Jira-project: eerst projectgegevens zonder issue, statussen uit de eerste slice-taak, overgang per wissel opzoeken, ontbrekende statussen aan jou vragen | ja (advies) | PRP-293, OPEN-267, ASM-319, ASM-322 |
| H154 | issuetype: epic = epic-type, slice-taak = Taak (Task), naam en nummer per project vastgelegd, anders vragen | ja (advies) | PRP-294, OPEN-268, ASM-320 |
| H155 | signaal "niets te doen" schrappen | ja (advies) | PRP-295, OPEN-269 |
| H156 | planbranch lokaal verwijderen na het opruimen als hij op main staat, anders vragen; per klantrepo "gemergde branch vanzelf weg" aan | ja (advies) | PRP-296, OPEN-270, ASM-321, ASM-323 |
| H157 | go backlog-manager.md (Inspect erbij, signaal eruit) | ja, go (advies) | PRP-293, PRP-295 |
| H158 | doorvoer: per plugin één vastlegging (devloop 0.6.1, socrates 0.4.1), proef in een leeg project, model 1.0 met CHG-088 | ja (advies) | voorstel §3, §4 |

## Vragen bij voorstel CHG-226 (B-221, beantwoord 2026-12-23)

Bron: [voorstel-chg-226.md](voorstel-chg-226.md) v1.0 §8; de volledige vraagteksten staan daar. Alle dertien ja, volgens het advies; geen nacontrole nodig. H170 is de go op één agentbestand; H171 het akkoord op de doorvoervolgorde (elke stap na een aparte go; go op stap 1 t/m 5 gegeven 2026-12-23).

| # | Vraag (kort) | Antwoord | Waar |
|---|---|---|---|
| H159 | koppeltype Blocks, naam en nummer per project, stoppen als het ontbreekt | ja (advies) | PRP-297, FND-341 |
| H160 | statussen per vaste stap met Jira-naam en nummer; zoeken en wisselen op nummer, nooit vertalen of een regel hernoemen of wissen | ja (advies) | PRP-298, FND-342, ASM-324 |
| H161 | alleen beginstatus en gelijke naam zelf koppelen, de rest één keer per project vragen met een voorstel | ja (advies) | PRP-298, FND-342 |
| H162 | hoofdbranch uit de repo, naar bouwscript en Atlas; het bouwscript controleert hem | ja (advies) | PRP-299, FND-343, ASM-325 |
| H163 | controles uit het toestemmingsbestand, letterlijk mee; zonder lijst geen bouw | ja (advies) | PRP-300, FND-344, ASM-326 |
| H164 | vaste lijst voor asp-facturen (.NET op api, vier app-controles, gitleaks) | ja (advies) | PRP-300, FND-344 |
| H165 | geheimenscan uit het toestemmingsbestand | ja (advies) | PRP-300, FND-344 |
| H166 | Jira-sleutel van de slice-taak voor bouwscript en werkmap; spec en branch houden de slice-id | ja (advies) | PRP-303, FND-347 |
| H167 | epics in het sliceplan, door Atlas; de hoofdsessie kiest ze nooit | ja (advies) | PRP-301, FND-345 |
| H168 | epics van asp-facturen door Atlas in het sliceplan, één vraag | ja (advies) | PRP-301, FND-345 |
| H169 | losse werkitems buiten de loop; een blokkerend werkitem moet gereed zijn | ja (advies) | PRP-302, FND-346 |
| H170 | go atlas.md r.46 (hoofdbranch uit de opdracht; atlas 0.4.1) | ja, go (advies) | PRP-299 |
| H171 | doorvoer per plugin één vastlegging (devloop 0.6.2, socrates 0.4.2, atlas 0.4.1), bouwscript apart, oude projecttabel van FC opzij, model 1.0 in CHG-088 | ja (advies) | voorstel §3, §4 |

## Open vragen bij CHG-226

| ID | Vraag (kort) | Stand | Wie |
|---|---|---|---|
| OPEN-271 | wat meldde de proefsessie letterlijk bij "alleen scripts uit package.json", en heeft asp-facturen een `package.json`? | **deels beantwoord**: `package.json` in de root (voorstel feit 12). Open: de letterlijke melding | hoofdsessie |

## Vragen bij voorstel CHG-227 (B-222, beantwoord 2026-12-26)

Bron: [voorstel-chg-227.md](voorstel-chg-227.md) v1.0 §8; de volledige vraagteksten staan daar. Alle vijf ja, volgens het advies.

| # | Vraag (kort) | Antwoord | Waar |
|---|---|---|---|
| H172 | A t/m J in het model, met de grenzen van §3 | ja (advies) | register 0.25, PRC-27, PRC-39 |
| H173 | een wijziging aan een test of check mag blijven na een letterlijk akkoord van Carlo | ja (advies) | ACT-39.10, ROL-31 |
| H174 | go op de regel over pakketten in `neo.md` en `neo-diep.md` | ja (advies) | AGT-30, AGT-21 |
| H175 | go op de regel over 4.000 regels in `atlas.md` | ja (advies) | AGT-03 |
| H176 | eerste echte slice klein, met Carlo erbij | ja (advies) | doorvoerlijst, deel CHG-227 stap 4 |

## Antwoorden van 2026-12-26 (B-224)

| ID | Antwoord |
|---|---|
| OPEN-242 | versie bevestigd (v0.1.5 of nieuwer); gedrag bij een time-out nog te meten |
| OPEN-243 | CONCURRENCY 5 staat aan; meten in de eerste echte slice |
| OPEN-252, OPEN-254 | uitgesteld tot er een tweede developer is |
| OPEN-263 | 0,015, ingesteld |
| ASM-278 | een slice die op Carlo wacht telt voorlopig mee in het maximum van 3 |
| PR 106 (asp-facturen) | lokale Sentinel-review achteraf van `c66f4957..1f280b8c`: ja; **uitgevoerd** (2026-12-26), geen P0/P1, 6 P2, 4 P3 |
