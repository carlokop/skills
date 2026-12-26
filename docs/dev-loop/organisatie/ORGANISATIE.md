# Organisatie dev-loop (Loop 2)

**Status:** Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-225; evaluatie achteraf), versie 0.26 (CHG-228: stand bijgewerkt na de echte runs, eindontwerp 0.26). Daarvoor versie 0.25, door de hoofdsessie (AGT-08). **CHG-227 (B-222):** dev-loop sneller, zelfde grenzen; in gebruik sinds 2026-12-26 (doorvoerlijst, deel CHG-227). Daarvoor versie 0.24, door Socrates (AGT-02). **CHG-226 (B-221):** bevindingen van de proef Loop 1 op asp-facturen: koppeltype Blocks; status per vaste stap met de naam van Jira en het id, "niet koppelbaar" één keer per project aan Carlo; basisbranch uit de repo (geen vaste `main`); gates en geheimenscan uit de allowlist; epic per slice uit het sliceplan; losse taak buiten de loop; Jira-sleutel van de slice-taak als sleutel van de werkmiddelen. Doorvoer per stap (doorvoerlijst, deel CHG-226). Versie 0.23, CHG-225 (B-219): opdracht Inspect, projecttabel in twee delen, planbranch opruimen. Versie 0.22: **CHG-224 doorgevoerd:** commits 8e3002c, 03eb5ee, 3777b73, 4efd0e0, d1ab9df; plugins bijgewerkt; eindontwerp 0.22; model 1.0 CHG-087; OPEN-266 beantwoord (Atlas); open: rooktest, OPEN-255, OPEN-263, OPEN-267..269. Versie 0.21, CHG-224 (B-218): **doorvoer Loop 1** goedgekeurd: de Loop 1-skills krijgen de goedgekeurde werkwijze (per slice een spec die Carlo merget; elke ronde schrijft in een plan-werkmap en de spec-PR bevat alle documenten van de ronde; epic en slice-taken in Jira); Morpheus, Neo-licht en simplicity-guard gaan uit skills en agentbestanden; go gegeven op atlas.md, backlog-manager.md, neo.md, trace.md (wijzigen) en neo-licht.md, morpheus.md, simplicity-guard.md (verwijderen); neo-diep.md en sentinel.md blijven. Alleen het model is bijgewerkt; de doorvoer volgt per stap (doorvoerlijst, deel CHG-224). Open: OPEN-263 (skilllijstbudget) en OPEN-266 (S<n>-markering, Atlas). Later, eigen voorstel: vervolgrun na een nieuwe spec-PR, kleine tweede werkmap, oude taakbegrippen in Loop 2-teksten. Versie 0.20, CHG-223 (B-217): skills van atlas, socrates, sentinel, neo en devloop Engels en ingekort (doorgevoerd); verdict-normalization verwijderd; skill-router blijft tot de Loop 1-doorvoer; open voor later: OPEN-262 (overlap regie en requirements-analysis) en OPEN-263 (skilllijstbudget). Versie 0.19, CHG-222 (B-216): Neo-licht, Morpheus en simplicity-guard uit het model; de eenvoudscheck doet Atlas-licht (AGT-10). CHG-221 (B-215), versie 0.18: Atlas zet per werkpakket de aanpak `standaard` (Neo) of `oordeel` (Neo-diep); elke fixronde en het vangnet na een stop van Neo op Neo-diep; de modelgrens staat in de criteria van GOV-46; meting per werkpakket (OPEN-257). Skills en plugins zijn doorgevoerd: de Nederlandse inhoud van CHG-219..222 (commit d8c6123), daarna Engels met nieuwe versies (2089e9c, 756b5d7, 9243ba5, 6e04196). Nog niet aangepast (doorvoerlijst, delen CHG-219..222): de beschermde agentbestanden, de vervallen agentbestanden (`morpheus.md`, `neo-licht.md`, `simplicity-guard.md`), de Loop 1-skills (`regie`, `backlog-regie`, `risk-triggers`, `skill-router`, het Morpheus-blok in `architect-implementation-plan`), werkmiddelen en ADR's; het eindontwerp staat op 0.19. Daarvoor versie 0.17. Aanvulling CHG-220b (B-212, B-213):
- geen maximum aantal delen en geen regelgrens ("toch bouwen" vervalt);
- criteriacontrole in groepen met hoogstens 3 Trace-agents per machine;
- de volgorde code → security ligt in de workflow, Sentinel voert elke aanvraag los uit;
- per review een startmarker; wachten de verwachte duur + 15 min, rij hoogstens 180 min;
- CI vóór de reviews, met fixronde, herhaling en herstart;
- route per soort fout van Sentinel;
- Loop 1 in het eindontwerp.

