# Advies: hele slices met ultracode-workflows

Status: advies, geen besluit over het organisatiemodel. Datum: 2026-12-21.
Bron: workflow `devloop-ultracode-advies` (run wf_199f0e85-3ac, 8 agents, alleen lezen). De Sentinel-regelnummers zijn nagelezen; tijden en aantallen agentruns zijn schattingen.

## Vraag van Carlo

Een taak kost ~1,5 uur en een slice ~2 dagen. Kan het eenvoudiger en sneller met ultracode, met per slice één grote spec uit Loop 1 in plaats van taken in een backlog, een workflow die zijn eigen werk controleert, en Sentinel die grote PR's in meerdere code- en securityreviews beoordeelt? Eisen: checks en code- en securityreview vóór elke merge blijven. Jira hoeft geen bron van waarheid te zijn.

## Afgesproken volgorde (Carlo, 2026-12-21)

1. Proef fase 5 (oude werkwijze) afmaken tot "Klaar voor merge". Niet stoppen: hij is de nulmeting en toetst ook wat blijft (gate-runner, review-poll, Sentinel, rechten, worktrees).
2. Nulmeting vastleggen in proef-fase5.md §7: duur per stap, aantal agentruns, tokens.
3. Bevindingen van de oude werkwijze die waarschijnlijk vervallen niet meer herstellen (itemplan, Jira-export uit geheugen, `\~`-normalisatie, linktype "Antwoord").
4. Sentinel S-A (lock per type, CONCURRENCY=2) en S-C (`incomplete` bij time-out): klein en in beide werkwijzen nodig.
5. Proef met slice-spec en `slice-build`-workflow in test-devloop, op dezelfde slice vanaf dezelfde basis-sha. Spec met de hand; geen wijziging aan agents, skills of register.
6. Pas na een geslaagde proef de modellering, via Socrates als CHG: PRC-02 en PRC-30..38 samenvoegen tot één slice-proces, rollen- en skillmodel, eindontwerp-artifact. Daarna pas skills en agents aanpassen (akkoord per beschermd bestand).

Niet eerder modelleren: dat kost veel rondes en wordt dubbel werk als de proef de opzet verandert. De regel "eindontwerp vóór doorvoer" blijft gelden; de proef draait in een testproject.

## Beoogde aanpassingen

### Sentinel (`~/Development/docker/sentinel`)

| # | Aanpassing | Waar |
|---|---|---|
| S-A | Lock per (repo, pr, type), `CONCURRENCY=2`: code- en securityreview tegelijk | `src/queue/db.ts:81`, `src/server.ts:42` |
| S-C | Time-out geeft `incomplete` (gaps) in plaats van `changes` | `src/review/job.ts:243` |
| S-B | Delen parallel in een pool van 3-4, `maxParts` ~24, tijdcheck herberekenen | `src/review/job.ts:197-209`, `agents.ts` |
| S-D | `docs/slices` in `NORM_DIRS`; spec mee naar de integratiepass | `src/review/context.ts:28` |
| S-E | Range-skills alleen bij security | `src/review/job.ts` |

Werkmiddelen: review-poll accepteert `incomplete`; verdict-normalization schrijft naar de PR-beschrijving in plaats van naar Jira.

### Loop 1

