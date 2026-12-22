# Voorstel CHG-219 – Slice-build: één workflow per slice in plaats van de taakstroom

Status: **Goedgekeurd (2026-12-21, Carlo)** op vraag 1-36 (vraag 17 afwijkend van het advies: Sonnet medium); vraag 37: nee (B-211, CHG-220) · Versie: 1.0 · Datum: 2026-12-21 · Door: Socrates (AGT-02) · Verwerkt in `register.yaml` 0.14 (B-210); bijgewerkt door CHG-220 in 0.15 (B-211) en CHG-220b in 0.17 (B-212, B-213). Eindontwerp goedgekeurd (2026-12-21, Carlo, B-214): eindontwerp.html 0.17

**Akkoord.** Het akkoord op vraag 1-36 is samen het akkoord op dit voorstel. Buiten het akkoord: vraag 37 (lock rond zware npm-processen), later met nee beantwoord (B-211, CHG-220): geen lock, meten in OPEN-240; de markering [v37] hieronder is historie. Open voorwaarde vóór de eerste echte slice-run: OPEN-242 (draaiende Sentinel-versie op de NAS, Carlo bevestigt); OPEN-243 is met CHG-220 de proef voor CONCURRENCY 5. Verder open: OPEN-240 (eerste echte slice), OPEN-244 (proef met 2 slices), OPEN-247 (hervatten na OOM of crash).

| | |
| --- | --- |
| Rust op | `register.yaml` 0.13 (Goedgekeurd 2026-12-15, B-205); `processen/PRC-25` (register), `PRC-27` 0.7, `PRC-30` 1.2, `PRC-31` 1.2, `PRC-32` 1.3, `PRC-33` 1.2, `PRC-34` 1.3, `PRC-35` 1.1, `PRC-36` 1.2, `PRC-37` 0.10, `PRC-38` 0.9; voorstellen CHG-214 v0.11, CHG-215 v0.9, CHG-216 v0.3, CHG-217 v0.1, CHG-218 v1.0 (alle Goedgekeurd, nog niet in het register; instructies doorgevoerd in fase 4, `doorvoer-fase4.md`); ADR-007, ADR-008 |
| Invoer | `advies-ultracode-vs-parallelle-agents.md` §7 (met de regels "Stand"); `advies-ultracode-slices.md`; `proef-fase5.md`; `werkmiddelen-staging/slice-build/` (`slice-build.js`, `README.md`, `test-slice-build.mjs`); `proef-slice/SL-1.md` v0.2 |
| Gecontroleerd | Kopieën van `slice-build.js` in staging en `~/.claude/workflows/` byte-gelijk (sha256 `25f275caa786…`, atlas-licht); regel `Workflow(slice-build)` in `~/.claude/settings.json` r.18; `~/.config/devloop/bin/gate-runner.py` r.424-453, 488; `review-poll.py` r.188-189, 231; `worktree-lifecycle.py` (maak-feature, opruim; atlas-licht); Sentinel: PR #7 "S-A + S-C (incomplete)" van `carlokop/sentinel-code-reviewer` gemerged in master op 2026-12-21 12:41 UTC (merge `bb549d5`, tag v0.1.5; atlas-licht) |
| Verwerkt | 0.2: controle socrates-licht en toets Atlas. 0.3: nacontrole socrates-licht op 0.2 en feitencontrole atlas-licht (2026-12-21, via de hoofdsessie) |
| Wijzigt | Verwerkt in register 0.14, PRC-39 1.0, PRC-27 0.8, de overzichten en eindontwerp-voorstel-chg-219.html (2026-12-21, B-210). Agents, skills, plugins, werkmiddelen en ADR's blijven ongewijzigd tot de doorvoer (doorvoerlijst, deel CHG-219) |
| Controle | [controle/2026-12-21-voorstel-chg-219.md](controle/2026-12-21-voorstel-chg-219.md) |

**Legenda.**
- **Codes:** CHG wijziging · B-2xx besluit in het register · PRC proces · ACT stap · XS beslispunt in PRC-39 · X, XP, XO beslispunt in PRC-30..38 · GOV akkoordmoment van Carlo · ROL rol · AGT agent · CAP capability · D doel · ASM aanname · OPEN open vraag · FND bevinding · PRP voorstel · r. regelnummer.
- **"besluit n"** = punt n van `advies-ultracode-vs-parallelle-agents.md` §7. Genomen door Carlo (2026-12-21): besluit 1, 2, 3, 4, 5 en 8. Besluit 6 en 7 zijn uitgevoerd, maar niet als besluit vastgelegd (regels "Stand").
- **Wie:** ROL-01 Carlo · ROL-02 regie · AGT-03 Atlas · AGT-08 hoofdsessie · AGT-22 Morpheus (was task-planner, CHG-215) · AGT-30 Neo · AGT-31 Trace · AGT-32 backlog-manager · AGT-34 Sentinel cloud · AGT-35 workflow-agent slice-build (nieuw, §4).
- **Soort uitspraak** (kolom S): **F** feit (met bron) · **A** aanname · **O** open vraag · **V** voorstel · **Bn** besluit n van Carlo.
- **Slice-run** = één Workflow-run van `slice-build` voor één slice. **Spec** = `docs/slices/SL-n.md`. **Spec-PR** = PR met alleen de spec. **Slice-PR** = PR met de code van de slice naar main. **Slice-werkmap** = `.worktrees/SL-n-feature` (soort "-feature" van worktree-lifecycle).
- **Statussen van de run** (slice-build.js r.51-186): `GEBLOKKEERD`, `WACHT_OP_CARLO`, `REVIEW_ONVOLLEDIG`, `FIX_OF_HERREVIEW`, `KLAAR_VOOR_CARLO`.
- **Vervolgrun** = een slice-run in vervolgmodus: op de bestaande slice-branch, eerst de preflight, daarna vanaf het startpunt rood, bouw, controle, basis of review, met de antwoorden van Carlo in de args (PRP-253).
- **[vN]** = rij hangt af van vraag N in §13.

## 1. Aanleiding

| # | Uitspraak | S | Bron |
| --- | --- | --- | --- |
| 1 | Oude loop, slice S01: 114 agentruns, Loop 2 in 2 u 34 min, 32 vragen in 8 dialogen in Loop 1, 6 PR's, 4 taken plus 4 hersteltaken | F | proef-fase5.md r.98-109 |
| 2 | Slice-build op dezelfde slice (SL-1): 31 agentruns, 1 u 35 min muurtijd, 0,37 M uitvoertokens (agents), 1 slice-PR in 4 delen, beide reviews approved, CI groen, gemerged door Carlo | F | proef-fase5.md r.125-136, r.150 |
| 3 | De run had vier stops op de omgeving; een schone tweede run ontbreekt | F | proef-fase5.md r.143 |
| 4 | Ontwerp minder strikt gevolgd (vier afwijkingen); Carlo besloot "de code volgt het ontwerp"; de hoofdsessie liet dat buiten de run herstellen (commit `ad6e000`), daarna review op `104c180..ad6e000` | F | proef-fase5.md r.142, r.149-151 |
| 5 | Na de proef aangepast in het script: gate-proef vóór rood en bouw, AC-verificatie pas na groene gates en schone guard, INFRA stopt direct (commit `0bd24f4`, na de go van Carlo "ja voer de drie maatregelen door"); een P0 of P1 gaat nooit door, ook niet bij `approved` (commit `1c6e131`, na de go "ja voer de P1-regel door") | F | slice-build.js r.65-73, 112-117, 131-135, 170-172; gesprek 2026-12-21 via de hoofdsessie |
| 6 | Besluit 1, 2, 3, 4, 5 en 8 zijn genomen; besluit 6 en 7 zijn uitgevoerd, niet als besluit vastgelegd | F | advies §7 |

## 2. Besluiten, feiten en voorstellen waarop het model rust

