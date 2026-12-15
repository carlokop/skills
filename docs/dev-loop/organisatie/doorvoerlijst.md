# Doorvoerlijst: aangenomen voorstellen dev-loop

**Status:** Goedgekeurd (2026-12-15, Carlo), versie 0.10: bijgewerkt met CHG-210 (B-202: rijen organisatie/, Skills en Eerdere rijen gelijkgetrokken met model 1.0; stap 6a en 7). Versie 0.9: deel CHG-208 onderaan (B-200), bijgewerkt met CHG-209 (B-201: stap 1 en 2 gedaan, stap 3 met V15, nieuwe stap 3a voor Sentinel). Versie 0.7 (2026-12-10): Afgeleid uit de besluiten van Carlo (ROL-01) op 2026-12-09 ([open-vragen.md](open-vragen.md)) en [voorstellen.md](voorstellen.md). Niets in deze lijst is doorgevoerd. Dit model wijzigt zelf niets buiten `docs/dev-loop/organisatie/`.
**Legenda:** PRP voorstel · FND bevinding · OPEN open vraag · GOV goedkeuringsmoment · B besluit in model 1.0. **Waar:** *WV pakket 1* = apart wijzigingsvoorstel op pakket 1 (met akkoord van Carlo); *pakket 2* = in pakket 2 (agentbestanden, skills, pilot); *organisatie/* = wijziging van model 1.0 via een CHG daar. **Beschermd** = wijzigen alleen na een apart akkoord van Carlo, nooit als onderdeel van een groter pakket.
**Eigenaars:** pakket 1 (`docs/dev-loop/` buiten deze map) = de maker van pakket 1 (de hoofdsessie); model 1.0 (`organisatie/`) = Carlo zelf, of Socrates op zijn verzoek via een CHG (Carlo handelt CHG-080 zelf af, vraag 38); skills in de plugin socrates = Socrates, doorgevoerd door de aanroeper; skills in de plugin atlas = Atlas, doorgevoerd door de aanroeper; nieuwe agents en skills = de aanroeper in pakket 2.

## Beschermde bestanden (apart akkoord van Carlo)

| Bestand | Wat | Voorstel | Eigenaar uitvoering | Waar | Open |
|---|---|---|---|---|---|
| agents/sentinel/agents/sentinel.md | `Write` erbij (r.6), alleen naar zijn eigen rapportbestand in de werkmap van de taak (vraag 34; voorgesteld pad afhankelijk van FND-239); r.3 ("antwoordt alleen aan de aanroeper") en r.24 ("antwoord alleen in je eindbericht") aanpassen; r.41 gelijk aan sentinel-review r.128 | PRP-223, PRP-224 | aanroeper, na apart akkoord | pakket 2 | voorstel aangenomen (vraag 34); padcontrole moet eerst bestaan (FND-236) |
| agents/sentinel/skills/sentinel-review/SKILL.md | r.9 ("rapport in je eindbericht") en r.137-138 ("Rapport (je eindbericht)"): rapport ook naar het pad van de aanroeper | PRP-223 | aanroeper, na apart akkoord (samen met sentinel.md) | pakket 2 | — |
| agents/atlas/agents/atlas.md | alleen bij de kleinste wijziging: regel bij Grenzen (r.102) voor `atlas-verdict.md` in `.devloop/`. Advies: alternatief (verdict onder `docs/`), dan geen wijziging (besluit 16, FND-241) | PRP-223 | aanroeper, na apart akkoord | pakket 2 | OPEN-219 |
| agents/neo/agents/neo.md, neo-licht.md, neo-diep.md | alleen bij de kleinste wijziging: elk een eigen opleverregel (neo.md r.55, neo-licht.md r.43-44, neo-diep.md r.40-41) voor `dev-report.md`. Advies: alternatief (via de opdracht), dan geen wijziging | PRP-223 | aanroeper, na apart akkoord | pakket 2 | OPEN-219 |
| agents/trace/agents/trace.md | kleinste wijziging: r.22 ("alleen testcode") aanvullen met het testrapport. Alternatief zonder wijziging: alleen via de opdracht (r.46), maar dan blijft r.22 strikt gelezen ermee in strijd. Advies: kleinste wijziging | PRP-223 | aanroeper, na apart akkoord | pakket 2 | OPEN-219 |
| organisatie/ (model 1.0) | ritme naar de runway-variant met alle rijen uit FND-238 (PRC-07, PRC-02, B-33, B-40..42, B-44 antw. 10, ASM-84, 85, 89, 93, 97, 98, 104, 105, 110, ACT-07.1-07.4 en G-07.1-07.4 met RACI (r.294-298, r.333-335, r.593-594), CAP-38, OPEN-31, 38, 40, 41, skillrij backlog-regie (r.488), communicatiemodel.md, ORGANISATIE.md r.48-49, r.54-56, r.179; ASM-95 blijft, vraag 35); backlogmappen met draft/ (ASM-100, 101, 102); de hoofdsessie verplaatst draft/ naar todo/, de taakbestanden en het epic-bestand (B-45 vraag 18, ASM-100, ASM-101; B-55 werkregel 1; vraag 32, 36a, 36b); vragen tijdens de voorbereiding via het vragenpakket (besluit 33; GOV-07, 11, 15 ongewijzigd, ASM-210); G-01 = GOV-18 met eenvoudscheck; CHG-080 vervalt (vraag 38) | PRP-225, PRP-226, PRP-208 | Carlo, of Socrates op zijn verzoek | organisatie/ | afgehandeld in model 1.0: CHG-081 (B-58) en CHG-082 (B-59; ritme vervallen, PRC-07 is de melding bij openen); runway-deel, draft/ en verplaatsen vervallen (C7, CHG-081); besluit 33 vervallen (CHG-210). Wat in de skills nog moet: tabel Skills |

## Pakket 1 (`docs/dev-loop/`)

| Voorstel | Bestanden en plekken | Eigenaar | Waar |
|---|---|---|---|
| FND-228 | GOEDKEURING-PROCES.md en 00-samenvatting.md: akkoord van Carlo (vraag 3) en versienummer vastleggen | maker pakket 1 | WV pakket 1 |
| PRP-201 | 00-samenvatting.md (roster); MATRICES.md (kolommen en RACI pr-manager, status-reporter); m02, m03 (lane pr-manager); m06 (lane status-reporter); 04 G-11 en §5; ADR-003; CONTROLE.md §3 | maker pakket 1 | WV pakket 1 |
| PRP-203 | 04 §1 G-06 en verdictregel (vertaling) | maker pakket 1 | WV pakket 1 |
| PRP-205 | m07 en bron (stap vóór T_pak); PROCES.md m07; 06 §5; 04 G-15; MATRICES.md | maker pakket 1 | WV pakket 1 |
| PRP-206 | PROCES.md r.82; MATRICES.md r.10; 04 G-08 | maker pakket 1 | WV pakket 1 |
| PRP-207 | m03 en bron (feature-test); PROCES.md m03; 04 §2 | maker pakket 1 | WV pakket 1 |
| PRP-208 | m01 (T_slices); 04 G-01; MATRICES.md RACI G-01 | maker pakket 1 | WV pakket 1 (samen met organisatie/) |
| PRP-209 | 04 §1 (GOV-46, GOV-47), §4 (inbox-typen); MATRICES.md RACI | maker pakket 1 | WV pakket 1 |
| PRP-210 | m03 en bron (lane T_rw); PROCES.md m03; ADR-003 | maker pakket 1 | WV pakket 1 |
| PRP-211 | 00-samenvatting.md (roster); MATRICES.md r.22, RACI G-09, G-13; GOEDKEURING-PROCES.md vraag 5, 6; pilotbeschrijving (09-pilot, pakket 2) | maker pakket 1 | WV pakket 1; pilot in pakket 2 |
| PRP-212 | m02 en bron (T_pr, T_dev); PROCES.md m02 en sequentiediagram; MATRICES.md matrix 1 | maker pakket 1 | WV pakket 1 |
| PRP-213 | 04 §1 r.28; G-04; MATRICES.md RACI | maker pakket 1 | WV pakket 1 |
| PRP-214 | 04 §4 (plek in `.devloop/`) | maker pakket 1 | WV pakket 1; detail pakket 2 |
| PRP-215 | m04 (T_fix); 04 §1, §3; 00-samenvatting.md (roster) | maker pakket 1 | WV pakket 1 |
| PRP-216 | m02, m03, m04, m08, m09 (.model.mjs, .bpmn, .svg); mermaid-preview.md | maker pakket 1 | WV pakket 1 |
| PRP-217 | 04 §4 (Feature Brief); m03 T_rdy | maker pakket 1 | WV pakket 1 |
| PRP-219 | m03 en bron (volgorde); PROCES.md m03; 04 G-10; CONTROLE.md §2 scenario d | maker pakket 1 | WV pakket 1 |
| PRP-220 | m02 en bron; PROCES.md m02; 04 §3; MATRICES.md matrix 1 | maker pakket 1 | WV pakket 1 |
| PRP-222 | 04 G-10 | maker pakket 1 | WV pakket 1 |
| PRP-223 | 04 §4 (wie schrijft), §5 (read-only behalve eigen rapportpad; tester ook `test-report.md`); MATRICES.md matrix 1 | maker pakket 1 | WV pakket 1, na het aparte akkoord op de definities |
| PRP-225 | loop1-wijzigingsvoorstel.md: status "gekozen variant"; rij "vragen in een doorloop" volgens besluit 33 (akkoorden blijven in de sessie); slice 1 start direct na het akkoord op het voorlopige sliceplan (vraag 35); de hoofdsessie verplaatst draft/ naar todo/ (vraag 36a) | maker pakket 1 | WV pakket 1 |
| PRP-226 | loop1-wijzigingsvoorstel.md r.24: het alternatief (hoofdsessie verplaatst de bestanden) gekozen; de aanbeveling "status in state.json" vervalt | maker pakket 1 | WV pakket 1 |
| FND-239 | 04 §4 en §5 r.80: plek van `.devloop/` ten opzichte van de worktree per feature, zodat geen agent buiten zijn worktree schrijft; ook de "werkmap van de taak" van vraag 34 | maker pakket 1 | pakket 2 (moet opgelost zijn vóór de pilot) |

## Skills

| Skill | Wat | Voorstel | Eigenaar | Waar |
|---|---|---|---|---|
| backlog-regie (plugin socrates) | volgens model 1.0 meta.openstaand_chg081 en openstaand_chg082: Jira-project, concept, in Jira zetten en controleren, afsluiten, grenzen; ritme eruit; melding bij openen met de nieuwe poging van een wachtende PRC-02-stap; aanleiding van PRC-02 volgens ASM-129; statussen en koppeltype van ASM-126 nalopen | model 1.0 CHG-081, CHG-082 (PRP-210, PRP-226 en het runway-deel van PRP-225 vervallen) | Socrates; aanroeper voert door | pakket 2 (organisatie/ is gedaan) |
| regie (plugin socrates) | status bestaat (B-59, CHG-082 r.131); alleen tekstwerk: r.10 ("het ritme doe je met backlog-regie") zonder ritme; r.44-47 en r.59 gelijktrekken met Jira; de regel over "doorloop" vervalt (B-59) | model 1.0 CHG-081 (meta.openstaand_chg081, register r.16), CHG-082 (B-59) | Socrates; aanroeper | pakket 2 |
| vragen-en-akkoordrondes (plugins socrates en atlas, twee kopieën) | vervalt: geen uitbreiding; besluit 33 vervallen (B-200 vraag C7, B-59, CHG-210) | PRP-225 (vervallen) | — | — |
| regelbestanden-en-kwaliteitslat (plugin atlas) | r.34: werkregel 1 van AGENTS.md volgens model 1.0 ASM-118 regel 1 (alleen ROL-01 of AGT-32 verandert de status van een taak in Jira na To Do); ook AGENTS.md van lopende klantprojecten | model 1.0 CHG-081, CHG-082 (PRP-226 vervallen) | Atlas; aanroeper | pakket 2, na organisatie/ |
| requirements-clarification (plugin socrates) | paginabrieven | PRP-205 | Socrates; aanroeper | pakket 2 |
| architect-implementation-plan (plugin atlas) | frontendpakket met mockdata en backendpakket per scherm met backendwerk, taken van circa 400 regels, toets en voorbeeld (model 1.0 meta.openstaand_chg082: r.150-159, r.171, r.196, r.199, r.200); de plandekking voor de bewaking vervalt (PRC-26, CHG-208) | model 1.0 CHG-082 (B-59) | Atlas; aanroeper | pakket 2 |
| ontwerp-controle (plugin atlas) | rij Implementatieplan: controle op de splitsing per scherm en de afhankelijkheid van het backendpakket (model 1.0 ASM-130) | model 1.0 CHG-082 (meta.openstaand_chg082) | Atlas; aanroeper | pakket 2, samen met architect-implementation-plan |
| skill-router (plugin neo) | koppelen aan `skills_required` | PRP-202 | aanroeper | pakket 2 |
| devloop-skills | 14 bestaan als concept in agents/devloop/skills (plugin devloop 0.1.0, geïnstalleerd): negen aanpassen in stap 8, vijf zonder inhoudelijke wijziging: drie bestaan, twee koppelen in stap 9 (register, CHG-210). Maken: jira-taakstroom en review-triage (stap 8); later design-brief, design-review, release-readiness | PRP-202, PRP-203, PRP-206, PRP-215, PRP-217 | aanroeper | pakket 2 |

## Nieuwe agents en werkmiddelen

| Wat | Voorstel | Eigenaar | Waar |
|---|---|---|---|
| task-planner, simplicity-guard (definities, modelkeuze als voorstel) | PRP-200 | aanroeper | pakket 2 |
| werkmiddelen (gate-runner, memory-check, worktree-lifecycle, state-and-event-log, admission-queue, pause-and-stop, rebase-push, rework-task, runway-metrics, notify, decision-inbox, ui-gates; deploy-pipeline later) | register `werkmiddelen` | aanroeper | pakket 2 |

## Niets door te voeren

PRP-204 en PRP-221 (afgewezen), PRP-218 (geen wijziging nodig).

## Deel CHG-208 (B-200, akkoord 2026-12-14)

**Grens:** niets hieronder is doorgevoerd. Agents, skills, plugins, ADR's en de `.bpmn`-bestanden in `03-proces/` veranderen pas na een **aparte go van Carlo**. Beschermde agents (Atlas, Sentinel, Neo, en Trace waar de definitie verandert) daarnaast elk met een apart akkoord. Bron: [voorstel-chg-208.md](voorstel-chg-208.md) v0.4, [processen/](processen/), register v0.8.

### Volgorde

| Stap | Wat | Voorstel | Eigenaar | Hangt af van |
|---|---|---|---|---|
| 0 | Aparte go van Carlo voor de doorvoer van CHG-208 | — | Carlo | — |
| 1 | **Gedaan (2026-12-14):** F1 beantwoord: zelfgehoste GitHub App in `/home/carlo/Development/docker/sentinel` (ADR-007) | OPEN-226 | Carlo | — |
| 2 | **Gedaan (2026-12-14):** ADR-007 (vervangt ADR-005) en ADR-008 (vervangt ADR-002 en ADR-003) geaccepteerd; model rechtgezet in CHG-209. `04-gates` bijgewerkt door Atlas (2026-12-14): G-10 vervallen, G-11 start bij "securityreview feature-PR geslaagd", "rebase schoon" vervallen | PRP-237, PRP-243 | Atlas, Carlo; `04-gates`: hoofdsessie | 0 |
| 3 | **Gedaan (2026-12-15):** CHG-082 goedgekeurd en doorgevoerd in model 1.0 (B-59; weekmoment, dagstart en inhaalcheck vervallen). Aparte CHG in `organisatie/` (model 1.0): Jira-statussen Tests, In Review, Klaar voor merge (ASM-126), labels (devloop, geblokkeerd, wacht-op-voorganger, review-geslaagd, review-bezig), ASM-100 (de loop zet statussen na To Do), splitsen van elk scherm in frontend met mockdata en backend in `architect-implementation-plan`, en V15 uit ADR-007: Atlas mikt in het plan op werkpakketten waarvan de taak-PR hoogstens circa 400 gewijzigde regels heeft (geen harde grens); Loop 1 verandert verder niet (C7) | PRP-239, PRP-240; ADR-007 V15 | Carlo, of Socrates op zijn verzoek | 0 |
| 3a | **Stand 2026-12-15:** repo vertaald naar het Engels (`e01b3af`), communicatie van Sentinel in het Engels toegestaan (ADR-007, aanvulling 2026-12-15); S0-S9 nog niet doorgevoerd. Sentinel (door Carlo, in `/home/carlo/Development/docker/sentinel`): S0 (bijwerken naar de GitHub-versie, eerst), S1 (marker met tellingen), S2 (fout- en skip-marker), S4 (uitkomst als PR-commentaar, Pull requests read), S5 (ontwerp uit de basis), S6 (vier skills gelijktrekken; **uitvoering door de hoofdsessie** volgens besluit Carlo 2026-12-15: de Engelse versie van elke gewijzigde reviewskill komt ook in `../docker/sentinel/config/skills`, niet gecommit, Carlo reviewt en commit), S7 (review in delen van 200-400 regels, max. 10 delen, override `parts=<n>`), S8 (notities en gaten, verdict `incomplete`), S9 (👀 weg bij een herstart); S3 vervalt. En OPEN-230 nalopen: `APP_SLUG` = `ck-sentinel`? Account van de loop in `ALLOWED_USERS` en collaborator? | PRP-248; FND-275..278; OPEN-230 | Carlo | 0; vóór stap 12 |
| 4 | Proef Jira-koppeling in een subagent (vijf punten: servernaam in de klantsessie, ToolSearch bij een vaste tools-lijst, Haiku, toestemmingsvragen bij een achtergrond-subagent, schrijven); uitkomst: koppeling of terugvalscript (REST-API v3 met ADF of v2, of `acli`; sleutel buiten de repo, gelezen door het script); let op het v1-endpoint dat op 2027-03-01 vervalt | PRP-246; OPEN-227; FND-261, FND-266 | hoofdsessie (proef), Carlo (go) | 0 |
| 5 | **Gedaan (2026-12-14):** feitencontrole van de rolbeschrijving (register ROL-20, 27, 28 en agents AGT-22, 30, 31; voorstel §8.1, §8.2) door Neo, Trace en task-planner; uitkomst en wat bij de doorvoer moet veranderen: `controle/2026-12-14-feitencontrole-agents.md` | `bpmn-conventies` | aanroeper start de agents | 0 |
| 6 | Inrichting door Carlo: Jira-project (statussen, labels, koppeling "herstel van"); toestemmingsregels voor push, PR en het reviewverzoek `@<APP_SLUG> <type> review` (main, merge en force blijven geweigerd); CI ook op PR's naar een featurebranch waar mogelijk (C16); V8 nalopen (agent-account zonder merge-rechten, branch protection; FND-264); rechten van de cloud-Sentinel (C20) | PRP-241; ASM-219, ASM-222 | Carlo | 1, 3 |
| 6a | **Goedgekeurd (2026-12-15, Carlo):** de workflow in het eindontwerp is goedgekeurd; FND-W1 (afgeleide agentstatus) en FND-W2 (afgeleide stromen PRC-21, 25, 27, 29) aanvaard volgens advies; FND-W3 en FND-W4 (verschillen tussen de registers) worden vóór stap 7 gelijkgetrokken in een klein voorstel CHG-210. **Gedaan (2026-12-15):** CHG-210 goedgekeurd (B-202) en doorgevoerd in register 0.10 en in model 1.0 (CHG-083, B-60); `eindontwerp.html` bijgewerkt (opnieuw publiceren door de hoofdsessie). `eindontwerp.html` als privé-artifact https://claude.ai/artifact/DTbDxxFURq8DK3CuzPKC8m. **Eindontwerp-artifact (wens van Carlo, 2026-12-14):** na het akkoord op alles (model 0.9, ADR-007/008 en de CHG voor model 1.0) en vóór stap 7-10 maakt Socrates met `bpmn-eindontwerp` een artifact-pagina met een klikbaar BPMN-model van de hele agent-workflow (PRC-30..36 en de raakvlakken met Loop 1). Per agent is te zien welke verantwoordelijkheid hij heeft (RACI) en welke taken (ACT) hij doet, met de skills erbij. Carlo beoordeelt de workflow daarop nog één keer; pas daarna start de doorvoer van agents en skills | `bpmn-eindontwerp`; register 0.9 | Socrates (maakt), hoofdsessie (publiceert), Carlo (beoordeelt) | 2, 3, 5 |
| 7 | Werkmiddelen: `taak-merge` (nieuw), `review-poll` (nieuw; volgens CHG-209: 5 min voor 👀 na het eerste verzoek, wachten tot 180 min, uitkomst eerst), `worktree-lifecycle` uitbreiden; vervallen: state-and-event-log, admission-queue, rebase-push, rework-task, runway-metrics; padhook, integrity-check, regels-opruimen niet activeren (de padhook stond aan in `~/.claude/settings.json`; op besluit van Carlo op 2026-12-15 weggehaald, B-202; de bestanden in `~/.config/devloop/` staan er nog) | PRP-244, PRP-230, PRP-236, PRP-242 | aanroeper (bouw), review, Carlo (akkoord) | 2 |
| 7b | **Werkregel skills (besluit Carlo, 2026-12-15):** elke skill die in stap 8 of later wordt geschreven of gewijzigd, wordt in dezelfde bewerking ingekort en naar het Engels vertaald, met dezelfde logica. Nederlands blijft: alles wat Carlo leest of beoordeelt (vragen, eindberichten, voorstellen, controlerapporten, registers, ADR's, plannen, paginabrieven, Jira-commentaar, PR-tekst) en in de skill de letterlijke sjablonen, vaste zinnen ("Het gaat om", "wacht op antwoorden"), Jira-statussen, labels en vaste termen (woordenlijst). Eén taalregel per agentdefinitie: output voor Carlo en elk bestand, Jira en GitHub in het Nederlands; berichten tussen agents mogen Engels. **Toets op functionele gelijkheid per skill:** (1) vóór de bewerking een lijst van alle regels, stappen, beslispunten en grenzen uit de oude skill; (2) bewerken; (3) een lichte controleur (socrates-licht of atlas-licht, niet de schrijver) legt oud en nieuw regel voor regel naast elkaar: gelijk, anders verwoord of weggevallen; elke weggevallen regel is een bevinding; (4) bij de grote skills (dev-loop-orchestration, architect-implementation-plan, vragen-en-akkoordrondes, sentinel-review) daarnaast een gedragstoets: dezelfde 3-5 scenario's met de oude en de nieuwe skill, uitkomsten vergeleken; (5) Carlo krijgt een Nederlandse samenvatting en het gelijkheidsrapport, niet de Engelse tekst. Bij een inhoudelijke wijziging (zoals de herschrijving van dev-loop-orchestration) toetst stap 3 tegen het model in plaats van tegen de oude skill | besluit Carlo 2026-12-15 | aanroeper (schrijft), lichte controleur (toetst), Carlo (akkoord) | 7 |
| 8 | Skills in de plugin devloop: dev-loop-orchestration (herschrijven), pr-lifecycle, verdict-normalization (formaat na stap 1), task-brief (Jira, A13 weg, Impeccable-tegenstrijdigheid FND-254), conformity-check (Trace-modus, route bij afwijking), status-report (geen STATUS.md), simplicity-review (alleen plan), testplan-economy (moment), stack-nextjs (frontend eerst); nieuw: jira-taakstroom, review-triage | PRP-228, 229, 231-235, 238 | aanroeper | 2, 3, 4, 7 |
| 9 | Agents: nieuw backlog-manager (AGT-32) en poll-subagent (AGT-33); task-planner (Jira-invoer, review-triage), simplicity-guard (alleen plan-modus); beschermd, elk met apart akkoord: Neo (`disallowedTools: mcp__*`, ponytail, taakbranch, niet pushen), Trace (`disallowedTools: mcp__*`, tests na de bouw, design-drift, conform vaststellen), Atlas (Loop 2-taken, geen code-review, verdict lokaal) | PRP-227, PRP-230, PRP-245, PRP-238 | aanroeper, Carlo (akkoord per beschermde agent) | 5, 8 |
| 10 | Ponytail installeren (github.com/DietrichGebert/ponytail), alleen de skill `ponytail`, koppelen aan Neo; de overige ponytail-skills alleen op verzoek | PRP-238; C28, C29 | Carlo (installatie), aanroeper | 0 |
| 11 | Documenten van pakket 1 bijwerken, zonder de `.bpmn` te wijzigen: `09-pilot-en-bediening.md` (V22, A5, A13), `BOUWPLAN.md` (B8b, padhook, §Stand), `03-proces/m10-backlogtaak-tot-merge.md` en `PROCES.md` (verwijzing: vervangen door `organisatie/processen/`), MATRICES.md | — | maker pakket 1 (hoofdsessie) | 2 |
| 12 | Eerste run met PRC-30..34 in stap-modus (één feature, hoofdworktree) | — | hoofdsessie, Carlo (start, GOV-32) | 1-10, 3a |
| 13 | Proef parallel werk in `.worktrees/` met nacontrole (C36); pas daarna PRC-35 | PRP-247; OPEN-229; FND-265, FND-272 | hoofdsessie (proef), Carlo (go) | 12 |
| 14 | Skills van de overige plugins inkorten en naar het Engels vertalen volgens de werkregel van stap 7b, met de gelijkheidstoets: socrates (19), atlas (22), sentinel (5, lokaal), neo (1). Per plugin een eigen klein voorstel en een apart akkoord (beschermde agents). Identieke kopieën (vragen-en-akkoordrondes, documenten-bijwerken, architectuurprofielen, kort, overdracht) samen, zodat ze gelijk blijven (B-47). Geschatte besparing samen met stap 8: ~45% van ~120.000 tokens | besluit Carlo 2026-12-15 | aanroeper, eigenaar per plugin, Carlo (akkoord per plugin) | 7b; na 12 |

### Eerdere rijen die door CHG-208 vervallen of veranderen

| Rij hierboven | Na CHG-208 |
|---|---|
| sentinel.md en sentinel-review (PRP-223, PRP-224) | vervalt voor de loop: AGT-29 is lokaal, buiten de loop |
| atlas.md, neo*.md, trace.md (PRP-223) | rapport lokaal buiten git, samenvatting in Jira (C25); de definitiewijzigingen gaan mee in stap 9 |
| organisatie/ (PRP-225, PRP-226, PRP-208) | PRP-226 vervalt (status in Jira, CHG-081); het runway-deel van PRP-225 vervalt (C7); de rest is afgehandeld in stap 3 (CHG-082, B-59: het ritme vervalt in model 1.0); besluit 33 vervalt (CHG-210) |
| PRP-201, PRP-210, PRP-216, PRP-219, PRP-220, PRP-222 | vervallen (vervangen door PRP-227, hersteltaken in Jira, PRC-30..36, ADR-007) |
| PRP-206 | vervangen door PRP-234 |
| FND-239 (plek `.devloop/`) | vervalt: `.devloop/` lokaal in de hoofdworktree, buiten git |
| backlog-regie: rework-taak, draft/, verplaatsen | vervalt; Jira via CHG-081 (model 1.0) |
| werkmiddelen state-and-event-log, admission-queue, rebase-push, rework-task, runway-metrics | vervallen (stap 7) |
