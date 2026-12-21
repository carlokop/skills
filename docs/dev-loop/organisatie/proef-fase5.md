# Draaiboek proef fase 5 (dev-loop CHG-214..218)

Status: concept · Datum: 2026-12-20 · Door: hoofdsessie
Bronnen: voorstel-chg-214.md §6 stap 1 en 1b, OPEN-232, OPEN-234 (punten 1-15, punt 18 uit 215 r.426), OPEN-237 (215 r.790), OPEN-238 (216 r.287), ASM-264/265 (215 §4), doorvoer-fase4.md §3 en §4 (O3, O10, O15), limiet-poort/SPEC.md (BP-punten).

## 1. Doel en slaagcriterium
Eén feature met 2 bouwers en 2 testers (N = M = 2) loopt van wens tot feature-PR. De proef slaagt als aan alles hieronder is voldaan:
- er komt nul keer een toestemmingsvraag;
- er komen nul onbedoelde weigeringen. Weigeringen van de limiet-poort en van de bedoelde weigerregels tellen niet mee;
- elk soort commando draait minstens één keer: TDD-tests, commit, mergeconflict ACT-33.12, push door AGT-32, installatie, gate-runner, taak-merge, worktree-lifecycle, één Trace;
- alle punten van §5 zijn getoetst (214-6.1).

Proef 1b (twee features tegelijk) volgt pas vóór PRC-35 aan gaat (214-6.1b).

## 2. Testproject
| Wat | Waarde |
|---|---|
| Repo | `carlokop/test`, privé, sha256 |
| Hoofdworktree | `/home/carlo/Development/test-devloop` |
| Basisbranch | `main`, eerste commit `d6460bc` (gepusht door Carlo) |
| Jira | project `TEST` (websitediewerkt) |
| Stack | Next.js 16.5.3 (App Router, `src/`), vitest 5 met jsdom; geen Playwright |
| Scripts | `lint`, `typecheck` (`next typegen && tsc --noEmit`), `test` (vitest run), `build`, `dev` |
| Genegeerd | `.devloop/` en `.worktrees/` staan in `.gitignore` (koude start stap 2) |
| Secret-scan | `gitleaks git --redact --no-banner .` (8.30.1, groen op de eerste commit) |

## 3. Voorbereiding door Carlo
1. De eerste commit pushen: `cd ~/Development/test-devloop && git push -u origin main`. De hoofdsessie mag niet naar `main` pushen.
2. ~~Sentinel~~: getest 2026-12-20 met PR #1 (`@ck-sentinel code review`): verdict approved, 1 deel, sha256-sha in de marker; PR gesloten zonder merge.
3. ~~Instellingen installeren~~: gedaan 2026-12-20 door de hoofdsessie (backup `instellingen-loop.json.bak-voor-fase5-*`).
4. ~~Allowlist~~: geschreven 2026-12-20 op verzoek van Carlo; `gate-runner valideer` OK.
5. Testdrempels: zonder `limiet-poort.json` gelden 80/92. Voor punt 7 van OPEN-234 schrijft de bouwsessie op Carlos teken `{"zacht_pct": 1, "hard_pct": 2}` en haalt het bestand daarna weg. De proefsessie mag `~/.config/devloop/**` zelf niet schrijven.
6. Starten in een nieuwe terminal, **niet in auto mode** (modus "accept edits" uit de instellingen): `cd ~/Development/test-devloop && claude --settings ~/.config/devloop/instellingen-proef.json`. Controleer met `/agents` dat `devloop:morpheus` er staat en `devloop:poll-subagent` niet.

## 4. Allowlist (ter goedkeuring)
```json
{
  "exact": ["gitleaks git --redact --no-banner ."],
  "secret_scan": "gitleaks git --redact --no-banner .",
  "gates_snel": ["lint=npm run lint", "typecheck=npm run typecheck", "suite=npm test", "build=npm run build"],
  "dev_server": "npm run dev",
  "omgeving": {"basis": 21000, "stap": 10, "aantal": 14,
               "variabelen": {"WORKTREE_ID": "{id}", "PORT": "{basis}"}}
}
```
- `gates_volledig` ontbreekt. De volledige set is dus gelijk aan de snelle set (216 §6.3 punt 5).
- `PORT` laat `next dev` per worktree een eigen poort kiezen. Dat is nodig voor punt 10 van §5.

## 5. Proefpunten
Elk punt krijgt een uitkomst (geslaagd, mislukt of niet getoetst) en bewijs: een regel uit de sessie, een bestand of een Jira-sleutel. Een mislukt punt wordt een herstelpunt in §7.

