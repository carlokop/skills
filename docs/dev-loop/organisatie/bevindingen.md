# Bevindingen dev-loop (Loop 2)

**Status:** Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-225), versie 0.26 (CHG-228: FND-283, 285, 286, 287, 292, 307..311, 314, 315 opgelost, FND-312 deels). Daarvoor versie 0.24 (CHG-226, B-221: FND-341..347 besloten, doorvoer open; onderaan). Versie 0.23 (CHG-225) had geen bevindingen. Versie 0.22 (doorvoer CHG-224: stand van FND-316..318, 326, 327, 332..338, 340 na de commits 8e3002c, 03eb5ee, 3777b73, 4efd0e0, d1ab9df en het eindontwerp 0.22). Versie 0.21 (CHG-224, B-218: FND-331..340 besloten; stand van FND-316..318, 326, 327; onderaan). Versie 0.20 (CHG-223, B-217: FND-324..330 besloten). Versie 0.19 (CHG-222, B-216: FND-316..319 nieuw, FND-295 opgelost; onderaan). Versie 0.18 (CHG-221, B-215: FND-314, FND-315 nieuw; onderaan). Versie 0.17 (CHG-220b (B-212, B-213): FND-307..313 besloten, doorvoer open; FND-285, 286 bijgewerkt; onderaan). Versie 0.15 (CHG-220, B-211: FND-300..306 nieuw, FND-296 opgelost, FND-299 met meetpunt; onderaan). Versie 0.14 (CHG-219, B-210: FND-282..299 nieuw). Versie 0.11 (CHG-211, B-203: stand van FND-257). Versie 0.10 (CHG-210, B-202: stand van FND-237 en FND-238). Versie 0.9 (CHG-209, B-201: FND-275..278 nieuw, FND-252 besloten; onderaan). Versie 0.8 (CHG-208, B-200; FND-242..274). Versie 0.7 (2026-12-10): alle vragen beantwoord (afwijkend: 4b, 11, 23, 32); ASM-210 bevestigd. **Bron van waarheid:** [register.yaml](register.yaml).
**Legenda:** FND bevinding · ACT activiteit · ROL rol · AGT agent · GOV goedkeuringsmoment van Carlo (ROL-01) · PRP voorstel · OPEN open vraag · ASM aanname · G-xx gate uit pakket 1 · m01..m09 procesmodel uit pakket 1. Ernst: **hoog**, **midden**, **laag**. Stand: *besloten* (met vraagnummer uit de besluitenlijst in [open-vragen.md](open-vragen.md)), *open*, of *restrisico* (bewust aanvaard). Nummers volgens de hernummering van vraag 2 (register `meta.hernummering_vraag_2`); FND-236 en hoger komen uit de verwerking van de besluiten (CHG-203).

## Bevindingen

