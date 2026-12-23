# Voorstellen gewenste inrichting dev-loop (Loop 2)

**Status:** Goedgekeurd (2026-12-23, Carlo), versie 0.24 (CHG-226, B-221: PRP-297..303 aangenomen; onderaan). Versie 0.23 (CHG-225, B-219: PRP-293..296 aangenomen; onderaan). Versie 0.22 (doorvoer CHG-224: stand van PRP-279..286, 289..291; onderaan). Versie 0.21 (CHG-224, B-218: PRP-279..292 aangenomen of later; PRP-275 beslist; onderaan). Versie 0.20 (CHG-223, B-217: PRP-269 en PRP-274..278 aangenomen). Versie 0.19 (CHG-222, B-216: PRP-265..268 aangenomen; onderaan). Versie 0.18 (CHG-221, B-215: PRP-262..264 aangenomen; onderaan). Versie 0.17 (CHG-220b (B-212, B-213): PRP-258..261 aangenomen; onderaan). Versie 0.15 (CHG-220, B-211: PRP-255..257 aangenomen, PRP-254 afgewezen; onderaan). Versie 0.14 (CHG-219, B-210: PRP-249..253 aangenomen). Versie 0.12 (CHG-212, B-204: PRP-214 vervallen). Versie 0.11 (CHG-211, B-203: geen voorstel gewijzigd; de besluiten van stap 8 staan in het register en de besluitenlijst). Versie 0.10 (CHG-210, B-202: stand van PRP-225). Versie 0.9 (CHG-209, B-201: PRP-248 nieuw; PRP-230, 233, 237, 243 bijgewerkt; onderaan). Versie 0.8 (CHG-208, B-200: PRP-227..247 nieuw; geraakte eerdere voorstellen idem). Versie 0.7 (2026-12-10): Alle voorstellen zijn door Carlo (ROL-01) beslist op 2026-12-09 (besluitenlijst: [open-vragen.md](open-vragen.md)); ASM-210 is bevestigd. "Aangenomen, nog door te voeren" betekent: besloten, maar nog niets veranderd in pakket 1, model 1.0, agentdefinities of skills. Wie wat doorvoert: [doorvoerlijst.md](doorvoerlijst.md).
**Legenda:** PRP voorstel · FND bevinding · ACT activiteit · ROL rol · AGT agent · CAP capability · GOV goedkeuringsmoment van Carlo · OPEN open vraag · ASM aanname · G-xx gate uit pakket 1 · m01..m09 procesmodel uit pakket 1. Nummers volgens de hernummering van vraag 2.
**Grens:** dit document wijzigt niets. Wijzigingen van agentdefinities (Sentinel, Atlas, Neo, Trace) en van de skill sentinel-review zijn beschermd: alleen na een apart akkoord van Carlo.

## Stand en raakvlak per voorstel

| PRP | Naam | Besluit | Stand | Raakt goedgekeurd werk |
|---|---|---|---|---|
| PRP-200 | nieuwe rol-agents | vraag 7 ja | aangenomen, nog door te voeren (pakket 2) | nee: neemt het roster over |
| PRP-201 | PR en status door de hoofdsessie | vraag 14 ja | aangenomen, nog door te voeren | ja: 00-samenvatting.md (roster); MATRICES.md; m02, m03 (lane pr-manager); m06 (lane status-reporter); 04 G-11, §5; ADR-003; CONTROLE.md §3 |
| PRP-202 | nieuwe skills | vraag 7 ja | aangenomen, nog door te voeren (pakket 2) | nee |
| PRP-203 | verdict vertalen | vraag 12a-c ja | aangenomen, nog door te voeren | ja: 04 §1 G-06 en verdictregel |
| PRP-204 | rapporten door de hoofdsessie | vraag 11 nee | afgewezen; vervangen door PRP-223 | — |
| PRP-205 | vraagroute in de bouw | vraag 5a-c, 6, 8 ja | aangenomen, nog door te voeren | ja: m07 en bron; PROCES.md m07; 06 §5; 04 G-15; MATRICES.md |
| PRP-206 | conformiteitstoets op design-drift | vraag 16 ja | aangenomen, nog door te voeren | ja: PROCES.md r.82; MATRICES.md r.10; 04 G-08. atlas.md blijft alleen ongewijzigd als bij PRP-223 voor Atlas het alternatief wordt gekozen (FND-241) |
| PRP-207 | feature-test door Trace | vraag 15 ja | aangenomen, nog door te voeren | ja: m03 en bron; PROCES.md m03; 04 §2 |
| PRP-208 | één akkoord op het backlog | vraag 4a ja; 4b: runway-variant | aangenomen in gewijzigde vorm, nog door te voeren | ja: m01 (T_slices); 04 G-01; MATRICES.md RACI G-01; model 1.0 (GOV-18) |
| PRP-209 | twee goedkeuringsmomenten | vraag 20 ja | aangenomen, nog door te voeren | ja: 04 §1, §4; MATRICES.md RACI |
| PRP-210 | rework-taak door de hoofdsessie | vraag 9 ja | aangenomen, nog door te voeren | ja: m03 en bron (lane T_rw); PROCES.md m03; ADR-003; skill backlog-regie |
| PRP-211 | pilot zonder UI- en release-agents | vraag 22a-c, 24a-b ja | aangenomen, nog door te voeren | ja: 00-samenvatting.md (roster); MATRICES.md r.22, RACI G-09, G-13; m08, m09 (uitvoerders in de pilot); GOEDKEURING-PROCES.md vraag 5, 6 |
| PRP-212 | commitverdeling | vraag 10 ja | aangenomen, nog door te voeren | ja: m02 en bron (T_pr, T_dev); PROCES.md m02; MATRICES.md matrix 1 |
| PRP-213 | hoofdsessie beslist niets inhoudelijks | vraag 21 ja | aangenomen, nog door te voeren | ja: 04 §1 r.28, G-04; MATRICES.md RACI |
| PRP-214 | plek van inbox en status | vraag 26 ja | vervallen (CHG-212): geen inbox; vragen in de sessie en VR op het epic | ja: 04 §4 |
| PRP-215 | developer-variant in de taakbrief | vraag 19a-c ja | aangenomen, nog door te voeren | ja: m04 (T_fix); 04 §1, §3; 00-samenvatting.md (roster) |
| PRP-216 | weergave van de diagrammen | vraag 28 ja | aangenomen, nog door te voeren | ja: m02, m03, m04, m08, m09 (.model.mjs, .bpmn, .svg); mermaid-preview.md |
| PRP-217 | Feature Brief alleen uit rapporten | vraag 25 ja | aangenomen, nog door te voeren | ja: 04 §4; m03 T_rdy |
| PRP-218 | documentatie | vraag 27 ja | aangenomen; niets door te voeren | nee |
| PRP-219 | volgorde op feature-niveau | vraag 17 ja | aangenomen, nog door te voeren | ja: m03 en bron; PROCES.md m03; 04 G-10; CONTROLE.md §2 scenario d |
| PRP-220 | één securityaanroep bij een trigger | vraag 18 ja | aangenomen, nog door te voeren | ja: m02 en bron; PROCES.md m02; 04 §3; MATRICES.md matrix 1 |
| PRP-221 | ontwerpakkoord vervalt in de pilot | vraag 23 nee | afgewezen; GOV-39 blijft (ASM-208) | — |
| PRP-222 | feature-review dekt testcode | vraag 31 ja | aangenomen, nog door te voeren | ja: 04 G-10 |
| PRP-223 | agents schrijven zelf hun rapport | vraag 11 (afwijkend antwoord); vraag 34 ja (variant Sentinel) | aangenomen als wijzigingsvoorstel voor pakket 2; beschermde definities: apart akkoord; Atlas, Neo en Trace open (OPEN-219) | ja: 04 §4, §5; MATRICES.md; sentinel.md r.3, r.6, r.24 en sentinel-review r.9, r.137-138 (beschermd); atlas.md r.102 (alleen bij de kleinste wijziging); neo.md r.55, neo-licht.md r.43-44, neo-diep.md r.40-41 (alleen bij de kleinste wijziging); trace.md r.22 |
| PRP-224 | CI-regel Sentinel gelijktrekken | vraag 13 ja | aangenomen als wijzigingsvoorstel voor pakket 2; beschermde definitie: apart akkoord | ja: sentinel.md r.41 (beschermd) |
| PRP-225 | ritme van model 1.0 naar de runway-variant | vraag 4b (afwijkend), 33, 35, 36a, 38 ja | afgehandeld: runway-deel vervallen (C7, CHG-208); ritme vervallen in model 1.0 (CHG-082, B-59); CHG-080 achterhaald door B-59; besluit 33 vervallen (CHG-210, B-202); ASM-95 blijft (vraag 35) | ja: model 1.0 (zie FND-238 voor de volledige lijst: PRC-07, PRC-02, B-33, B-40, B-41, B-42, B-44 antw. 10, ASM-84, 85, 89, 93, 97, 98, 100, 101, 102, 104, 105, 110 (ASM-95 blijft, vraag 35), ACT-07.1-07.4, G-07.1-07.4 met RACI, CAP-38, OPEN-31, 38, 40, 41, skillrij backlog-regie, communicatiemodel.md, ORGANISATIE.md r.48-49, r.54-56, r.179); skills backlog-regie, regie, vragen-en-akkoordrondes (GOV-07, 11, 15 ongewijzigd: ASM-210); loop1-wijzigingsvoorstel.md |
| PRP-226 | de hoofdsessie verplaatst de taakbestanden | vraag 32 (afwijkend antwoord), 36a, 36b ja | aangenomen als wijzigingsvoorstel; niet doorgevoerd | ja: model 1.0 (B-45 vraag 18, ASM-100, ASM-89, ASM-101, ASM-102); B-55 werkregel 1 in AGENTS.md van klantprojecten; skills backlog-regie r.17, r.132 en regelbestanden-en-kwaliteitslat r.34; loop1-wijzigingsvoorstel.md r.24 |

