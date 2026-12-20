# Doorvoer fase 4: instructies en instellingen (CHG-214..218)

Status: uitgevoerd 2026-12-20 (commits 8149901..7f28204), behalve de beschermde agents (voorstellen in fase4-beschermd/, wachten op akkoord per bestand) · Datum: 2026-12-20 · Door: hoofdsessie (subagent)
Bouwt op: voorstel-chg-214.md v0.11, -215 v0.9, -216 v0.3, -217 v0.1, -218 v1.0 (alle goedgekeurd); `werkmiddelen-staging/WIJZIGINGEN-CHG-214-216-SPEC.md` v0.4; doorvoerlijst v0.13; fase 4E (commit 8149901: review-poll en worktree-lifecycle accepteren sha 40|64, `parts=1..12`, `too_big` met `lines`/`parts`).

**Bronafkortingen:** `214-6.5` = voorstel-chg-214.md §6 punt 5; `215-13.5` = voorstel-chg-215.md §13 punt 5; `216-12.5` = voorstel-chg-216.md §12 punt 5; `217-3` = voorstel-chg-217.md §3; `218-4` = voorstel-chg-218.md §4; `SPEC-6` = WIJZIGINGEN-SPEC §6; `IP` = `itemplan/SPEC.md`; `LP` = `limiet-poort/SPEC.md`; `DL` = doorvoerlijst. r. = regel in het huidige bestand; ✓ = met grep gecontroleerd op 2026-12-20.

## 0. Regels voor de hele fase
1. **Werkregel 7b (DL stap 7b):** elke gewijzigde of nieuwe skill: inkorten, Engels (sjablonen, vaste zinnen, labels, statussen Nederlands), gelijkheidstoets door een lichte controleur; gedragstoets bij `dev-loop-orchestration`, `architect-implementation-plan`, `vragen-en-akkoordrondes`. Bij een inhoudelijke herschrijving toetst stap 3 tegen het voorstel, niet tegen de oude skill. Zie onduidelijkheid O9 voor de plugins socrates en atlas.
2. **Beschermd (DL):** `atlas.md`, `trace.md`, `neo*.md` (en `sentinel.md`) alleen na apart akkoord van Carlo per bestand.
3. **Geen werkmiddel-code** in fase 4. Gevolg: de sectie "Allowlist for `skills_required`" in `task-brief` blijft letterlijk gelijk (itemplan-test T-49 vergelijkt haar, IP §4.3, r.288); de agentnaam wordt precies `morpheus` (limiet-poort r.52 verwacht `devloop:morpheus` ✓).
4. Wat Carlo leest blijft Nederlands; agent- en skillnamen volgens de bestaande vorm.

---

## D. Toestemmingen en instellingen