| # | Punt | Bron | Uitkomst |
|---|---|---|---|
| 1 | Loop 1 in de loopsessie: Socrates en Atlas, sliceplan, Morpheus maakt de items, plan-PR, merge door Carlo | 215 ASM-141/142 | |
| 2 | Morpheus laadt `socrates:vragen-en-akkoordrondes` uit een andere plugin | O10 | |
| 3 | Itemtekst komt ongewijzigd terug uit Jira: twee keer lezen geeft dezelfde vingerafdruk (`itemplan vergelijk --controleer`) | OPEN-237 | |
| 4 | Epic- en itemsjabloon gaan heen en terug via Jira | OPEN-238 | |
| 5 | Model van Morpheus (Sonnet, high): kwaliteit en duur van de items | ASM-264/265 | |
| 6 | Weigerregel `./docs/**` blokkeert de hoofdworktree, maar niet `.worktrees/plan-*/docs/**` | O3, P-10 | |
| 7 | Groottegrens: `taken_met_plan` wordt geteld, X12 werkt | CHG-218 | |
| 8 | Koude start: ignore-controle, `app_slug`, allowlist met `omgeving` | start-resume.md | |
| 9 | Elk soort commando één keer, zonder toestemmingsvraag (lijst in §1) | 214-6.1 | |
| 10 | Haalt Node een ontbrekend pakket stil uit de `node_modules` van de hoofdworktree? | 214-6.1 | |
| 11 | Mergeconflict ACT-33.12, opgelost door Neo in de taakworktree | 214-6.1 | |
| 12 | Voorgangerstest door Trace (ACT-32.2) en featuretests (ACT-34.3) | 216 §6 | |
| 13 | Review-poll zonder agent; Sentinel-review in delen | 214 vraag 51; ASM-255 | |
| 14 | SendMessage hervat Trace met context, ook na compactie, `autoContinue` en wachten in de zachte stand | OPEN-234 punt 18 | |
| 15-29 | De 15 punten van OPEN-234: `rate_limits`, versheid, weigering op Agent/SendMessage/Workflow, Subagent-hooks, zacht 1 van 2, compactie, harde stand met CronCreate, geen tweede bouwer, hookfout blokkeert, poorten van twee worktrees, koppeling key en `agent_id` (BP-11), klaar tijdens pauze, stop zonder SubagentStop, sessielock, verbruik van Sentinel | OPEN-234 1-15 | |
| 30 | `git switch` wordt niet gebruikt (dan gaat de regel eruit) | O15 | |
| 31 | Berichten blokkeren de sessie niet | 214-6.1 | |

**Meting** (214-6.1): geheugen en schijf per worktree, met een schatting voor N en M = 5. Verder de duur per stap en het aantal agents tegelijk.

## 6. Wens voor de proef
"Takenlijst: een taak toevoegen, afvinken en verwijderen, en filteren op open of klaar. De lijst wordt bewaard in localStorage."

Die wens is klein, maar geeft 3 tot 5 taken. Daarbij zit een afhankelijkheid (opslag vóór UI), een schermtaak en een gedeeld bestand (`page.tsx`). Dat gedeelde bestand geeft een kans op het mergeconflict van punt 11.