## Inhoud per voorstel

**PRP-200 Nieuwe rol-agents** (FND-221, FND-225). Aangenomen: task-planner (AGT-22) en simplicity-guard (AGT-23) in de pilot; pr-manager en status-reporter niet (PRP-201); ui-designer, design-reviewer en release-manager later. Modelvoorstel (geen besluit, R9, te meten in de pilot): task-planner sonnet medium; simplicity-guard sonnet high, alleen lezen.

**PRP-201 PR en status door de hoofdsessie** (FND-225). De hoofdsessie (AGT-08) doet ROL-22 en ROL-23 in de pilot met de skills `pr-lifecycle` en `status-report` en de werkmiddelen rebase-push en notify. Meetpunt in de pilot.

**PRP-202 Nieuwe skills** (FND-227, FND-223). 17 werknamen; wat ze moeten kunnen staat in het register (`skills`) en in [overzichten/capabilities-en-skills.md](overzichten/capabilities-en-skills.md). Bestaande skills: `skill-router` koppelen; `requirements-clarification` uitbreiden (paginabrieven); `architect-implementation-plan` uitbreiden (plandekking); `backlog-regie` en `regie` uitbreiden (runway, rework-taak).

**PRP-203 Verdict vertalen bij de hoofdsessie** (FND-207). P0 en P1 blokkerend, P2 klein, P3 detail (12a); ONVOLLEDIG of OPMERKINGEN met twijfel één keer opnieuw reviewen, buiten de teller, daarna GOV-37 (12b); "niet getest" en "mislukt" = FAIL (12c). Geldt ook voor de security-reviewer.

**PRP-204 Rapporten door de hoofdsessie.** Afgewezen (vraag 11). Blijft de terugvaloptie als het aparte akkoord op PRP-223 voor Sentinel nee is (FND-236).

**PRP-205 Vraagroute in de bouw** (FND-201, 202, 232, 233). Bedoeling van een eis: eerst Socrates-licht, anders Socrates (5a); paginabrief: Socrates (5b); ontwerp of implementatie: Atlas (5c); de hoofdsessie deelt in naar het document, bij twijfel product (6); een standaardantwoord alleen bij een technische, omkeerbare keuze; een productkeuze wacht, alleen de afhankelijke taak staat stil (8).

**PRP-206 Conformiteitstoets op design-drift** (FND-205, FND-224). Atlas beoordeelt brief, plansecties en het design-drift-rapport van Sentinel en leest code alleen om een gemelde afwijking te beoordelen: geen code-review (vraag 16). atlas.md blijft ongewijzigd op voorwaarde dat bij PRP-223 voor Atlas het alternatief wordt gekozen (FND-241, advies bij OPEN-219). De hoofdsessie noemt `conformity-check` in de opdracht en stopt de taak bij MAJOR of PLAN_GAP. Sentinel krijgt het taakitem met DoD en planningsakkoord mee.