- Blijft: Socrates (eisen, use cases met AC's), Atlas (ontwerp, sliceplan, contract), akkoorden van Carlo.
- Nieuw: één slice-spec `docs/slices/SL-n.md` (AC's met id, contract, testplan per AC, werkpakketten, hotspots, breaking changes, UI met paginabrief en Impeccable, aannames), via een Atlas-skill `slice-spec` met sjabloon.
- GOV-06 en GOV-18 worden één akkoord: Carlo merget de spec-PR (de spec moet op main staan, want Sentinel leest zijn norm van de base).
- Eén controleronde plus één herstel per document; alleen echte keuzes als vraag, de rest als aanname in de spec.
- Plan-werkmap vóór de analyse; JSON-modellen en HTML-ontwerppagina's alleen bij P3 of op verzoek.
- Vervalt: Morpheus-itemconcepten en de Atlas-toets daarop, itemplan, acs.json, vingerafdruk, backlog-manager voor Jira, jira-taakstroom, Jira-deel van backlog-regie, planbranch en plan-PR.

---

## Volledig advies van de beoordelaar

# Advies: hele slices bouwen met één ultracode-workflow

## Conclusie

Je richting klopt: één slice-spec per slice, één bouw-workflow, één slice-PR, Sentinel op delen, en jij merget. Het blijkt alleen dat de 2 dagen vooral uit Loop 1 en uit wachten komen, niet uit het bouwen. In de proef duurde Loop 1 ongeveer 3 uur, met circa 55 vragen en 16 controlerondes. Daarna lag de plan-PR een nacht open en zat de weeklimiet op 95-99%. Loop 2 deed 4 taken in ongeveer 70 minuten, en één taak kostte 15-25 minuten in plaats van 1,5 uur. Ultracode wint dus vooral omdat Jira, Morpheus, itemplan en de reviews en merges per taak verdwijnen. De limiet lost het niet op.

**Mijn keuze is ontwerp 2** (de workflow die zijn eigen werk controleert), aangevuld met onderdelen uit 1 en 3. Haalbaar: een slice in 2,5-4 uur, waarvan 20-40 minuten van jouw tijd.

## Je richting getoetst

- **Klopt:** Loop 1 blijft de bron van de AC's, er komt één spec zonder backlog, en de review gebeurt op één PR.
- **Ontbreekt 1: de spec moet vóór de bouw op main staan.** Sentinel leest zijn norm alleen van de basisbranch. Dat heb ik nagelezen: `NORM_DIRS = ["docs/adr"]` in `context.ts:28`. Staat de spec alleen in de slice-PR, dan bepaalt die PR zijn eigen norm. Je hebt dus een kleine spec-PR nodig, en die merge is meteen je akkoord.
- **Ontbreekt 2: zelfcontrole alleen is geen controle.** De onafhankelijkheid moet in de opbouw zitten:
  - Trace schrijft eerst rode tests vanuit de spec, voordat er code is.
  - Die tests liggen daarna vast.
  - CI op GitHub draait de gates opnieuw.
  - Cloud-Sentinel gebruikt een ander model.

  Een agent die "gates groen" meldt, is geen bewijs.
- **Riskant: Sentinel aanpassen is nodig, niet "wellicht".** Wat ik heb nagelezen:
  - De delen lopen na elkaar (`job.ts:198`, een for-await-lus).
  - De lock geldt per PR en niet per type (`db.ts:81`), en `CONCURRENCY` staat op 1. Code- en securityreview lopen daardoor na elkaar.
  - Het maximum is 12×400 = 4800 regels.
  - Een time-out komt binnen als "changes" (`job.ts:244`).
- **Riskant: grote PR's.** Hanteer een groottegrens per slice van ongeveer 2000 regels inclusief tests. Wat groter is, splitst Atlas al in Loop 1.

## Vergelijking

| | 1: golven parallel | **2: rode tests, één bouwlijn** | 3: sequentieel, simpel |
|---|---|---|---|
| Borging onafhankelijk van de bouwer | goed (CI, Trace) | **best: rode tests eerst, vaste tests, controle op afzwakken, CI** | goed |
| Doorlooptijd | 2,5-4 u | 2,5-4 u | 2,5-3,5 u |
| Eenvoud | middel (golven, merges) | goed, als de lokale Sentinel-voorfilter eruit gaat | best |
| Tokens en weeklimiet | hoogst (parallelle Opus-bouwers) | middel | laagst |
| Past bij wat er is | goed | goed | de schets gebruikt `sh()`, maar het script zelf heeft geen shell; alleen agents hebben Bash |
| Grootste risico | mergeconflicten | spec-fouten vangt geen enkele laag | te weinig onafhankelijkheid |

**Overgenomen uit de andere ontwerpen:**
- Uit 3: standaard na elkaar bouwen. Bij "incomplete" alleen de review opnieuw aanvragen en niet gaan fixen. Sentinel-aanpassingen S-A en S-C eerst.
- Uit 1: `gh pr checks` moet groen zijn, de preflight controleert de spec-sha op main, en het sliceplan krijgt een statuskolom als overzicht.

**Geschrapt uit 2:** de lokale Sentinel-voorfilter per deel. Die doet hetzelfde werk als cloud-Sentinel en kost ongeveer 20% tokens.

## Aanbevolen werkwijze per fase

1. **Spec (Loop 1).**
   - Atlas schrijft `docs/slices/SL-n.md` met deze secties: AC's met id, contract, testplan per AC, werkpakketten in volgorde, breaking changes, UI met paginabrief en Impeccable, en aannames.
   - atlas-licht controleert één ronde, daarna volgt één herstel en dan stopt het.
   - Alleen echte keuzes komen als vraag bij jou. De rest wordt een aanname in de spec.
2. **Akkoord.** Jij merget de spec-PR van één bestand. Dat vervangt GOV-06, GOV-18 en de plan-PR.
3. **Workflow `slice-build`** (alles in één run):
   - preflight;
   - Trace schrijft de rode tests;
   - Neo bouwt per werkpakket, met de vaste tests alleen-lezen en Impeccable bij UI;
   - parallel: gate-runner met de volledige set en gitleaks, een controle op afzwakken, een AC-verificateur (ONZEKER telt als FAIL) en bij UI een browsercheck;
   - hoogstens 2 fixrondes;
   - push, slice-PR, code- en securityreview, en `gh pr checks`.
4. **Merge.** Alleen als code en security allebei approved zijn op dezelfde head-sha en CI groen is. Jij merget.

## Wat vervalt

- **Skills:**
  - `jira-taakstroom`, het Jira-deel van `backlog-regie`, `task-allocation` en `task-brief` voor geplande taken;
  - `decision-log` als Jira-commentaar, de Jira-uitvoer van `verdict-normalization` en `review-triage` als aparte agent;
  - `dev-loop-orchestration`, want dat wordt het workflowscript.
- **Werkmiddelen en momenten:** `itemplan` (graaf, brief, vergelijk), de momenten M1..M5, de plan-werkmap en de planbranch.
- **Agentrollen:** de Jira-rol van de backlog-manager, Morpheus per werkpakket en de toets van de concepten door Atlas.
- **Werkwijze:**
  - review, merge en integratiegates per taak, en de projectbrede review-mutex (X15);
  - hersteltaken en voorgangerstests;
  - sessielock, VR/BES-tellers, en de limiet-poort per agentstart (er blijft één check bij de start);
  - JSON-modellen en HTML-pagina's per slice, behalve bij P3.
- **Blijft:** gate-runner, review-poll (`SL-1` past al op de key-regex `[A-Z][A-Z0-9]+-[0-9]+`), worktree-lifecycle en taak-merge, beide alleen bij parallelle lijnen, en `testplan-economy`, `conformity-check` en `verification-before-completion`.

## Schets van de workflow

```js
// .claude/workflows/slice-build.js  args:{slice:'SL-1'}
const spec=`docs/slices/${args.slice}.md`;
const pre=await agent(`Preflight: ${spec} op origin/main? branch slice/${args.slice}, installeer, gate-runner basis`,{model:'haiku',schema:PRE});
if(!pre.ok) return {status:'GEBLOKKEERD',pre};
const red=await agent(`Per AC een falende test uit ${spec}; lees geen productiecode`,{agentType:'trace:trace',schema:RED});
if(!pre.acs.every(a=>red.tests.some(t=>t.ac===a))||!red.ran_red) return {status:'GEBLOKKEERD',red};
for(const wp of pre.werkpakketten)
  await agent(`Bouw ${wp.id}; ${red.files} read-only; ${wp.ui?'Impeccable verplicht; ':''}gates_snel`,{agentType:'neo:neo',schema:BOUW});
for(let r=0;;r++){
  const res=await parallel([()=>agent('gate-runner volledig + gitleaks',{model:'haiku',schema:GATES}),
    ()=>agent(`Afzwakken: diff op ${red.files}, skip/ignore, drempels, pakketten`,{model:'haiku',schema:GUARD}),
    ()=>agent(`Per AC bewijs; ONZEKER=FAIL; ${spec}`,{agentType:'trace:trace',schema:AC})]);
  const open=fouten(res); if(!open.length) break;
  if(r===2) return {status:'GEBLOKKEERD',open};
  await agent(`Fix zonder testwijziging: ${JSON.stringify(open)}`,{agentType:'neo:neo',schema:BOUW});
}
const pr=await agent(`Push, gh pr create (AC-tabel, aannames, open P2/P3), code+security review parts=n, review-poll beide, gh pr checks`,{model:'sonnet',schema:REVIEW});
return {status:pr.code==='approved'&&pr.security==='approved'&&pr.ci==='groen'?'KLAAR_VOOR_CARLO':'FIX_OF_HERREVIEW',...pr};
```

## Eerlijke beperkingen van ultracode

- **Geen vragen midden in een run.** Een productvraag stopt de run. Na je antwoord gaat hij verder met `resumeFromRunId`. Slechte aannames in de spec kosten dus een herstart.
- **Kosten.** Ik schat 12-18 agentruns per slice, tegen 55-65 nu. Dat is niet gemeten. Parallelle Opus-bouwers breken de weeklimiet snel, dus houd Sonnet en Haiku aan waar dat kan en draai één slice tegelijk.
- **Onbewezen.** Nog niet getest:
  - of auto mode `git push` en `gh` in workflow-agents toestaat (in de proef werden die geweigerd);
  - of een verzonnen gate-uitslag wordt gevangen; alleen CI is hier hard.
- **Grote diff.** Je ziet één grote diff. Je overzicht moet dan uit de PR-beschrijving komen: de AC-matrix, de aannames en de verdicts.

## Migratiepad

1. **Proef op `carlokop/test`.**
   - Vat het goedgekeurde plan van TEST-5 (plan-PR #2) met de hand samen tot `docs/slices/SL-1.md`, en merge die als spec-PR.
   - Bouw dezelfde slice opnieuw met een handgeschreven `slice-build.js` op een nieuwe branch vanaf de basis-sha van TEST-5.
   - Meet de doorlooptijd, de tokens en de vondsten tegen Loop 2 (70 minuten) en tegen de reviews van TEST-5.
   - Sentinel hoeft hiervoor niet aangepast te worden: bij ongeveer 590 regels zijn het 2 delen.
2. Voeg een GitHub Actions-CI toe aan het testproject: lint, typecheck, test, build en gitleaks.
3. Sentinel, eerste ronde: lock per (repo, pr, type) met `CONCURRENCY=2`, en "incomplete" bij een time-out.
4. Sentinel, tweede ronde:
   - delen parallel in een pool van 3-4, met een nieuwe tijdformule en `maxParts` naar ongeveer 24;
   - `docs/slices` in `NORM_DIRS`;
   - range-skills alleen bij security.
5. Een Atlas-skill `slice-spec` met sjabloon. In `regie`: 1 controleronde plus 1 herstel, en alleen echte vragen.
6. Na een geslaagde proef een CHG via Socrates: één slice-proces, en de Jira-skills afvoeren in `register.yaml`.

---
Niet gecontroleerd: of de UI-check en Impeccable in een achtergrondrun zonder browserkoppeling werken, en de huidige stand van de TEST-5-branches.
Risico: tot stap 3 klaar is, geeft een time-out bij Sentinel "changes", en dan gaat de workflow onterecht fixen.

Gecontroleerde bestanden: `/home/carlo/Development/docker/sentinel/src/review/job.ts`, `/home/carlo/Development/docker/sentinel/src/queue/db.ts`, `/home/carlo/Development/docker/sentinel/src/server.ts`, `/home/carlo/Development/docker/sentinel/src/review/context.ts`, `/home/carlo/Development/skills/docs/dev-loop/werkmiddelen-staging/review-poll/review-poll.py`