## 7. Logboek en herstel
| Datum | Punt | Bevinding | Herstel |
|---|---|---|---|
| 2026-12-20 | 1, 15-29 (sessielock) | Eerste Agent-aanroep van Loop 1 geweigerd: `SESSIELOCK reden=geen_lock`. `socrates:regie` en `backlog-regie` noemen ACT-25.1 (`limiet-poort.py sessie`) niet; alleen `dev-loop-orchestration` (`limit-resume.md`) doet dat bij Loop 2. De proefsessie nam de lock daarna zelf, op de gedocumenteerde manier. | Voorstel: `regie` begint in een loopsessie met ACT-25.1 en volgt bij codes van de limiet-poort de tabel van `limit-resume.md`. Doorgevoerd 2026-12-20 (Carlo: "bij vragen de aanbevolen"). |
| 2026-12-20 | 15-29 (harde stand, punt 7) | `LIMIET-HARD` op het echte zevendaagse venster (95% ≥ `hard_pct` 92), reset 2026-12-21 11:00. De poort weigerde zonder toestemmingsvraag; `stand` gaf venster en resetmoment. Geen testdrempels nodig geweest. Proef staat stil tot de reset. | Geen; wachten. |
| 2026-12-20 | 15-29 | Carlo kiest om ondanks het weekvenster door te gaan: `limiet-poort.json` = `{"zacht_pct": 99, "hard_pct": 100}` (door de bouwsessie). `stand` daarna `normaal`, `gegevens: vers`. Risico: het echte weeklimiet raakt op. | Na de proef het bestand weghalen (standaard 80/92). |
| 2026-12-20 | 1 (Loop 1, vraaglast) | Analysepakket PLAN-S01 v0.5: 32 vragen aan Carlo in 8 dialogen voor een wens van 5 regels, na 5 controlerondes van socrates-licht. Vragen waren in vorm goed (Het gaat om, advies, gevolg bij nee). | Uitzoeken: waarom 5 rondes (regie noemt hoogstens 2 toetsrondes tussen Socrates en Atlas; geldt er een grens voor de controle door de lichte variant?) en een maat voor het aantal vragen bij een kleine wens. |
| 2026-12-20 | 1, 6 (plan-werkmap) | Bij een nieuw project schreef Socrates de analyse in `.devloop/analyse/`, want de plan-werkmap bestaat pas bij de lus per slice (regie r.45). Daarna moest de hoofdsessie analyse en stand verplaatsen; haar Bash-opdracht (`mkdir`/`cp`/`mv` over meerdere paden) werd door de automatische controle geweigerd. `backlog-regie` zegt niet hoe het overzetten gaat. Weigering ≠ de regel `./docs/**`. | Proef: Carlo geeft toestemming om met Read en Write over te zetten. Na de proef: plan-werkmap ook bij een nieuw project vóór de analyse maken (ACT-02.66 eerst), zodat er niets te verplaatsen valt. |
| 2026-12-20 | 6 (padvorm, O3) | **Mislukt.** `Write(./docs/**)` weigert ook `.worktrees/plan-S01/docs/analyse/pages.md` ("directory that is denied"). De relatieve padvorm raakt elke `docs/` onder de cwd; dat geldt dan ook voor `./CLAUDE.md` e.d. in de plan-werkmap. | Proef: in de geïnstalleerde `instellingen-proef.json` de 12 regels omgezet naar absolute paden `//home/carlo/Development/test-devloop/...` (backup `.bak-voor-padregels-*`); staging ongewijzigd. Na de proef: generieke oplossing kiezen (instellingen per project, of de regel laten vallen en vertrouwen op de skillregel). |
| 2026-12-20 | 6 | **Geslaagd** na absolute padregels: Write in `.worktrees/plan-S01/docs/` zonder weigering. | - |
| 2026-12-20 | 15-29 (zacht, planning) | Morpheus-runs 3 en 4 geweigerd: `LIMIET-ZACHT reden=planningsagents lopend=3 planning=2`. Poort en regie zijn het eens (stil 5, bouw 2), maar er liep een derde agent zonder plankey (`lopend=3`, `planning=2`), dus `bouw_of_test` = waar (SPEC r.289). Sessie wachtte en startte opnieuw. | Uitzoeken welke agent zonder `PLAN-` in de beschrijving liep (backlog-manager?). Regel: elke Loop 1-aanroep, ook de backlog-manager, begint met `PLAN-<slice>` (regie r.122). |
| 2026-12-20 | 1, 9 (modus) | Commit en push van de planbranch (ACT-02.64, `cd .worktrees/plan-S01 && git add -A && git commit … && git push -u origin plan/S01-takenlijst`) geweigerd door de **auto mode**-controle; ook de eerdere Bash-kopie kwam daar vandaan. De proefsessie stond in auto mode, niet in `acceptEdits` uit de instellingen; de allow-regels staan alle drie commando's toe. Telt niet als fout in de regels. | Carlo zet de proefsessie op "accept edits" (shift+tab). Draaiboek §3 stap 6: auto mode uit. |
| 2026-12-20 | 3, 12 (itemplan) | Drie bevindingen van de sessie: (a) deel A, kolom case-type accepteert alleen `happy`, `grens`, `fout`; (b) AC-dekking matcht op taakcriterium-ID's, niet op de use-case-AC's; (c) scenariobron moet `UC-nn §8 Sn` zijn, het sliceplan nummert S1..S12 per slice. itemplan gaf uiteindelijk GROEN. | Na de proef: (b) is bedoeld (`--acs` matcht AC-id of `Bron`), uitleg in backlog-regie; (a) en (c) toetsen tegen SPEC en task-allocation. |
| 2026-12-20 | 1, 3 | **Loop 1 klaar.** Plan-PR carlokop/test#2 open (3557 planregels), epic TEST-5 met TEST-6..9, terugleescontrole GROEN na herstel. Bevindingen: (a) Jira zet `~` om in `\~`, vingerafdruk eerst rood (OPEN-237 deels: normalisatie nodig); (b) backlog-manager schreef de export van TEST-9 uit geheugen, niet uit Jira (hoofdsessie corrigeerde graaf.json); (c) `opruim` (ACT-02.67) wist ook de itemconcepten in `.devloop/plan-S01/` (bedoeld); (d) commits van de backlog-manager hebben trailer Haiku 5.5 (zijn eigen model, geen fout). | (a) normalisatie `\~` in itemplan `vergelijk`; (b) jira-taakstroom: export altijd uit een verse Jira-lees. |