Het eindontwerp 0.17 is goedgekeurd (2026-12-21, Carlo, B-214), ook voor de Loop 1-wijzigingen in model 1.0 (vraag 81) en het behoud van de skills van Neo (CHG-220e). Daarvoor Goedgekeurd (2026-12-21, Carlo), versie 0.15: wijziging CHG-220 (besluit B-211): **meerdere developers en planning via Jira**: projectprofiel solo of team; Jira altijd voor planning, toewijzing en status per slice (epic, één taak per slice); backlog-manager licht als enige schrijvende agent; een mens merget (Carlo of een developer), nooit een agent; Sentinel doet hoogstens 5 reviews tegelijk, per slice eerst code dan security; geen npm-lock (vraag 37 nee, eerst meten). Daarvoor CHG-219 (B-210): **slice-build**, één workflow per slice (PRC-39); PRC-30..38 vervallen; AC-verificatie op Sonnet medium. Eerdere wijzigingen: CHG-213 (B-205) tot CHG-208 (B-200), versie 0.7 (2026-12-10). Doorvoeren in agents, skills, plugins, ADR's en werkmiddelen alleen na een aparte go van Carlo. **Bron van waarheid:** [register.yaml](register.yaml). **Besluiten:** [open-vragen.md](open-vragen.md). **Doorvoeren:** [doorvoerlijst.md](doorvoerlijst.md). **Voorstellen:** [voorstel-chg-219.md](voorstel-chg-219.md) v1.0, [voorstel-chg-220.md](voorstel-chg-220.md) v1.3, [voorstel-chg-221.md](voorstel-chg-221.md) v1.0, [voorstel-chg-222.md](voorstel-chg-222.md) v1.0, [voorstel-chg-223.md](voorstel-chg-223.md) v1.1, [voorstel-chg-224.md](voorstel-chg-224.md) v1.0, [voorstel-chg-225.md](voorstel-chg-225.md) v1.0, [voorstel-chg-226.md](voorstel-chg-226.md) v1.0. **Proces:** [processen/PRC-39-slice-build.md](processen/PRC-39-slice-build.md) 1.4.
**Legenda:** D doel · PRC proces · ACT activiteit · XS beslispunt in PRC-39 · ROL rol · AGT agent · CAP capability · GOV goedkeuringsmoment · ASM aanname · OPEN open vraag · FND bevinding · PRP voorstel · CHG wijziging · B besluit · slice-run = één Workflow-run van slice-build voor één slice · vervolgrun = slice-run op de bestaande branch na een besluit · toegewezen mens = Carlo of een developer aan wie de slice-taak in Jira is toegewezen.
**Eindontwerp:** geldend [eindontwerp.html](eindontwerp.html), versie 0.17, Goedgekeurd (2026-12-21, Carlo, B-214): Loop 1, slice-build en planning via Jira (CHG-219, CHG-220, CHG-220b..e); bijgewerkt naar 0.19 als weergave van het register na CHG-221 en CHG-222, geen nieuw akkoord. Vorige versie 0.13 (Goedgekeurd 2026-12-15, artifact https://claude.ai/artifact/DTbDxxFURq8DK3CuzPKC8m) staat in git. Het nieuwe eindontwerp is nog niet gepubliceerd.
**Labels:** *feit* (met bron) · *besluit* (B-nummer of vraagnummer) · *aanname* (ASM) · *open* (OPEN) · *voorstel* (PRP).

## Plek en nummering
Dit model staat apart in `docs/dev-loop/organisatie/` (besluit 1). Eigen reeks met het oude nummer in `was`; besluit-ID's B-200 en hoger.

## Scope
Van een gemergde slice-spec en een toegewezen slice-taak in Jira tot de merge van de slice-PR door een mens en de release-handoff. Loop 1 (model 1.0) is één deelproces (ACT-21.1): per slice een spec, per epic een epic en per slice een Jira-taak (B-210 vraag 2, B-211 vraag 40, 52); de uitwerking volgt in een apart voorstel in model 1.0. In de pilot valt de release buiten de loop (besluit 24a).

## Huidige situatie (as-is)
- Slice-build is op één slice beproefd (SL-1 in carlokop/test-slice): 31 agentruns, 1 u 35 min, één slice-PR, beide reviews approved, CI groen, gemerged door Carlo; vier stops op de omgeving. *Feit (proef-fase5.md).*
- `slice-build.js` staat in staging en byte-gelijk in `~/.claude/workflows/`; regel `Workflow(slice-build)` staat in `~/.claude/settings.json`. Het script vraagt code- en securityreview nu nog tegelijk aan (r.163-166); dat wordt na elkaar (doorvoer). *Feit.*
- Sentinel v0.1.5 is gemerged in master; Carlo bevestigde op 2026-12-26 dat de NAS v0.1.5 of nieuwer draait met CONCURRENCY 5 (B-224). *Feit en besluit.*
- De limiet-poort (CHG-214) is geïnstalleerd; hij ziet een slice-run als één aanroep. *Feit; ASM-281.*

## Doelen

| ID | Naam | Gedekt door | Label |
|---|---|---|---|
| D20 | slices bouwen tot merge | PRC-21, 27, 39 | een mens merget, nooit een agent (B-211) |
| D21 | tijd van Carlo beschermen in de bouw | PRC-21, 27, 39 | touchpoints GOV-31, 32, 45, 37, 48, 42, 43; in een team deels bij developers |
| D22 | onafhankelijke controle | PRC-39 | CI en Sentinel onafhankelijk; vaste rode tests (FND-294) |
| D23 | voorraadgestuurd doorlopen | — | vervallen (B-210 vraag 9) |
| D24 | veilig en hervatbaar | PRC-25, 29, 39 | hervatten met run-id, vervolgrun na een besluit |
| D25 | eenvoud in plan, tests en code | PRC-21, 39 | ponytail; rode tests per criterium |
| D26 | release met go van Carlo | PRC-29 | in de pilot buiten de loop |

**Mate van automatisering:** één slice-run per start van de toegewezen mens; binnen de run automatisch tot een stop of "klaar". **Altijd bij een mens:** GOV-31, 32, 37, 42, 43, 45, 46, 47, 48 (solo Carlo; team per rol); nooit automatisch: een run starten zonder start, mergen, plan of design system wijzigen, releasen, dependency buiten budget, hoger model dan goedgekeurd.

## Processen
Zie [overzichten/proces-catalogus.md](overzichten/proces-catalogus.md). Geldend: PRC-21 (m01, gewijzigd), PRC-25 (m05, gewijzigd), PRC-27 ([processen/PRC-27](processen/PRC-27-vragenstroom.md) 0.9), PRC-29 (m09) en **PRC-39** ([processen/PRC-39](processen/PRC-39-slice-build.md) 1.4). Vervallen (CHG-219): PRC-30..36; PRC-37 en PRC-38 vóór de doorvoer. Eerder vervangen: PRC-22, 23, 24, 26, 28 (CHG-208).

## Rollen en agents

| Rol | Uitvoerder | Label |
|---|---|---|
| ROL-01 project owner / product owner | Carlo. Solo: alle akkoorden. Team: spec-PR (GOV-31), productvragen, scherm (GOV-48), planwijziging of stoppen (GOV-37), securityrisico (GOV-47), model boven grens (GOV-46), release-go (GOV-43); wijst slice-taken toe; mag mergen | B-210, B-211 |
| ROL-32 developer (nieuw, mens, alleen team) | bouwt een toegewezen slice, start zijn run, beantwoordt technische vragen en een eerste escalatie, mag mergen | B-211 |
| ROL-02 regie | AGT-08 hoofdsessie (van elke mens die bouwt): orkestreert PRC-39, toewijzingsregel, Jira via AGT-32, grenzen per machine | B-210, B-211 |
| ROL-03 business analist | AGT-02 Socrates | feit |
| ROL-04 systeemarchitect | AGT-03 Atlas: onafhankelijkheid van slices bij twijfel; "code terug" beslist hij zelf; in Loop 1 eigenaar van de spec en het sliceplan met epic per slice | B-210, B-211 |
| ROL-27 developer (agent) | AGT-30 Neo (werkpakketten met `standaard`); AGT-21 Neo-diep (werkpakketten met `oordeel`, elke fixronde, vangnet) | B-210, B-215 |
| ROL-28 tester | AGT-31 Trace: rode tests vóór de bouw, AC-verificatie (Sonnet medium) in groepen, hoogstens 3 tegelijk | B-210, B-212 |
| ROL-29 reviewer code en security | AGT-34 Sentinel cloud, hoogstens 5 reviews tegelijk | ADR-007, B-211 |
| ROL-22 PR-beheer | AGT-35 slice-pr; AGT-08 (spec-PR) | B-210 |
| ROL-30 branch-, review- en Jira-beheer | AGT-35 (preflight, basis, reviews, ci); AGT-32 licht (Jira) | B-210, B-211 |
| ROL-31 afzwakcontroleur | AGT-35 guard | B-210 |
| ROL-23 statusrapportage | AGT-08 (melding in de sessie); korte regel in Jira via AGT-32 | B-211 |
| ROL-21 eenvoudscontroleur | AGT-10 Atlas-licht, naast ROL-09: eenvoudscheck in de controle van de spec (ACT-21.2) | B-216 |
| ROL-09, ROL-24..26 | zoals in 0.14 | — |
| ROL-20 taakplanner | vervallen (CHG-222): Atlas doet het werk | B-216 |

**AGT-35 workflow-agent slice-build**: de agents uit het script zonder agentdefinitie (ASM-277). **AGT-32 backlog-manager** is terug in een lichte vorm: alleen Jira op slice-niveau; zijn agentbestand wordt herschreven (beschermd, apart akkoord). **AGT-33** blijft vervallen. **AGT-20 Neo-licht, AGT-22 Morpheus en AGT-23 simplicity-guard** zijn vervallen (CHG-222); hun bestanden blijven tot een go van Carlo per bestand.

Bevoegdheden in het kort: een mens merget (Carlo of een developer), nooit een agent, zonder harde eisen; alleen de product owner beslist over plan, design system, scherm, release en open securityrisico's. Geen rebase of force. Atlas beslist alleen "code terug naar het goedgekeurde ontwerp".

## Systemen
Claude Code (Workflow-tool; hoofdworktree blijft op main) · Jira (planning, toewijzing, status per slice; korte regels; geen logs) · git (per slice `slice/SL-n` en `.worktrees/SL-n-feature`) · GitHub en CI (spec-PR, slice-PR, cloud-Sentinel met CONCURRENCY 5) · `.devloop/` per machine (gate-logs, `besluiten.md`, `jira.json` per developer) · eigen server. Werkmiddelen: slice-build, limiet-poort, gate-runner, review-poll, worktree-lifecycle.

## Overdrachten

| Van | Naar | Wat | Waar |
|---|---|---|---|
| Loop 1 (AGT-08, AGT-02, AGT-03, AGT-32) | product owner, Jira | spec-PR, epic en slice-taken | ACT-21.1, ACT-21.3, GOV-31 |
| product owner of developer | Jira | toewijzing | ACT-39.24 |
| toegewezen mens | AGT-08 | start, antwoorden, scherm, merge | GOV-32, 45, 48, 42 |
| AGT-08 | AGT-32 | status op de grenzen van een run | ACT-39.23 |
| AGT-08 | slice-build (AGT-35, AGT-30, AGT-31) | args van de run of vervolgrun | ACT-39.4 |
| AGT-35 | GitHub, AGT-34 | push, slice-PR, codereview en daarna securityreview | ACT-39.13, 39.14 |
| slice-build | AGT-08 | uitkomst van de run | ACT-39.17 |
| AGT-08 | toegewezen mens of product owner | bundel vragen met advies | ACT-27.3, GOV-45 |

## Wat Carlo moet weten
- **Loop 1 is doorgevoerd (CHG-224).** Commits A 8e3002c, A2 03eb5ee, B 3777b73, C 4efd0e0, D d1ab9df; plugins bijgewerkt (atlas en socrates 0.4.0, neo 0.3.0, devloop 0.6.0, trace 0.2.0). Eindontwerp 0.22 (weergave, geen nieuw akkoord, B-218 vraag 132) en model 1.0 CHG-087 (B-218 vraag 134). Open: rooktest in een nieuwe sessie, OPEN-255 (v2-endpoint vóór 2027-03-01), OPEN-263 (skilllijstbudget). OPEN-267..270 (Jira bij een leeg project, issuetype bij Create, signaal "niets te doen", lokale planbranch) zijn beantwoord in CHG-225 (B-219). Instelling van Carlo: alleen merge commits per klantrepo (B-218 vraag 152); ADR-011 staat nog op "voorgesteld" tot jij hem verandert.
- **CHG-226 (B-221):** doorvoer stap 1 t/m 5 met go (2026-12-23): register 0.24, devloop 0.6.2, socrates 0.4.2, atlas 0.4.1 (`atlas.md` r.46), slice-build in staging. Daarna door jou: plugins en slice-build installeren (stap 6), de allowlist van asp-facturen (stap 7), de epics in het sliceplan (stap 9) en de eerste bouwrun op F2 (stap 10). Open: OPEN-271 (letterlijke melding van de proefsessie), ASM-324 (statusnamen per account), ASM-325 (origin/HEAD in de clone).
- **CHG-227 (B-222, B-223):** A t/m K zijn in gebruik sinds 2026-12-26. Nu door jou: een kleine eerste slice waar je bij bent, in een nieuwe sessie. Asp-facturen heeft nog een kopie van de oude versie (`.devloop/slice-build-run.js`); start daarom op naam. Niet getest: echte GitHub, CI, Sentinel en Jira.
- **Volgende stap:** de rooktest (voorstel-chg-224.md §5 punt 6) in een nieuwe sessie. Wat nog open staat in de delen CHG-222..219 (o.a. werkmiddelen, ADR's, Loop 2-teksten) volgt apart.
- **CHG-221 bij de doorvoer:** een bestaande spec zonder kolom Aanpak (zoals die van de proef) wordt na de doorvoer van slice-build geblokkeerd en krijgt de kolom via een nieuwe spec-PR; de extra kosten van Neo-diep zijn vooraf niet te schatten (OPEN-257 meet per werkpakket).
- **Vraag 65 bij de doorvoer:** "geen maximum aantal delen" geldt technisch pas als Sentinel zijn vaste grens van 24 delen en de startcontrole van 180 minuten kwijt is (vraag 87).
- **Vóór de eerste echte slice-run:** Sentinel v0.1.5 of nieuwer op de NAS is bevestigd (B-224).
- **CONCURRENCY:** zet Sentinel op 5; daarna is de eerste echte run met reviews de proef (OPEN-243).
- **Eerste echte slice-run = proef:** tijd, tokens, geheugenpiek, aantal gelijktijdige npm-processen (OPEN-240) en, bij de reviews, tokenverbruik, time-out en `incomplete` (OPEN-243). Daarna 2 slices tegelijk (OPEN-244), dan tot 3 per machine.
- **In te richten door jou:** Jira-statussen en koppeltype tussen epics (OPEN-253), ALLOWED_USERS en repo-rechten per developer (OPEN-252), merge-rechten op GitHub (OPEN-254).
- **Doorvoer:** skills en plugins doorgevoerd (d8c6123; Engels in 2089e9c, 756b5d7, 9243ba5, 6e04196; Loop 1 in 8e3002c, 03eb5ee, 3777b73, 4efd0e0, d1ab9df). `morpheus.md`, `neo-licht.md` en `simplicity-guard.md` zijn verwijderd; `atlas.md`, `backlog-manager.md`, `neo.md` en `trace.md` §0 aangepast. Nog niet: werkmiddelen, overige ADR's en Loop 2-teksten (delen CHG-219..222 en latere voorstellen, FND-331).
- **Restrisico's:** geen npm-lock (FND-299, eerst meten); zelfcontrole van de workflow is geen onafhankelijke controle (FND-294); hervatten na een OOM is niet bewezen (OPEN-247); de toewijzing in Jira is niet atomair (ASM-287); alle reviews draaien op jouw abonnement (FND-305); een zeer grote slice kost veel tokens en tijd en kan op de wachtgrens lopen (FND-312); het script start de reviews nu nog tegelijk en kent geen CI-fixronde (FND-307, FND-308).