### D1 `docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/instellingen-loop.json` (installatie: kopie naar `~/.config/devloop/instellingen-loop.json`, door Carlo; nu identiek ✓)
Nu (vóór de proef):
- allow `Bash(python3 -I ~/.config/devloop/bin/itemplan.py:*)` (IP §11 punt 3; itemplan/README "Installeren").
- allow test- en buildcommando's van Neo en Trace: `Bash(npm test:*)`, `Bash(npx --no-install vitest:*)`, `Bash(npx --no-install playwright test:*)`, `Bash(dotnet test --no-restore:*)`, `Bash(npm run:*)`, `Bash(dotnet build --no-restore:*)` (214-6.5; 214 vragen 43, 47). Geen regel voor kale `npx` (214-6.5: alleen `--no-install`; een weigerregel op `npx` zou ook `--no-install` blokkeren).
- deny `Bash(git -C:*)` (214-6.5; PRC-37 werkregel 5).
- deny `Bash(claude:*)` (214-6.5; vraag 49). Advies: nu al, hangt niet van de hooks af (zie O2).
- deny Edit en Write in de hoofdworktree op `docs/**`, `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, `GLOSSARY.md`, `.claude/rules/**` (215-13.4; ASM-142, 215 r.721). Padvorm relatief aan de cwd (`./docs/**`), zodat `.worktrees/plan-*/docs/**` vrij blijft; werking toetsen in de proef (P-10). Zie O3.
- Ongewijzigd laten: `review-poll.py:*` en `worktree-lifecycle.py:*` dekken `poll` en `installeer` al (SPEC-6 "Toestemmingen: niets wijzigen"; 214-6.5 noemt smallere regels, zie O1); `git fetch origin:*` en `git push -u origin:*` dekken `git fetch` en de push van de planbranch door AGT-32 (215-13.4); geen regel noemt task-planner, dus "de oude naam vervangen" (215-13.4) is hier niets.
- SendMessage en TaskStop: alleen toevoegen als ze in de proef om toestemming vragen (214-6.5). SendMessage wordt gebruikt (215 §9.6, 216 ACT-34.3).
- Optioneel: deny `EnterWorktree` als slot op "geen ingebouwde worktree-isolatie" (214-6.5); anders alleen een regel in `dev-loop-orchestration`.

Pas na de proef (niet in fase 4, zie §3): `hooks`, `statusLine`, `autoContinueAtUsageLimit: true`, allow `CronCreate`, `limiet-poort.py stand` en `sessie`, deny `Edit(~/.config/devloop/**)` en `Write(~/.config/devloop/**)` (214-6.4; LP §9; limiet-poort/README "Installatievoorbeeld").

### D2 `docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/instellingen-proef.json` (nieuw; voorbereiding voor fase 5)
- Volledige kopie van D1 plus het blok van LP §9 (hooks op `Agent|SendMessage|Workflow`, SubagentStart/Stop, Stop, statusLine, `autoContinueAtUsageLimit`, CronCreate, `stand`, `sessie`, de deny-regels). Bron: LP §9 "voor de proef in een apart `--settings`-bestand"; 214-6.1 (harde stand met testdrempels).
- Testdrempels in `~/.config/devloop/limiet-poort.json` (`zacht_pct`, `hard_pct`, `reset_marge_s`, `grens_agent_s`; limiet-poort/README "Bestanden"); het bestand zelf maakt Carlo bij de start van de proef.

### D3 `docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/README.md`
- Tabel "Wat het bestand doet": zes werkmiddelen (itemplan, limiet-poort erbij), de test- en buildcommando's, de nieuwe weigerregels.
- r.18 ("installeren blijft om toestemming vragen"): installatie loopt nu via `worktree-lifecycle installeer` door AGT-08, zonder vraag (214 vragen 42, 50; SPEC §2.9).
- r.27 kopieerregel: zes werkmiddelen, met sha256 (IP §11; limiet-poort/README). Ze staan al in `~/.config/devloop/bin` (sha gelijk aan staging ✓); de regel dient voor herinstallatie.
- r.36: "poll-subagent" weg (214 vraag 51).
- Nieuw: start van de proef met `claude --settings ~/.config/devloop/instellingen-proef.json`; na de proef het blok overnemen in D1.
- Nieuw: sleutels van `allowlist-<project>.json`: `exact`, `secret_scan`, `dev_server`, `gates_snel`, `gates_volledig` (216 §6.3 punt 4-5), `omgeving` (SPEC §2.4; 217 vraag 2). Alleen na akkoord van Carlo op de letterlijke commando's (CHG-213 §4.8).
- r.43 (notify, decision-inbox): achterhaald door CHG-212; regel weghalen.

### D4 `docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/allowlist-sjabloon.json` (nieuw, optioneel)
- Sjabloon met de zes sleutels van D3, met de grenzen van SPEC §2.4 (`aantal` ≥ 14) en een voorbeeld `"<label>=<commando>"` per set. Geen echte commando's; de allowlist van de pilot volgt in fase 5. Bron: 216-12.3; SPEC §2.4.

### D5 (optioneel) README's van de werkmiddelen
- `gate-runner`, `worktree-lifecycle`, `review-poll`, `taak-merge`, `itemplan`, `limiet-poort`/README.md: de statusregel ("CONCEPT, niet geïnstalleerd") klopt niet meer; alle zes zijn geïnstalleerd (sha gelijk ✓). Alleen de statusregel; de rest is fase 2/4E.

---

## A. Plugin devloop (`agents/devloop/`)

### A1 `skills/dev-loop-orchestration/SKILL.md` (inhoudelijke herschrijving; gedragstoets)
Bronnen: 214-6.6, 215-13.5 (§9.5, §9.6), 216-12.5, 218-4, SPEC-6; procesbeschrijvingen PRC-37 v0.10, PRC-38, en de indeling van 215 §9.0 (PRC-25, PRC-30).
- r.16 ✓ rij poll-subagent (AGT-33) weg (vraag 51); r.17 ✓ task-planner → Morpheus, alleen ACT-31.3 voor taken zonder plan, triage, risico van een vraag (215 §4).
- r.42 ✓ "to AGT-33: `APP_SLUG`" weg; r.43 ✓ "task-planner" → Morpheus.
- r.64 ✓ `too_big (> 4000 lines)` → ASM-255: feature-PR één nieuw verzoek met `parts=<n>` (n uit het veld `parts` van review-poll, fase 4E) tot 12, daarboven of opnieuw `too_big`: epic geparkeerd; taak-PR: parkeren (vraag 52), telt niet voor vraag 17.
- r.68 ✓ exit-tabel gate-runner: exit 1 met `VUIL` is geen gatesronde (PRC-31 X3); exit 3 `omgeving_ontbreekt`.
- r.79 ✓ `installeer-voorstel` vervalt: AGT-08 draait `worktree-lifecycle installeer` op de achtergrond, zonder vraag (vragen 42, 50); `--pakket-doel` = het manifest uit `verwachte_bestanden` (niet precies één: vraag via PRC-27) (SPEC-6).
- r.80 ✓ werkmiddelen: ook `itemplan`, `limiet-poort`.
- Erbij: werkregels 1-12 van PRC-37 (één schrijver; marker `[devloop:schrijver]` in de beschrijving van AGT-32; Jira-key in de beschrijving van elke achtergrondagent, `PLAN-<slice>` voor Loop 1-starts (215 §9.1 ACT-25.9); geen `cd`/`git -C` voor AGT-08, subagents `cd <absoluut pad> && …`; geen ingebouwde worktree-isolatie (214-6.5)).
- Erbij: limiet-poort (214-6.6): codes `LIMIET-HARD`, `LIMIET-ZACHT`, `SESSIELOCK`, geen code; `stand` vóór ACT-37.3/37.13; `sessie` bij ACT-25.1; `autoContinueAtUsageLimit` = hervatting → ACT-30.5/ACT-25.9.
- Erbij: N en M (start 2 en 2, max 5 en 5, verhogen alleen op BES, meting per slice; 214 vragen 1-5, ASM-238); berichten in plaats van vraagdialogen (werkregel 9); vragenoverzicht en parkeren (PRC-38).
- Erbij: vaste momenten M1..M5 voor AGT-32 (215 §9.5); Trace in één sessie met SendMessage en `test-r<n>.json` (215 §9.6); ACT-30.10..30.13, X9..X11, `vrijgave-open` (215 §9.1); XP23/ACT-37.17 met `itemplan brief` en X14; ACT-30.11 met `itemplan graaf --export`, X10; PRC-30 X12 met label `grootte-akkoord` (218-4); snelle en volledige set uit `gates_snel`/`gates_volledig`, anders de standaardset van de stack-skill (216 §6.3).
- Advies: twee nieuwe references, `references/limit-resume.md` (PRC-25) en `references/overview.md` (PRC-38), zodat SKILL.md kort blijft.

### A2 `skills/dev-loop-orchestration/references/build.md`
- stap 2 (r.6 ✓): ACT-31.2 vervalt; taakworktree via ACT-37.4 (`maak-taak`) in M1 (SPEC-6; 215 §9.5).
- stap 3 (r.7 ✓): task-planner → Morpheus; ACT-31.3 alleen voor taken zonder plan, anders ACT-37.17 `itemplan brief --voor bouwer` (215 §9.1), X14 ervoor.
- stap 6a (r.16 ✓): ACT-31.11 → `installeer --brief … --pakket-doel …` (SPEC-6, §2.9).
- stap 10 (r.22 ✓): ACT-31.6 `gate-runner run --worktree <taakworktree> --key <T> --log-dir .devloop/<epic>/<taak>/gates-r<n>/ --basis <git merge-base taak feature> --eis-schoon`; `VUIL` → terug naar de bouwer zonder ronde (SPEC §5 GR-a..g).

### A3 `references/test.md`
- stap 1 (r.5): ACT-32.1 zonder `git switch`; werkmap controleren, testplek (XP6) (215 §9.5 M2).
- stap 2 en 5 (r.6, r.9): ACT-32.2 en 32.4 in één Trace-sessie, hervat met SendMessage; `test-r<n>.json`; deel A uit `task-brief-trace-r<n>.md` (215 §9.6, §9.1).
- stap 4 (r.8): ACT-32.7 schuift naar M3 (215 vraag 20).
- stap 6 (r.11): X6/ACT-32.9 (wachten op voorganger na de bouw) vervalt: opvolger start pas na merge (214 §2a.1).
- stap 7 (r.12 ✓): ACT-32.8 alleen in de route FAIL-VOORGANGER, in de bestaande taakworktree, `--basis <merge-sha>^2` door AGT-08 met `git rev-parse` (216-12.5; SPEC GR-d). XP11 met FAIL-VOORGANGER, twijfel → Atlas (ACT-32.5).

### A4 `references/review.md`
- r.13 ✓ stap 2: verzoek door AGT-32 in M3/M4; `parts=<n>` alleen na `too_big` van een feature-PR (ASM-255).
- r.14 ✓ stap 3: AGT-08 draait `review-poll poll … --key <K> --hoofdworktree <H>` zelf op de achtergrond, niet AGT-33 (vraag 51; SPEC RP-a, RP-d); `--vastzittend` bij een vastzittend verzoek (ACT-33.18, vraag 18; RP-c).
- r.22 ✓ `too_big` → ASM-255; r.44 ✓ GOV-37 (d) vervalt voor `too_big`: keuzes in het vragenoverzicht (vraag 52: opnieuw in meer delen tot 12, opsplitsen via Atlas, doorgaan zonder review).
- r.31-32 ✓ task-planner → Morpheus.
- r.40 ✓ ACT-33.12: de bouwer merget in de taakworktree met `git merge`, nooit update-ref (214-6.7); tweede conflict → parkeren (vraag 36).
- stap 12: `taak-merge --push` ook bij `al_gemerged` (SPEC TM-b); XP15 wachten op een uitgecheckte featureworktree.
- Open vraag van Sentinel over plandocumenten uit de planbranch: bekende melding, niet naar Atlas (215 §9.1, ACT-33.11).

### A5 `references/feature.md`
- r.3 ✓: featurebranch alleen in de featureworktree (`maak-feature`, ACT-34.10), niet in de hoofdworktree (SPEC-6).
- ACT-34.3 in twee delen met SendMessage, volledige set, X8 (DoD gewijzigd, drie keuzes), X2 (216-12.5; 216 r.117).
- r.10 ✓: "More than 4000 changed lines: GOV-37 (d)" → ASM-255 (feature-PR: opnieuw in delen tot 12); 4000 is nu een zachte richtlijn per feature, geen route (218 antwoord 1).

### A6 `references/escalation.md`
- r.11 ✓ GOV-37 (d) `too_big` → ASM-255 en vraag 52 (214-6.6).
- Vastgelopen taak (vraag 46) en harde vragen parkeren; GOV-37 alleen nog voor directe vragen (214 §2a punt 5-6; vragen 17, 19, 20).

### A7 `references/parallel.md`
- r.10 ✓ ACT-35.4 en r.13 ✓ ACT-35.7 vervallen; r.12 ✓ ACT-35.8 → `worktree-lifecycle controleer` (geen `git -C`) (SPEC-6).
- Een lopende review-poll met dezelfde key blokkeert `opruim` en `verzet` (bij `--vastzittend` tot 12 uur) (SPEC-6, §2.10).
- PRC-35 pas na proef 1b (214-6.1b); ACT-35.2 met koppeling tussen epics en serie-hotspots (215 §9.1).

### A8 `references/start-resume.md`
- ACT-25.1 met `controleer` (`plan-*` overslaan), `limiet-poort sessie`; ACT-30.5/ACT-25.9 labels gelijktrekken; hervatten na `autoContinueAtUsageLimit`; `claude -p` vervalt (214 §2a.7, vraag 49; SPEC-6; 215 §9.1).

### A9 `references/local-files.md`
- r.14 ✓ task-planner → `itemplan brief` (of Morpheus bij taken zonder plan).
- Erbij: `.devloop/lopend/`, `omgeving/`, `poortblokken.json`, logsubmappen per run, `plan-<slice>/`, `<epic>/graaf.json`, `<epic>/<taak>/item.md`, `<epic>/<epic>/item.md`, `goedgekeurd/`, `task-brief-trace-r<n>.md`, `test-r<n>.json`, `limiet-poort/` (SPEC-6; IP §3; 215 §9.6; 216).

### A10 `references/ui-route.md`
- r.13 ✓: backendtaak na GOV-48 draait de gates in haar taakworktree (SPEC-6) en start pas na de merge van de schermtaak (214 §2a.1).

### A11 `skills/pr-lifecycle/SKILL.md` en `references/review-poll-outcomes.md`
- r.29 ✓ `parts=<n>` na `too_big` van een feature-PR (ASM-255), niet na GOV-37 (d); r.30 ✓ wachten door AGT-08, niet AGT-33; r.31 ✓ nieuw verzoek idem (214-6.6; SPEC-6).
- Verzoek plaatsen in de bundels M3/M4 (215 §9.5).
- `review-poll-outcomes.md`: `too_big` met `lines`/`parts` volgens ASM-255 (fase 4E); `vastzittend`, `vrijgekomen`, `tijd_op_vastzittend`, `merkteken_fout`, `gestopt` (SPEC-6, RP-c/d).

### A12 `skills/verdict-normalization/SKILL.md`
- r.24 ✓ `too_big` → ASM-255 (feature: nieuw verzoek in delen; taak: parkeren); r.26 ✓ fouten op het review-poll-pad: de poll draait nu bij AGT-08 (214-6.6; SPEC-6).

### A13 `skills/jira-taakstroom/SKILL.md`
- r.40 ✓ ACT-30.7: `worktree-lifecycle featurebranch` (van `origin/<basis>`) en `taak-merge --remote-bron <planbranch>`; basis-sha = die merge-commit; commentaren `Planbranch:` en `Basis:` (SPEC-6; 215 §9.1; 216-12.5).
- r.45 ✓ (taakbranch vanaf de branch van de voorganger) vervalt (215-13.5; 214 §2a.1); taakworktree via `maak-taak` in M1.
- r.46 ✓ ACT-32.1 zonder `git switch`.
- r.76 ✓ "description from task-planner" → Morpheus.
- Lezen, vergelijken, alleen het verschil schrijven, vaste marker (214-5b; ASM-242).
- Bundels M1..M5, stoppen bij de eerste afwijking, tellers `in-bouw`/`in-test` teruggeven (215 §9.5).
- Exports: `item.md` per taak (M1), `graaf.json` (ACT-30.11), het epic-item (216); commentaar met vingerafdruk; tekengrens 32.767 (215-13.4).
- Loop 1: ACT-02.66 `maak-plan`, ACT-02.60 (item-ID in de titel, "Afhankelijk van", koppelingen ook tussen epics, planbranch op het epic), ACT-02.61 export, GOV-18-commentaar met vingerafdruk, ACT-02.64 planbranch committen en pushen, ACT-02.67 `opruim` (SPEC-6; 215 §7.1).
- Labels `vrijgave-open` (216), `grootte-akkoord` in ACT-38.5 of ACT-02.60 (218-4); antwoordtaak "Antwoord VR-n" (ACT-38.4, PRC-38); hersteltaak `Bron: voorgangerstest <item-ID>` met ontdubbelen en koppeling (216-12.5).

### A14 `skills/task-brief/SKILL.md`
- r.3, r.6 ✓ task-planner → Morpheus.
- Loop 1-modus: het itemsjabloon van IP §4 (YAML in een codeblok, aanhalingstekens, criteria als lijst met `afgeleid`, `werkpakket`, `hotspots`, `database`, `contract`, "Afhankelijk van: <item-ID> – <reden>", tekengrens) (215-13.4, 215-13.5).
- `voorbeeld` alleen als het op de basis bestaat; in Loop 2 alleen taken zonder plan; r.39 ✓ "At most one page" weg (215-13.5).
- De pakketregel noemt het manifest (bron voor `--pakket-doel`, SPEC-6).
- r.19 ✓ `omvang`: niet in Loop 1-modus (ASM-134; 218 antwoord 1); Loop 2 zie O8.
- Sectie "Allowlist for `skills_required`" letterlijk laten (T-49).

### A15 `skills/task-allocation/SKILL.md` (nieuw)
- Morpheus, ACT-02.62, 02.11, 03.7: per taak klassen en methoden uit het ontwerpklassediagram met verwijzing, verwachte bestanden, hotspots, `gebruikt_door`, `database`, taakplan, extra DoD, subtaken; "afhankelijk van … omdat …", "mag parallel met" met reden, nooit parallel bij een serie-hotspot; concepten in `.devloop/plan-<slice>/`; graafbestand met `itemplan graaf --concepten … --schrijf`; nieuwe klasse of methode → melden aan Atlas (ASM-147) (215 §4, §7.3, §8).
- Epic-item `<slice>-EPIC` met de DoD van de feature; rijen per afhankelijkheid letterlijk in deel A (216-12.5).
- Taken tellen: meer dan 10 taken met plan → terug naar Atlas (218-4).

### A16 `skills/testplan-economy/SKILL.md`
- Deel A in Loop 1 (ACT-02.63), alleen in het eindbericht; deel B na de bouw (215-13.5).
- Rijen per afhankelijkheid (geen mock, "n.v.t." met reden), voorgangerstest, FAIL-VOORGANGER, twijfel, gemengd, NIET GETEST door de omgeving, SKIP alleen met een groene test zonder mock, featurecriteria in deel A, featuretests bij het afsluiten (216-12.5).

### A17 `skills/conformity-check/SKILL.md`
- ACT-32.4: toets aan de taakbrief (geldige vingerafdruk) en de plandocumenten op de basis-sha; klassen, hotspots, extra DoD; `gebruikt_door` noemt opvolgers; ander epic → planwijziging (ASM-262); XP13 "aanvaardbaar" alleen als geen opvolger op de signatuur steunt (215 §9.1).
- Trace-modus met de DoD van de feature; controle "geen mock" in voorgangerstests; Atlas-modus met de vierde uitkomst van XP13 (216-12.5).

### A18 `skills/verification-before-completion/SKILL.md`
- Uitzondering: uitvoer van de gate-runner (pad en sha) telt als bewijs in ACT-34.3 (216-12.5).

### A19 `skills/question-pack/SKILL.md`, A20 `skills/status-report/SKILL.md`, A21 `skills/decision-log/SKILL.md`
- Bron 214-6.6 met PRC-38: vragenoverzicht als bericht, gesorteerd op gevolg, op de momenten van vraag 15; VR/BES-vorm (ACT-27.6, 27.9, 38.1); parkeerredenen en keuzes, ook "graaf ongeldig (X10)", "vingerafdruk klopt niet (XP23)" met "huidige tekst accepteren" (215 §9.1, vraag 18), "DoD van de feature ongeldig (X8)" (216-12.2) en "feature te groot (X12)" met drie keuzes (218-7.2).
- `status-report`: meting na elke slice (duur, geheugen, storingen; vraag 4); meldingen van pauze en stilstand.
- `decision-log`: BES bij verhogen van N/M (ASM-238).
- `question-pack`: Loop 1-vragen tijdens de bouw als bericht, de planning wacht (215 §5, vraag 9).

### A22 `skills/review-triage/SKILL.md`, A23 `skills/risk-triggers/SKILL.md`
- Alleen de naam: r.3, r.6 (review-triage) ✓ en r.3, r.32 (risk-triggers) ✓ task-planner → Morpheus. In risk-triggers ook "het risico van een vraag beoordelen" (215 §4).

### A24 `skills/stack-dotnet/SKILL.md`, A25 `skills/stack-nextjs/SKILL.md`
- Omgevingsbestand met absoluut pad (`--env-file .env --env-file <pad>`); testscripts starten en wissen hun eigen database met de naam uit `{id}` en wissen bij de start een bestaande database met die naam (217-3; SPEC §2.4, SPEC-6).
- stack-dotnet r.20 ✓ "Run in the hoofdworktree" → de werkmap uit de opdracht, `cd <absoluut pad> && …` (PRC-37 werkregel 5). stack-nextjs idem.
- Testcommando's volgens vragen 43 en 47 (`npx --no-install`, `dotnet test --no-restore`, `dotnet build --no-restore`).
- Hotspotlijst machineleesbaar, serie en registratie (215-13.4; ASM-139), gelijk aan IP §3.5 (zie O11).
- Standaardset snel en volledig per stack, dotnet per testproject (216 §6.3, 216-12.5).

### A26 `TERMS.md`
- r.9 ✓ "task brief written by task-planner" → `itemplan brief` of Morpheus. Nieuwe termen: Morpheus, plan-werkmap, planbranch, vingerafdruk, omgevingsbestand, lopend-merkteken, poortblok, M1..M5, FAIL-VOORGANGER, groottegrens, `grootte-akkoord`, `vrijgave-open`.

### A27 `README.md`
- Status (r.3, "0.1.0, niet geïnstalleerd") en r.10 ✓ agentlijst (Morpheus, backlog-manager, simplicity-guard; poll-subagent weg); r.19 ✓ staging-pad naast het vaste pad, zes werkmiddelen (SPEC-6); r.36 ✓ task-planner → Morpheus.

### A28 `.claude-plugin/plugin.json`
- Versie 0.3.0 → 0.4.0 (agent hernoemd en verwijderd, nieuwe skill). Voorstel, geen bron.

### A29 `/.claude-plugin/marketplace.json` (repo-root)
- r.36 ✓ beschrijving: "agents task-planner en simplicity-guard en 14 skills" → Morpheus, backlog-manager, simplicity-guard, 17 skills.

Ongewijzigd: `simplicity-review`, `simplicity-guard.md`.

---

## B. Agents

### B1 `agents/devloop/agents/task-planner.md` → `morpheus.md` (git mv)
- `name: morpheus` (limiet-poort r.52); beschrijving Loop 1 en Loop 2; `model: sonnet`, `effort: high` (ASM-264); tools erbij Write, Edit, Bash; skills erbij `task-allocation`, `vragen-en-akkoordrondes` (zie O10) (215 §4, 215-13.5).
- Werkwijze Loop 1: ACT-02.62, 02.11, 03.7, graafbestand, sessie met Atlas. Loop 2: ACT-31.3 alleen zonder plan, triage, risico van een vraag (215 §4).
- Grenzen: Write/Edit alleen in de plan-werkmap en `.devloop/plan-<slice>/`; Bash alleen `python3 -I ~/.config/devloop/bin/itemplan.py graaf …` (IP §11 punt 4). r.42 ("You write nothing … No Bash") vervalt.
- Stoppen: meer dan 10 taken met plan → Atlas (218-4).

### B2 `agents/devloop/agents/poll-subagent.md` → verwijderen
- AGT-33 vervalt (214 vraag 51; SPEC-6).

### B3 `agents/devloop/agents/backlog-manager.md`
- r.3 ✓ beschrijving: ook Loop 1 (planbranch, items in Jira, plan-werkmap) (215-13.5).
- r.19 ✓ opdracht: één opdracht per moment M1..M5 met vaste reeks; stoppen bij de eerste afwijking; tellers teruggeven (215 §9.5, 215-13.5).
- r.26 ✓ werkmiddelen: opdrachten `featurebranch`, `maak-plan`, `maak-taak`, `maak-integratie`, `verzet`, `maak-feature`, `opruim`; `taak-merge --remote-bron`/`--push`; niet `installeer` of `controleer` (AGT-08) (SPEC-6, SPEC §11 punt 3).
- r.33 ✓: de installatie gebeurt niet meer in de hoofdworktree; uitzondering voor manifest en lockfile herformuleren.

### B4 `agents/trace/agents/trace.md` (beschermd)
- Loop 1: ACT-02.63 deel A in het eindbericht, geen bestanden (215 §7.3). r.24 ✓ ("testplan na de bouw") verzoenen met deel A vóór de bouw.
- ACT-32.2 en 32.4 in één sessie, hervat met SendMessage (215 §9.6).
- r.48 ✓ werkmap: taak- of featureworktree uit de opdracht, `cd <absoluut pad> && …`; onafgemaakt werk van de eigen taak (PRC-37 werkregel 10) (214-6.6: toets op het pad).
- 216-12.5: deel A per afhankelijkheid en featurecriterium; voorgangerstests in ACT-32.2 met de falende test gecommit bij FAIL-VOORGANGER; featuretests in ACT-34.3; rapportkoppen `## voorganger <item-ID>` en `## <slice>-F<n>`.

### B5 `agents/atlas/agents/atlas.md` (beschermd, apart akkoord: 215-13.5)
- r.44 ✓ "Taken toetsen" → de concepten van Morpheus toetsen in PRC-03 (ASM-83); nieuwe klassen die Morpheus meldt opnemen (ASM-147); sessie met Morpheus via `architect-clarification` (215 §4).
- r.31 ✓ en r.101 ✓ (documenten onder `docs/`): in Loop 1 in de plan-werkmap met het absolute pad uit de opdracht, nooit in de hoofdworktree (ASM-142).
- r.40 ✓ sliceplan met kolom "hangt af van slice"; groottegrens en route "slice te groot" (218-4).
- r.46 ✓ Loop 2: ACT-32.5 met de vierde uitkomst van XP13 (216) en "aanvaardbaar alleen zonder opvolger op de signatuur" (215 §9.1).

### B6 `agents/neo/agents/neo.md`, `neo-licht.md`, `neo-diep.md` (beschermd; alleen toets, 214-6.6)
- r.57 / r.46 / r.43 ✓ werkmap met absoluut pad staat er al. Te toetsen: `cd <absoluut pad> && …`; onafgemaakt werk van de eigen taak (werkregel 10) naast "stop bij vreemde wijzigingen"; ACT-33.12 merge in de taakworktree; conflict bij ACT-30.12 in de featureworktree (215 §9.1 stap 3); commit per TDD-stap (vraag 48). Advies: via de opdracht; alleen wijzigen als een regel botst.

### B7 `agents/socrates/agents/socrates.md` (niet beschermd; toets)
- r.31 ✓ documentlocaties relatief: in Loop 1 de plan-werkmap (215 §7.1 punt 2). Advies: via de opdracht van `regie` (absoluut pad); alleen wijzigen als dat niet volstaat.

---

## C. Loop 1-skills (plugins socrates en atlas) en overige

### C1 `agents/socrates/skills/regie/SKILL.md`
- Keten met Morpheus (ACT-02.62, 02.11, 03.7), Trace deel A (ACT-02.63), AGT-32 in Loop 1 (ACT-02.60, 64, 66, 67), plan-werkmap met absolute paden, PRC-03 op de concepten, G-02.17-routes, ingang planwijziging (215 §7.3, §7.4).
- Vragen tijdens de bouw als bericht (vraag 9); key `PLAN-<slice>` in de beschrijving van Loop 1-agents (215 §9.1).
- GOV-17 met "toch bouwen" (218 vraag 5); ACT-02.54 (218-4).
- Restpunten DL (tabel Skills): r.10, r.44-47, r.59 (CHG-081/082). Zie O12.

### C2 `agents/socrates/skills/backlog-regie/SKILL.md`
- G-02.8 → ACT-02.66; uitbreidingslijst eerst in `.devloop/` (215-13.4); ACT-02.17 afsluiting in `.devloop/` (215 §7.3).
- ACT-02.54 met `itemplan graaf` en `vergelijk` op de concepten: graaf, secties, tekengrens, allowlists, testrij per criterium, epic-item; G-02.17 (215 §7.3; 216-12.5).
- Groottegrens: `taken_met_plan` ≤ 10 (zie O6); planregels als signaal in het GOV-18-commentaar met het letterlijke telcommando (vaste telregel, 218 r.12) (218-4).
- ACT-02.61 terugleescontrole met `itemplan vergelijk`, vingerafdruk (215 §7.1 punt 5).
- Restpunten DL (CHG-081/082: Jira in plaats van `docs/backlog/`, ritme eruit). Zie O12.

### C3 `agents/socrates/skills/vragen-en-akkoordrondes/SKILL.md` en C4 `agents/atlas/skills/vragen-en-akkoordrondes/SKILL.md` (identiek houden, B-47)
- Sessie Morpheus–Atlas per slice; de hoofdsessie bundelt de vragen; contextverslag in de plan-werkmap; vragen tijdens de bouw als bericht, de planning wacht (215 §4, §5 vraag 9; 215-13.5). Zie O5.

### C5 `agents/atlas/skills/architect-implementation-plan/SKILL.md` (gedragstoets)
- Werkpakketten met inhoudelijke afhankelijkheden; klassediagram volledig per slice (ASM-133); kolom "hangt af van slice" nalopen; toets op de concepten in PRC-03 (215-13.5, §7.3).
- §8 per use case met `S<n>` en markering `WP-<n>` of `feature`; toets van het epic-item en van de n.v.t.-redenen (216-12.5).
- Hoogstens 10 werkpakketten per slice, richtlijn circa 4000 regels inclusief plandocumenten, route "slice te groot" (218-4).
- Restpunten DL (CHG-082: frontend/backend per scherm, ~400 regels, r.150-159, 171, 196, 199, 200). Zie O12.

### C6 `agents/atlas/skills/architect-vertical-slices/SKILL.md`
- Kolom "hangt af van slice" (ACT-01.16, ACT-02.5) (215 §7.3); groottegrens, "slice te groot", uitgang "toch bouwen" bij GOV-17 (218-4, vraag 5).

### C7 `agents/atlas/skills/architect-componentontwerp/SKILL.md`
- Genoemd in 215-13.5 zonder inhoud. Afgeleid uit 215 §4: per werkpakket de klassen of modules als naam met verwijzing. Zie O7.

### C8 `agents/atlas/skills/architect-clarification/SKILL.md`
- Antwoorden op de gebundelde vragen van Morpheus in de sessie; een antwoord dat het model wijzigt → G-02.17 → ACT-02.9 (215 §4).

### C9 `agents/atlas/skills/uml-class-diagram/SKILL.md`
- Filter per werkpakket (215-13.5); volledig per slice (ASM-133); klassen opnemen die Morpheus meldt (ASM-147).

### C10 `agents/atlas/skills/ontwerp-controle/SKILL.md`
- Rij Implementatieplan: werkpakketten met afhankelijkheden, kolom "hangt af van slice", graafbestand (215 §5). Advies: ook de groottegrens (218) controleren. Restpunt DL: ASM-130 (CHG-082).

### Overige plugins
- `agents/sentinel/skills/design-drift`: geen wijziging (zie O4). `agents/sentinel/**` verder niets.
- `agents/neo/skills/skill-router`: geen bron in CHG-214..218.

---

## 2. Volgorde en afhankelijkheden

1. **Akkoorden vooraf:** Carlo op deze lijst; apart per beschermd bestand (B4, B5, B6); antwoorden op O2, O3, O6, O9, O12.
2. **Morpheus en AGT-33 in één bewerking** (B1, B2 met alle verwijzingen), anders verwijst de plugin naar een agent die niet bestaat. Bestanden die "task-planner" of "poll-subagent"/"AGT-33" noemen (grep ✓):
   - **Fase 4 (wijzigen):** `agents/devloop/agents/task-planner.md`, `poll-subagent.md`; `agents/devloop/README.md` (r.10, 36); `agents/devloop/TERMS.md` (r.9); `skills/dev-loop-orchestration/SKILL.md` (r.16, 17, 42, 43); `references/build.md` (r.7); `references/local-files.md` (r.14); `references/review.md` (r.14, 31, 32); `skills/jira-taakstroom/SKILL.md` (r.76); `skills/pr-lifecycle/SKILL.md` (r.30); `skills/review-triage/SKILL.md` (r.3, 6); `skills/risk-triggers/SKILL.md` (r.3, 32); `skills/task-brief/SKILL.md` (r.3, 6); `.claude-plugin/marketplace.json` (r.36); `werkmiddelen-staging/stap6-toestemmingen/README.md` (r.36).
   - **Fase 6 (model):** `docs/dev-loop/organisatie/register.yaml`, `ORGANISATIE.md`, `overzichten/{agent-skillmatrix,activiteit-skillmatrix,verantwoordelijkheden}.md`, `eindontwerp.html`, `processen/PRC-33`, `PRC-37`, `open-vragen.md`, `doorvoerlijst.md`; `docs/dev-loop/10-adr/ADR-007`; model 1.0 `organisatie/register.yaml`.
   - **Niet wijzigen (historisch, vervallen of code die al klopt):** `docs/dev-loop/0*.md`, `03-proces/*`, `BOUWPLAN.md`, `CONTROLE*.md`, `GOEDKEURING-*`, `REVIEW-PROCES.md`, `B3a-*`, `B7-B9-*`, `VOORSTEL-MARKETPLACE-DEVLOOP.md`, `devloop-proces.html`, `agents-staging/`, `skills-staging/`, `werkmiddelen-staging/{devloop-plugin,b4-pakket,padhook}/`, `HERSTEL-NA-REVIEW.md`, `REVIEW-*.md`, `organisatie/controle/*`, `organisatie/voorstel*.md`, `organisatie/eindontwerp-voorstel-*.html`, `organisatie/voorstel-model-chg081.md`, `limiet-poort/SPEC.md` en `test_limiet_poort.py`.
3. **`task-allocation` (A15) vóór `morpheus.md` (B1)**, want het agentbestand laadt de skill.
4. **Eén contract tussen vier bestanden:** `dev-loop-orchestration` (A1-A10) ↔ `jira-taakstroom` (A13) ↔ `pr-lifecycle` (A11) ↔ `backlog-manager.md` (B3): bundels M1..M5, labels, wie welk werkmiddel draait. Samen schrijven en samen toetsen.
5. **`too_big`-route (ASM-255) gelijk** in A1 r.64, A4, A5, A6, A11, A12.
6. **Stack-skills (A24, A25) vóór de allowlist van de pilot** (fase 5): de standaardset is de terugval als `gates_snel` ontbreekt.
7. **Loop 1 (C) na A13-A15 en B1**: `regie`/`backlog-regie` verwijzen naar Morpheus, `task-allocation` en de Loop 1-opdrachten van AGT-32. C3 en C4 in één bewerking.
8. **D1 en D2 als laatste**, na de skills (de commando's in de skills bepalen de regels); Carlo kopieert D1 naar `~/.config/devloop/`.
9. **Gelijkheidstoets per skill** (werkregel 7b) direct na elke bewerking; gedragstoets bij A1, C3/C4, C5.

## 3. Niet in fase 4

**Fase 5 (proef):**
- Proef 1 met één feature en 2 bouwers (214-6.1, OPEN-232, OPEN-234 met punt 18, ASM-264/265 metingen, OPEN-237, OPEN-238, SPEC §8 P-01..P-12), met D2 en testdrempels.
- Allowlist van de pilot met `omgeving`, `gates_snel`, `gates_volledig` (akkoord Carlo op de letterlijke commando's).
- Proef 1b met twee features vóór PRC-35 aan gaat (214-6.1b).
- Hooks, statusLine, `autoContinueAtUsageLimit`, CronCreate, `limiet-poort stand`/`sessie` en de weigerregel op `~/.config/devloop/**` naar D1: **pas na de proef** (214-6.4; LP §9).
- Start N = 2, M = 2 (214-6.8); verhogen alleen op besluit (vraag 5).

**Fase 6 (model en ADR's):** register 0.14 met ASM, OPEN, `vorige_namen`, sha256 van de werkmiddelen; PRC-37, 38, 27, 25 naar 1.0; PRC-30..36 bijgewerkt; overzichten, `ORGANISATIE.md`, `wijzigingen.md`, `bevindingen.md`, `eindontwerp.html`; model 1.0 (CHG-084, 085, 086); ADR-007, 008, 009, 010 (Atlas); `bpmn-modelcontrole` (214-6.2/3/7/9; 215-13.1-3, 13.7; 216-12.1/2/4; 218-7.1/2/3).

**Werkmiddel-code (buiten fase 4):** `itemplan` met `taken_met_plan` (218-7.3; zie O6).

## 4. Onduidelijkheden en tegenstrijdigheden (met advies)

| # | Punt | Bronnen | Advies |
|---|---|---|---|
| O1 | 214-6.5 noemt smalle regels (`review-poll.py poll:*`, `worktree-lifecycle.py installeer:*`); SPEC-6 zegt "niets wijzigen", de bestaande brede regels dekken alles | 214-6.5; SPEC-6 | Brede regels laten staan. Regels gelden voor de hele sessie, dus smaller per agent kan toch niet. |
| O2 | 214-6.5 zet hooks, `autoContinueAtUsageLimit` en deny `claude:*` in de loop-instellingen zonder moment; 214-6.4 en LP §9: hooks en statusLine pas na de proef | 214-6.4/6.5; LP §9 | Splitsen: deny `claude:*` nu in D1; het limiet-poort-blok alleen in D2 (proef) en na de proef in D1. |
| O3 | Weigerregels ASM-142 op `docs/**` in de hoofdworktree: gelden ze ook voor de eerste analyse (PRC-01, nog geen plan-werkmap) als die in dezelfde sessie met `instellingen-loop.json` draait? Padsyntax niet bewezen | 215 r.198, r.721 | Loop 1 altijd via de plan-werkmap (215 §7.1). Carlo bevestigt dat PRC-01 ook zo loopt, of PRC-01 draait zonder deze instellingen. Syntax toetsen in P-10. |
| O4 | `design-drift`: 215 §9.1 "ongewijzigd", maar 215 §10 (r.678) en 215-13.5 "uitbreiden" | 215 | Ongewijzigd; de extra toets (klassen, hotspots, extra DoD) zit in `conformity-check`. |
| O5 | `vragen-en-akkoordrondes`: DL tabel Skills "vervalt: geen uitbreiding" tegenover 215-13.5 "uitbreiden" | DL; 215-13.5 | 215 is later en goedgekeurd: uitbreiden. DL-rij bijwerken in fase 6. |
| O6 | `taken_met_plan` staat niet in `itemplan` (SPEC en geïnstalleerde code: 0 treffers ✓), terwijl `backlog-regie` en X12 erop leunen | 218-4, 218-7.3 | Eerst de kleine itemplan-wijziging bouwen met Sentinel-review (aparte stap, zoals 4E). Tot dan geen skilltekst die het veld noemt, of tijdelijk tellen in de concepten. |
| O7 | `architect-componentontwerp` staat in 215-13.5 zonder inhoud | 215-13.5 | Alleen "klassen of modules per werkpakket, als naam met verwijzing" (215 §4); anders laten. Atlas bevestigt. |
| O8 | `omvang` in `task-brief` Loop 2 (taken zonder plan): ASM-134 en 218 antwoord 1 ("schatting per taak: nee") tegenover r.19 (signaal boven ~400, B-203 C2) | 215 §8; 218 §6; DL stap 8 C2 | Weg uit Loop 1-modus; in Loop 2 laten als signaal (218 noemt `task-brief` niet). Carlo bevestigt. |
| O9 | Werkregel 7b (elke gewijzigde skill naar Engels) tegenover DL stap 14 (socrates/atlas pas na stap 12 vertalen, eigen voorstel en akkoord per plugin) | DL 7b, 14 | Vraag aan Carlo. Advies: C-skills nu in het Nederlands wijzigen, met gelijkheidstoets; vertalen in stap 14. |
| O10 | Morpheus (plugin devloop) laadt `vragen-en-akkoordrondes`, die alleen in de plugins socrates en atlas staat; of een agent een skill uit een andere plugin voorlaadt, is niet bewezen. Ook `planning-and-task-breakdown` (U7) blijft extern | 215 §4; devloop/README r.36 | Volledige naam (`socrates:vragen-en-akkoordrondes`) en een proefpunt in fase 5. |
| O11 | Hotspotlijst: 215-13.4 wil serie en registratie in de stack-skills; `itemplan` heeft een ingebouwde, ruimere serielijst en gebruikt registratiebestanden niet; de plek van het projectbestand `--hotspotlijst` staat nergens | 215-13.4; IP §3.5 | Stack-skills nemen de lijst van IP §3.5 letterlijk over (code is leidend); registratie als tekstregel voor gedeelde bestanden; projectbestand voorstellen als `~/.config/devloop/hotspots-<project>.json`, akkoord Carlo. |
| O12 | `regie`, `backlog-regie`, `architect-implementation-plan`, `ontwerp-controle` (en `regelbestanden-en-kwaliteitslat` r.34) missen nog de wijzigingen van CHG-081/082 (DL tabel Skills; bv. `backlog-regie` 0 keer "Jira" ✓). Zonder die wijzigingen botst de CHG-215-tekst met de rest van de skill | DL | Meenemen in fase 4, in dezelfde bewerking; Carlo bevestigt de grotere omvang. |
| O13 | Naam van de planbranch: `plan-<slice>` (215 §7.1) tegenover "volgens het push-hookpatroon, in de pilot met een nummer" (215-13.4; ADR-008 pilot `task/<nummer>-<naam>`) | 215 | Skills nemen het patroon van het project; de werkmap blijft `.worktrees/plan-<slice>`. Pilotnaam vastleggen in fase 5 (P-09). |
| O14 | Waar staan N en M? "Als instelling" (vragen 1-2) tegenover "vastgelegd als BES" (ASM-238) | 214 §7, ASM-238 | De laatste BES is de bron, standaard 2/2; `dev-loop-orchestration` leest die. Geen nieuw bestand. |
| O15 | `git switch:*` blijft toegestaan, terwijl de hoofdworktree volgens werkregel 5 altijd op de basisbranch staat | D1; PRC-37 | Laten tot de proef; weghalen als niets het gebruikt. |
| O16 | WIJZIGINGEN-SPEC §2.6 noemt nog "40 hex-tekens" voor `maak-integratie`; na 4E 40 of 64 | SPEC §2.6; 4E | Skills schrijven "sha (40 of 64 hex)"; SPEC-tekst bijwerken in fase 6. |
| O17 | De verwijzing "CHG-218 §7.3" bestaat niet: §7 heeft punten 1-4 | 218 §7 | Gelezen als §7 punt 3 (ADR en itemplan; niet fase 4, zie O6) en punt 4 (skills = §4). |

## 5. Telling
- **D:** 4 bestanden (D1, D2 nieuw, D3, D4 nieuw en optioneel), plus 6 optionele README-statusregels (D5).
- **A:** 30 bestanden (waarvan 1 nieuw: `task-allocation`), plus 2 voorgestelde nieuwe references.
- **B:** 9 bestanden (1 hernoemd, 1 verwijderd, 1 gewijzigd, 5 beschermd, 1 alleen toets).
- **C:** 10 bestanden (plus `regelbestanden-en-kwaliteitslat` als restpunt van O12).

## 6. Besluiten hoofdsessie (2026-12-20)

Carlo gaf op 2026-12-20 de opdracht fase 4 zonder tussenstops door te voeren ("kun je automatisch door blijven gaan tot taak 4 is afgerond"). Daarom gelden de adviezen van §4 als besluit, behalve waar hieronder anders staat. Elk besluit staat in het eindverslag aan Carlo; hij kan het terugdraaien.

- O1-O2, O4-O8, O10, O13-O17: advies gevolgd.
- O3: weigerregels ASM-142 zoals in de bron, gelden alleen in de loop-instellingen; de padvorm wordt in de proef (fase 5) getoetst. Vraag aan Carlo in het eindverslag.
- O6: `taken_met_plan` wordt eerst in itemplan gebouwd (hoofdsessie, tests, Sentinel-review), zoals fase 4E.
- O9: skills van de plugins socrates en atlas blijven Nederlands; vertalen in stap 14.
- O11: de itemplan-lijst is leidend; plek van het projectbestand: `.devloop/hotspots.json` in de projectrepo (voorstel, Carlo bevestigt in het eindverslag).
- O12: achterstand CHG-081/082 meenemen, beperkt tot wat de bronnen noemen.
- Beschermde agents (B4 trace, B5 atlas, B6 neo): regel 0.2 blijft gelden. De nieuwe tekst komt als voorstel in `docs/dev-loop/organisatie/fase4-beschermd/<bestand>.md` (volledige nieuwe tekst plus korte lijst wijzigingen met bron); het agentbestand zelf verandert pas na Carlo's akkoord per bestand.
- itemplan CHG-216 (Sentinel-review OPMERKINGEN, alleen P3, verwerkt): drie keuzes van de bouwer gelden en gaan mee in de aanvulling op ADR-010 (fase 6, Atlas): (a) een epic met yaml zonder vingerafdruk-commentaar en zonder lokale kopie geeft `vingerafdruk_ontbreekt`, niet `oud_epic` (strenger dan de letterlijke ASM-272); (b) precies één rij per afhankelijkheid wordt alleen in de conceptmodus afgedwongen; (c) item-ID's op `-EPIC` zijn gereserveerd. AC-dekking (`--acs`) loopt via het AC-ID, niet via de tekst (SV-1).
- Telregel planregels: `git diff --shortstat` zonder pipe in plaats van `--numstat` (zelfde totaal; toegestaan door `Bash(git diff:*)`); tekst van CHG-218 bijwerken in fase 6.