| ID | Ernst | Soort | Bevinding | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-200 | midden | afhankelijkheid van één agent | De hoofdsessie (AGT-08) draagt Loop 1 én Loop 2, en in de pilot ook PR-beheer en statusrapportage (vraag 14). Een crash van VS Code stopt alles. | ADR-001 optie C; register `raci` | — (ADR-001 heeft hier al meetpunten voor) | restrisico |
| FND-201 | hoog | ontbrekende verantwoordelijkheid | Een vraag over de bedoeling van een eis had in Loop 2 geen route naar Socrates (AGT-02) of Socrates-licht (AGT-09). | m07; model 1.0 B-55 werkregel 3; socrates-licht.md r.20 | PRP-205 | besloten (vraag 5a-c) |
| FND-202 | hoog | conflicterende regels | m07 liet de loop doorgaan op een standaardantwoord, ook bij een productkeuze. | m07 T_aan; vragen-en-akkoordrondes | PRP-205 | besloten (vraag 8) |
| FND-203 | hoog | conflicterende verantwoordelijkheid | "Rework-taak toevoegen" (ACT-23.8) stond in de lane van Atlas (AGT-03), die geen taken maakt; backlog-regie maakt taken alleen uit een werkpakket. | m03 T_rw; atlas.md r.43; architect-implementation-plan r.193 | PRP-210 | besloten (vraag 9) |
| FND-204 | midden | overlap | Vijf definities committen (Neo, Neo-licht, Neo-diep, Trace, en de PR-stap van m02). | neo.md r.25; neo-licht.md r.28; neo-diep.md r.24; trace.md r.27; m02 T_dev, T_pr | PRP-212 | besloten (vraag 10) |
| FND-205 | midden | overlap, onduidelijke bevoegdheid | Sentinel (AGT-29) meldt ontwerpafwijkingen met `design-drift`; Atlas toetste conformiteit op brief en diff, terwijl hij geen code-reviews doet. | sentinel.md r.12; design-drift r.24-29; PROCES.md r.82; MATRICES.md r.10; atlas.md r.86 | PRP-206 | besloten (vraag 16) |
| FND-206 | laag | overlap | `skills/code-reviewer` en `skills/testplan-en-rapport` overlappen met `sentinel-review` en trace.md; aan geen agent gekoppeld. | skills/; model 1.0 register r.502 | — | open (geen keuze nodig) |
| FND-207 | hoog | onvoldoende verificatie | Het oordeel van Sentinel (P0-P3, OPMERKINGEN met twee betekenissen, ONVOLLEDIG) en van Trace (niet getest) paste niet op G-06. | 04 G-06; sentinel-review r.128-140; sentinel.md r.43; trace.md r.46 | PRP-203 | besloten (vraag 12a-c) |
| FND-208 | laag | kosten | Een securityreview van Sentinel neemt altijd de hele branch. | sentinel-review r.27; sentinel.md r.32; 04 G-10; ADR-005 | PRP-220 | besloten (vraag 18); kosten blijven |
| FND-209 | midden | conflicterende regels | Sentinel keurt volgens zijn definitie alleen goed bij geslaagde CI; zijn procedure staat "CI ontbreekt en gemeld" toe; CI draait pas na de review. | sentinel.md r.41, r.43; sentinel-review r.128; m02; m03 r.38 | PRP-224 | besloten (vraag 13); wijziging beschermde definitie: apart akkoord |
| FND-210 | laag | onvoldoende verificatie | Testcode van Trace werd per taak door niemand gereviewd. | m02 G_split | PRP-222 | besloten (vraag 31) |
| FND-211 | midden | overlap | De design brief (ACT-28.1) overlapte met de paginabrief van Socrates. | m08 T_br; paginalijst-en-paginabrieven | PRP-211 | besloten (vraag 22b) |
| FND-212 | midden | ontbrekende activiteit | Geen stap voor de test van de hele feature door Trace. | trace.md §2; m03 | PRP-207 | besloten (vraag 15) |
| FND-213 | midden | dubbel akkoord, dubbel geregeld ritme | G-01 en GOV-18 van model 1.0 waren twee akkoorden op hetzelfde backlog; loop1-wijzigingsvoorstel.md en voorstel CHG-080 regelen het ritme verschillend. | 04 G-01; model 1.0 GOV-18; loop1-wijzigingsvoorstel.md; organisatie/voorstel-model-chg080.md | PRP-208, PRP-225, PRP-226 | besloten (vraag 4a: één akkoord; 4b: runway-variant, niet CHG-080; 32: hoofdsessie verplaatst; 33: vragen asynchroon; 35, 36a, 36b, 38) |
| FND-214 | midden | ontbrekende afspraak | Plek van Decision Inbox en STATUS.md lag niet vast. | 04 §4; atlas.md r.76 | PRP-214 | besloten (vraag 26) |
| FND-215 | midden | conflict met agentdefinities | Sentinel kan geen rapportbestand schrijven (geen Write); Neo levert een samenvatting; Atlas schrijft standaard onder docs/. | sentinel.md r.6, r.24; neo.md r.55; atlas.md r.31, r.102; trace.md r.46 | PRP-223 (vervangt PRP-204) | besloten (vraag 11, tegen het advies in); zie FND-236 |
| FND-216 | laag | weergave | Type of lane klopt niet bij T_pl, T_br, T_rw, T_her; eindevents met een handeling. | bron/m02, m03, m04, m08, m09 | PRP-216 | besloten (vraag 28) |
| FND-217 | laag | onvoldoende verificatie | De Feature Brief heeft geen tweede lezer. | m03 T_rdy; 04 §4 | PRP-217 | besloten (vraag 25: mechanische controle, geen extra controleur); restrisico |
| FND-218 | midden | onduidelijke bevoegdheid | De hoofdsessie zou bij onenigheid en na 2 testplanrondes inhoudelijk beslissen. | 04 §1 r.28, G-04; PROCES.md m04 | PRP-213 | besloten (vraag 21) |
| FND-219 | midden | onduidelijke bevoegdheid | Vier regels kozen een andere developer-variant. | neo.md r.28-31; neo-licht.md r.17, r.27-31; skill-router r.64; m04; 04 §3, §5 | PRP-215 | besloten (vraag 19a-c) |
| FND-220 | midden | ontbrekend goedkeuringsmoment | Geen GOV voor een open securityrisico of een model boven de grens. | sentinel.md r.44; 04 §1, §4 | PRP-209 | besloten (vraag 20) |
| FND-221 | hoog | geen uitvoerder | In de pilot hadden ontwerp, design review en release geen uitvoerder; ROL-26 had geen bezetter. | 00-samenvatting.md roster; GOEDKEURING-PROCES.md vraag 5, 6 | PRP-200, PRP-211 | besloten (vraag 22a-c, 24a-b): ROL-01 ontwerpt en doet de release, Trace toetst |
| FND-222 | laag | ontbrekende activiteit | Documentatie bij een feature had geen stap. | 0.18 CAP-34; m02, m03 | PRP-218 | besloten (vraag 27) |
| FND-223 | midden | overlap | Taakbrief en taakbestand beschrijven dezelfde taak. | 04 §4; model 1.0 ASM-102 | PRP-202 | besloten (vraag 7) |
| FND-224 | laag | belasting van één agent | Atlas krijgt in Loop 2 taken die niet in atlas.md staan; pakket 1 zegt "atlas ongewijzigd". | 04 G-08, r.28; m06; m07; 00-samenvatting.md r.39 | PRP-206 | besloten (vraag 16, 17); atlas.md blijft ongewijzigd op voorwaarde van het alternatief bij PRP-223 (FND-241) |
| FND-225 | laag | onnodige overdracht | pr-manager en status-reporter zijn grotendeels script. | CONTROLE.md §3 | PRP-200, PRP-201 | besloten (vraag 14) |
| FND-226 | laag | overlap | Toegankelijkheid wordt op drie plekken getoetst. | trace.md r.24; m08 | PRP-211 | besloten (vraag 22c: in de pilot Trace en de UI-gates) |
| FND-227 | hoog | ontbrekende skills | 17 skills hebben status nieuw. | register `skills` | PRP-202 | besloten (vraag 7); door te voeren in pakket 2 |
| FND-228 | midden | status niet vastgelegd | Pakket 1 heeft geen versienummer en geen vastgelegd akkoord; diagrammen tonen G-ID's. | GOEDKEURING-PROCES.md r.7-21; 00-samenvatting.md r.3 | — | open: Carlo bevestigde de basis (vraag 3); het vastleggen in pakket 1 doet de maker van pakket 1 (doorvoerlijst.md) |
| FND-229 | laag | weergave | In de tabellen staan codes zonder korte naam per rij. | overzichten/* | — | open (weergave) |
| FND-230 | midden | conflicterende verantwoordelijkheid | In de pilot ontwerpt Carlo zelf en keurt hij zijn eigen ontwerp apart goed (GOV-39). Dat wijkt af van model 1.0 en er is geen onafhankelijke toets van het ontwerp zelf; Trace en de UI-gates toetsen alleen het gebouwde resultaat. | m08 T_ont, T_goed; model 1.0 ASM-28; ASM-208 | — | restrisico, bewust aanvaard (vraag 23, tegen het advies in); alleen bij major (vraag 37) |
| FND-231 | midden | onvoldoende verificatie | Atlas toetste de feature vóór de feature-review, zonder design-drift-rapport. | m03 | PRP-219 | besloten (vraag 17) |
| FND-232 | midden | onduidelijke bevoegdheid | Niemand deelde een vraag in als product of technisch. | m07 X_risk; atlas.md r.58 | PRP-205 | besloten (vraag 6) |
| FND-233 | midden | ontbrekende skill | `requirements-clarification` behandelt geen paginabrieven. | requirements-clarification; B-55 werkregel 3 | PRP-205 | besloten (vraag 5b: Socrates zelf); skill blijft op uitbreiden |
| FND-234 | laag | overlap | Bij een risico-trigger draaiden de security-assen twee keer. | sentinel.md r.29-31; m02 | PRP-220 | besloten (vraag 18) |
| FND-235 | midden | ID's | Het model gebruikte ID's die model 1.0 vervallen verklaarde. | organisatie/register.yaml r.360-367, r.378, r.405 | — | besloten (vraag 2) en doorgevoerd in 0.4 |
| FND-236 | hoog | conflict met goedgekeurde grenzen | Besluit 11 (agents schrijven zelf hun rapport) botst met pakket 1: 04 §5 zegt dat reviewers en Atlas read-only zijn (afgedwongen met `tools:`) en dat de tester alleen in testmappen schrijft (ook trace.md r.22); Sentinel heeft nu geen Write en antwoordt volgens zijn definitie en skill alleen in zijn eindbericht. Tot PRP-223 apart is goedgekeurd en doorgevoerd, heeft het rapport van Sentinel geen pad volgens besluit 11; dat blokkeert de pilot. Risico bij de gekozen variant (vraag 34): een te ruime schrijfregel opent een gat (04 §5 r.88), en de padcontrole (PreToolUse-hook) bestaat nog niet. | 04 §5 (r.81, r.88); sentinel.md r.3, r.6, r.24; sentinel-review r.9, r.137; trace.md r.22, r.46; atlas.md r.102 | PRP-223 | Sentinel-variant aangenomen als voorstel (vraag 34); de definitie verandert pas in pakket 2 met apart akkoord; Atlas en Neo open (OPEN-219) |
| FND-237 | midden | tegenstrijdige voorstellen | loop1-wijzigingsvoorstel.md (pakket 1) en CHG-080 (organisatie/) spreken elkaar tegen: weekmoment-cron en inhaalcheck vervallen tegenover weekmoment blijft en vraagt; dagstart op runway tegenover drempel 10; start via één inbox-item tegenover een vraag in de sessie; vragen asynchroon tegenover samen in de sessie. Besluit 4b kiest de runway-variant; CHG-080 vervalt en Carlo handelt het zelf af (vraag 38, ASM-209). Besluit 32 kiest in het Loop 1-voorstel het alternatief: de hoofdsessie verplaatst de taakbestanden; daarmee vervalt de aanbeveling "status in state.json" als statusbron; de status staat alleen in de map (model 1.0 ASM-102). Wat overblijft van state.json volgt uit pakket 1: stappen, rondes en hervatten (04 §7) en de event-log voor STATUS.md en de doorvoer van de runway (06 §1). Besluit 33: vragen tijdens de voorbereiding asynchroon, akkoorden in de sessie. Slice 1 start direct na het akkoord op het voorlopige sliceplan (vraag 35, ASM-95 blijft); de hoofdsessie verplaatst draft/ naar todo/ (vraag 36a). | loop1-wijzigingsvoorstel.md r.18-26, r.31-32; organisatie/voorstel-model-chg080.md; model 1.0 ASM-95, ASM-102; 04 §7; 06 §1 | PRP-225, PRP-226 | besloten (4b, 32, 33, 35, 36a, 38); vervallen: 4b (runway) door B-200 vraag C7, 32 door CHG-081 (status in Jira), 33 door CHG-210 (B-202); het ritme is in model 1.0 vervallen (B-59, CHG-082) |
| FND-238 | midden | gevolg voor model 1.0 | De runway-variant (besluit 4b) met besluit 32 en 33 laat het ritme van model 1.0 vervallen of verandert het. Geraakt in organisatie/register.yaml: PRC-07 (weekmoment, cron, inhaalcheck, dagstart); PRC-02 (aanleiding en afhankelijkheden "weekmoment of dagstart"); B-33, B-40, B-41, B-42; B-44 antwoord 10 (inhaalcheck, r.66); B-45 vraag 18 (alleen ROL-01 verplaatst); ASM-84, ASM-85 (cron, r.611), ASM-89, ASM-93, ASM-95 (r.622; blijft ongewijzigd, vraag 35), ASM-97, ASM-98 (r.626), ASM-100 (r.629), ASM-101 (r.630), ASM-102 (r.631: status alleen in de map; met de nieuwe map draft/ uit loop1-wijzigingsvoorstel.md r.23), ASM-104 (datum laatste weekmoment, r.634), ASM-110 (dagstart, r.640); CAP-38 (wekmechanisme, r.436); OPEN-31, 38, 40, 41 (cron, r.663-673); ASM-105 (r.635); ACT-07.1 t/m ACT-07.4 en G-07.1 t/m G-07.4 met hun RACI-rijen (r.294-298, r.333-335, r.593-594); de skillrij backlog-regie (r.488); B-57 en de andere voor CHG-080 gereserveerde ID's. Ook organisatie/communicatiemodel.md en organisatie/ORGANISATIE.md r.48-49, r.54-56 en r.179, en de vragendialoog in een doorloop (besluit 33; GOV-07, 11 en 15 blijven in de sessie, ASM-210). | organisatie/register.yaml (regels genoemd); organisatie/voorstel-model-chg080.md "Geraakte rijen"; loop1-wijzigingsvoorstel.md r.23, r.29 | PRP-225, PRP-226 | afgehandeld in organisatie/: CHG-081 (B-58) en CHG-082 (B-59; ritme vervallen in plaats van de runway-variant); besluit 33 vervallen (CHG-210, B-202) |
| FND-239 | midden | conflict met goedgekeurde grenzen | `.devloop/` staat volgens besluit 26 in de klantrepo, terwijl 04 §5 schrijven buiten de eigen worktree verbiedt en Sentinel volgens vraag 34 in "de werkmap van de taak" schrijft (Carlo's woorden; het pad `.devloop/<feature>/<taak>/review-report.md` is een voorstel dat van deze bevinding afhangt). Waar `.devloop/` staat ten opzichte van de worktree per feature is niet vastgelegd. | 04 §5 r.80; 04 §4; besluit 26, 34 | PRP-214 (detail in pakket 2) | open: pakket 2 moet dit oplossen |
| FND-240 | midden | conflict met geldende regels | Besluit 32 (de hoofdsessie verplaatst de taakbestanden), met 36a (ook draft/ naar todo/) en 36b (ook het epic-bestand), botst met model 1.0 B-45 vraag 18 ("alleen ik"), ASM-100 en ASM-101, met werkregel 1 in AGENTS.md van elk klantproject (B-55; regelbestanden-en-kwaliteitslat r.34) en met backlog-regie r.17 en r.132. Kleinste route (niet gekozen): de sessie van Loop 2 lezen als "zijn bouwsessie" in ASM-100, dan blijft de regel zoals hij is. | organisatie/register.yaml B-45, B-55, ASM-100; agents/atlas/skills/regelbestanden-en-kwaliteitslat r.34; agents/socrates/skills/backlog-regie r.17, r.132 | PRP-226 | besloten (vraag 32, tegen het advies in; 36a, 36b); doorvoeren via organisatie/ en de skills |
| FND-241 | laag | voorwaardelijke tegenspraak | Besluit 16 zegt "atlas.md ongewijzigd"; PRP-223 wijzigt atlas.md r.102, tenzij voor Atlas het alternatief (verdict onder docs/) wordt gekozen. | atlas.md r.102; PRP-206, PRP-223 | PRP-223 | open: advies bij OPEN-219 is het alternatief, zodat atlas.md ongewijzigd blijft |

## Nagelopen per proces (organisatieanalyse stap 4)

Punten: ontbrekende verantwoordelijkheid (OV), overlap (OL), onduidelijke bevoegdheid (OB), onnodige overdracht (OO), één agent (EA), automatisering (AU), menselijke beoordeling (MB).

| Proces | OV | OL | OB | OO | EA | AU | MB |
|---|---|---|---|---|---|---|---|
| PRC-21 bedrijfsproces | FND-221 | — | — | FND-213 | FND-200 | — | GOV-31, 32, 37, 38, 42 aanwezig |
| PRC-22 één taak | FND-215, FND-236, FND-239 | FND-204, FND-205, FND-223, FND-234 | FND-207, FND-209, FND-218, FND-219 | FND-225 | FND-200, FND-224 | gate-runner script | FND-220 |
| PRC-23 feature | FND-212 | FND-205 | FND-203, FND-209 | FND-225 | FND-224 | rebase en CI script | GOV-42; FND-217, FND-231 |
| PRC-24 herstelronde | — | — | FND-219 | — | — | teller script | GOV-37 |
| PRC-25 orkestratie | — | — | — | — | FND-200 | alles script | pauze en noodstop bij ROL-01 |
| PRC-26 backlog-bewaking | — | FND-213, FND-237 | FND-240 | FND-225 | — | metrics script | GOV-44; FND-238 |
| PRC-27 vragenstroom | FND-201, FND-233 | — | FND-202, FND-232 | — | — | — | GOV-45; OPEN-220 |
| PRC-28 UI-route | FND-221 | FND-211, FND-226 | FND-230 | — | — | UI-gates script | GOV-39; FND-230 |
| PRC-29 release | FND-221 | — | — | — | — | uitrol script (niet in de pilot) | GOV-43 |

PRC-22, 23, 24, 26 en 28 zijn vervangen (CHG-208); hun rijen hierboven zijn historisch.

## Bevindingen uit CHG-208 (versie 0.8)

Bron: [voorstel-chg-208.md](voorstel-chg-208.md) §11 (v0.4), besloten met B-200 (2026-12-14). Stand "besloten" = maatregel aangenomen, doorvoer volgens [doorvoerlijst.md](doorvoerlijst.md), deel CHG-208.

| ID | Ernst | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-242 | hoog | cloud keert ADR-005 om | G-10 vervalt; de toets aan het plan verliest het design-drift-rapport van Sentinel | ADR-005; 04 r.19-20 | PRP-237, PRP-234 | besloten (C1-C37); ADR-007 door Atlas |
| FND-243 | hoog | worktree botst met padhook | werken in de hoofdworktree en `.worktrees/` botst met V22, A5, padhook en integrity-check | 09 §3.1 | PRP-242, PRP-236 | besloten (C13) |
| FND-244 | hoog | statussen niet in CHG-081 | Tests, In Review, Klaar voor merge staan niet in ASM-126 (model 1.0) | voorstel-model-chg081.md | PRP-240 | besloten (C2, C3); CHG in organisatie/ |
| FND-245 | hoog | feature ongedefinieerd | feature tegenover epic, taak, subtaak | wens 5 | PRP-228 | besloten (C1: feature = epic) |
| FND-246 | hoog | afhankelijke taken en merge | afhankelijke taak bouwt op ongereviewde code van de voorganger | §4.2 voorstel | PRP-232, PRP-243, PRP-244 | besloten (C10: optie A, vijf regels) |
| FND-247 | midden | één map, één branch | geen gelijktijdige checkouts in de hoofdworktree | wens 2, 6, 7 | PRP-241 | besloten (C12) |
| FND-248 | midden | toewijzing zegt niets | alles staat op Carlo | wens 5 | PRP-228, PRP-240 | besloten (C5: label devloop) |
| FND-249 | midden | Atlas maakt geen items | wens 5 laat Atlas de slice in het backlog zetten | atlas.md r.43 | — | besloten (C7): via Loop 1, ongewijzigd |
| FND-250 | midden | P2 is inhoudelijk | hoofdsessie mag P2 niet beoordelen | besluit 21 | PRP-229, PRP-227 | besloten (C21) |
| FND-251 | midden | grenzen ontbreken | geen grens bij P0/P1 na 2 rondes, falende tests, poll | wens 7-10 | PRP-230 | besloten (C18, C22, C23) |
| FND-252 | midden | cloud niet in repo | definitie, formaat en rechten van de cloud-Sentinel onbekend | Grep agents/ | PRP-233 | besloten (F1 beantwoord 2026-12-14; ADR-007; CHG-209) |
| FND-253 | laag | pollen kost tokens | denkende subagent per 30 s | wens 9 | PRP-230 | besloten (C17) |
| FND-254 | midden | impeccable tegenstrijdig | task-brief stap 7 tegenover r.38 en stack-nextjs r.43 | task-brief r.29, r.38 | PRP-235 | besloten; doorvoer |
| FND-255 | laag | taakbestanden vervallen | A13 en "Taakbestanden verplaatsen" vervallen | task-brief stap 9 | PRP-231, PRP-235 | besloten |
| FND-256 | laag | m10 los van register | m10 vervangen | m10 | — | besloten |
| FND-257 | laag | besluitenlogboek per branch | docs/besluiten.md verschilt per branch | ADR-006 | — | opgelost: besluitenlogboek als Jira-commentaar `BES-<nr>` op het epic en in `.devloop/besluiten.md`, buiten git (B-203 C9, CHG-211) |
| FND-258 | midden | splitsen UI-taak | frontend eerst vraagt twee taken; planner splitst niet | task-brief stap 1 | PRP-239 | besloten (C33); CHG in organisatie/ |
| FND-259 | laag | Trace in Carlo's map | Trace checkt uit in de map waar Carlo werkt | wens 2, 7 | — | besloten (C12, ASM-230) |
| FND-260 | laag | Jira onder Carlo's naam | commentaar verschijnt als Carlo | OPEN-55 (1.0) | — | restrisico (ASM-220) |
| FND-261 | midden | Jira in subagent | MCP-tools in een subagent gedocumenteerd, niet getest; terugval REST-API of acli | Atlas 2026-12-14 | PRP-246 | open (OPEN-227, proef C9) |
| FND-262 | midden | Neo en Trace erven Jira | geen tools-veld: erven Jira-tools | Atlas | PRP-245 | besloten (C8) |
| FND-263 | midden | CI op taak-PR's | CI draait mogelijk alleen op PR's naar main | Atlas; sentinel-review r.128 | PRP-232 | besloten (C16, ASM-222) |
| FND-264 | midden | eigen PR goedkeuren | auteur kan eigen PR niet goedkeuren | Atlas; V8 | — | restrisico tot V8 geverifieerd (ASM-219) |
| FND-265 | laag | twee CLAUDE.md-versies | geneste CLAUDE.md in `.worktrees/` | Atlas | PRP-247 | open (proef C36) |
| FND-266 | midden | Jira-koppeling verouderd | v1-endpoint vervalt 2027-03-01 | Atlas | PRP-246 | open (proef C9) |
| FND-267 | laag | Trace en testpakketten | design-drift toetst ook testpakketten | design-drift r.42, r.45 | PRP-234 | besloten (ACT-32.4) |
| FND-268 | laag | plek Atlas-verdict | verdict bij de lokale rapporten, samenvatting in Jira | conformity-check r.34 | PRP-234 | besloten (C25) |
| FND-269 | midden | conformity-check stopt | skill stopt zonder design-drift-rapport | conformity-check r.3, 11, 16 | PRP-234 | besloten (C14) |
| FND-270 | midden | eenvoudscontrole weg | geen onafhankelijke eenvoudscontrole per taak | D22, D25 | PRP-238 | restrisico, bewust aanvaard (C27) |
| FND-271 | laag | skill over plugins heen | Trace laadt design-drift uit de sentinel-plugin | Atlas | PRP-234 | open (te testen bij doorvoer) |
| FND-272 | laag | tests vinden .worktrees | testrunners en globs nemen `.worktrees/` mee | Atlas | PRP-236 | open (proef C36) |
| FND-273 | midden | merge op uitgecheckte branch | update-ref op een uitgecheckte branch draait stil terug | Atlas | PRP-244 | besloten (ACT-32.8, 33.10, 34.10) |
| FND-274 | midden | Staging dubbel | "staging" is ook de uitrolomgeving | GOV-43 | PRP-240 | besloten (C3: Klaar voor merge) |

## Bevindingen uit CHG-209 (versie 0.9)

Bron: [voorstel-chg-209.md](voorstel-chg-209.md) v0.3 en ADR-007, besloten met B-201 (2026-12-14).

| ID | Ernst | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-275 | hoog | Sentinel-versie paginate | de draaiende versie gebruikt `o.paginate`; zonder S0 faalt mogelijk elke review | ADR-007 Open | PRP-248 (S0) | open: Carlo voert S0 door vóór de eerste run |
| FND-276 | midden | collaborator zonder merge-rechten | het account van de loop moet pushen en collaborator zijn, maar geen merge-rechten hebben; of GitHub dat scheidt, is niet nagelopen | ADR-008 Open; ASM-219 | — | open (OPEN-230, V8) |
| FND-277 | midden | goedkeuren tot S4 | tot S4 heeft de App Pull requests write en kan hij technisch goedkeuren; vr. 20 is dan niet technisch afgedwongen | ADR-007 besluit 7 | PRP-248 (S4) | restrisico tot S4 |
| FND-278 | laag | fout herkennen vóór S1/S2 | tot S1 en S2 draaien, herkent review-poll een fout alleen aan een commentaar van de bot dat begint met "Sentinel:" zonder marker | ADR-007 besluit 4 | PRP-248 (S1, S2) | restrisico tot S1/S2 |

**Eerdere bevindingen geraakt door CHG-208:** FND-236 (Sentinel kan geen rapport schrijven) vervalt voor de loop: AGT-29 valt buiten de loop. FND-239 (plek van `.devloop/` ten opzichte van de worktree) vervalt: alles in de hoofdworktree, `.devloop/` lokaal buiten git. FND-230 (eigen ontwerp zonder onafhankelijke toets) blijft als restrisico onder GOV-48.

## Bevindingen uit CHG-219 (versie 0.14)

Bron: [voorstel-chg-219.md](voorstel-chg-219.md) v1.0, besloten met B-210 (2026-12-21). FND-280 en FND-281 (CHG-216) volgen bij de doorvoer van CHG-216 in model 1.0. FND-279 is niet gebruikt.

| ID | Ernst | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-282 | midden | workflow-agents zonder definitie | preflight, gates, guard, basis, slice-pr, review-agents en ci hebben geen agentdefinitie, skills of disallowedTools | slice-build.js r.43-178 | PRP-249 | besloten (vraag 12, 13): AGT-35 registreren |
| FND-283 | hoog | alleen hoofdworktree | het script werkt alleen in de hoofdworktree; `.worktrees/SL-n` zou `onbekende_worktree` geven; `--log-dir` moet onder `<hoofd>/.devloop` | slice-build.js r.14, 21; gate-runner r.447, 488 | PRP-250 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (vraag 26); bouwen vóór parallel werk |
| FND-284 | hoog | geen geheugenbewaking | memory-check vervallen; vrij geheugen bij de start toont de pieken van lopende runs niet; OOM sluit de workflow af | register r.168; besluit 4 | PRP-251 | besloten (vraag 29-31); piek uit OPEN-240 |
| FND-285 | midden | delen tot 24 | het script stuurt `parts` tot 24 en telt anders dan Sentinel; review-poll accepteert 1..12 | slice-build.js r.154; review-poll r.231 | PRP-252, PRP-260 | **opgelost** (CHG-228); was: besloten (volgt uit ASM-255); sinds B-212 vraag 65: geen vaste grens, review-poll 1..12 en de cap 24 gaan weg bij de doorvoer |
| FND-286 | midden | grens 2000 regels | preflight blokkeert boven 2000 regels; CHG-218 zegt 10 taken hard, 4000 richtlijn | slice-build.js r.49 | — | **opgelost** (CHG-228); was: besloten (vraag 24, 25); sinds B-212 vraag 65: geen regelgrens, de schatting alleen ter informatie |
| FND-287 | hoog | hervatroute werkt niet | na WACHT_OP_CARLO geeft `resumeFromRunId` opgeslagen uitslagen terug; andere args laten alles opnieuw draaien en de preflight weigert de branch | slice-build.js r.94; README r.9 | PRP-253 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (vraag 21): vervolgmodus |
| FND-288 | laag | README en standaard-allowlist | README op "nooit gedraaid" en "één slice tegelijk"; standaard-allowlist naar het testproject | README r.3, 29; slice-build.js r.17 | PRP-252 | besloten |
| FND-289 | laag | twee kopieën | staging en `~/.claude/workflows/` zonder vaste vergelijking (nu byte-gelijk) | besluit 2 | PRP-252 | besloten |
| FND-290 | midden | limiet-poort binnen een run | de poort ziet de agents binnen een workflow waarschijnlijk niet | advies r.68 | — | open (OPEN-244) |
| FND-291 | midden | ontwerptrouw | AC-verificatie toetste geen ontwerp; proef: vier afwijkingen pas bij review en Carlo | proef-fase5.md r.142 | — | besloten (vraag 18) |
| FND-292 | midden | main bijwerken | geen stap om main in de slice-branch te mergen; na een approved review komt ander werk in het reviewbereik | toets Atlas 1f | — | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (vraag 33, 34): ACT-39.22, XS17 |
| FND-293 | laag | too_big als onvolledig | `too_big` valt onder REVIEW_ONVOLLEDIG met "alleen opnieuw aanvragen" | slice-build.js r.168-169 | PRP-252 | besloten |
| FND-294 | midden | zelfcontrole | gates, guard en AC-verificatie zijn werk van de workflow; onafhankelijk alleen CI en Sentinel; Trace schrijft en verifieert | advies §6 | — | restrisico (D22) |
| FND-295 | laag | C26 in teksten | rode tests vóór de bouw vervangt B-200 C26; ROL-28, CAP-83, ROL-21, AGT-23, simplicity-review, ORGANISATIE.md r.48/53 noemden C26 | register r.112, 116, 136, 206, 278 | — | ROL-28, CAP-83, ROL-21 bijgewerkt; opgelost door CHG-222 (AGT-23 en simplicity-review vervallen, B-216) |
| FND-296 | midden | reviews tegelijk | code- en securityreview tegelijk botst met ADR-007 r.56 tot de NAS v0.1.5 met CONCURRENCY=2 draait | slice-build.js r.163-166 | — | opgelost (B-211 vraag 64): per slice code, dan security; zie CHG-220 hieronder |
| FND-297 | laag | fix op P2/P3 | bij `changes` zonder P0/P1 fixt het script alle bevindingen | slice-build.js r.173 | PRP-252 | besloten (vraag 20) |
| FND-298 | midden | atlas.md zonder Loop 2-taak | atlas.md noemt alleen vervallen activiteiten; ACT-39.2 en 39.18 ontbreken | atlas.md; toets Atlas 2b | — | doorvoer met apart akkoord |
| FND-299 | hoog | zware npm-processen | Carlo (feit, 2026-12-21): meer dan 5 gelijktijdige npm-testinstanties gaven OOM. De gate-lock dekt alleen de gates; Neo en Trace starten zelf npm test of build | B-210 | PRP-254 (afgewezen) | open: vraag 37 nee (B-211), eerst zonder lock; meetpunt OPEN-240 |

## Bevindingen uit CHG-220 (versie 0.15)

Bron: [voorstel-chg-220.md](voorstel-chg-220.md) v1.0, besloten met B-211 (2026-12-21).

| ID | Ernst | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-300 | midden | sliceplan zonder epic | het sliceplan houdt niet bij welke slices bij een epic horen; "feature" en "epic-item" hebben al een andere betekenis | architect-vertical-slices; architect-implementation-plan r.201-207 | PRP-256 | besloten (vraag 41) |
| FND-301 | — | status liep uiteen | status in een bestand in `docs/` liep tussen worktrees uiteen (Carlo) | sessie | — | besloten: Jira (vraag 39, 42) |
| FND-302 | — | Jira-grens | logboeken zitten tegen de grens van wat in Jira kan (Carlo) | sessie | — | besloten: alleen korte regels (vraag 42) |
| FND-303 | — | reviewgrens niet te tellen | een grens over developers is niet te tellen | atlas-licht | — | opgelost: de loop telt niet; Sentinel 5 tegelijk (vraag 55, 63) |
| FND-304 | — | onderbouwing CHG-219 §7 | "4 jobs, 147 minuten" was onjuist; per slice één job tegelijk, langste 75 (10 delen) of 123 minuten (24) | Sentinel 5c59a46 (atlas-licht) | — | rechtgezet (vraag 60) |
| FND-305 | laag | reviews op één abonnement | alle Sentinel-reviews van alle developers draaien op Carlo's abonnement en NAS | ADR-007 r.80 | — | aanvaard en meten (vraag 59, 63) |
| FND-306 | midden | Done zonder trigger | de merger heeft niet per se een hoofdsessie | atlas-licht | — | besloten: Done bij het lezen van de stand (vraag 62) |

## Bevindingen uit CHG-220b (versie 0.17)

Bron: [voorstel-chg-220.md](voorstel-chg-220.md) v1.3 §10.2 (slice-build.js gelezen 2026-12-21; vergeleken met PRC-39 1.1; besloten in B-213, PRC-39 1.3).

| ID | Ernst | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-307 | hoog | reviews tegelijk in het script | het script vraagt code- en securityreview tegelijk aan; botst met vraag 64 en 68 (de workflow bewaakt de volgorde) | slice-build.js r.163-166 | PRP-258 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (vraag 64, 68); open: doorvoer |
| FND-308 | hoog | CI na de reviews, zonder fixronde | de CI wordt pas na beide reviews afgewacht; rood geeft FIX_OF_HERREVIEW en gaat via XS15 naar GOV-37; na een fix vervallen beide reviews (nieuwe head) | slice-build.js r.177-181; PRC-39 XS14, XS15 | PRP-258 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (B-213 vraag 70, 71); open: doorvoer |
| FND-309 | midden | hangende of flaky CI | schema groen, rood of geen: een hangende (30 min) of niet gestarte CI valt samen met rood of geen; geen herhaling bij een flaky check | slice-build.js r.39, r.177-178 | PRP-258 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (B-213 vraag 72, 82); open: doorvoer |
| FND-310 | midden | fouten van Sentinel gelijk behandeld | elke fout-marker (timeout, limit, refusal, restart, closed, invalid, internal) krijgt één nieuw verzoek; bij limit, refusal en closed helpt herhalen niet (invalid is een onbruikbaar modelresultaat of API-fout en is wel tijdelijk, toets Atlas); `incomplete` en een herstartbericht zonder marker hebben geen eigen route | slice-build.js r.161; ADR-007 S2 r.171 | PRP-259 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (B-213 vraag 73, 83, 84); open: doorvoer |
| FND-311 | midden | too_big zonder route | de prompt van de review-agent kent too_big niet; het script stopt met REVIEW_ONVOLLEDIG, terwijl XS13 een nieuw verzoek noemt | slice-build.js r.161, r.168-169; PRC-39 XS13 | PRP-259 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (B-213 vraag 74); open: doorvoer |
| FND-312 | midden | lang wachten op Sentinel | de workflow-agent wacht in de run tot 180 min na het eerste verzoek; een grote slice of een volle rij loopt daarop vast; de wachtende slice houdt een plek op de machine bezet (XS3) | review-poll; ASM-278; Carlo 2026-12-21 | PRP-257, PRP-260 | **deels opgelost** (CHG-228: wachten vanaf de startmarker en de rijgrens werken). Open: een run wacht zelf op Sentinel en houdt zijn plek bezet; de uitzondering van vraag 76 komt zo nooit voor; was: besloten (B-213 vraag 75, 76, 85, 87: wachten vanaf de startmarker, rijgrens 180 min, wachtende slice telt niet mee); open: doorvoer |
| FND-313 | laag | Jira na een mislukte run | zonder slice-PR is de status na de run niet bepaald (In Review vraagt een open slice-PR) | voorstel-chg-220.md §3.2 | — | besloten (B-213 vraag 77) |

## Bevindingen uit CHG-221 (versie 0.18)

Bron: [voorstel-chg-221.md](voorstel-chg-221.md) v1.0 §1 en §5 (B-215).

| ID | Ernst | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-314 | hoog | slice-loop kiest nooit Neo-diep | geen keuzemoment: slice-build start elk werkpakket en elke fixronde als `neo:neo`; een stop van Neo wordt `ok=false` en dus GEBLOKKEERD | slice-build.js r.35, r.102-109, r.151-153; voorstel-chg-221.md feit 3, 5 | PRP-262, PRP-263 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (B-215 vraag 91-94); open: doorvoer (skills, slice-build) |
| FND-315 | midden | geen meting per werkpakket | Sentinel-bevindingen hebben geen werkpakket; fixrondes zijn slicebreed; P0/P1 die een fixronde startten en vroege uitgangen geven geen meetgegevens terug | slice-build.js; voorstel-chg-221.md feit 11 | PRP-264 | **opgelost** (CHG-228: zit in slice-build, review-poll of Sentinel v0.1.6); was: besloten (B-215 vraag 95); open: doorvoer (slice-build) |

## Bevindingen uit CHG-222 (versie 0.19)

Bron: [voorstel-chg-222.md](voorstel-chg-222.md) v1.0 §1 en §5 (B-216).

| ID | Ernst | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-316 | midden | eenvoudscheck zonder uitvoerder | geen skill of werkmiddel start AGT-23; de eenvoudscheck van GOV-31 had in de praktijk geen uitvoerder | voorstel-chg-222.md feit 7 | PRP-266 | opgelost: AGT-10 in het model (B-216 vraag 97, 98); doorgevoerd in ontwerp-controle en slice-spec (d8c6123) en regie (8e3002c, CHG-224) |
| FND-317 | midden | Morpheus nog in de teksten | AGT-22 heeft geen taak in het geldende model, maar de Loop 1-teksten en atlas.md beschrijven hem nog; regie start hem | voorstel-chg-222.md feit 5 | PRP-265 | opgelost (B-216 vraag 96, 101): Morpheus uit de skills en atlas.md in 8e3002c, morpheus.md verwijderd in 4efd0e0 (CHG-224) |
| FND-318 | laag | ongebruikte agents en skills | ongebruikte agents en skills staan in elke sessie in de lijst en kunnen per vergissing gekozen worden | voorstel-chg-222.md feit 18 | PRP-268 | opgelost (B-216 vraag 99): neo-licht.md verwijderd in 3777b73, morpheus.md en simplicity-guard.md in 4efd0e0 (CHG-224, go B-218 vraag 139, 143, 144) |
| FND-319 | laag | behoud_skills botst met afschaffen | de regel behoud_skills voor AGT-20 botst met afschaffen; Neo-licht heeft geen eigen skills, er verdwijnt geen skill | voorstel-chg-222.md feit 14 | PRP-267 | besloten (B-216 vraag 96): de regel vervalt alleen voor AGT-20 |

## Bevindingen uit CHG-223 (versie 0.20)

Bron: [voorstel-chg-223.md](voorstel-chg-223.md) v1.1 §1 en §6 (B-217). Het voorstel geeft per bevinding een soort, geen ernst; daarom staat hier de kolom Soort. FND-320..323 zijn niet gebruikt (vervallen in CHG-222 v0.1).

| ID | Soort | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-324 | kosten | skills groot en dubbel in de lijst | 65 skills, 456,5 kB; beschrijvingen 19,2-20,1 kB (naar meetwijze) in elke sessie; de vijf gedeelde skills staan twee keer in de sessielijst | voorstel-chg-223.md feit 1, 4; §2 B | PRP-269, PRP-276 | besloten (B-217) |
| FND-325 | consistentie | ongeldige YAML in beschrijvingen | in de bron zijn 18 beschrijvingen (17 skills) ongeldige YAML | voorstel-chg-223.md feit 5 | PRP-269 | besloten (B-217) |
| FND-326 | dode verwijzing | regie verwijst naar verwijderd bestand | `regie` r.12 verwijst naar een verwijderd bestand en ACT-25.1 | voorstel-chg-223.md feit 16 | — | opgelost: regie r.12 naar ACT-25.1 en "Pause or limit" (ASM-309), doorgevoerd in 8e3002c (CHG-224); besloten in B-217 vraag 108 |
| FND-327 | consistentie | agentbestanden achter op skills | `trace.md`, `atlas.md` en `backlog-manager.md` lopen achter op `conformity-check` en `jira-taakstroom` | voorstel-chg-223.md feit 16 | — | opgelost voor atlas.md (8e3002c) en backlog-manager.md (4efd0e0) (CHG-224); het deel over trace.md is FND-331 |
| FND-328 | tegenspraak | verdict-normalization bewaren of niet | beschrijving en register "niet gebruikt", CHG-222 §2 E "bewaren" | voorstel-chg-223.md feit 12 | PRP-274 | besloten (B-217) |
| FND-329 | kosten | skill-router door niets geladen | skill-router wordt door niets geladen | voorstel-chg-223.md feit 13 | PRP-275 | besloten (B-217) |
| FND-330 | consistentie | regelnummers verschuiven door vertaling | regelnummerverwijzingen naar skills verschuiven door de vertaling | voorstel-chg-223.md feit 18 | — (ASM-304) | besloten (B-217): ASM-304 |

**Stand na CHG-224 (B-218):** FND-316, FND-317, FND-318, FND-326: besloten in CHG-224 (regie, morpheus.md, simplicity-guard.md, neo-licht.md: go gegeven); opgelost na de doorvoer van deel CHG-224. FND-327: voor `atlas.md` en `backlog-manager.md` go gegeven (B-218 vraag 136, 137), doorvoer in commit A en C; het deel over `trace.md` (achterstand op `conformity-check`) gaat naar FND-331.

## Bevindingen uit CHG-224 (versie 0.21)

Bron: [voorstel-chg-224.md](voorstel-chg-224.md) v1.0 §1 en §7 (B-218). Soort in plaats van ernst, zoals bij CHG-223.

| ID | Soort | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-331 | consistentie | oude taakbegrippen in Loop 2-teksten | taakbrief, taakbranch, hersteltaak, frontend eerst, `itemplan` en Jira-taakbegrippen staan nog in stack-dotnet, stack-nextjs, risk-triggers r.22-23, r.33, neo.md, neo-diep.md, trace.md (ook het deel van FND-327) en TERMS.md | voorstel-chg-224.md feit 14 | — | besloten (B-218 vraag 145): later, Loop 2-doorvoer of eigen voorstel |
| FND-332 | hiaat | plek van de Loop 1-documenten | waar Loop 1 schrijft en hoe de documenten van een doorloop op main komen, was niet vastgelegd | voorstel-chg-224.md feit 6 | PRP-280 | opgelost: doorgevoerd in 8e3002c en 03eb5ee (B-218 vraag 129) |
| FND-333 | weergave | eindontwerp wijkt af | spec-PR vóór de controle, zonder eenvoudscheck; versie 0.19 tegen register 0.20 | voorstel-chg-224.md feit 8 | PRP-283 | opgelost: eindontwerp 0.22 (B-218 vraag 132) |
| FND-334 | consistentie | toch bouwen en 4000 regels | "toch bouwen", 4000 regels en het signaal "laatste epic" in regie, backlog-regie, atlas.md en TERMS.md, na B-212 vraag 65 en B-213 vraag 80 | voorstel-chg-224.md feit 11 | PRP-279, PRP-286 | opgelost: 8e3002c en 4efd0e0 (B-218 vraag 128, 136) |
| FND-335 | consistentie | agentbestanden laden verwijderde skills | morpheus.md en simplicity-guard.md laden verwijderde skills; register en doorvoerlijst liepen achter | voorstel-chg-224.md feit 12 | PRP-286 | opgelost: beide bestanden verwijderd in 4efd0e0 (B-218 vraag 143, 144) |
| FND-336 | hiaat | jira-taakstroom kan niets maken | geen opdracht om een epic of slice-taak te maken | voorstel-chg-224.md feit 7 | PRP-279 | opgelost: Create in jira-taakstroom, 4efd0e0 (B-218 vraag 128); open punten OPEN-267, OPEN-268 |
| FND-337 | consistentie | takenstroom in Atlas-skills | plan per UC, parallel bouwen, §8-markering "feature", plan aanpassen tijdens de bouw, "per taak", status Tests, check op taken | voorstel-chg-224.md feit 20 | PRP-279 | opgelost in 8e3002c (B-218 vraag 128); OPEN-266 beantwoord door Atlas: de markering WP-<n> of feature/slice vervalt, scenario's houden S<n>, §8 niet naar Trace |
| FND-338 | tegenspraak | ADR-011 alleen de spec | ADR-011 besluit 2 (r.13, 42, 50): "eigen spec-PR met alleen de spec" | voorstel-chg-224.md feit 6 | PRP-280 | opgelost: ADR-011 besluit 2 aangevuld in 03eb5ee (commit A2); status van ADR-011 blijft "voorgesteld" tot Carlo hem verandert (B-218 vraag 129) |
| FND-339 | hiaat | vervolgrun op de oude basis | een vervolgrun na een nieuwe spec-PR leest oude spec, contract en plan | voorstel-chg-224.md feit 24 | PRP-288 | besloten (B-218 vraag 148): eigen voorstel, later |
| FND-340 | hiaat | revisie als commit-hash | de commit-hash bestaat niet in één run van Atlas; `is-ancestor` herkent een squash-merge niet | voorstel-chg-224.md feit 23 | PRP-289, PRP-292 | besloten (B-218 vraag 149, 152); inhoudshash doorgevoerd in 8e3002c; merge commits per klantrepo: instelling van Carlo |

## Bevindingen uit CHG-226 (versie 0.24)

Bron: [voorstel-chg-226.md](voorstel-chg-226.md) v1.0 §1 en §7 (B-221): de proef Loop 1 op asp-facturen (Jira-project FC). Soort in plaats van ernst, zoals bij CHG-223.

| ID | Soort | Naam | Bevinding (kort) | Bewijs | Voorstel | Stand |
|---|---|---|---|---|---|---|
| FND-341 | tegenspraak | koppeltype heet anders | `jira-taakstroom` noemt het koppeltype "wordt geblokkeerd door"; in FC heet het Blocks (id 10000) | voorstel-chg-226.md feit 1 | PRP-297 | besloten (B-221 vraag 159); doorvoer deel CHG-226 stap 2 |
| FND-342 | hiaat | statussleutels door elkaar | rolnamen en Jira-namen door elkaar in de projecttabel; de backlog-manager overschreef de tabel van FC; koppelen en een leeg id vullen op rolnaam faalt in een Nederlands project | voorstel-chg-226.md feit 2-5 | PRP-298 | besloten (B-221 vraag 160, 161); doorvoer stap 2, 3 en 8 |
| FND-343 | hiaat | letterlijk main | slice-build, de devloop-skills, `atlas.md` en `regie`/`backlog-regie` gebruiken letterlijk `main` of een onbepaalde `<basis>`; asp-facturen heeft `master`, de preflight stopt | voorstel-chg-226.md feit 6-8 | PRP-299 | besloten (B-221 vraag 162, 170); doorvoer stap 2-5 |
| FND-344 | hiaat | preflight negeert de allowlist | de preflight kiest in asp-facturen de prototype-scripts (verkeerde gates) en de vaste gitleaks-gate staat niet in `exact`, zodat de gate-proef stopt (afgeleid, niet gedraaid) | voorstel-chg-226.md feit 9-14 | PRP-300 | besloten (B-221 vraag 163, 164, 165); doorvoer stap 2, 5 en 7; OPEN-271 deels open |
| FND-345 | hiaat | sliceplan zonder epics | het sliceplan van asp-facturen heeft geen kolom epic; de proefsessie koos de vijf epics zelf | voorstel-chg-226.md feit 15, 16 | PRP-301 | besloten (B-221 vraag 167, 168); doorvoer stap 3 en 9 |
| FND-346 | hiaat | los werkitem zonder regel | geen regel voor een issue onder een epic dat geen slice-taak is (FC-35, inmiddels Gereed) | voorstel-chg-226.md feit 17, 18 | PRP-302 | besloten (B-221 vraag 169); doorvoer stap 2 |
| FND-347 | hiaat | slice-id is geen Jira-sleutel | slice-id's zonder getal (F2, 4a) passen niet op het sleutelpatroon van de werkmiddelen: een bouwrun op F2 start niet | voorstel-chg-226.md feit 19, 20 | PRP-303 | besloten (B-221 vraag 166); doorvoer stap 2 en 5 |