### Nulmeting van de oude loop (2026-12-21, referentie voor de proef slice-build)

Bron: `.devloop/proef-log.md`, `git log` en de sessietranscripten van test-devloop. Slice S01 Takenlijst, 41 AC's, 4 taken met plan.

| Maat | Waarde |
|---|---|
| Loop 1 (analyse tot plan-PR #2) | 2026-12-20 ± 18:00 tot 21:12, ± 3 uur; 38 agentruns; 32 vragen aan Carlo in 8 dialogen; 5 controlerondes socrates-licht |
| Wachttijd op merge plan-PR | 21:12 tot 10:52 de volgende dag (nacht, limiet) |
| Loop 2 (koude start tot einde) | 10:54 tot 13:28 = 2 u 34 min; 76 agentruns |
| Totaal agentruns | 114 (38 + 76) |
| Tokens | uitvoer: agents 1,80 M (0,91 M Loop 1, 0,88 M Loop 2), hoofdsessie 0,37 M; samen 2,16 M. Cache-aanmaak 12,3 M, cache-lezen 237 M |
| Taken | 4 uit het plan (TEST-6..9) plus 4 hersteltaken (TEST-10..13) |
| PR's | taak-PR's #3, #4, #5, #6, #8 plus feature-PR #7; 7 codereviews en 2 securityreviews, alle approved |
| Reviewbevindingen die werk opleverden | PR #5: extra velden in Task (TEST-10); PR #6: 5 testnamen (TEST-11); securityreview: 5 lage punten, waarvan 1 (TEST-12) en daarna een inspringing (TEST-13) tot herstel leidden |
| Resultaat | 153 tests; lint, typecheck, build en secret-scan groen; `src` +1547 regels (waarvan 1215 in testbestanden) |
| Duur per taak | ± 25 tot 60 min van brief tot merge; de taken liepen deels parallel (N = 2) |

Wat de oude loop extra kostte en wat een slice-build moet verslaan of ook vinden:
- Een cosmetische P3 op een hersteltaak zette de hele featureafsluiting opnieuw in gang (gates, featuretest, Atlas, securityreview).
- Gevonden bij de review en niet eerder: ids boven 2^53 (gat in ADR-0003) en de hersteltaken TEST-11 en TEST-12. De SL-1-spec neemt die bewust niet over.
- Open voor Carlo na de proef: vijf handcontroles (Firefox, Safari desktop, Safari iPhone, schermlezer, browser sluiten).
- Open voor Loop 1: sectie "Dreigingen en aannames", `handleFilter` uit het model, `afterEach(cleanup)` in de conventies, meetmethode First Load JS.
- Draaiboekbevindingen (trailers, `gh pr edit`, `git -C`, haiku-trailer van AGT-32) staan in het proeflog.
- Geen enkele toestemmingsvraag; de enige weigeringen waren bedoeld (`git -C`) of kwamen van de auto mode in Loop 1.

Vergelijkingspunten voor stap 9: duur van brief tot merge-klare slice, agentruns, uitvoertokens, aantal reviewrondes, aantal bevindingen dat tot extra werk leidt, en of de ids boven 2^53 en de testhygiëne nu vóór de review zijn gevonden.

### Uitkomst slice-build SL-1 en vergelijking met de nulmeting (2026-12-21, stap 9)

Bron: journal en agenttranscripten van workflow `wf_4e4251f4-51d` (drie segmenten: eerste run, stops op de omgeving, hervatting na de sessielimiet), PR #7 van carlokop/test-slice. Dezelfde basis (46 bestanden, ontwerp, bouwcontract) en dezelfde slice (S01, 41 AC's).

| Maat | Oude loop (nulmeting) | slice-build |
|---|---|---|
| Looptijd | Loop 1 ± 3 u, Loop 2 2 u 34 min (plus nacht wachten op plan-PR) | 14:29 tot 16:04 = 1 u 35 min muurtijd, inclusief de pauze door de sessielimiet en de tijd voor de vier stops |
| Agentruns | 114 | 31 |
| Uitvoertokens agents | 1,80 M | 0,37 M |
| Vragen aan Carlo tijdens het werk | 32 in 8 dialogen | 0 tijdens de run; 11 gebundeld aan het eind |
| Taken, hersteltaken | 4 plus 4 | 0 taken, 0 hersteltaken, 0 fixrondes |
| PR's | 6 | 1 (slice-PR #7, 1285 regels, 4 delen) |
| Reviews | 7 codereviews, 2 securityreviews | 1 code- en 1 securityreview in delen; beide approved |
| Open na de review | 5 lage punten, waarvan 2 tot herstel leidden | 5 P2 en 6 P3, geen fix nodig volgens de run |
| Tests | 153 | 92 |
| Ids boven 2^53 | gevonden in de securityreview | gevonden in de codereview én de securityreview |

Wat de cijfers niet zeggen:
- De spec (SL-1) en het ontwerp stonden al; die tijd zit niet in de slice-build. De oude loop telt Loop 1 wel mee. Een eerlijke vergelijking van Loop 1 volgt pas met een slice vanaf nul.
- De tokens van de hoofdsessie (opdrachten, reparaties van de vier stops) zijn niet meegeteld; de 0,37 M zijn alleen agents. Het totaal van de oude loop was 2,16 M inclusief 0,37 M hoofdsessie.
- 31 agentruns zijn gemeten over alle drie de segmenten. Een deel daarvan (verificaties die voor niets liepen door infrastructuurstops) is verspild.
- 92 tegen 153 tests: de slice-build bouwde minder testcode. De P2 "saveTasks dan loadTasks niet getest" en de ontwerpafwijkingen (`Filter` tegenover `StatusFilter`, ontbrekend `TitleError`, `readonly Task[]`, andere constantnamen) laten zien dat het ontwerp minder strikt is gevolgd. De oude loop kreeg dat via taakbrieven en plantoetsen.
- De run was een proef met vier stops op de omgeving (zie het logboek hierboven en `slice-build/README.md`), alle vier opgelost. Een schone tweede run is nodig voor een zuivere meting van tijd en tokens.

Open vragen uit de run, voor Carlo: code aanpassen aan het ontwerp of het ontwerp aan de code (typenamen, `TaskApp`-leden, constanten, `readonly`); ids boven `MAX_SAFE_INTEGER` als onleesbaar (ADR-0003); een grootte-limiet op titels; een kort threat model voor localStorage; de handmatige controles NFR-001, 002, 003, 005 en 007.

### Afronding slice-build SL-1 (2026-12-21)

- Carlo besloot: de code volgt het ontwerp. Commit `ad6e000` hernoemt naar `StatusFilter`, `TitleError`, `TASKS_KEY` en `UNREADABLE_KEY_PREFIX`, zet de `TaskApp`-leden gelijk aan het klassediagram, houdt de `Storage` van de start vast en gebruikt `Task[]` in plaats van `readonly Task[]`. Tests ongewijzigd, 92 groen.
- Sentinel op `104c180..ad6e000`: code review approved (0 bevindingen, 1 info over `readonly Task[]`), security review approved (1 P3: id-gat). CI groen. Carlo mergede PR #7 van carlokop/test-slice.
- Beide reviews beoordelen alleen de laatste range; de rest van de slice is gereviewd op `104c180` (beide approved).
- Maatregelen in `slice-build.js` na de proef (`0bd24f4`, `1c6e131`): gate-proef vóór rood en bouw, AC-verificatie pas na groene gates en een schone guard, INFRA stopt direct (alleen een time-out krijgt één herhaling), een P0 of P1 gaat nooit door bij `approved`.
- Gemeten verspilling (uit de transcripten): 6 van de 7 Opus-AC-verificaties draaiden op dezelfde commit terwijl de gates INFRA gaven: 180k van 370k uitvoertokens (48,6%) en 25,3 M van 38,4 M cache-lezen (66,0%). Alle 7 gaven alleen PASS.

Open punten voor de modellering (Carlo besliste nog niet): ids boven `MAX_SAFE_INTEGER` (ADR-0003), grootte-limiet op titels, threat model voor localStorage, handmatige controles NFR-001, 002, 003, 005 en 007, `readonly Task[]` terug in het model, en een proef sonnet tegenover Opus voor de AC-verificatie. De besluiten uit `advies-ultracode-vs-parallelle-agents.md` §7 zijn nog niet genomen.