| Bron | Inhoud (kern) | Gevolg in dit voorstel | S |
| --- | --- | --- | --- |
| besluit 1 | Ultracode uit; slice-build als eigen Workflow-run | GOV-32 heet "slice-build starten". **Niet besloten:** dat elke run alleen op verzoek van Carlo start en de hoofdsessie nooit zelf de volgende slice start (D23 vervalt): vraag 9 | B1; V |
| besluit 2 | Toestemming `Workflow(slice-build)`; script ook in `~/.claude/workflows/`, na een wijziging opnieuw kopiëren | werkmiddel slice-build met twee kopieën (§8) | B2 |
| besluit 3 | Loop 1 blijft bij hoofdsessie en gewone agents, met de akkoorden GOV-10, GOV-17, GOV-06, GOV-18 | Loop 1 blijft in werkwijze. **Niet besloten:** de spec als enige uitvoer per slice en de merge van de spec-PR als akkoord: vraag 2 en 3 | B3; V |
| besluit 4 | Limiet-poort blijft; aantalgrenzen pas wijzigen na een proef (met N en M gelijk aan 3 en een vaste geheugengrens); "ja, met een maximum aantal"; geheugenbewaking belangrijk, OOM sluit de workflow af; schijf geen beperking tot hij vol raakt | §7; de vertaling naar hoogstens 3 slices is een aanname (ASM-278, vraag 27); geheugen vraag 29-31 | B4; A |
| besluit 5 | Eén slice-PR per slice; parallel blijft; eerst meerdere onafhankelijke slices tegelijk (eigen worktree en slice-PR) met een maximum en geheugenbewaking; parallelle taken binnen een slice pas als de bouwstap de bottleneck blijkt; eerste test: twee slices tegelijk; plan-PR, taakbrieven en hersteltaken vervallen. Gevolg bij nee noemde: PRC-35 en PRC-37 blijven | PRC-39; PRC-35 en PRC-37 vervallen. **Niet besloten:** het vervallen van PRC-30..34, PRC-36, PRC-38, GOV-38, GOV-49 en de nieuwe doelen: vraag 6, 7, 8, 22. Volgorde ten opzichte van besluit 8: vraag 28 | B5; V |
| besluit 8 | Eerst proef afmaken, dan modelleren; de schone tweede run draait als eerste echte slice | OPEN-240; vraag 28 (eerst alleen, dan twee tegelijk) | B8 |
| besluit 6 (uitgevoerd) en de P1-regel | Feit uit het script, na de go van Carlo (§1 rij 5): gates eerst, INFRA stopt direct, AC-verificatie pas na groene gates (`0bd24f4`); P0/P1 gaat nooit door, ook niet bij `approved` (`1c6e131`). Niet als besluit vastgelegd | XS6, XS9, XS10, XS13: vraag 15 en 16 | F; V |
| besluit 7 (uitgevoerd) | Sentinel S-A (lock per soort, twee tegelijk) en S-C (`incomplete` bij time-out): gemerged in master, tag v0.1.5 (`bb549d5`, met `74ae692` en `5c59a46`, delen parallel tot 24). Niet vast te stellen: of de NAS v0.1.5 draait en met welke `CONCURRENCY` (code valt zonder variabele terug op 1; `.env.example` zegt 2), en of een time-out echt het `incomplete`-pad neemt (alleen uit het commitbericht) | AGT-34, OPEN-242, OPEN-243; vraag 35 en 36 | F; O |
| uitspraak Carlo | "Sentinel-modellen niet aanpassen" (geen besluit in de lijst) | AGT-34 ongewijzigd | F |
| vraag 17 (2026-12-21) | Carlo, afwijkend van het advies: "dit kan al naar sonnet medium" | AC-verificatie op Sonnet medium via de aanroep in slice-build.js; agentdefinitie Trace blijft Opus; meetpunt in de eerste echte slice (OPEN-245) | B (vraag 17) |
| feit Carlo (2026-12-21) | "zware runs die eerder voor OOM zorgde waren meer dan 5 gelijktijdige NPM tests instanties. Dergelijke zware gelijktijdige runs moeten voorkomen worden" | FND-299; voorstel lock rond alle zware npm-processen: vraag 37 (open) | F; V |
| register en proef | Alleen ROL-01 merget (register D20 r.92; proef: Carlo mergede PR #7). De mergevoorwaarden (beide reviews op dezelfde head, geen P0/P1, CI groen, open punten beantwoord) zijn een voorstel | GOV-42; vraag 23 | F; V |
| script | Rode tests vóór de bouw (r.75-83) vervangt B-200 vraag C26 ("geen testplan vóór de bouw"); dezelfde agent (Trace) schrijft de rode tests en verifieert de AC's | vraag 14 | F; V |

## 3. Nieuw proces PRC-39 – Slice bouwen met slice-build

### 3.1 Afbakening

| Veld | Inhoud | S |
| --- | --- | --- |
| Doel | Eén slice van gemergde spec tot slice-PR met groene gates, AC's met bewijs, code- en securityreview zonder P0/P1 op dezelfde head en groene CI, gemerged door Carlo | B5 (één slice-PR); V (voorwaarden, vraag 23) |
| Trigger | Verzoek van Carlo om een slice-run te starten (GOV-32), na de merge van de spec-PR (GOV-31) | V [v3, v9] |
| Startconditie | Spec op `origin/main` (F: preflight r.45); geen lopende run en geen open slice-PR voor deze slice (V); `slice/SL-n` bestaat en staat op de basis (V, PRP-250) | F; V |
| Eindconditie | Slice-PR gemerged en werkmap en lokale branch opgeruimd; of gestopt na GOV-37 | V |
| Eigenaar | ROL-01; beheer ROL-02 | V (zoals PRC-30..38) |
| Input | Spec met vaste velden (AC-id's als `AC-n.m`; werkpakketten met id, titel en ui; stack; schatting in regels; open vragen), allowlist van het project, basis-sha | F (SL-1.md; slice-build.js r.4, r.16-18, r.47); V (vaste vorm, [v1]) |
| Output | Slice-PR met AC-tabel, aannames en open vragen (zonder reviewuitkomsten); uitkomst van de run; besluiten in `.devloop/besluiten.md` | F (r.152-154, r.180-186); V [v10] |
| Rollen en systemen | ROL-01, ROL-02, ROL-04, ROL-22, ROL-27, ROL-28, ROL-29, ROL-30, ROL-31 (nieuw); Claude Code (Workflow), git, worktrees, GitHub en CI, Sentinel-server, `.devloop/` | V |
| Relatie | Volgt op Loop 1 (ACT-21.1; model 1.0 PRC-02); vervangt PRC-35 en PRC-37 (besluit 5) en PRC-30..34, 36, 38 [v6, v7, v22]; vragen via PRC-27; hervatten en limiet via PRC-25; release PRC-29 ongewijzigd | B5; V |

### 3.2 Verloop in woorden
Carlo merget de spec-PR en vraagt de hoofdsessie een slice-run te starten. De hoofdsessie haalt één keer `origin` op en controleert of de slice klaar is, of er ruimte is (maximum, geheugenregel, limiet-poort) en of de slice los staat van de lopende slices. Ze maakt de branch op de basis, een eigen slice-werkmap met installatie, en start de workflow. De workflow doet de preflight en draait de gates op de basis. Trace schrijft per AC een falende test; Neo bouwt de werkpakketten na elkaar. Daarna draaien gates en afzwakcontrole tegelijk; alleen als die schoon zijn verifieert Trace elke AC. Fouten gaan naar Neo, hoogstens twee fixrondes per run. Vóór de eerste review werkt de run main bij als main verder is. Dan volgen de slice-PR, code- en securityreview en de CI. De hoofdsessie verwerkt de uitkomst. Elk besluit van Carlo of Atlas dat code of spec raakt, loopt via een vervolgrun, die ook langs de ruimtecheck en de preflight gaat. Carlo keurt bij UI het scherm goed en merget.

### 3.3 Activiteiten

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg | S |
| --- | --- | --- | --- | --- | --- | --- |
| ACT-39.1 | Slice-run voorbereiden | AGT-08 | verzoek van Carlo; `git fetch origin` (één keer, hier); open slice-PR's en runs; `limiet-poort stand`; geheugenregel | args (`slice`, `repo`, `werkmap`, `hoofdworktree`, `basis`, `allowlist`) of melding | XS1 | V |
| ACT-39.2 | Onafhankelijkheid van slices beoordelen | AGT-03 | specs van de lopende slices en de nieuwe slice | onafhankelijk of afhankelijk | XS4 | V (gelijk aan ACT-35.3) |
| ACT-39.3 | Slice-werkmap maken | AGT-08 (git; werkmiddel worktree-lifecycle) | slice, basis | lokale branch `slice/SL-n` op de basis; `worktree-lifecycle maak-feature --epic SL-n --branch slice/SL-n` → `.worktrees/SL-n-feature` met poortblok en env-bestand; `installeer` | ACT-39.4 | F (worktree-lifecycle accepteert `slice/SL-n` en `--epic SL-1`, eist een bestaande lokale branch; atlas-licht); V (gebruik voor slices) [v26] |
| ACT-39.4 | Slice-build starten, vervolgen of hervatten | AGT-08 (Workflow-tool, werkmiddel slice-build) | args; vervolgrun: `args.vervolg` = rood, bouw, controle, basis of review, `vanaf_wp`, antwoorden van Carlo; hervatten alleen na een onderbreking: `resumeFromRunId` | lopende slice-run | ACT-39.5 | F (start; hervatten na de sessielimiet, proef); V (vervolgrun) [v21] |
| ACT-39.5 | Preflight uitvoeren | AGT-35 (`preflight`, Haiku) | spec op `origin/main` (alleen lezen, geen fetch [v26]), werkmap | AC-id's, werkpakketten, stack, gates, schatting, productvragen; branch-controle | XS5 | F (r.42-63); V (werkmapmodus en vervolgrun, PRP-250, PRP-253) |
| ACT-39.6 | Gate-proef op de basis draaien | AGT-35 (`gate-proef`, Haiku; werkmiddel gate-runner) | gates, allowlist, `<hoofdworktree>/.devloop` | GROEN, ROOD of INFRA | XS6 | F (r.65-73) |
| ACT-39.7 | Rode tests per AC schrijven | AGT-31 | spec, contract, testconventies; geen productiecode | per AC een falende test, commit `test(SL-n): rode tests per AC`; vaste testbestanden | XS7 | F (r.75-83) [v14] |
| ACT-39.8 | Werkpakket bouwen | AGT-30 (per werkpakket, na elkaar) | spec, vaste tests alleen-lezen; Impeccable bij UI | commits, snelle gates groen, of productvraag | XS8 | F (r.85-96) |
| ACT-39.9 | Gates draaien | AGT-35 (`gates`, Haiku; gate-runner met secret-scan) | branch | GROEN, ROOD of INFRA | XS9 | F (r.100-103); V (zware gates één tegelijk over alle runs [v30]) |
| ACT-39.10 | Afzwakking controleren | AGT-35 (`guard`, Sonnet), tegelijk met ACT-39.9 | diff `red_sha..HEAD` | schoon of lijst afzwakkingen | XS9 | F (r.104-110) |
| ACT-39.11 | AC's verifiëren | AGT-31 (Sonnet, effort medium: instelling op de aanroep in slice-build.js; de agentdefinitie van Trace blijft Opus) | spec, branch | per AC PASS, FAIL of ONZEKER met bewijs (ONZEKER = FAIL); de run noteert per AC de uitkomst (meetpunt OPEN-245) | XS10 | F (r.112-117); besluit Carlo vraag 17; ontwerptrouw [v18] |
| ACT-39.12 | Bevindingen herstellen | AGT-30 | open bevindingen; vaste tests niet wijzigen | commits, of productvraag | XS12 | F (r.128-140) |
| ACT-39.22 | Main in de slice-branch mergen | AGT-35 (`basis`, nieuw); conflict: AGT-30 (telt als fixronde) | `origin/main`, branch | `git merge --no-ff origin/main` (geen rebase, geen force, ADR-008 regel 4) | ACT-39.9 | V [v33, v34]; niet gebouwd (FND-292) |
| ACT-39.13 | Slice-PR maken of bijwerken | AGT-35 (`slice-pr`, Sonnet) | branch | push, slice-PR naar main met AC-tabel, aannames, open vragen, zonder reviewuitkomsten | ACT-39.14 | F (r.150-155); V (geen `parts` berekenen, PRP-252) |
| ACT-39.14 | Reviews aanvragen en afwachten | AGT-35 (`review-code`, `review-security`, Sonnet; werkmiddel review-poll met `--hoofdworktree` = hoofdworktree) | PR-nummer, head | per type verdict, head, bevindingen P0-P3, vragen; bij `too_big` lines en parts | XS13 | F (r.157-167; review-poll r.188-189); tegelijk: ADR-007 r.56 en OPEN-243 [v35] |
| ACT-39.15 | Code- en securityreview uitvoeren | AGT-34 (extern) | `@ck-sentinel <type> review`, eerste verzoek zonder `parts` | uitkomst met marker | ACT-39.14 | F (ADR-007; proef PR #7); V (geen `parts` in het eerste verzoek, PRP-252) |
| ACT-39.16 | CI afwachten | AGT-35 (`ci`, Haiku) | PR, head | groen, rood of geen | XS14 | F (r.177-179) |
| ACT-39.17 | Uitkomst verwerken en Carlo melden | AGT-08 | uitkomst van de run | melding in de sessie; vragen, open P2/P3 en ontwerpvragen gebundeld met advies; besluiten vastgelegd | XS15 | V [v10, v20] |
| ACT-39.18 | Ontwerpafwijkingen beoordelen | AGT-03 | ontwerpvragen uit de review, spec, ontwerp | "code terug naar het ontwerp" (beslist Atlas zelf) of wijzigingsverzoek "ontwerp aanpassen" of "aanvaardbaar" | code terug → ACT-39.19; wijzigingsverzoek → GOV-45 | V [v19] |
| ACT-39.19 | Vervolgopdracht vastleggen | AGT-08 | besluit van Carlo of Atlas; conflict met main bij de merge | args voor de vervolgrun (startpunt, antwoorden); bij een specwijziging eerst een nieuwe spec-PR via Loop 1 (GOV-31) | XS3 (vervolgrun) | V [v21]; F (proef: herstel buiten de run, `ad6e000`) |
| ACT-39.20 | Slice-PR mergen | ROL-01 | slice-PR klaar, open punten beantwoord | gemerged, wijzigingen of conflict met main | ACT-39.21 of ACT-39.19 | F (alleen ROL-01 merget, D20); V (voorwaarden [v23]) |
| ACT-39.21 | Werkmap en branch opruimen | AGT-08 | gemergde of gestopte slice | `worktree-lifecycle opruim` (met `--archief` als `.devloop/` in de werkmap staat): werkmap en poortblok vrij; daarna verwijdert AGT-08 de lokale branch `slice/SL-n` apart (`opruim` weigert `--branch-verwijderen` op een "-feature"-map) | einde | F (atlas-licht); V [v11] |

### 3.4 Beslissingen en goedkeuringen

| ID | Vraag | Uitkomsten | Bij afwijzing of afwijkend | S |
| --- | --- | --- | --- | --- |
| XS1 | Nieuwe run: spec op main en geen lopende run of open slice-PR voor deze slice? | ja → XS3 | nee → melding aan Carlo, geen run | V |
| XS2 | — | vervallen in 0.2 (elke run een slice-werkmap [v26]) | — | — |
| XS3 | Ruimte (nieuwe run én vervolgrun): onder het maximum (ASM-278), past de geheugenregel (ASM-279), limiet-poort normaal? | ja, nieuwe run → XS4; ja, vervolgrun → ACT-39.4 (werkmap bestaat, onafhankelijkheid al getoetst) | maximum of geheugen → wachten tot een run klaar is, dan XS3; limiet-poort zacht of hard → melding aan Carlo, geen start [v32] | V |
| XS4 | Onafhankelijk van de lopende slices (geen gedeelde bestanden of contracten volgens de specs)? Geen lopende slice: ja | ja → ACT-39.3; twijfel → ACT-39.2 (onafhankelijk → ACT-39.3) | nee of afhankelijk → wachten, dan XS3 | V (zoals PRC-35 X1, X2) |
| XS5 | Preflight in orde? | ok, nieuwe run → ACT-39.6; ok, vervolgrun → het startpunt (ACT-39.7, 39.8, 39.9, 39.22 of 39.14); bij gewijzigde AC's altijd vanaf rood | meer dan 10 werkpakketten → `GEBLOKKEERD` [v24]; schatting boven circa 4000 regels zonder "toch bouwen" in de spec → `WACHT_OP_CARLO` [v25]; open productvragen → `WACHT_OP_CARLO`; spec niet op main, werkmap vuil, branch niet op de basis (nieuwe run) of ontbreekt (vervolgrun), geen AC-id's → `GEBLOKKEERD`; alle → ACT-39.17 | F (r.49-52, r.63); V (grenzen; nu 2000 regels hard, FND-286; vervolgvorm PRP-253) |
| XS6 | Gates groen op de basis? | GROEN → ACT-39.7 | ROOD of INFRA → `GEBLOKKEERD` → ACT-39.17 | F (r.73) [v15] |
| XS7 | Elke AC een test die rood is om de juiste reden? | ja → ACT-39.8 | nee → `GEBLOKKEERD` → ACT-39.17 | F (r.81-82) |
| XS8 | Uitkomst werkpakket | ok en nog een werkpakket → ACT-39.8; ok en alle klaar → ACT-39.9 en ACT-39.10 tegelijk | productvraag, ook een stop op schema, contract of pakket buiten de spec (was GOV-38) → `WACHT_OP_CARLO`; niet ok of geen resultaat → `GEBLOKKEERD`; → ACT-39.17 | F (r.90, r.93-95); V (GOV-38-deel [v8]) |
| XS9 | Uitkomst gates en guard | GROEN en schoon → ACT-39.11; time-out (eerste keer) → ACT-39.9; ROOD of afgezwakt → XS11 | INFRA (geen time-out, of tweede time-out) → `GEBLOKKEERD` direct → ACT-39.17 | F (r.119-121, r.132-135) [v15] |
| XS10 | Elke AC PASS? | ja → XS17 | FAIL, ONZEKER of ontbrekend → XS11 | F (r.122-125) |
| XS17 | Nog geen review gehad op deze branch én `origin/main` voorbij de basis? | nee → ACT-39.13; ja → ACT-39.22 | conflict → XS11 (telt als fixronde) | V [v33] |
| XS11 | Minder dan 2 fixrondes gebruikt in deze run (één teller voor controle, conflict en review)? | ja → ACT-39.12 | nee → `GEBLOKKEERD` → ACT-39.17 | F (r.15, r.136) |
| XS12 | Uitkomst herstel | ok → ACT-39.9 | productvraag → `WACHT_OP_CARLO`; niet ok → `GEBLOKKEERD`; → ACT-39.17 | F (r.139-140) |
| XS13 | Reviewuitkomst (op de bevindingen, niet op het verdict) | geen P0/P1 → ACT-39.16, P2/P3 als open punt [v20]; P0/P1 (ook bij `approved`) → XS11 [v16] | `too_big` → één nieuw verzoek met de `parts` uit de marker als die hoogstens 12 is, anders `REVIEW_ONVOLLEDIG`; `incomplete`, `fout` of uitgevallen 👀 na het ene nieuwe verzoek dat de review-agent zelf plaatst (r.161) → `REVIEW_ONVOLLEDIG`; geen resultaat van een review-agent → `REVIEW_ONVOLLEDIG` met "geen resultaat"; → ACT-39.17 | F (r.161, r.168-174); V (P2/P3, `too_big`-route PRP-252, volgt uit ASM-255) |
| XS14 | Klaar: beide reviews op de head van de PR en CI groen (of geen CI met `zonder_ci`)? | ja → `KLAAR_VOOR_CARLO` | nee → `FIX_OF_HERREVIEW`; → ACT-39.17 | F (r.179-181) |
| XS15 | Status van de run (ACT-39.17) | `KLAAR_VOOR_CARLO`: ontwerpvragen → ACT-39.18; andere open punten → GOV-45; geen → GOV-48 (UI) of GOV-42. `WACHT_OP_CARLO` → GOV-45. `REVIEW_ONVOLLEDIG` met "geen resultaat" (eerste keer) → ACT-39.19 (vervolg vanaf review) | `REVIEW_ONVOLLEDIG` met een uitkomst van Sentinel (al de tweede mislukking, ADR-007 punt 5), tweede keer "geen resultaat", `GEBLOKKEERD` of `FIX_OF_HERREVIEW` → GOV-37 | V |
| XS16 | Vraagt het antwoord iets aan de code of de spec? | ja → ACT-39.19 (vervolgrun; gewijzigde AC's: vanaf rood); nee en de run was klaar → GOV-48 (UI) of GOV-42; nee en de run wachtte → ACT-39.19 (vervolgrun met het antwoord) | na 3 vervolgrondes op dezelfde slice → GOV-37 | V [v21] |
| GOV-31 | Spec-PR mergen (akkoord op de spec) | gemerged → GOV-32 mogelijk | wijzigingen → terug naar Loop 1 | V [v3] |
| GOV-32 | Slice-build starten (verzoek van Carlo per run) | verzoek → ACT-39.1 | geen verzoek: niets start | B1 (naam); V (per run, [v9]) |
| GOV-45 | Vragen en open punten beantwoorden | antwoord per punt → XS16 | geen antwoord: de slice wacht; niets als aanname bij een productkeuze of P0/P1 | V (PRC-27) |
| GOV-37 | Escalatie beslissen | opnieuw na herstel van de omgeving → ACT-39.19 (vervolgrun) of ACT-39.1 (nieuwe run); securitybevinding houden → GOV-47; planwijziging → Loop 1 (nieuwe spec-PR) | stoppen → slice-PR dicht, ACT-39.21, einde | V (keuzes zoals register r.601) |
| GOV-47 | Open securityrisico accepteren | akkoord → GOV-42 met het risico vastgelegd | afwijzen → herstel verplicht (ACT-39.19) | F (register r.609); route V |
| GOV-48 | Scherm goedkeuren (alleen bij een werkpakket met UI) | akkoord → GOV-42 | afgewezen → ACT-39.19 | V [v22] |
| GOV-42 | Slice-PR mergen | gemerged → ACT-39.21 | wijzigingen → ACT-39.19; conflict met main (GitHub) → ACT-39.19 (vervolg vanaf basis) [v34] | F (alleen ROL-01); V [v23] |

### 3.5 Uitzonderingen en loops
- **Fixrondes:** hoogstens 2 per run voor controle, conflict met main en review samen (XS11). Uitgang `GEBLOKKEERD`. F (r.15, r.136); V voor het conflict.
- **INFRA:** direct stoppen; alleen een time-out krijgt één herhaling (XS9). F (r.134).
- **Review onvolledig:** de review-agent plaatst zelf al één nieuw verzoek (r.161); daarna GOV-37. Alleen bij "geen resultaat" één vervolg vanaf de review (XS15). V.
- **Vervolgrondes** na een besluit van Carlo of Atlas: hoogstens 3 per slice, dan GOV-37 (XS16). Elke vervolgrun gaat langs XS3 en de preflight. V [v21].
- **Wachten op ruimte** (XS3 maximum of geheugen, XS4): stopt zodra een andere run klaar is. V.
- **Limiet-poort zacht of hard** bij de start: melding, geen wachten (XS3). V [v32].
- **Onderbreking** (sessie- of abonnementslimiet): hervatten met `resumeFromRunId`. F (proef: derde segment, proef-fase5.md r.123). Na een OOM of crash: verwacht, niet bewezen; een afgebroken Neo kan ongecommit werk achterlaten (OPEN-247).
- **Na `WACHT_OP_CARLO` of een gewijzigde spec** is hervatten met `resumeFromRunId` géén route: de opgeslagen uitslagen komen terug (dezelfde productvraag, oude gates en AC's). Route: vervolgrun (ACT-39.19). F (toets Atlas 1c); V.
- **Na een gewijzigde spec** leest de preflight van de vervolgrun de nieuwe AC-id's, werkpakketten en schatting; de spec-PR heeft main verschoven, maar alleen `docs/slices/`: geen merge van main nodig, tenzij XS17 of een conflict daarom vraagt. V.
- **Conflict met main na een goedgekeurde review:** alleen dan main mergen (GOV-42 → vervolg vanaf basis); controle en review volgen opnieuw. V [v34].

### 3.6 Tussendiagram

```mermaid
flowchart TB
  subgraph carlo["Carlo (ROL-01)"]
    G31{{"GOV-31 Spec-PR mergen"}}
    G32{{"GOV-32 Slice-build starten"}}
    G45{{"GOV-45 Vragen beantwoorden"}}
    G37{{"GOV-37 Escalatie beslissen"}}
    G47{{"GOV-47 Securityrisico accepteren"}}
    G48{{"GOV-48 Scherm goedkeuren (bij UI)"}}
    G42{{"GOV-42 / ACT-39.20 Slice-PR mergen"}}
  end
  subgraph hs["Hoofdsessie (AGT-08)"]
    A1["ACT-39.1 Slice-run voorbereiden"]
    XS1{"XS1 Spec op main, geen run of PR?"}
    XS3{"XS3 Maximum, geheugen, poort?"}
    XS4{"XS4 Onafhankelijk?"}
    A3["ACT-39.3 Slice-werkmap maken"]
    A4["ACT-39.4 Slice-build starten, vervolgen of hervatten"]
    A17["ACT-39.17 Uitkomst verwerken en melden"]
    XS15{"XS15 Status van de run"}
    XS16{"XS16 Code of spec geraakt?"}
    A19["ACT-39.19 Vervolgopdracht vastleggen"]
    A21["ACT-39.21 Werkmap en branch opruimen"]
  end
  subgraph atlas["Atlas (AGT-03)"]
    A2["ACT-39.2 Onafhankelijkheid beoordelen"]
    A18["ACT-39.18 Ontwerpafwijkingen beoordelen"]
  end
  subgraph wf["Workflow slice-build (AGT-35)"]
    A5["ACT-39.5 Preflight uitvoeren"]
    XS5{"XS5 Preflight in orde?"}
    A6["ACT-39.6 Gate-proef draaien"]
    XS6{"XS6 Basis groen?"}
    XS7{"XS7 Elke AC rood?"}
    XS8{"XS8 Uitkomst werkpakket"}
    A9["ACT-39.9 Gates draaien"]
    A10["ACT-39.10 Afzwakking controleren"]
    XS9{"XS9 Gates en guard"}
    XS10{"XS10 Elke AC PASS?"}
    XS17{"XS17 Nog geen review en main verder?"}
    A22["ACT-39.22 Main in de slice-branch mergen"]
    XS11{"XS11 Minder dan 2 fixrondes?"}
    XS12{"XS12 Uitkomst herstel"}
    A13["ACT-39.13 Slice-PR maken"]
    A14["ACT-39.14 Reviews aanvragen en afwachten"]
    XS13{"XS13 Reviewbevindingen"}
    A16["ACT-39.16 CI afwachten"]
    XS14{"XS14 Klaar?"}
  end
  subgraph trace["Trace (AGT-31)"]
    A7["ACT-39.7 Rode tests per AC schrijven"]
    A11["ACT-39.11 AC's verifiëren"]
  end
  subgraph neo["Neo (AGT-30)"]
    A8["ACT-39.8 Werkpakket bouwen"]
    A12["ACT-39.12 Bevindingen herstellen"]
  end
  subgraph ext["Sentinel cloud (AGT-34)"]
    A15["ACT-39.15 Code- en securityreview uitvoeren"]
  end

  S(["Spec-PR klaar (Loop 1)"]) --> G31
  G31 -- gemerged --> G32
  G31 -. wijzigingen .-> L1(["Terug naar Loop 1"])
  G32 -- verzoek --> A1 --> XS1
  XS1 -- nee --> E0(["Melding, geen run"])
  XS1 -- ja --> XS3
  XS3 -- maximum of geheugen --> W(["Wachten tot een run klaar is"])
  W -. run klaar .-> XS3
  XS3 -- poort zacht of hard --> E1(["Melding aan Carlo, geen start"])
  XS3 -- ja, nieuwe run --> XS4
  XS3 -- ja, vervolgrun --> A4
  XS4 -- ja --> A3
  XS4 -- twijfel --> A2
  A2 -- onafhankelijk --> A3
  A2 -- afhankelijk --> W
  XS4 -- nee --> W
  A3 --> A4 --> A5 --> XS5
  XS5 -- ok, nieuwe run --> A6 --> XS6
  XS5 -. vervolg vanaf rood .-> A7
  XS5 -. vervolg vanaf bouw .-> A8
  XS5 -. vervolg vanaf controle .-> A9
  XS5 -. vervolg vanaf basis .-> A22
  XS5 -. vervolg vanaf review .-> A14
  XS5 -- productvraag, te groot of blokkade --> A17
  XS6 -- groen --> A7 --> XS7
  XS6 -- rood of INFRA --> A17
  XS7 -- ja --> A8 --> XS8
  XS7 -- nee --> A17
  XS8 -. volgend werkpakket .-> A8
  XS8 -- alle klaar --> A9
  XS8 -- alle klaar --> A10
  XS8 -- productvraag of fout --> A17
  A9 --> XS9
  A10 --> XS9
  XS9 -- groen en schoon --> A11 --> XS10
  XS9 -. time-out eerste keer .-> A9
  XS9 -- INFRA --> A17
  XS9 -- rood of afgezwakt --> XS11
  XS10 -- ja --> XS17
  XS10 -- nee --> XS11
  XS17 -- nee --> A13
  XS17 -- ja --> A22
  A22 -. gemerged .-> A9
  A22 -- conflict --> XS11
  A13 --> A14 --> A15 --> A14
  A14 --> XS13
  XS11 -- ja --> A12 --> XS12
  XS11 -- nee --> A17
  XS12 -. ok .-> A9
  XS12 -- productvraag of fout --> A17
  XS13 -- geen P0/P1 --> A16 --> XS14
  XS13 -- P0/P1 --> XS11
  XS13 -. too_big, tot 12 delen .-> A14
  XS13 -- onvolledig --> A17
  XS14 -- ja of nee --> A17
  A17 --> XS15
  XS15 -- klaar, ontwerpvragen --> A18
  A18 -- code terug --> A19
  A18 -- wijzigingsverzoek --> G45
  XS15 -- klaar of wacht op Carlo --> G45
  XS15 -- klaar zonder open punten --> G48
  XS15 -. geen resultaat, eerste keer .-> A19
  XS15 -- geblokkeerd of onvolledig --> G37
  G45 --> XS16
  XS16 -- ja, of run wachtte --> A19
  A19 -. vervolgrun, hoogstens 3 .-> XS3
  A19 -- spec gewijzigd --> L1
  XS16 -- nee, run klaar --> G48
  G48 -- akkoord of geen UI --> G42
  G48 -. afgewezen .-> A19
  G42 -- gemerged --> A21 --> E(["Slice gemerged"])
  G42 -. wijzigingen of conflict .-> A19
  G37 -. opnieuw .-> A19
  G37 -- securitybevinding houden --> G47
  G47 -- akkoord --> G42
  G47 -. afgewezen .-> A19
  G37 -- planwijziging --> L1
  G37 -- stoppen --> A21
```

### 3.7 RACI PRC-39

R uitvoerder · A verantwoordelijke rol · besl beslisser · ctl controleur (niet de uitvoerder) · C geraadpleegd · I geïnformeerd. Skillstatus volgens `bpmn-conventies`.

| ACT | R | A | besl | ctl | C | I | CAP | Skills (status) | S |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 39.1 | AGT-08 | ROL-02 | ROL-02 (mechanisch); ROL-01 bij poort zacht of hard | n.v.t. | AGT-03 bij twijfel | ROL-01 | CAP-60, CAP-74 | dev-loop-orchestration (uitbreiden: herschrijven naar slice-build) | V |
| 39.2 | AGT-03 | ROL-04 | ROL-04 | n.v.t. | AGT-08 | AGT-08 | CAP-63 | architect-implementation-plan (bestaat) | V |
| 39.3 | AGT-08 (worktree-lifecycle) | ROL-02 | script | n.v.t. | — | — | CAP-78 | werkmiddel worktree-lifecycle (bestaat) | V [v26] |
| 39.4 | AGT-08 (Workflow, slice-build) | ROL-02 | ROL-01 (GOV-32) | limiet-poort (bij de start) | — | ROL-01 | CAP-60 | dev-loop-orchestration (uitbreiden) | F (proef); V |
| 39.5 | AGT-35 `preflight` | ROL-30 | script | XS5 in het script | — | AGT-08 | CAP-60, CAP-78 | geen (prompt in slice-build.js), FND-282 | F |
| 39.6 | AGT-35 `gate-proef` (gate-runner), werkmiddel van AGT-08 | ROL-02 | script | CI (pas bij ACT-39.16) | — | AGT-08 | CAP-64 | werkmiddel gate-runner (bestaat) | F |
| 39.7 | AGT-31 | ROL-28 | ROL-28 | XS7 in het script; AGT-35 `guard` bewaakt de vaste tests | — | AGT-08 | CAP-83, CAP-84 | testplan-economy (uitbreiden: rode tests vóór de bouw [v14]), verification-before-completion (bestaat), test-driven-development (bestaat), stack-nextjs, stack-dotnet (bestaat) | F; V |
| 39.8 | AGT-30 | ROL-27 | ROL-27; productvraag → ROL-01 | ACT-39.9, 39.10, 39.11 | — | AGT-08 | CAP-82 | test-driven-development, ponytail, impeccable (bij UI), stack-skills (alle bestaat) | F |
| 39.9 | AGT-35 `gates` (gate-runner), werkmiddel van AGT-08 | ROL-02 | script | CI (ACT-39.16) | — | AGT-08 | CAP-64 | werkmiddel gate-runner (bestaat; lock over runs [v30]) | F; V |
| 39.10 | AGT-35 `guard` | ROL-31 (nieuw) | ROL-31 | n.v.t. (toetser) | — | AGT-08 | CAP-91 (nieuw) | constraint-driven-development (koppelen [v13]) | F (taak); V |
| 39.11 | AGT-31 | ROL-28 | ROL-28 | n.v.t. (toetser); Sentinel en CI daarna | — | AGT-08 | CAP-84, CAP-63 | verification-before-completion (bestaat), conformity-check (bestaat; ontwerptrouw [v18]) | F |
| 39.12 | AGT-30 | ROL-27 | ROL-27 | ACT-39.9..39.11, ACT-39.15 | — | AGT-08 | CAP-82 | test-driven-development (bestaat) | F |
| 39.22 | AGT-35 `basis`; conflict AGT-30 | ROL-30 | script | ACT-39.9..39.11 | — | AGT-08 | CAP-65 | geen (nieuw in het script) | V [v33] |
| 39.13 | AGT-35 `slice-pr` | ROL-22 | script | n.v.t. | — | AGT-08 | CAP-65 | pr-lifecycle (uitbreiden; nu niet geladen) | F |
| 39.14 | AGT-35 `review-code`, `review-security` (review-poll) | ROL-30 | script | n.v.t. | — | AGT-08 | CAP-88 | werkmiddel review-poll (bestaat) | F |
| 39.15 | AGT-34 (extern) | ROL-29 | ROL-29 | n.v.t. (toetser) | — | AGT-08 | CAP-85, CAP-86 | definitie `sentinel/config/` (ADR-007) | F |
| 39.16 | AGT-35 `ci` | ROL-30 | CI | n.v.t. | — | AGT-08 | CAP-64 | geen | F |
| 39.17 | AGT-08 | ROL-02 | ROL-01 via GOV | n.v.t. | AGT-03 (ontwerpvragen) | ROL-01 | CAP-66, CAP-68, CAP-69 | status-report (uitbreiden: zonder Jira), question-pack (bestaat), decision-log (uitbreiden: alleen `.devloop/besluiten.md` [v10]), risk-triggers (bestaat) | V |
| 39.18 | AGT-03 | ROL-04 | ROL-04 bij "code terug"; ROL-01 bij een wijzigingsverzoek | n.v.t. | — | AGT-08, ROL-01 | CAP-63 | conformity-check (bestaat) | V [v19] |
| 39.19 | AGT-08 | ROL-02 | ROL-01 (besluit) of ROL-04 (code terug) | vervolgrun: ACT-39.5..39.15 | AGT-03 bij een specwijziging | ROL-01 | CAP-60 | dev-loop-orchestration (uitbreiden) | V [v21] |
| 39.20 | ROL-01 | ROL-01 | ROL-01 (GOV-42) | Sentinel en CI vooraf | — | AGT-08 | CAP-75 | — | F; V [v23] |
| 39.21 | AGT-08 (worktree-lifecycle, git) | ROL-02 | script | n.v.t. | — | ROL-01 | CAP-78 | werkmiddel worktree-lifecycle (bestaat) | F; V [v11] |

**Onafhankelijke controle (D22):** gates, guard en AC-verificatie zijn werk van de workflow zelf; onafhankelijk zijn alleen CI (ACT-39.16) en Sentinel (ACT-39.15) (advies §6). Trace schrijft de rode tests én verifieert de AC's: de verificatie toetst dus mede tegen zijn eigen tests [v14]. Zonder CI (`zonder_ci`) blijft alleen Sentinel (FND-294).

## 4. Rollen, agents en capabilities

| ID | Huidige tekst (kern, register 0.13) | Nieuwe tekst | S |
| --- | --- | --- | --- |
| AGT-35 (nieuw) | — | **Workflow-agent slice-build.** Agents die `slice-build.js` start zonder agentdefinitie: `preflight`, `gate-proef`, `gates`, `ci` (Haiku), `guard`, `basis`, `slice-pr`, `review-code`, `review-security` (Sonnet). Definitie = prompt en schema in het script (r.43-50, 68-70, 104-110, 151-154, 157-166, 177-178). Werkmiddel van AGT-08 (ASM-277). Bezet ROL-22 (`slice-pr`), ROL-30 (`preflight`, `basis`, `review-*`, `ci`) en ROL-31 (`guard`). `gate-proef` en `gates` draaien de gate-runner als werkmiddel van AGT-08 onder ROL-02 (AGT-08 bezet ROL-02). Geen eigen skills, geen disallowedTools | F (script); V [v12] |
| ROL-31 (nieuw) | — | **Afzwakcontroleur.** Toetst de diff na de bouw op afgezwakte tests en checks (vaste tests gewijzigd, skip/only, ignore-regels, drempels, config, nieuwe pakketten buiten de spec); leest de diff, niet de bewering van de bouwer. Bezet door AGT-35 `guard` | V |
| CAP-91 (nieuw) | — | **Afzwakcontrole:** afzwakking van tests en kwaliteitslat in een diff herkennen | V |
| ROL-30 (r.122) | Jira, branches en worktrees, taak-merge, main in de featurebranch, review-poll; bezet door AGT-32 | **Branch- en reviewbeheer van de slice:** preflight, main in de slice-branch (ACT-39.22), reviews aanvragen en afwachten, CI afwachten. Geen Jira, geen taak-merge. Bezet door AGT-35. Wijzigt geen code (conflict naar ROL-27), merget niet naar main, oordeelt niet. Nieuwe korte naam "Branch- en reviewbeheer" | V [v10, v11] |
| AGT-08 hoofdsessie (r.125) | orkestreert PRC-30..36 vanuit de hoofdworktree | orkestreert PRC-39: haalt `origin` één keer op, bewaakt maximum, geheugenregel en limiet-poort vóór elke (vervolg)run, maakt branch en slice-werkmap, start en vervolgt runs, verwerkt de uitkomst, stelt de vragen, maakt de spec-PR [v11], ruimt werkmap en lokale branch op. De hoofdworktree blijft op main [v26] | V |
| ROL-02 regie (r.108) | orchestratie PRC-30..36, gate-runner, UI-gates, normaliseren, DoR, Jira via ROL-30 | orchestratie PRC-39 (ACT-39.1, 39.3, 39.4, 39.17, 39.19, 39.21); gates via de workflow; geen DoR, taakbrief of normaliseren buiten het script; vragen en besluiten zonder Jira [v10]. Beslist niets namens ROL-01 | V |
| AGT-30 Neo / ROL-27 (r.111, 129) | bouwt de taak op de taakbranch, hersteltaken, mergeconflicten, Jira-commentaar | bouwt per werkpakket op `slice/SL-n` met de vaste tests alleen-lezen; herstelt in fixrondes en vervolgruns; lost een conflict met main op (ACT-39.22); geen Jira-commentaar; stopt bij een productvraag, ook bij schema, contract of pakket buiten de spec. Agentdefinitie: nagaan bij de doorvoer (taakbranch, featurebranch); beschermd | F (script r.88-95, 128-130); V |
| AGT-31 Trace / ROL-28 (r.112, 132) | tests na de bouw, testplan in twee fasen, geen testplan vóór de bouw (C26), design-drift, design review | schrijft vóór de bouw per AC een falende test [v14]; verifieert na groene gates elke AC met bewijs (ONZEKER = FAIL) op Sonnet medium (instelling op de aanroep; besluit vraag 17); ontwerptrouw [v18]. Agentdefinitie: nagaan bij de doorvoer (trace.md noemt het testplan na de bouw); beschermd | F (script); V |
| AGT-03 Atlas / ROL-04 (r.110, 127) | afwijkingen per taak (ACT-32.5), uit de review (ACT-33.11), feature (ACT-34.5); onafhankelijkheid (ACT-35.3); GOV-38 | onafhankelijkheid van slices bij twijfel (ACT-39.2); ontwerpafwijkingen uit de review (ACT-39.18): "code terug naar het ontwerp" beslist hij zelf, anders wijzigingsverzoek aan Carlo [v19]. Loop 1: eigenaar van de vaste vorm van de spec; stelt hem samen uit de AC's van Socrates, het testplan van Trace en zijn werkpakketten (hoogstens 10), contract, verwijzing naar de paginabrief per UI-pakket, schatting en poorten [v1]. **atlas.md moet mee** (§9; beschermd) | V; F (atlas.md noemt in Loop 2 alleen ACT-32.5, 33.11, 34.5, 35.3, GOV-38) |
| AGT-22 Morpheus / ROL-20 (r.115, 135; CHG-215) | taakbrief, review-triage, hersteltaken, risico van een vraag | geen taak in Loop 2 (besluit 5: taakbrieven en hersteltaken vervallen); P2/P3 als open punt naar Carlo [v20]. Rol in Loop 1: model 1.0 [v4] | B5; V |
| AGT-32 backlog-manager (r.139) | Jira, branches, worktrees, taak-merge, review-poll | vervalt in Loop 2 [v10, v11] | V |
| AGT-33 poll-subagent (r.140) | start review-poll | vervallen (al in CHG-214 vraag 51); review-poll draait in AGT-35 | F (CHG-214 r.29) |
| AGT-34 Sentinel cloud (r.141) | één job tegelijk, lock per PR | v0.1.5 gemerged in master (2026-12-21, `bb549d5`): lock per (PR, soort review), `incomplete` bij time-out, delen parallel tot 24 (`74ae692`, `5c59a46`); `CONCURRENCY` valt zonder variabele terug op 1. Draaiende versie op de NAS en `CONCURRENCY` onbevestigd [v36]. Sentinel-modellen ongewijzigd (uitspraak Carlo) | F; O (OPEN-242, OPEN-243) |
| ROL-22 PR-beheer (r.117) | push taak- en featurebranches, taak-PR's, feature-PR | push `slice/SL-n` en slice-PR naar main (AGT-35 `slice-pr`); spec-PR door AGT-08 [v11]; nooit merge, nooit force | V |
| ROL-23 statusrapportage (r.118) | status in Jira, VR op het epic, melding bij Klaar voor merge | melding in de sessie (ACT-39.17); status per slice in het sliceplan [v10] | V |
| ROL-01 (r.107) | … merget de feature-PR, keurt elke frontend met mockdata goed (GOV-48) … | … merget de spec-PR (GOV-31, V [v3]) en de slice-PR (GOV-42; F: alleen ROL-01 merget, D20), vraagt elke slice-run aan (GOV-32, V [v9]), keurt bij UI het scherm goed bij de slice-PR (GOV-48, V [v22]); rest ongewijzigd | F; V |
| CAP-60 Orkestratie (r.210) | routeren op de Jira-stand, normaliseren, hervatten | runs starten, vervolgen en hervatten met run-id; geen Jira | V |
| CAP-65 Git- en PR-beheer (r.215) | taak-merge, taak-PR naar de featurebranch, feature-PR naar main | push van `slice/SL-n`, slice-PR naar main, main in de slice-branch met `--no-ff`; geen rebase, nooit force. Skill `git-workflow-and-versioning` (register r.251, nu met CAP-90) gaat naar CAP-65 | V |
| CAP-66 Status en meldingen (r.216) | status in Jira, VR-commentaar | melding in de sessie, status in het sliceplan [v10] | V |
| CAP-74 Resourcebewaking (r.224) | geheugen vóór een tweede feature (PRC-35 X9; OPEN-231) | geheugenregel vóór elke (vervolg)run (ASM-279); zware gates één tegelijk over alle runs [v29, v30] | V |
| CAP-78 Werkruimtebeheer (r.228) | worktree, branch, poorten, testdatabase, .env | branch `slice/SL-n`, slice-werkmap, poortblok, env-bestand, installatie; opruimen | V |
| CAP-83 Testplan uit acceptatiecriteria (r.206) | testplan na de bouw, in twee fasen | per AC een falende test vóór de bouw, uit de spec, zonder productiecode [v14] | V |
| CAP-87 Jira-taakstroom (r.232) | zoeken, statussen, labels, hersteltaken | vervalt [v10] | V |
| CAP-88 Cloudreview aanvragen (r.233) | reviewverzoek plaatsen, één tegelijk | per slice code- en securityverzoek tegelijk zodra OPEN-243 bevestigd is; tot dan één tegelijk (ADR-007 r.56) [v35, v36] | V |
| CAP-89 Reviewbevindingen beoordelen (r.234) | P2/P3 beoordelen, hersteltaak beschrijven | vervalt: P2/P3 als open punt met advies van AGT-08 (CAP-68) [v20] | V |
| CAP-90 Taken in de feature integreren (r.235) | taak in featurebranch, main in featurebranch | vervalt; main in de slice-branch valt onder CAP-65 | V |

**Wie doet de PR's en de merge:** spec-PR maken: AGT-08 [v11]; spec-PR mergen: ROL-01 (GOV-31). Slice-PR maken: AGT-35 `slice-pr`; slice-PR mergen: alleen ROL-01 (GOV-42; F, D20). Geen agent merget.

## 5. Geraakte processen en doelen

| Proces | Lot | Geraakte rijen (kern) | Vervangen door | S |
| --- | --- | --- | --- | --- |
| PRC-21 Loop 1 en touchpoints | wijzigt | ACT-21.1 output → "spec op main na GOV-31" [v2, v3]. ACT-21.3 "items Ready" → "spec-PR gemerged" [v3]. ACT-21.4 → "slice-build starten per slice-run op verzoek" (GOV-32) [v9]. ACT-21.5 "PRC-30..36" → PRC-39. ACT-21.6 gov `[GOV-37, GOV-38, GOV-46, GOV-47]` → `[GOV-37, GOV-46, GOV-47]` [v8]. ACT-21.7 "feature-PR" → "slice-PR". ACT-21.2 en ACT-21.8 blijven | PRC-39 | V |
| PRC-25 Hervatten en limiet | wijzigt | ACT-25.1 → "open slice-PR's, branches `slice/*`, slice-werkmappen, lopende of gestopte runs (run-id), `.devloop/besluiten.md`". ACT-25.2 hervatpunt = run-id na een onderbreking; na een besluit een vervolgrun. ACT-25.7, 25.8 (werkmiddel pause-and-stop, nooit gebouwd) → de run stoppen vanuit de sessie (OPEN-247). Limiet-poort (CHG-214) blijft (besluit 4), ziet een run als één aanroep (ASM-281) | ACT-39.4, ACT-39.19 | B4; V; O |
| PRC-27 Vragenstroom | wijzigt | Vragen ontstaan bij een stop (`WACHT_OP_CARLO`) of in de uitkomst. ACT-27.1, 27.3, 27.4 (GOV-45), 27.6, 27.7 blijven, zonder Jira [v10]. ACT-27.8, 27.9 (aanbevolen keuze toepassen en doorgaan, CHG-214) vervallen voor slice-build: een productvraag stopt de run. ACT-37.7 vervalt | ACT-39.17, GOV-45 | F (r.52, r.94); V |
| PRC-29 Release | blijft | — | — | — |
| PRC-30 Taken oppakken in Jira | vervalt [v6] | ACT-30.1..30.9, X3..X7, GOV-32 (koude start); ACT-30.10..30.13, X9..X12 (CHG-215, CHG-218) | ACT-39.1, ACT-39.2 | V |
| PRC-31 Bouw per taak | vervalt [v6] | ACT-31.1..31.8, 31.10, 31.11, X1..X13; taakbrief en DoR | ACT-39.8, 39.9, 39.5 | B5 (taakbrieven); V |
| PRC-32 Test en plantoets | vervalt [v6] | ACT-32.1..32.9, X1..X7 | ACT-39.7, ACT-39.11 [v18] | V |
| PRC-33 Review afhandelen | vervalt [v6] | ACT-33.1..33.7, 33.9..33.19, X0..X19; review-mutex X15, triage, hersteltaken, taak-merge | ACT-39.13..39.15, XS13, ACT-39.18 | B5 (hersteltaken); V |
| PRC-34 Feature-integratie | vervalt [v6] | ACT-34.1..34.11, X1..X6, X8 (CHG-216) | ACT-39.13..39.17, ACT-39.22 | V |
| PRC-35 Parallelle features | vervalt | ACT-35.1..35.8, X0..X10 | XS3, XS4, ACT-39.2, 39.3, 39.21 | B5 |
| PRC-36 UI-route | vervalt [v22] | ACT-36.1, 36.2, 36.4..36.8, X1..X4 | ACT-39.8 (Impeccable); GOV-48 bij de slice-PR | V |
| PRC-37 Parallelle taakstroom (CHG-214) | vervalt | ACT-37.1..37.19, XP0..XP24 | PRC-39 | B5 |
| PRC-38 Vragenoverzicht (CHG-214) | vervalt [v7] | ACT-38.1..38.5, XO0..XO5, GOV-49 | ACT-39.17, GOV-45; GOV-46, GOV-47 via GOV-37 | V |
| Model 1.0 PRC-02 (Loop 1) | wijzigt, apart voorstel [v4] | zie §9 | — | V |

**Doelen (register r.92-98), alle V:** D20 → "slice via één slice-PR, die alleen ROL-01 merget" [v6]. D21 touchpoints → "spec-PR mergen, slice-run aanvragen, vragen na de run, escalatie, scherm bij de slice-PR (GOV-48), slice-PR mergen, release-go" [v6]. D22 → "Trace en guard krijgen spec en diff, niet de redenering van de bouwer; onafhankelijk zijn CI en Sentinel" [v6]. D23 (voorraadgestuurd, ACT-30.8) vervalt: elke run op verzoek [v9]. D24 "hervatten uit Jira" → "hervatten met run-id; vervolgrun na een besluit" [v6]. D25: "taakbrief" eruit [v6]. `gedekt_door` PRC-30..36 → PRC-39.

**Automatisering (r.100-104):** "Begeleid-automatisch na GOV-32, daarna pakt de loop zelf de volgende feature" → "één slice-run per verzoek van ROL-01; geen automatische volgende slice" [v9]. Menselijk: GOV-31, GOV-32, GOV-37, GOV-42, GOV-43, GOV-45, GOV-46, GOV-47, GOV-48. V.

## 6. Goedkeuringsmomenten

| GOV | Nu (kern) | Nieuw | S |
| --- | --- | --- | --- |
| GOV-06 (model 1.0) bouwcontract per slice | eigen vragenronde in Loop 1 | vragen over het bouwcontract blijven in Loop 1 (besluit 3); het akkoord valt samen met de merge van de spec-PR (GOV-31) [v3] | B3; V |
| GOV-31 (= GOV-18 model 1.0) | akkoord op het backlog; items naar Ready | **Spec-PR mergen.** Informatie: spec met vaste velden, eenvoudscheck (G-01); criteria: alleen echte keuzes open, grootte binnen de grens [v24, v25]; bij goedkeuring: spec op main, slice-run mogelijk; bij afwijzing: terug naar Loop 1; escalatie GOV-08 (model 1.0) | V [v3] |
| GOV-32 startpoort | één keer per project | **Slice-build starten:** verzoek per slice-run (ook meerdere tegelijk); eerste keer per project ook allowlist (B-205) en `app_slug` | B1 (naam); V [v9] |
| GOV-37 escalatie | rondes, gate-runner, review mislukt, Jira, taak-merge … | ook bij: `GEBLOKKEERD`, `FIX_OF_HERREVIEW`, `REVIEW_ONVOLLEDIG` met een uitkomst van Sentinel, tweede keer "geen resultaat", 3 vervolgrondes; keuzes: opnieuw na herstel, planwijziging (nieuwe spec), securitybevinding houden (GOV-47), stoppen. Jira-redenen en taak-merge vervallen | V |
| GOV-38 planafwijking | Atlas-verdict per taak of feature | vervalt als eigen moment [v8]: een stop van Neo op schema, contract of pakket buiten de spec wordt `WACHT_OP_CARLO` (XS8, GOV-45); een ontwerpafwijking uit de review loopt via ACT-39.18 [v19] | V |
| GOV-42 merge | feature-PR | **Slice-PR mergen:** geen P0/P1, beide reviews op dezelfde head, CI groen, open punten beantwoord [v23]; bij wijzigingen of conflict met main ACT-39.19; na 3 rondes GOV-37 | F (alleen ROL-01); V |
| GOV-43 release-go | ongewijzigd | blijft (PRC-29) | F |
| GOV-45 vragenpakket | VR in Jira | **Vragen en open punten na een run:** één bundel per run met advies per punt; niets als aanname bij een productkeuze of P0/P1; zonder Jira [v10, v20] | V |
| GOV-46 model boven grens | aangenomen, niet doorgevoerd | blijft; niet geraakt | F |
| GOV-47 securityrisico | via GOV-37 (b) | blijft, via GOV-37 | F |
| GOV-48 frontend met mockdata | vóór de backend | **Scherm goedkeuren bij de slice-PR**, alleen bij een werkpakket met UI, vóór GOV-42 [v22] | V |
| GOV-49 vragenoverzicht (CHG-214) | bij einde slice en stilstand | vervalt; opgegaan in GOV-45 per run [v7] | V |

## 7. Grenzen

| Grens | Waarde | S | Bron |
| --- | --- | --- | --- |
| Gelijktijdige agents | 16 per workflow-run (instelbaar tot 256), 1000 agent-aanroepen per run. Slice-build: hoogstens 3 tegelijk, 31 runs in de proef | F | advies r.60, r.94; toets Atlas 1h |
| Slice-runs per slice | één; de preflight controleert de branch | F (r.46) | §3.4 XS1, XS5 |
| Volgorde van inzet | eerste echte slice alleen (besluit 8, OPEN-240, meet de piek); daarna een proef met 2 tegelijk (besluit 5, OPEN-244); pas daarna tot het maximum | V | vraag 28 |
| Parallelle slices | hoogstens 3 (voorlopig; elke run heeft hoogstens één bouwer en één tester tegelijk, gelijk aan N = M = 3) | A | ASM-278 [v27] |
| Slices in de reviewfase | hoogstens 2 tegelijk tot bevestigd is dat de NAS v0.1.5 draait met `CONCURRENCY=2` en een proef dat bewijst (met 3 slices 6 jobs bij `CONCURRENCY=2`, langste job 147 min tegen 180 min van review-poll). **Rechtgezet en vervangen door CHG-220 (B-211, vraag 55, 60, 63):** per slice loopt één reviewjob tegelijk (code, dan security); langste job 75 min (10 delen), 123 min (24 delen); de grens van 2 slices vervalt, Sentinel doet hoogstens 5 reviews tegelijk | V | toets Atlas 1g [v35]; CHG-220 |
| Geheugen | start (ook een vervolgrun) alleen als (lopende runs + 1) × gemeten piek + basisgebruik ≤ totaal geheugen; tot er een gemeten piek is: één run tegelijk; zware gates één tegelijk over alle runs; geen meting tijdens de run; herstel na OOM niet bewezen | B (vraag 29-31) | ASM-279, FND-284, OPEN-247 |
| Zware npm-processen | Carlo (feit): meer dan 5 gelijktijdige npm-testinstanties gaven OOM. Voorstel: lock rond alle zware npm-processen (gates, Neo, Trace), hoogstens enkele tegelijk | F; V [v37] | FND-299, PRP-254, ASM-282 |
| Schijf | geen grens zolang de schijf niet vol raakt (circa 0,6 GB per werkmap) | B4; F | advies r.57 |
| Limiet-poort | blijft; zacht 80%, hard 92% (CHG-214 ASM-250); controleert bij de start van elke (vervolg)run; ziet de agents binnen een run waarschijnlijk niet | B4; A | ASM-281, FND-290 |
| Fixrondes | 2 per run, controle, conflict en review samen | F; V (conflict) | r.15 |
| Vervolgrondes | 3 per slice, dan GOV-37 | V (zoals GOV-42, register r.604) | vraag 21 |
| Grootte van een slice | hoogstens 10 werkpakketten hard [v24]; boven circa 4000 regels `WACHT_OP_CARLO` met "toch bouwen", tenzij de spec dat akkoord noemt; 2000 vervalt [v25]. De 4000 van CHG-218 is inclusief plandocumenten; die zitten niet in de slice-PR | V | FND-286; toets Atlas 3a |
| Delen per review | eerste verzoek zonder `parts` (Sentinel deelt zelf tot 10 delen, circa 4000 regels); na `too_big` één nieuw verzoek met de `parts` uit de marker als die hoogstens 12 is (review-poll r.231); anders GOV-37 | V (volgt uit ASM-255) | FND-285; toets Atlas 1e |

## 8. Werkmiddelen

| Werkmiddel | Nu | Nieuw | S |
| --- | --- | --- | --- |
| slice-build (nieuw) | staging (`werkmiddelen-staging/slice-build/`: script, README, droogtest met nepagents) en kopie in `~/.claude/workflows/slice-build.js`, nu byte-gelijk; regel `Workflow(slice-build)` | werkmiddel van AGT-08, eigenaar ROL-02; staging is de bron; na elke wijziging opnieuw kopiëren (besluit 2) en de sha256 vergelijken | F; V |
| slice-build: uitbreidingen (alleen het script) | — | (a) werkmapmodus: `args.hoofdworktree` apart (voor `--log-dir` onder `<hoofd>/.devloop` en review-poll `--hoofdworktree`); preflight: branch bestaat en staat op de basis; geen fetch (PRP-250) [v26]; (b) vervolgrun met preflight (PRP-253) [v21]; (c) delen en `too_big` volgens §7, `args.allowlist` verplicht, XS13 op de bevindingen, telling werkpakketten (PRP-252) [v20, v24]; (d) grens in regels [v25]; (e) ACT-39.22 en XS17 [v33]; (f) ontwerptrouw [v18] | V |
| gate-runner | werkmap: hoofdworktree of `.worktrees/<KEY>-feature`, `<KEY>-integratie`, `<E>-<T>` | ongewijzigd: `.worktrees/SL-n-feature` past al; `--log-dir` onder `<hoofdworktree>/.devloop`; lock rond de zware gates over alle runs [v30] (vorm bij Atlas) | F (r.424-453, 488); V |
| Allowlist per project | `~/.config/devloop/allowlist-<project>.json`, goedgekeurd door ROL-01 (B-205) | ongewijzigd; secret-scan vast `gitleaks git --redact --no-banner .` (r.66) | F |
| `.devloop/` | per taak en feature, `jira.json`, `besluiten.md` | in de hoofdworktree: gate-logs `SL-n-gates`, `besluiten.md`; `jira.json` en de map per taak vervallen [v10] | F (r.69); V |
| review-poll | AGT-33, label `review-bezig` | ongewijzigd; aangeroepen door AGT-35 met `--key SL-n --hoofdworktree <hoofdworktree>`; `parts` 1..12 (r.231); geeft lines en parts bij `too_big` (r.188-189) | F |
| worktree-lifecycle | alleen PRC-35 en PRC-37 | `maak-feature`, `installeer`, `opruim` (met `--archief` als `.devloop/` aanwezig) voor de slice-werkmap; lokale branch apart door AGT-08. Nog geen test met `slice/` of `SL-`: toevoegen bij de doorvoer | F (atlas-licht); V |
| taak-merge | ACT-33.10 | vervalt | B5 (geen taken) |
| itemplan (CHG-215) | backlog gereed | vervalt voor Loop 2; Loop 1: model 1.0 [v4] | V |
| memory-check | vervallen (CHG-213) | blijft vervallen; geheugenregel door AGT-08 (ASM-279) [v29] | V |
| limiet-poort (CHG-214) | hook op Agent, SendMessage, Workflow | blijft (besluit 4); sessielock blijft | B4 |
| pause-and-stop | nieuw, nooit gebouwd | vervalt (PRC-25) | V |

## 9. Gevolgen (alleen benoemd, niet doorgevoerd)

**Skills:**

| Skill | Gevolg | S |
| --- | --- | --- |
| dev-loop-orchestration | herschrijven naar PRC-39 (ACT-39.1, 39.3, 39.4, 39.17, 39.19, 39.21; hervatten met run-id; vervolgrun; maximum, geheugenregel, reviewfase-grens, volgorde van inzet) | V |
| task-brief, task-allocation (CHG-215) | vervallen in Loop 2 | B5 |
| jira-taakstroom | vervalt [v10] | V |
| backlog-regie (socrates) | Jira-deel, itemplan, terugleescontrole en items vervallen; spec-PR en GOV-31 erbij (model 1.0) [v4] | V |
| review-triage | vervalt [v20] | V |
| verdict-normalization | vervalt in de run (schema van de review-agent en review-poll); de PR-tekst mag geen reviewuitkomsten bevatten (r.153) | F; V |
| decision-log | alleen `.devloop/besluiten.md` [v10] | V |
| question-pack, status-report | bundel per run; status zonder Jira [v10] | V |
| pr-lifecycle | slice-PR naar main; `gh api -X PATCH` in plaats van `gh pr edit` (r.152) | F; V |
| git-workflow-and-versioning | van CAP-90 naar CAP-65 (register r.251) | V |
| testplan-economy | rode tests vóór de bouw [v14] | V |
| conformity-check | ontwerptrouw in de AC-verificatie [v18]; "code terug" door Atlas [v19] | V |
| simplicity-review | ongewijzigd in werking; tekst "C26, C27" (register r.278) nagaan [v14] | V |
| risk-triggers | ongewijzigd | — |
| constraint-driven-development | koppelen aan AGT-35 `guard` (regel in de prompt) [v13] | V |
| regie (socrates) | spec als uitvoer van de lus per slice [v1, v2] | V |
| slice-spec (Atlas, nieuw, werknaam) | vaste vorm van `docs/slices/SL-n.md` met de velden van §3.1 [v1] | V |

**Agents (beschermd, apart akkoord per bestand):**
- `atlas.md`: noemt in Loop 2 alleen ACT-32.5, 33.11, 34.5, 35.3 en GOV-38, die vervallen; ACT-39.2, ACT-39.18 en de vaste vorm van de spec moeten erin (FND-298). V.
- `trace.md`, `neo.md`: nagaan of ze taakbranch, featurebranch of "testplan na de bouw" voorschrijven; de prompts in het script overrulen dat nu alleen tijdens de run. O.
- `morpheus.md`, `backlog-manager.md`: geen taak meer in Loop 2 [v4, v11]. `simplicity-guard.md` (AGT-23, "alleen plan-modus (C26, C27)", register r.136): nagaan [v14].

**ADR's (Atlas, na akkoord):**
- **ADR-007** botst op vijf punten: twee reviews tegelijk (r.56), route bij `incomplete` (punt 5), triage P2/P3 door AGT-22 (punt 6), beperkingen en delen "mee in Jira" (Jira vervalt en de PR-tekst mag geen uitkomsten bevatten), `maxParts` 10 tegen 12. Aanvulling nodig [v6, v35].
- **ADR-008:** het branchmodel vervalt (taakbranches, taak-PR's, featurebranch, taak-merge, regel 3 hoofdworktree, regel 10 "hoogstens 2 tegelijk"). Blijft: geen rebase of force, main mergen met `--no-ff`, alleen Carlo merget. Nieuw ADR "slice-branch en slice-PR" (vervangt ADR-008 deels) [v6].

**Jira:** geen epic, taken, statussen, labels, VR- en BES-commentaar meer voor slice-build; status per slice in het sliceplan en de slice-PR [v10].

**Model 1.0 (Loop 1, PRC-02), apart voorstel [v4]:** ACT-02.11, 02.54, 02.60, 02.62..02.67, G-02.17, GOV-18 (wordt de merge van de spec-PR), GOV-06 [v3]; nieuw: spec samenstellen [v1] en spec-PR; de rijen van CHG-218 daar (10 taken) [v24].

**CHG-214..218 (Goedgekeurd, niet in het register) [v5]:** blijven: limiet-poort en sessielock (CHG-214), vragenvorm, review in delen tot 12 (ASM-255), Loop 1-delen die de spec nog nodig heeft. Vervallen: PRC-37, PRC-38, GOV-49, ACT-27.8, 27.9, taakworktrees en poortblokken per taak, Morpheus-items, itemplan, antwoordtaken, Jira-labels.

**Register:** OPEN-231 (vorm en drempel van de geheugencheck) gaat op in ASM-279 en OPEN-244. ASM-228 ("PRC-35 start niet vóór OPEN-231", r.647) vervalt met PRC-35.

## 10. Aannames, open vragen en bevindingen

### 10.1 Aannames (nieuw)

| ID | Tekst | Bevestigen via |
| --- | --- | --- |
| ASM-277 | De workflow-agents (AGT-35) zijn een werkmiddel van AGT-08 (ASM-203); prompt en schema in `slice-build.js` zijn hun definitie | vraag 12 |
| ASM-278 | Hoogstens 3 slices tegelijk (besluit 4: N = M = 3; elke run heeft hoogstens één bouwer en één tester tegelijk) | vraag 27; proef |
| ASM-279 | Geheugenregel: AGT-08 start een (vervolg)run alleen als (lopende runs + 1) × gemeten piek + basisgebruik ≤ totaal geheugen; tot er een gemeten piek is één run tegelijk; de zware gates draaien één tegelijk over alle runs; geen meting tijdens de run. Piek en basisgebruik uit OPEN-240 | vraag 29-31 |
| ASM-280 | vervallen in 0.2 (was een feit); niet hergebruiken | — |
| ASM-281 | De limiet-poort controleert bij de start van een run; binnen de run stopt hij niet bij 92% | proef (OPEN-244) |
| ASM-282 | **Voorstel [v37].** Hoogstens enkele zware npm-processen tegelijk over alle slice-runs (getal ruim onder 5; Carlo: meer dan 5 gaf OOM), vast te stellen in de eerste echte slice | vraag 37; OPEN-240 |

### 10.2 Open vragen en proefvoorwaarden (nieuw)

| ID | Tekst | Wie | Voorwaarde voor |
| --- | --- | --- | --- |
| OPEN-240 | Schone tweede run, alleen: tijd, tokens, agentruns, geheugenpiek zonder stops (besluit 8: de eerste echte slice) | AGT-08 | maten in het model; ASM-279; proef met 2 (vraag 28) |
| OPEN-241 | vervallen in 0.2: gaat op in OPEN-239 (CHG-218). Aanvulling bij OPEN-239: Sentinel v0.1.5 staat delen tot 24 toe, review-poll 1..12 (r.231) | — | — |
| OPEN-242 | Neemt een time-out op de NAS echt het `incomplete`-pad? S-C is gemerged in master (tag v0.1.5), maar alleen bewezen uit het commitbericht; de draaiende versie op de NAS is door Carlo onbevestigd | ROL-01, AGT-08 | XS13 [v36] |
| OPEN-243 | Draait de NAS v0.1.5 met `CONCURRENCY=2`? Gemerged in master (`bb549d5`); CI deployt op tag, dus waarschijnlijk uitgerold, onbevestigd; zonder variabele valt de code terug op 1. Tot bevestigd botst ACT-39.14 met ADR-007 r.56 | ROL-01, AGT-08 | reviews tegelijk; meer dan 2 slices in de reviewfase [v35, v36] |
| OPEN-244 | Proef met 2 slices tegelijk: tijd, geheugenpiek, Sentinel-wachtrij, conflicten met main, gedrag van de limiet-poort bij meerdere runs. Neemt OPEN-231 op | AGT-08, ROL-01 | maximum definitief |
| OPEN-245 | Meetpunt eerste echte slice: wat vindt de AC-verificatie op Sonnet medium (per AC uitkomst en bewijs)? In de proef gaf Opus 7 keer alleen PASS. Daarna beoordeelt Carlo of Sonnet genoeg is (vervangt de vergelijkende proef; besluit vraag 17) | AGT-08 (meten), ROL-01 (oordeel) | blijvend gebruik van Sonnet |
| OPEN-246 | Mogen workflow-agents `git push` en `gh` uitvoeren zonder vraag? Slice-PR #7 bestaat; welke stap hem maakte is niet vastgesteld | AGT-08 | ACT-39.13, 39.14, 39.22 |
| OPEN-247 | Hervatten met `resumeFromRunId` na een OOM of crash (verwacht, niet bewezen; halfgedaan werk van Neo); hoe een run vanuit de sessie te stoppen | AGT-08 | PRC-25 |
| OPEN-248 | gesloten in 0.2: 16 gelijktijdige agents per workflow-run, 1000 aanroepen per run | — | — |
| OPEN-249 | Werken de browsercheck en Impeccable in een workflow zonder browserkoppeling? | AGT-08 | UI-werkpakketten |
| OPEN-250 | gesloten in 0.3: worktree-lifecycle accepteert `slice/SL-n` en `--epic SL-1`; `opruim` weigert `--branch-verwijderen` op een "-feature"-map (ACT-39.21 aangepast) | — | — |
| OPEN-251 | gesloten in 0.3: de twee kopieën van `slice-build.js` zijn byte-gelijk | — | — |

### 10.3 Bevindingen (nieuw; in `bevindingen.md` bij de doorvoer)

| ID | Soort | Bevinding | Voorstel |
| --- | --- | --- | --- |
| FND-282 | hiaat | Workflow-agents zonder agentdefinitie, skills of disallowedTools (r.43-178) | PRP-249 [v12, v13] |
| FND-283 | hiaat | Script werkt alleen in de hoofdworktree (r.14, r.21); `.worktrees/SL-n` zou `onbekende_worktree` geven (gate-runner r.447); `--log-dir` moet onder `<hoofd>/.devloop` (r.488) | PRP-250 [v26] |
| FND-284 | hiaat | Geen geheugenbewaking: memory-check vervallen (register r.168); vrij geheugen bij de start toont de pieken van lopende runs niet; OOM sluit de workflow af (besluit 4); de gemeten piek ontbreekt nog | PRP-251 [v29-v31] |
| FND-285 | fout | Script stuurt `parts = min(24, ⌈regels/400⌉)` (r.154), telt anders dan Sentinel en `parts` verlaagt ook het maximum; review-poll accepteert 1..12 (r.231) | PRP-252 (volgt uit ASM-255) |
| FND-286 | conflict | Preflight blokkeert boven 2000 regels (r.49); CHG-218: 10 taken hard, 4000 regels richtlijn, "toch bouwen"; het script telt de werkpakketten niet | vraag 24, 25 |
| FND-287 | fout | De hervatroute na `WACHT_OP_CARLO` (r.94, README r.9) werkt niet: `resumeFromRunId` geeft opgeslagen uitslagen terug; andere args laten alles opnieuw draaien en de preflight weigert de branch | PRP-253 [v21] |
| FND-288 | waarschuwing | README op "concept, nooit gedraaid" en "één slice tegelijk" (r.3, r.29); standaard-allowlist naar het testproject (r.17) | PRP-252 |
| FND-289 | waarschuwing | Twee kopieën van het script; nu gelijk, maar zonder vaste vergelijking na een wijziging | PRP-252 |
| FND-290 | risico | Limiet-poort ziet de agents binnen een workflow waarschijnlijk niet (advies r.68) | OPEN-244 |
| FND-291 | risico | AC-verificatie toetst AC's, niet het ontwerp; proef: vier afwijkingen pas bij review en Carlo (proef-fase5.md r.142) | vraag 18 |
| FND-292 | hiaat | Geen stap om main in de slice-branch te mergen; na een approved review brengt mergen het werk van een andere slice in het reviewbereik | ACT-39.22, vraag 33, 34 |
| FND-293 | fout | `too_big` valt onder `REVIEW_ONVOLLEDIG` met "alleen opnieuw aanvragen" (r.168-169) | PRP-252 |
| FND-294 | waarschuwing | Zelfcontrole van de workflow is geen onafhankelijke controle; met `zonder_ci` alleen Sentinel | melden bij `zonder_ci` |
| FND-295 | consistentie | Rode tests vóór de bouw vervangt B-200 vraag C26; geraakt: ROL-28 (r.112), CAP-83 (r.206), ROL-21 (r.116) en AGT-23 (r.136) "alleen plan-modus (C26, C27)", skill simplicity-review (r.278), register r.256-257 (volgens de nacontrole), ORGANISATIE.md r.48 en r.53 (volgens de nacontrole) | vraag 14 |
| FND-296 | conflict | Code- en securityreview tegelijk (r.163-166) botst met ADR-007 r.56 tot bevestigd is dat de NAS v0.1.5 met `CONCURRENCY=2` draait | vraag 35, 36; aanvulling ADR-007 |
| FND-297 | fout | Bij `changes` zonder P0/P1 start het script een fixronde op alle bevindingen (r.173), dus ook P2/P3 | PRP-252 [v20] |
| FND-298 | hiaat | `atlas.md` kent na deze wijziging geen Loop 2-taak meer | §9 |
| FND-299 | risico | OOM-bron volgens Carlo (2026-12-21, feit): meer dan 5 gelijktijdige npm-testinstanties gaven eerder OOM. De gate-lock (vraag 30) dekt alleen de gates; Neo (bouw, snelle gates, ACT-39.8, 39.12) en Trace (rode tests, AC-verificatie, ACT-39.7, 39.11) starten zelf `npm test` of build, buiten de gate-runner. Met 3 slices kunnen zo meer dan 5 instanties tegelijk lopen | PRP-254 [v37] |

### 10.4 Voorstellen (nieuw; in `voorstellen.md` bij de doorvoer)

| ID | Voorstel |
| --- | --- |
| PRP-249 | AGT-35 en ROL-31 registreren; geen nieuwe agentdefinities [v12]; `guard` verwijst naar `constraint-driven-development` [v13] |
| PRP-250 | Werkmapmodus alleen in `slice-build.js`: `args.hoofdworktree`, preflight eist een bestaande branch op de basis en fetcht niet; AGT-08 maakt branch en `.worktrees/SL-n-feature` met worktree-lifecycle; geen wijziging aan gate-runner of review-poll [v26] |
| PRP-251 | Geheugenregel door AGT-08 vóór elke (vervolg)run, tot er een piek is één run tegelijk, en een lock rond de zware gates over alle runs (ASM-279) [v29, v30] |
| PRP-252 | Herstellingen in slice-build: geen `parts` in het eerste verzoek, `too_big` volgens §7, XS13 op de bevindingen, `args.allowlist` verplicht, telling werkpakketten, README bijwerken, sha-vergelijking na kopiëren |
| PRP-254 | **Voorstel, hangt af van vraag 37 (open).** Eén lock rond alle zware npm-processen (test en build) over alle slice-runs, voor de gates én voor Neo en Trace; alle agents in het script krijgen de opdracht zware commando's alleen via die lock te starten; hoogstens enkele tegelijk (getal ruim onder 5, vast te stellen in de eerste echte slice); de eerste echte slice meet het aantal gelijktijdige instanties en de geheugenpiek (ASM-282) [v37] |
| PRP-253 | Vervolgrun: `args.vervolg` = rood, bouw, controle, basis of review, `vanaf_wp`, antwoorden van Carlo; altijd eerst de preflight (nieuwe AC-id's, werkpakketten, schatting); leidt `red_sha` en de vaste testbestanden af uit de commit `test(SL-n): rode tests per AC`; raakt een specwijziging de AC's, dan vanaf rood [v21] |

## 11. Doorvoer (na akkoord)
1. Register 0.13 → 0.14: de rijen van §3-§8 en §10, samen met de delen van CHG-214..218 die blijven [v5]; `korte_namen` voor PRC-39, ACT-39.1..39.22, XS1, XS3..XS17, AGT-35, ROL-31, CAP-91, ROL-30 (nieuwe korte naam).
2. `processen/PRC-39-slice-build.md` (nieuw, uit §3); PRC-21 en PRC-25 bijwerken; PRC-30..38 krijgen de status "vervallen (CHG-219)".
3. Overzichten, `ORGANISATIE.md`, `bevindingen.md`, `voorstellen.md`, `wijzigingen.md`; `proef-fase5.md` r.155 rechtzetten ("De besluiten … zijn nog niet genomen" klopt niet meer); daarna `eindontwerp.html` opnieuw (regel "eindontwerp vóór doorvoer").
4. Apart voorstel in model 1.0 voor Loop 1 [v4].
5. Atlas: nieuw ADR "slice-branch en slice-PR" (vervangt ADR-008 deels) en aanvulling ADR-007 (§9).
6. Pas daarna werkmiddelen (slice-build, PRP-250..253; een test met `slice/` en `SL-` in worktree-lifecycle), skills en, met akkoord per bestand, agents (`atlas.md` eerst).

## 12. Gereserveerde ID's
CHG-219; B-210 (akkoord); PRC-39; ACT-39.1..39.22; XS1..XS17 (XS2 vervallen); AGT-35; ROL-31; CAP-91; ASM-277..282 (ASM-280 vervallen; ASM-282 voorstel); OPEN-240..251 (OPEN-241 vervallen; OPEN-248, 250, 251 gesloten); FND-282..299; PRP-249..254 (PRP-254 voorstel). Daarna vrij: CHG-220, B-211, PRC-40, GOV-50, AGT-36, ROL-32, CAP-92, ASM-283, OPEN-252, FND-300, PRP-255. FND-279 is nergens gebruikt (CHG-216 sloeg het over); dit voorstel gebruikt het ook niet.

## 13. Vragen aan Carlo
Vraag 1-36 samen vormen het akkoord op dit voorstel; een nee raakt alleen het onderdeel van die vraag. [vN] in dit document verwijst naar vraag N.

**Antwoorden van Carlo (2026-12-21, in de sessie, via de hoofdsessie):** vraag 1-16 ja; vraag 17 afwijkend: "dit kan al naar sonnet medium" (verwerkt: §2, ACT-39.11, AGT-31, OPEN-245); vraag 18-36 ja. Bij vraag 36 heeft Carlo de draaiende versie nog niet bevestigd: OPEN-242 en OPEN-243 blijven open als voorwaarde vóór de eerste echte slice-run. Vraag 37 is nieuw na zijn melding over OOM en staat open.

**Loop 1 en de spec**
1. Het gaat om de slice-spec: Atlas is eigenaar van de vaste vorm en stelt hem samen uit de criteria van Socrates, het testplan van Trace en zijn eigen werkpakketten, contract en schatting. Advies: ja. Bij nee stelt de hoofdsessie de spec met de hand samen, zoals in de proef.
2. Het gaat om de uitvoer van Loop 1: per slice is de spec de enige uitvoer, zonder taken, Jira-items of plan-PR. Advies: ja. Bij nee maakt Loop 1 ook taken die slice-build niet gebruikt.
3. Het gaat om het akkoord per slice: de vragen over het bouwcontract blijven in Loop 1, en jouw merge van de spec-PR is het akkoord op contract en spec samen. Advies: ja. Bij nee krijg je twee akkoorden na elkaar.
4. Het gaat om Loop 1 in het andere model (organisatiemodel 1.0): daar komt een apart voorstel om Loop 1 de spec en de spec-PR te laten maken. Advies: ja. Bij nee spreken de twee modellen elkaar tegen.
5. Het gaat om de goedgekeurde wijzigingen van 16 tot en met 18 december die nog niet in het model staan: alleen doorvoeren wat blijft (limiet-poort, vragenvorm, review in delen). Advies: ja. Bij nee eerst alles doorvoeren en daarna weer weghalen (dubbel werk).

**De oude werkwijze**
6. Het gaat om de taakstroom: oppakken in Jira en bouw, test, review en integratie per taak vervallen. De doelen worden herschreven naar één slice-PR, en het branchmodel met taak- en featurebranches wordt door Atlas in een nieuw ADR vervangen. Advies: ja. Bij nee bestaan twee werkwijzen naast elkaar.
7. Het gaat om het vragenoverzicht met antwoordtaken in Jira: dat vervalt en gaat op in één bundel vragen na elke run. Advies: ja. Bij nee blijft het overzicht naast de bundel bestaan.
8. Het gaat om de planafwijking als los akkoord: die vervalt, en Neo stopt bij schema, contract of pakket buiten de spec met een vraag aan jou. Advies: ja. Bij nee blijft het een apart moment met een oordeel van Atlas.
9. Het gaat om het starten van slices: elke slice-run start alleen op jouw verzoek, en de hoofdsessie start nooit zelf de volgende slice. Advies: ja. Bij nee start de hoofdsessie na een merge zelf de volgende gemergde spec.
10. Het gaat om Jira: dat vervalt voor slice-build, de status staat in het sliceplan en de slice-PR, en besluiten in een lokaal logboek. Advies: ja. Bij nee blijft één epic per slice als overzicht, met de backlog-manager erbij.
11. Het gaat om de backlog-manager: die vervalt, en de hoofdsessie maakt de spec-PR en de werkmap en ruimt op. Advies: ja. Bij nee doet de backlog-manager dat, met extra agentruns.
12. Het gaat om de hulpagents in het script (controles, PR, reviews): die krijgen geen eigen agentdefinitie en staan als één workflow-agent in het model. Advies: ja. Bij nee komen er negen agentdefinities om te onderhouden.
13. Het gaat om de afzwakcontrole: die gebruikt de bestaande skill tegen het verlagen van de kwaliteitslat. Advies: ja. Bij nee werkt hij alleen met zijn eigen korte opdracht.

**Bouw en controle**
14. Het gaat om de testvolgorde: Trace schrijft vóór de bouw per criterium een falende test en controleert na de bouw ook de criteria. Dit vervangt je besluit van 14 december "geen testplan vóór de bouw". Advies: ja. Bij nee geldt weer "geen testplan vóór de bouw", en de afzwakcontrole heeft dan geen vaste tests om te bewaken.
15. Het gaat om de controlevolgorde die al in het script staat (na je go van 21 december): gates eerst, een omgevingsfout stopt direct, criteria pas na groene gates. Advies: ja. Bij nee draaien gates en criteria weer tegelijk en kan de dure controle voor niets lopen.
16. Het gaat om ernstige bevindingen (P0 en P1, al in het script na je go): die gaan nooit door, ook niet als Sentinel goedkeurt. Advies: ja. Bij nee is een goedkeuring van Sentinel genoeg, ook met een ernstige bevinding.
17. Het gaat om het model van de eindcontrole van de criteria: dat blijft Opus tot een vergelijkende proef op één slice laat zien dat Sonnet evenveel vindt. Advies: ja. Bij nee gaat het nu al naar Sonnet, met kans op gemiste fouten. **Antwoord: nee, nu al Sonnet medium; meetpunt in de eerste echte slice (OPEN-245).**
18. Het gaat om ontwerptrouw: Trace controleert bij de eindcontrole ook klassen en namen tegen het ontwerp. Advies: ja. Bij nee zie je afwijkingen pas bij de review of zelf (in de proef waren dat er vier).
19. Het gaat om ontwerpafwijkingen uit de review: Atlas besluit zelf "code terug naar het goedgekeurde ontwerp", en alleen "ontwerp aanpassen" of "afwijking aanvaarden" komt bij jou. Advies: ja. Bij nee komt elke afwijking bij jou.
20. Het gaat om de kleinere reviewbevindingen (P2 en P3): de run herstelt ze niet, ook niet bij "wijzigingen gevraagd", maar ze komen als open punt met een advies bij jou. Advies: ja. Bij nee herstelt de run alles (meer fixrondes) of beoordeelt Morpheus ze eerst.
21. Het gaat om wat er na jouw besluit gebeurt, ook na een gewijzigde spec: een vervolgrun op de bestaande branch, eerst langs de ruimtecheck en de preflight, dan vanaf de juiste stap (bij gewijzigde criteria vanaf de rode tests), en na drie vervolgruns op dezelfde slice escalatie. Advies: ja. Bij nee doet de hoofdsessie het herstel met de hand, zonder vaste controlevolgorde.
22. Het gaat om schermen: de route "eerst de frontend met mockdata" vervalt, en je keurt het scherm goed bij de slice-PR, vóór de merge. Advies: ja. Bij nee stopt de run na de schermwerkpakketten voor jouw akkoord (een nieuwe stop in het script).
23. Het gaat om de mergevoorwaarden: je merget een slice-PR alleen als beide reviews op dezelfde versie geen ernstige bevinding hebben, de CI groen is en de open punten beantwoord zijn. Advies: ja. Bij nee bepaal je per PR zelf wanneer je merget.

**Grootte**
24. Het gaat om het aantal werkpakketten: boven 10 werkpakketten stopt de run en gaat de slice terug naar Loop 1. Advies: ja. Bij nee is er geen harde grens op werkpakketten.
25. Het gaat om de omvang in regels: boven circa 4000 regels vraagt de run "toch bouwen", tenzij de spec dat akkoord al noemt, en de huidige harde grens van 2000 regels vervalt. Advies: ja. Bij nee stopt elke slice boven 2000 regels.

**Parallel werken en geheugen**
26. Het gaat om werkmappen: elke slice-run, ook de eerste, krijgt een eigen werkmap met eigen installatie, en de hoofdmap blijft op main. Advies: ja. Bij nee deelt de eerste slice de hoofdmap met Loop 1 en de spec-PR, die de run dan kunnen breken.
27. Het gaat om het aantal slices tegelijk: hoogstens 3 (gelijk aan 3 bouwers en 3 testers). Advies: ja. Bij nee kies je zelf een ander maximum.
28. Het gaat om de volgorde van inzet: de eerste echte slice draait alleen en meet de geheugenpiek, daarna volgt een proef met 2 tegelijk, en pas daarna het maximum. Advies: ja. Bij nee draaien meteen 2 slices tegelijk, zonder gemeten piek.
29. Het gaat om de geheugenregel bij de start: een extra slice of vervolgrun start alleen als alle lopende runs samen met hun gemeten piek in het geheugen passen; tot er een gemeten piek is, draait er één run tegelijk. Advies: ja. Bij nee bewaakt alleen het maximum het geheugen.
30. Het gaat om de zware controles (bouwen en de testsuite): die draaien over alle slices heen één tegelijk. Advies: ja. Bij nee lopen ze tegelijk, met een hogere piek en meer kans dat een run door geheugentekort stopt.
31. Het gaat om bewaking tijdens de run: er komt geen hulpmiddel dat tijdens een run het geheugen meet, omdat de startregel en de volgorde van de zware controles de pieken al begrenzen. Herstel na een geheugencrash is nog niet bewezen. Advies: ja. Bij nee wordt zo'n hulpmiddel eerst gebouwd en getest.
32. Het gaat om de abonnementslimiet bij de start: staat de limiet-poort in de zachte of harde stand, dan start de hoofdsessie geen run en meldt ze het jou. Advies: ja. Bij nee wacht de hoofdsessie zelf tot de reset en start dan.
33. Het gaat om een verouderde basis: vóór de eerste review werkt de run main bij als main verder is (mergen, geen rebase), daarna gates en criteria opnieuw. Advies: ja. Bij nee los jij het op bij de merge, of wachten slices op elkaar.
34. Het gaat om main na een goedgekeurde review: alleen bij een conflict wordt main nog gemerged, met daarna controle en review opnieuw. Advies: ja. Bij nee wordt na elke merge van een andere slice opnieuw gemerged en dubbel gereviewd.

**Review en Sentinel**
35. Het gaat om reviews bij parallel werk: hoogstens 2 slices tegelijk in de reviewfase, tot bevestigd en in een proef bewezen is dat Sentinel twee reviews tegelijk draait. Atlas legt dat vast in een aanvulling op het ADR van Sentinel. Advies: ja. Bij nee kunnen 3 slices tegelijk in review gaan, wachten reviews in de rij en kan de grens van 180 minuten onterecht escaleren.
36. Het gaat om de versie van Sentinel: jij bevestigt vóór de eerste echte slice-run dat de NAS versie 0.1.5 draait (gemerged op 21 december) met twee reviews tegelijk. Advies: ja. Bij nee kan een time-out onterecht "wijzigingen" geven, gaat de run fixen en lopen de reviews na elkaar.

**Nieuw, open (hoort niet bij het akkoord)**
37. Het gaat om zware npm-processen: één gedeelde lock laat over alle slices heen hoogstens enkele test- en buildprocessen tegelijk lopen, ook als Neo of Trace ze zelf start; het precieze getal (ruim onder de 5 die eerder OOM gaven) wordt in de eerste echte slice gemeten en vastgesteld. Advies: ja. Bij nee bewaakt alleen de lock rond de gates (vraag 30) dit, en kunnen Neo en Trace in parallelle slices samen meer dan 5 instanties starten.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-21 | Opgesteld op opdracht van de hoofdsessie na de besluiten van Carlo; modelcontrole; status Voorstel | Socrates (AGT-02) |
| 0.2 | 2026-12-21 | Controle socrates-licht en toets Atlas verwerkt: besluitschema "besluit n"; altijd een slice-werkmap; geheugenregel met gate-lock; vervolgmodus; XS13, XS15 herzien; ACT-39.22 en XS17; ACT-39.18 "code terug" door Atlas; grootte; reviewfase; ROL-30, CAP's; atlas.md, ADR-007, ADR-008 in §9 en §11; 24 vragen | Socrates (AGT-02) |
| 0.3 | 2026-12-21 | Nacontrole socrates-licht en feitencontrole atlas-licht verwerkt: Sentinel v0.1.5 gemerged (draaiende versie onbevestigd; OPEN-242, 243, AGT-34); OPEN-250 en 251 gesloten; ACT-39.21 lokale branch apart; labels gecorrigeerd (GOV-32 per run, D23, merge door ROL-01, mergevoorwaarden, script-feiten met commits); vervolgrun langs XS3 en preflight; XS17 alleen vóór de eerste review, conflict bij GOV-42; geheugen tot gemeten piek één run; volgorde van inzet; CAP-65, CAP-88, git-workflow-and-versioning; FND-295 aangevuld; ASM-228 vervalt; XS8 met GOV-38-deel; vragen gesplitst en volledig (36) in §13 | Socrates (AGT-02) |
| 1.0 | 2026-12-21 | Antwoorden Carlo verwerkt: vraag 1-16 en 18-36 ja, vraag 17 afwijkend (Sonnet medium, meetpunt OPEN-245); OPEN-242/243 open tot Carlo de versie bevestigt. Nieuw na zijn OOM-melding: FND-299, ASM-282, PRP-254, vraag 37 (open, buiten het akkoord). **Goedgekeurd (2026-12-21, Carlo)** op vraag 1-36; verwerkt in register 0.14 (B-210) | Socrates (AGT-02) |