**PRP-207 Feature-test door Trace** (FND-212). Stap in m03 na de laatste taak, vóór de feature-review.

**PRP-208 Eén akkoord op het backlog** (FND-213). Aangenomen in gewijzigde vorm: G-01 valt samen met GOV-18 van model 1.0, met de eenvoudscheck als één regel (4a). Niet samen met CHG-080: Carlo koos de runway-variant van loop1-wijzigingsvoorstel.md (4b, zie PRP-225).

**PRP-209 Twee goedkeuringsmomenten** (FND-220). GOV-46 model boven de grens, GOV-47 open securityrisico accepteren, elk als eigen inbox-type.

**PRP-210 Rework-taak door de hoofdsessie** (FND-203). De hoofdsessie zet de gelabelde rework-taak in het backlog met een nieuwe regel in `backlog-regie` (bron: het wijzigingsverzoek of de review, geen werkpakket); A wordt ROL-02. Twijfel over de scope: eisen → Socrates, plan → Atlas.

**PRP-211 Pilot zonder UI- en release-agents** (FND-221, 211, 226). Carlo ontwerpt zelf (22a); de paginabrief is de ontwerpbrief (22b); Trace en de UI-gates toetsen het gebouwde scherm, Trace bezet ROL-25 (22c). De release valt buiten de pilot en Carlo rolt uit zoals nu (24a); Carlo is daar A en bezet ROL-26 (24b).

**PRP-212 Commitverdeling** (FND-204). Developers en Trace committen zelf; de hoofdsessie pusht, werkt de PR bij en rebaset. Label T_pr wordt "Pushen, PR bijwerken".

**PRP-213 De hoofdsessie beslist niets inhoudelijks** (FND-218). Technische punten naar Atlas, de rest naar Carlo (GOV-37).

**PRP-214 Plek van inbox en status** (FND-214). In `.devloop/` van de klantrepo; detail in pakket 2. Vervallen (CHG-212): geen inbox; vragen in de sessie en VR op het epic.

**PRP-215 Developer-variant in de taakbrief** (FND-219). De task-planner kiest Neo-licht, Neo of Neo-diep (19a); ronde 3 naar Neo-diep (19b); een stop van de developer telt als storing, niet als herstelronde (19c); binnen de modelgrens van pakket 2, anders GOV-46.

**PRP-216 Weergave van de diagrammen** (FND-216). Typen en lanes rechtzetten; opruimen en terugdraaien als eigen stap.

**PRP-217 Feature Brief alleen uit rapporten** (FND-217). Elke bewering verwijst naar een rapport; de hoofdsessie controleert dat mechanisch vóór ready.

**PRP-218 Documentatie** (FND-222). De Feature Brief volstaat in de pilot; documentatie wordt een taak als een criterium erom vraagt.

**PRP-219 Volgorde op feature-niveau** (FND-231). In m03 eerst de feature-review van Sentinel, dan de toets van Atlas op het design-drift-rapport over de hele feature. Bij REQUEST_CHANGES toetst Atlas pas na herstel.

**PRP-220 Eén securityaanroep bij een trigger** (FND-234, FND-208). Bij een risico-trigger één aanroep van Sentinel als securityreview.

**PRP-221 Ontwerpakkoord vervalt in de pilot.** Afgewezen (vraag 23): GOV-39 blijft, ook voor het eigen ontwerp van Carlo (ASM-208). Restrisico: geen onafhankelijke toets van het ontwerp zelf (FND-230).

**PRP-222 Feature-review dekt ook testcode** (FND-210). Eén regel in 04 G-10.

**PRP-223 Agents schrijven zelf hun rapport** (FND-215, FND-236, FND-241; besluit 11, tegen het advies in; vraag 34). Wijzigingsvoorstel voor pakket 2. Agentdefinities en de skill sentinel-review zijn beschermd: niets verandert zonder een apart akkoord van Carlo. Voor Sentinel is de variant gekozen als voorstel (vraag 34, in Carlo's woorden: "alleen naar zijn eigen rapportbestand in de werkmap van de taak, met padcontrole"); voor Atlas, Neo en Trace is de keuze open (OPEN-219, met advies).

| Agent | Kleinste wijziging | Alternatief | Gevolg |
|---|---|---|---|
| Sentinel (sentinel.md, skill sentinel-review) — gekozen in vraag 34 | `Write` toevoegen aan `tools` (r.6), met één regel: "schrijf je rapport alleen naar je eigen rapportbestand in de werkmap van de taak, op het pad dat de aanroeper noemt; verder wijzig je niets" (voorgesteld pad: `.devloop/<feature>/<taak>/review-report.md`; blijft een voorstel dat afhangt van FND-239); daarbij r.3 (beschrijving "antwoordt alleen aan de aanroeper") en r.24 ("antwoord alleen in je eindbericht") aanpassen, en in sentinel-review r.9 ("rapport in je eindbericht") en r.137-138 ("Rapport (je eindbericht)"); afdwingen met een padcontrole (PreToolUse-hook) die nog niet bestaat | geen Write; Sentinel geeft het rapport in zijn eindbericht en de hoofdsessie schrijft het letterlijk weg (PRP-204, afgewezen, blijft terugval) | 04 §5 "reviewers read-only" wordt "read-only behalve het eigen rapportpad". Risico: een te ruime schrijfregel opent een gat (04 §5 r.88), en zonder de padcontrole is de beperking alleen een afspraak in de prompt |
| Atlas (atlas.md) — advies: alternatief | regel bij "Grenzen" (r.102): "ook `atlas-verdict.md` op het pad dat de aanroeper noemt in `.devloop/`" | de conformiteitstoets schrijft zijn verdict onder `docs/` (bijvoorbeeld `docs/architecture/verdicts/`), waar Atlas al mag schrijven; de loop leest het daar | het alternatief houdt atlas.md ongewijzigd, zoals besluit 16 zegt (FND-241); het raakt wel het pad in 04 §4 |
| Neo — advies: alternatief | neo.md r.55, neo-licht.md r.43-44 en neo-diep.md r.40-41 (elk een eigen opleverregel): "schrijf je oplevering ook naar het pad dat de aanroeper noemt (`dev-report.md`)"; de drie hebben al alle tools | geen wijziging: de opdracht van de hoofdsessie vraagt het bestand | het alternatief raakt geen definitie |
| Trace (trace.md) — advies: kleinste wijziging, omdat het alternatief r.22 tegenspreekt | r.22 ("je schrijft alleen testcode") aanvullen met "en je testrapport op het pad dat de aanroeper noemt"; r.46 staat een bestand al toe | geen wijziging, alleen via de opdracht (r.46); dan blijft r.22 er strikt gelezen mee in strijd | 04 §5 "tester schrijft alleen in testmappen" krijgt een uitzondering voor `test-report.md` |

**PRP-224 CI-regel Sentinel gelijktrekken** (FND-209; vraag 13). Wijzigingsvoorstel voor pakket 2: sentinel.md r.41 gelijk aan sentinel-review r.128 ("of de verplichte CI ontbreekt en dat is gemeld"). Beschermde definitie: apart akkoord. Combineren met PRP-223 in één wijziging van sentinel.md.

**PRP-225 Ritme van model 1.0 naar de runway-variant** (FND-213, 237, 238; besluit 4b, tegen het advies in; besluit 33). Onderwerp van een wijziging in `organisatie/`; dit model raakt `organisatie/` niet. CHG-080 vervalt en Carlo handelt dat zelf af (vraag 38, ASM-209 bevestigd). Wat de wijziging moet regelen:
- PRC-07: weekmoment-cron en inhaalcheck vervallen; dagstart wordt een stille samenvatting; de start van PRC-02 wordt één inbox-item met besluit van Carlo (GOV-44). Ook PRC-02 (aanleiding en afhankelijkheden "weekmoment of dagstart").
- Besluiten: B-33 (vast ritme met wekmechanisme), B-40, B-41, B-42, B-44 antwoord 10 (inhaalcheck); B-57 en de andere ID's die voor CHG-080 gereserveerd waren.
- Aannames en capability: ASM-84, ASM-85 (cron), ASM-89, ASM-93, ASM-97, ASM-98, ASM-104 (datum laatste weekmoment), ASM-110 (dagstart); CAP-38 (wekmechanisme); OPEN-31, 38, 40, 41 (cron).
- Backlogmappen: de nieuwe map `docs/backlog/draft/` uit het Loop 1-voorstel (r.23; item wordt todo na GOV-31 = GOV-18); ASM-100, ASM-101, ASM-102 (status alleen in de map; zie PRP-226); de hoofdsessie verplaatst draft/ naar todo/ na het akkoord (vraag 36a).
- Start van slice 1: blijft direct na het akkoord op het voorlopige sliceplan (ASM-95 ongewijzigd; vraag 35).
- Vragen tijdens de voorbereiding van een slice (besluit 33): product- en grill-vragen van Socrates en Atlas via het vragenpakket; akkoorden op documenten (GOV-06, 10, 17, 18) blijven vragen in de sessie. GOV-07 (keuze volgende slice of wens), GOV-11 (akkoord op het technisch ontwerp van een klantproject) en GOV-15 (akkoord op de richting) blijven ook vragen in de sessie, zoals in model 1.0 (ASM-210, bevestigd door Carlo op 2026-12-10). Raakt de skill `vragen-en-akkoordrondes` (uitbreiden) en de grill-momenten.
- Ook geraakt in organisatie/register.yaml: ASM-105 (r.635); ACT-07.1 t/m ACT-07.4 en G-07.1 t/m G-07.4 met hun RACI-rijen (r.294-298, r.333-335, r.593-594); de skillrij backlog-regie (r.488); en organisatie/ORGANISATIE.md r.48-49 en r.179.
- Weergaven: organisatie/communicatiemodel.md, organisatie/ORGANISATIE.md r.54-56, de overzichten en eindontwerp.html.
- Skills `backlog-regie` en `regie`.
- Van het Loop 1-voorstel vervalt door besluit 32 de aanbeveling "status in state.json"; state.json blijft voor stappen, rondes en hervatten (04 §7) en de event-log voor de doorvoer van de runway (06 §1).

**PRP-226 De hoofdsessie verplaatst de taakbestanden** (FND-240; besluit 32, tegen het advies in; vraag 36a, 36b). Wijzigingsvoorstel; niet doorgevoerd. De hoofdsessie verplaatst een taakbestand van `draft/` naar `todo/` na het akkoord op het backlog (36a), naar `in-progress/` als de bouw begint en naar `done/` na de merge, en het epic-bestand naar `done/` als al zijn taken in `done/` staan (36b); de status blijft alleen in de map (model 1.0 ASM-102). Geraakt: model 1.0 B-45 vraag 18 ("alleen ik"), ASM-100 (en ASM-89 voor wat de telling meetelt), ASM-101 (epic), ASM-102 (map draft/); werkregel 1 in AGENTS.md van elk klantproject (B-55; skill regelbestanden-en-kwaliteitslat r.34); skill backlog-regie r.17 en r.132; loop1-wijzigingsvoorstel.md r.24. Alternatief (niet gekozen, alleen ter kennis): de sessie van Loop 2 lezen als "zijn bouwsessie" in ASM-100; dan blijft de regel zoals hij is en is alleen een verduidelijking nodig.

## Voorstellen uit CHG-208 (versie 0.8)

Aangenomen met B-200 (2026-12-14, alle vragen C1..C37 volgens het advies; F1 open). Inhoud: [voorstel-chg-208.md](voorstel-chg-208.md) v0.4 en [processen/](processen/). Doorvoer alleen na een aparte go van Carlo: [doorvoerlijst.md](doorvoerlijst.md), deel CHG-208.

| PRP | Naam | FND | Besluit | Stand |
|---|---|---|---|---|
| PRP-227 | agent backlog-manager (AGT-32, ROL-30) | FND-250, 253, 261, 262 | C8 | aangenomen, nog door te voeren |
| PRP-228 | skill jira-taakstroom | FND-244, 245, 248 | C1-C5 | aangenomen, nog door te voeren |
| PRP-229 | skill review-triage | FND-250 | C21 | aangenomen, nog door te voeren |
| PRP-230 | werkmiddel review-poll en AGT-33 | FND-251, 253 | C17, C18 | aangenomen, nog door te voeren |
| PRP-231 | dev-loop-orchestration herschrijven | FND-243, 247, 255 | alle | aangenomen, nog door te voeren |
| PRP-232 | pr-lifecycle uitbreiden | FND-246, 263 | C10, C11, C16 | aangenomen, nog door te voeren |
| PRP-233 | verdict-normalization uitbreiden | FND-252 | C19, C22, C23 | aangenomen; formaat hangt aan F1 (OPEN-226) |
| PRP-234 | conformity-check: Trace-modus en route bij afwijking | FND-242, 267, 268, 269 | C14 | aangenomen, nog door te voeren |
| PRP-235 | task-brief uitbreiden en herstellen | FND-254, 255 | C1, C37-advies (ASM-227) | aangenomen, nog door te voeren |
| PRP-236 | worktree-lifecycle uitbreiden | FND-243, 272 | C35-C37 | aangenomen, na proef |
| PRP-237 | ADR-007 cloudreview (vervangt ADR-005; G-10 vervalt, G-11 aangepast) | FND-242 | C15, C17-C23 | aangenomen; Atlas schrijft |
| PRP-238 | ponytail bij Neo; simplicity-guard alleen plan-modus | FND-270 | C26-C28 | aangenomen, nog door te voeren |
| PRP-239 | Atlas splitst UI-werkpakketten | FND-258 | C33 | aangenomen; CHG in organisatie/ (model 1.0) |
| PRP-240 | Jira-statussen en labels in model 1.0 | FND-244, 248, 274 | C2-C5 | aangenomen; CHG in organisatie/ (model 1.0) |
| PRP-241 | toestemmingsregels push, PR en commentaar | FND-247 | C11 | aangenomen; Carlo stelt in |
| PRP-242 | padhook en integrity-check niet activeren | FND-243 | C13 | aangenomen |
| PRP-243 | ADR-008 branch- en PR-model (vervangt ADR-002, ADR-003) | FND-246 | C10 | aangenomen; Atlas schrijft |
| PRP-244 | werkmiddel taak-merge | FND-246, 273 | C10 | aangenomen, nog te bouwen |
| PRP-245 | `disallowedTools: mcp__*` bij Neo en Trace | FND-262 | C8 | aangenomen; beschermde definities, aparte go |
| PRP-246 | proef Jira-koppeling in een subagent, terugvalscript | FND-261, 266 | C9 | aangenomen; proef eerst |
| PRP-247 | proef parallel werk in `.worktrees/` met nacontrole | FND-265, 272 | C36, C37 | aangenomen; proef vóór parallel werk |

**Bijgewerkt door CHG-209 (B-201, 2026-12-14):** PRP-230: aangenomen; inhoud volgens CHG-209 (5 min voor 👀 na het eerste verzoek, daarna wachten op uitkomst of fout tot 180 min, uitkomst eerst, één nieuw verzoek per review). PRP-233: aangenomen; formaat volgens ADR-007 besluit 4-5. PRP-237 en PRP-243: uitgevoerd (ADR-007 en ADR-008 geaccepteerd 2026-12-14). **PRP-248 (nieuw) Sentinel-wijzigingen S0-S9** (FND-275, 277, 278; ADR-007 "Voorstel voor Sentinel"): Carlo voert S0, S1, S2, S4, S5, S6, S7, S8 en S9 door in `/home/carlo/Development/docker/sentinel`; S3 vervalt. Stand: aangenomen, door Carlo uit te voeren.

**Eerdere voorstellen geraakt door CHG-208:** PRP-201 (PR en status door de hoofdsessie) → vervangen door PRP-227. PRP-203 (verdict) → aangevuld door PRP-233. PRP-206 (conformiteit op design-drift van Sentinel) → vervangen door PRP-234. PRP-207 (featuretest) → blijft (C24). PRP-210 (rework-taak) → vervangen door hersteltaken in Jira (ASM-223). PRP-212 (commitverdeling) → blijft, pushen door AGT-32. PRP-214 (plek inbox) → blijft; STATUS.md vervalt. PRP-216 (weergave m02, m03, m04, m08) → vervalt: modellen vervangen. PRP-217 (Feature Brief) → blijft. PRP-219 (volgorde feature) → vervangen door PRC-34. PRP-220 (één securityaanroep) → vervangen door C15. PRP-222 (feature-review dekt testcode) → vervalt (G-10 vervalt). PRP-223 en PRP-224 → Sentinel-deel vervalt; Atlas, Neo, Trace: rapport lokaal, samenvatting in Jira (C25). PRP-225 → runway-deel vervalt in Loop 2 (C7); Loop 1 ongewijzigd. PRP-226 → vervalt (status in Jira, CHG-081).

## Voorstellen uit CHG-219 (versie 0.14)

Bron: [voorstel-chg-219.md](voorstel-chg-219.md) v1.0, besloten met B-210 (2026-12-21). Alle werk aan `slice-build.js` en worktree-lifecycle gebeurt via de doorvoerlijst, met aparte go.

| ID | Voorstel | Bevinding | Raakt goedgekeurd werk | Stand |
|---|---|---|---|---|
| PRP-249 | AGT-35 en ROL-31 registreren; geen nieuwe agentdefinities; guard verwijst naar constraint-driven-development | FND-282 | register (gedaan in 0.14); prompt in slice-build.js | aangenomen (vraag 12, 13); prompt nog door te voeren |
| PRP-250 | Werkmapmodus alleen in slice-build.js: `args.hoofdworktree`, preflight eist een bestaande branch op de basis en fetcht niet; AGT-08 maakt branch en `.worktrees/SL-n-feature`; geen wijziging aan gate-runner of review-poll | FND-283 | slice-build.js | aangenomen (vraag 26); door te voeren vóór de eerste echte run |
| PRP-251 | Geheugenregel door AGT-08 vóór elke (vervolg)run; tot er een piek is één run tegelijk; lock rond de zware gates over alle runs | FND-284 | dev-loop-orchestration; gate-runner-aanroep (vorm bij Atlas) | aangenomen (vraag 29-31) |
| PRP-252 | Herstellingen in slice-build: geen `parts` in het eerste verzoek, `too_big` tot 12 delen anders GOV-37, XS13 op de bevindingen, `args.allowlist` verplicht, telling werkpakketten (hoogstens 10), grens in regels (4000 met "toch bouwen"), README bijwerken, sha-vergelijking na kopiëren; AC-verificatie op Sonnet medium (vraag 17) | FND-285, 286, 288, 289, 293, 297 | slice-build.js, README | aangenomen |
| PRP-253 | Vervolgmodus: `args.vervolg` (rood, bouw, controle, basis, review), `vanaf_wp`, antwoorden; altijd eerst de preflight; `red_sha` en vaste tests uit de commit `test(SL-n): rode tests per AC`; ACT-39.22 en XS17 | FND-287, FND-292 | slice-build.js | aangenomen (vraag 21, 33, 34) |
| PRP-254 | Eén lock rond alle zware npm-processen (test en build) over alle slice-runs, ook voor Neo en Trace; hoogstens enkele tegelijk (getal ruim onder 5, vast te stellen in de eerste echte slice); meting van gelijktijdige instanties en geheugenpiek (ASM-282) | FND-299 | slice-build.js, stack-skills, mogelijk gate-runner | **afgewezen** (vraag 37 nee, B-211): eerst zonder lock; meetpunt OPEN-240 |

## Voorstellen uit CHG-220 (versie 0.15)

Bron: [voorstel-chg-220.md](voorstel-chg-220.md) v1.0, besloten met B-211 (2026-12-21).

| ID | Voorstel | Bevinding | Raakt goedgekeurd werk | Stand |
|---|---|---|---|---|
| PRP-255 | Backlog-manager licht als enige schrijvende agent naar Jira; jira-taakstroom ombouwen naar slice-niveau; backlog-manager.md herschrijven (pr-lifecycle en git-werk eruit) samen met de endpoint-overstap | FND-301, FND-302 | backlog-manager.md (beschermd), jira-taakstroom, status-report | aangenomen (vraag 43) |
| PRP-256 | Epic-kolom in het sjabloon van architect-vertical-slices, kwaliteitscriterium "precies één epic", deel-epics met koppeling, sliceplan-rij in ontwerp-controle, "feature"/"epic-item" in architect-implementation-plan r.201-207 | FND-300 | skills van Atlas | aangenomen (vraag 41) |
| PRP-257 | Start-marker van Sentinel als nieuw PR-commentaar; review-poll telt de 180 minuten vanaf die marker en heeft een aparte grens op wachten in de rij | FND-303 | Sentinel (job.ts, marker.ts), review-poll, ADR-007 | aangenomen (vraag 54); nodig zodra er meer dan 5 verzoeken tegelijk open staan (het 6e kan bij de langste jobs al boven 180 min komen: 123 + 123) |

## Voorstellen uit CHG-220b (versie 0.17)

Bron: [voorstel-chg-220.md](voorstel-chg-220.md) v1.3 §10 (B-212, B-213).

| ID | Voorstel | Bevinding | Raakt | Stand |
|---|---|---|---|---|
| PRP-258 | slice-build: reviews na elkaar (code, dan security); CI vóór de reviews; rode CI na één herhaling als fixronde binnen de 2 fixrondes; hangende of niet gestarte CI één keer opnieuw starten; flaky check in de uitkomst; CI-schema met "hangt" en "niet gestart" | FND-307, FND-308, FND-309 | slice-build.js r.39, r.163-166, r.177-181 | aangenomen (vraag 64, 68; B-213 vraag 70, 71, 72, 82) |
| PRP-259 | review-agent in slice-build: route per soort fout van Sentinel (XS19) en too_big met de delen uit de marker | FND-310, FND-311 | slice-build.js r.157-169 | aangenomen (vraag 65; B-213 vraag 73, 74, 83, 84) |
| PRP-260 | review-poll en Sentinel: grens 1..12 voor parts weg; maxParts op de NAS omhoog of weg (Carlo); `MAX_PARTS_HARD = 24` (types.ts) en de startcontrole van 180 min (agents.ts) vervangen door een startmarker per review met aantal delen en verwachte duur (vraag 87); wachten de verwachte duur + 15 min na de startmarker (vraag 75), rijgrens 180 min (vraag 85); geen gecombineerd verzoek (vraag 68 omgedraaid, 86 vervallen) | FND-285, FND-312 | review-poll r.231, Sentinel `src/config/agents.ts`, `types.ts`, NAS | aangenomen (vraag 65; B-213 vraag 75, 85, 87) |
| PRP-261 | slice-build: criteriacontrole in groepen samenhangende criteria, per groep een Trace-agent, hoogstens 3 tegelijk, uitkomst van de gates hergebruiken, samenvoegen tot één lijst | — | slice-build.js r.112-126 | aangenomen (vraag 66, 67) |

## Voorstellen uit CHG-221 (versie 0.18)

Bron: [voorstel-chg-221.md](voorstel-chg-221.md) v1.0 §2 en §5 (B-215).

| ID | Voorstel | Bevinding | Raakt | Stand |
|---|---|---|---|---|
| PRP-262 | Veld `aanpak` per werkpakket (Atlas-skills), §5 en §6 van het implementatieplan per item, de keuze van Neo of Neo-diep in slice-build en de modelgrens in de criteria van GOV-46 | FND-314 | architect-implementation-plan, slice-spec, ontwerp-controle, risk-triggers, slice-build.js; register GOV-46 | aangenomen (B-215 vraag 91, 92, 93); model doorgevoerd in 0.18; skills en werkmiddel open |
| PRP-263 | Vangnet `diep_nodig`: één herstart van een werkpakket met Neo-diep na een stop van Neo | FND-314 | slice-build.js (schema BOUW, prompts) | aangenomen (B-215 vraag 94); model doorgevoerd in 0.18; werkmiddel open |
| PRP-264 | Wrapper met `meting` per werkpakket en per fixronde in elke uitkomst van slice-build; controle op `vanaf_wp` | FND-315 | slice-build.js, test-slice-build.mjs, README | aangenomen (B-215 vraag 95); model doorgevoerd in 0.18; werkmiddel open |

## Voorstellen uit CHG-222 (versie 0.19)

Bron: [voorstel-chg-222.md](voorstel-chg-222.md) v1.0 §2 en §5 (B-216).

| ID | Voorstel | Bevinding | Raakt | Stand |
|---|---|---|---|---|
| PRP-265 | AGT-22 en ROL-20 uit het model; Morpheus-teksten mee in de geplande Loop 1-doorvoer | FND-317 | register; regie, backlog-regie, vragen-en-akkoordrondes, Atlas-skills, atlas.md (beschermd), morpheus.md | aangenomen (B-216 vraag 96, 101); model doorgevoerd in 0.19; teksten en bestanden open |
| PRP-266 | AGT-23 uit het model; eenvoudscheck door AGT-10 met een rij in ontwerp-controle | FND-316 | register; ontwerp-controle, slice-spec, regie; simplicity-guard.md, simplicity-review | aangenomen (B-216 vraag 96, 97, 98); model doorgevoerd in 0.19; skills en bestanden open |
| PRP-267 | AGT-20 uit het model; behoud_skills vervalt voor AGT-20; Neo-teksten tegelijk met het verwijderen | FND-319 | register; neo.md, neo-licht.md (beide beschermd), skill-router | aangenomen (B-216 vraag 96, 100); model doorgevoerd in 0.19; bestanden open (go per bestand) |
| PRP-268 | Skills verwijderen en bijwerken; plugins, marketplace en README | FND-318 | agents/devloop/skills, plugin.json van devloop, neo, atlas en socrates, marketplace.json, README | aangenomen (B-216 vraag 98, 99, 104); open: doorvoer met go |

## Voorstellen uit CHG-223 (versie 0.20)

Bron: [voorstel-chg-223.md](voorstel-chg-223.md) v1.1 §2, §4 en §6 (B-217). Doorvoer stap 1-5: commits ae542ee, 52f334b, d8c6123, 2089e9c, 756b5d7, 9243ba5, 6e04196 (doorvoerlijst, deel CHG-223). PRP-270..273 zijn niet gebruikt (vervallen in CHG-222 v0.1).

| ID | Voorstel | Bevinding | Raakt | Stand |
|---|---|---|---|---|
| PRP-269 | 55 unieke skills (60 bestanden) Engels en ingekort volgens de vertaalregel, per plugin met akkoord (§2 A, B) | FND-324, FND-325 | SKILL.md van atlas, socrates, sentinel, neo en devloop | aangenomen (B-217 vraag 106..110, 121); doorgevoerd (stap 3) |
| PRP-274 | verdict-normalization verwijderen (§2 C) | FND-328 | agents/devloop/skills/verdict-normalization/; register | aangenomen (B-217 vraag 123); doorgevoerd (stap 4; register 0.20) |
| PRP-275 | skill-router bewaren tot de Loop 1-doorvoer (§2 D) | FND-329 | agents/neo/skills/skill-router; register | aangenomen (B-217 vraag 124); beslist in CHG-224: skill-router blijft (B-218 vraag 133, PRP-284) |
| PRP-276 | Gedeelde skills in beide plugins, byte-gelijk, één commit (§2 D) | FND-324 | architectuurprofielen, documenten-bijwerken, kort, overdracht, vragen-en-akkoordrondes in atlas en socrates | aangenomen (B-217 vraag 122); doorgevoerd (stap 3) |
| PRP-277 | Volgorde: eerst de openstaande wijzigingen committen, dan per plugin; oudere stukken niet herschrijven (§4, §2 F) | — | doorvoervolgorde; pakketdocumenten en historie | aangenomen (B-217 vraag 125, 126); gevolgd (stap 1-3) |
| PRP-278 | Plugin-versies: één verhoging per commit, doelversies volgens §2 H | — | plugin.json van atlas, socrates, sentinel, neo en devloop | aangenomen (B-217 vraag 127); doorgevoerd (atlas en socrates 0.3.0, sentinel 0.5.0, neo 0.2.0, devloop 0.5.0) |

## Voorstellen uit CHG-224 (versie 0.21)

Bron: [voorstel-chg-224.md](voorstel-chg-224.md) v1.0 §2, §4 en §7 (B-218). Doorvoer per stap van deel CHG-224 in de doorvoerlijst, elk na een go van Carlo; nog niets doorgevoerd buiten het model.

| ID | Voorstel | Bevinding | Raakt | Stand |
|---|---|---|---|---|
| PRP-279 | Loop 1-skills naar de Loop 1-weergave; Morpheus, Neo-licht en simplicity-guard uit de skills; restpunten CHG-221 en CHG-223; Create in jira-taakstroom; de Loop 1-teksten van feit 20 (§2 A, B) | FND-334, FND-336, FND-337 | skills van socrates, atlas, devloop en neo | doorgevoerd: 8e3002c (A), 3777b73 (B), 4efd0e0 (C) (B-218 vraag 128) |
| PRP-280 | Elke doorloop schrijft in een plan-werkmap op een planbranch (AGT-08 met worktree-lifecycle, ook vóór de analyse); de spec-PR bevat alle documenten van de doorloop; voorwaarden a-f (§7 van het voorstel) | FND-332, FND-338 | regie, backlog-regie, slice-spec, ontwerp-controle, vragen-en-akkoordrondes, atlas.md, ADR-011, eindontwerp, model 1.0 | doorgevoerd: skills en atlas.md in 8e3002c, ADR-011 in 03eb5ee, eindontwerp 0.22, model 1.0 CHG-087 (B-218 vraag 129) |
| PRP-281 | Nieuwe beschrijving van regie (OPEN-262) | — | regie | doorgevoerd in 8e3002c (B-218 vraag 130); rooktest in een nieuwe sessie nog te doen |
| PRP-282 | Eenvoudscheck en vaste controles na elke wijziging van de spec en in de nacontrole; regel uit de laatste run in de PR-tekst | FND-316 | regie, slice-spec, ontwerp-controle | doorgevoerd in 8e3002c (B-218 vraag 131) |
| PRP-283 | Eindontwerp bijwerken (volgorde controle en spec-PR, eenvoudscheck, plan-werkmap) | FND-333 | eindontwerp.html | doorgevoerd: eindontwerp 0.22, geen nieuw akkoord (B-218 vraag 132); controle socrates-licht open |
| PRP-284 | skill-router blijft; alleen r.74 | FND-329 | skill-router | doorgevoerd in 3777b73 (B-218 vraag 133) |
| PRP-285 | Model 1.0 met een eigen CHG daar | — | organisatie/ (model 1.0) | doorgevoerd als CHG-087 in model 1.0 (B-62; B-218 vraag 134); CHG-087 Goedgekeurd (2026-12-22, Carlo); weergaven van model 1.0 bijgewerkt (2026-12-22); controle socrates-licht open |
| PRP-286 | Agentbestanden per bestand (go gegeven), versies ook bij alleen een agentbestand (trace 0.2.0), volgorde en commits | FND-327, FND-334, FND-335 | atlas.md, backlog-manager.md, neo.md, neo-licht.md, trace.md, morpheus.md, simplicity-guard.md; plugin.json | doorgevoerd: 8e3002c, 03eb5ee, 3777b73, 4efd0e0, d1ab9df; atlas en socrates 0.4.0, neo 0.3.0, devloop 0.6.0, trace 0.2.0, bijgewerkt in de installatie (B-218 vraag 135-144, 146); v2-endpoint in backlog-manager.md nog open (OPEN-255) |
| PRP-287 | Kleine tweede plan-werkmap voor een specwijziging van een slice in de bouw | — | worktree-lifecycle, regie | later, eigen voorstel na de eerste echte slices (vraag 147 vervallen) |
| PRP-288 | Vervolgrun na een nieuwe spec-PR: vlag spec_gewijzigd, eerst origin/main in de slice-branch, nieuwe basis | FND-339 | slice-build.js, PRC-39, dev-loop-orchestration | aangenomen als eigen voorstel (B-218 vraag 148); later, go op het script; tot dan wacht een specwijziging van een slice in de bouw |
| PRP-289 | Revisie van het bouwcontract als inhoudshash | FND-340 | architect-api-contracts, backlog-regie, slice-spec | doorgevoerd in 8e3002c (B-218 vraag 149) |
| PRP-290 | Uitbreidingslijst altijd in `<root>/.devloop/` | — | backlog-regie, dev-loop-orchestration | doorgevoerd in 8e3002c en 4efd0e0 (B-218 vraag 150) |
| PRP-291 | Keuze "niets": PR met alleen al goedgekeurde documenten | — | backlog-regie, regie | doorgevoerd in 8e3002c (B-218 vraag 151) |
| PRP-292 | Alleen merge commits per klantrepo op GitHub | FND-340 | repo-instelling (Carlo) | aangenomen (B-218 vraag 152); instelling door Carlo per klantrepo |

## Voorstellen uit CHG-225 (versie 0.23)

Bron: [voorstel-chg-225.md](voorstel-chg-225.md) v1.0 §2 (B-219). Doorvoer per stap van deel CHG-225 in de doorvoerlijst.

| ID | Voorstel | Open vraag | Raakt | Stand |
|---|---|---|---|---|
| PRP-293 | Opdracht Inspect in jira-taakstroom; projecttabel in twee delen: deel 1 zonder issue, deel 2 alleen status-id's, gevuld in Create uit de eerste net gemaakte slice-taak; een status zonder overgang vanuit To Do krijgt zijn id bij de eerste wissel; overgang per wissel via `to.id`; ontbrekende statussen vooraf melden | OPEN-267 | jira-taakstroom, backlog-regie, backlog-manager.md | aangenomen (B-219 vraag 153, 157); in de werkmap doorgevoerd (deel CHG-225 stap 2, 3), commit door de aanroeper; proef stap 6 open |
| PRP-294 | Issuetype met naam en id in de projecttabel, gevuld door Inspect: epic = epic-niveau, slice-taak = Task of Taak op het gewone niveau; anders vragen; Create met de naam | OPEN-268 | jira-taakstroom | aangenomen (B-219 vraag 154); in de werkmap doorgevoerd (stap 2); proef stap 6 open |
| PRP-295 | Signaal "niets te doen" schrappen | OPEN-269 | TERMS.md, backlog-manager.md | aangenomen (B-219 vraag 155, 157); in de werkmap doorgevoerd (stap 2) |
| PRP-296 | Lokale planbranch na elk opruimen verwijderen als hij een voorganger is van `origin/<basis>` (uitkomst 0; 1: de gebruiker vragen; anders fout); remote via de GitHub-instelling "Automatically delete head branches" | OPEN-270 | backlog-regie, regie; repo-instelling (Carlo) | aangenomen (B-219 vraag 156); skills in de werkmap doorgevoerd (stap 3); instelling door Carlo per klantrepo (stap 5) |

## Voorstellen uit CHG-226 (versie 0.24)

Bron: [voorstel-chg-226.md](voorstel-chg-226.md) v1.0 §2 en §7 (B-221). Doorvoer per stap van deel CHG-226 in de doorvoerlijst, elk na een go van Carlo; go op stap 1 t/m 5 gegeven (2026-12-23).

| ID | Voorstel | Bevinding | Raakt | Stand |
|---|---|---|---|---|
| PRP-297 | Koppeltype Blocks met naam en id in deel 1 van de projecttabel (Inspect; niet precies één treffer: stoppen); de voorganger blocks de opvolger; Create met de naam, het id voor het teruglezen (§2 A) | FND-341 | jira-taakstroom | aangenomen (B-221 vraag 159); doorvoer deel CHG-226 stap 2 |
| PRP-298 | Status per rol met de naam zoals Jira hem toont en het id; zoeken en wisselen op id; To Do automatisch, een andere rol alleen bij precies dezelfde naam of een id uit de opdracht, anders "niet koppelbaar" met een vraag van de hoofdsessie één keer per project; tabel alleen aanvullen; oude tabel opzij als `jira.json.oud` (§2 B) | FND-342 | jira-taakstroom, backlog-regie; projecttabel van FC | aangenomen (B-221 vraag 160, 161); doorvoer stap 2, 3 en 8 |
| PRP-299 | Basisbranch uit `origin/HEAD`, anders `ls-remote`, anders vragen; in de stand en de opdracht aan Atlas; args `basisbranch` en `slice` met patroon in slice-build; namen bij een slice; `atlas.md` r.46 (§2 C) | FND-343 | pr-lifecycle, dev-loop-orchestration, jira-taakstroom, conformity-check, testplan-economy, status-report, regie, backlog-regie, TERMS.md, atlas.md, slice-build | aangenomen (B-221 vraag 162, 170); doorvoer stap 2-5 |
| PRP-300 | Gates en secrets-gate uit de allowlist als args `gates` en `gates_snel` van slice-build; `SECRET_GATE` vervalt; allowlist van asp-facturen met .NET- en app-gates en gitleaks (§2 D) | FND-344 | slice-build, dev-loop-orchestration; allowlist-asp-facturen.json | aangenomen (B-221 vraag 163, 164, 165); doorvoer stap 2, 5 en 7 |
| PRP-301 | Epic per slice in het sliceplan controleren vóór Create, aangevuld door Atlas via de route planwijziging; epics van asp-facturen via planwijziging (§2 E) | FND-345 | backlog-regie; sliceplan van asp-facturen | aangenomen (B-221 vraag 167, 168); doorvoer stap 3 en 9 |
| PRP-302 | Losse taak (titel zonder voorvoegsel `SL-`) buiten de loop; als voorganger start de slice pas na Done (§2 F) | FND-346 | jira-taakstroom, dev-loop-orchestration, TERMS.md | aangenomen (B-221 vraag 169); doorvoer stap 2 |
| PRP-303 | Jira-sleutel van de slice-taak als sleutel van de werkmiddelen; arg `key` met patroon en lengte in slice-build (§2 G) | FND-347 | slice-build, pr-lifecycle, dev-loop-orchestration | aangenomen (B-221 vraag 166); doorvoer stap 2 en 5 |
