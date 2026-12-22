# Voorstel CHG-213: werkmiddelen vóór de eerste run (gate-runner, memory-check, ui-gates, oude kopieën)

| | |
| --- | --- |
| Status | Goedgekeurd (2026-12-15, Carlo), versie 0.3: vraag 1-4 volgens advies. Verwerkt in register.yaml v0.13 (B-205), PRC-31 1.2, PRC-32 1.3, PRC-36 1.2, doorvoerlijst 0.13 (2026-12-15); §5-6 bij de hoofdsessie (doorvoerstap 11b, bezig) |
| Verwerkt in 0.3 | Nacontroles van Atlas en socrates-licht op 0.2: Neo erft de browsertools net als Trace (A4, vraag 4); opruimen eerlijk onderbouwd; `instellingen-asp-facturen.json` met controle; vraag 1 en 3 scherper; vaste aanroep met `--allowlist` en `--gate secret-scan` indien aanwezig; basis bij ACT-32.8 na een goedgekeurde scriptwijziging; secret-scan via het label `secret-scan`; route zonder startpunt-sha; vangnet `<project>` in het script; "alleen localhost" is een afspraak |
| Verwerkt in 0.2 | Toets van Atlas (basis per aanroep, schone werkmap, logmap per poging, uitslag uit JSON, `valideer` bij de DoR, AFWIJKING, secret-scan, storing bij geheugentekort, ADR-008, stap 11c, Trace en de browser) en controle van socrates-licht op 0.1 (allowlist alleen uit `~/.config/devloop/`, akkoord van Carlo per allowlist, schermcontrole lichter, doorvoerlijst, X9, "Niet geraakt") |
| Rust op | `register.yaml` 0.12 (Goedgekeurd 2026-12-15, B-204); `processen/PRC-31` 1.1, `PRC-32` 1.2, `PRC-36` 1.1; `doorvoerlijst.md` 0.12; skills en README's in `agents/devloop/` op commit e06e06a; `agents/trace/agents/trace.md`; `agents/neo/agents/neo.md`, `neo-licht.md`, `neo-diep.md`; `10-adr/ADR-008-branch-en-pr-model.md`; `werkmiddelen-staging/stap6-toestemmingen/README.md` en `instellingen-loop.json` (Goedgekeurd 2026-12-15) |
| Aanleiding | Opdracht van de hoofdsessie (2026-12-15), op verzoek van Carlo: drie gaten vóór doorvoerstap 12 |
| Bron (gelezen 2026-12-15) | register r.101, 122, 125, 140-144, 159-173, 216, 245, 374-375, 379, 384, 391, 434, 526, 584-585, 593, 639, 677, 811; `PRC-31` r.2, 24, 61, 123; `PRC-32` r.2, 24, 112; `PRC-35` r.36, 39; `PRC-36` r.2, 13, 28, 96; `doorvoerlijst.md` r.3, 65, 86, 88, 94-96; `04-gates` G-03, G-05, G-09; ADR-008 r.26, 34; `trace.md` r.6, 20, 26; `neo.md` r.6, 44, `neo-licht.md` r.6, `neo-diep.md` r.6; skills (§5); `werkmiddelen-staging/gate-runner/` (README, `gate-runner.py` r.81-125, 178-242), `HERSTEL-NA-REVIEW.md`, `TESTUITSLAG-B7-B8.md`, `V21-UITKOMST.md` r.18, 22-24; `~/.config/devloop/` (Glob, regeltellingen); toets van Atlas, controle van socrates-licht en hun nacontroles op 0.2 (via de hoofdsessie, 2026-12-15) |
| Datum | 2026-12-15 |

**Legenda.**
- **Codes:** CHG wijziging · B besluit van Carlo · PRC proces · ACT stap · GOV akkoordmoment van Carlo · ROL rol · AGT agent · CAP capability · ASM aanname · OPEN open vraag · PRP voorstel · X beslispunt in een procesbeschrijving · G-03/G-05/G-09 gates uit pakket 1 (geheugencheck, gate-runner, UI-ontwerp) · D25 doel eenvoud · r. regelnummer.
- **Wie:** ROL-01 Carlo · ROL-02 regie · AGT-08 hoofdsessie · AGT-29 Sentinel lokaal · AGT-30 Neo · AGT-31 Trace · AGT-32 backlog-manager.
- **Uitslag** = het JSON-veld `uitslag` van de gate-runner: `GROEN`, `ROOD`, `INFRASTRUCTUUR`, `GEWEIGERD`, `AFWIJKING` of `FOUT`.
- **Storing** = geen herstelronde, herplannen via ACT-31.10: uitslag `INFRASTRUCTUUR` (time-out, signaal zoals exit 137, programma niet gevonden), een `ROOD` met een geheugen- of crashmelding in het log (§4.6), of exit 1 zonder JSON.
- **Allowlist van het project** = `~/.config/devloop/allowlist-<project>.json`, `<project>` = mapnaam van de hoofdworktree (zoals `allowlist-asp-facturen.json`).
- **[vN]** = rij hangt af van vraag N in §7.

## 1. Probleem (feiten)

1. **gate-runner** bestaat in `werkmiddelen-staging/gate-runner/` (15 tests, groen) en als kopie in `~/.config/devloop/bin/gate-runner.py` (246 regels, gelijk aan staging volgens de hoofdsessie). Twee reviews door AGT-29 op 2026-12-10 (`HERSTEL-NA-REVIEW.md`: P2-9 opgelost, tweede ronde zonder bevinding voor gate-runner); daarna niet gewijzigd en niet opnieuw gebouwd in stap 7. Niet bewezen: een echte `dotnet`- of `npm`-run (`TESTUITSLAG-B7-B8.md` r.41). Niet gebouwd: coverage-delta, secret-scan als ingebouwde gate (README r.15).
2. De skills roepen hem aan (`dev-loop-orchestration` r.21, `build.md` r.22, `test.md` r.12, `pr-lifecycle` r.21-23, `local-files.md` r.15), maar als `gate-runner run …`, niet in de vaste vorm. Hij staat niet in de regel met het vaste pad (`dev-loop-orchestration` r.79), niet in `instellingen-loop.json` en niet in de stap6-README.
3. **Past bij model 0.12:** `--worktree` is alleen de werkmap van de commando's (`gate-runner.py` r.181, 206, 226); in de hoofdworktree is dat het pad van de hoofdworktree. Het script hoeft daarvoor niet te veranderen.
4. **Gaten in de skill rond de gate-runner:**
   - (a) De uitslagen `GEWEIGERD`, `AFWIJKING` en `FOUT` (exit 2) hebben geen route in `build.md` r.22.
   - (b) Commando's buiten de ingebouwde lijst (bijvoorbeeld `dotnet build api`: alleen `.sln/.csproj`-paden mogen, README r.9) en `stack: overig` (`build.md` r.10-11) worden zonder `--allowlist` geweigerd. Voor asp-facturen bestaat een allowlist, maar de skill geeft hem niet mee.
   - (c) De secret-scan draait de hoofdsessie "zelf" (`build.md` r.22), zonder toestemmingsregel.
   - (d) `--basis` bepaalt welke `package.json`-scripts gelden (r.47-79). Met de basis van het epic geeft elk script dat een eerdere taak van dezelfde feature wijzigde een valse `AFWIJKING`.
   - (e) Logbestanden worden nooit overschreven (r.227-228): een tweede run in dezelfde logmap geeft `GEWEIGERD`.
   - (f) Een commando in `exact` slaat alle controles over (r.83-84), ook die op de basis.
5. **Risico van de allowlist:** de regel `Bash(python3 -I ~/.config/devloop/bin/gate-runner.py:*)` staat elke waarde van `--allowlist` toe. Een JSON-bestand dat een bouwer in de repo zet, zou zo elk programma laten draaien (controle socrates-licht).
6. **memory-check** (register r.160, status nieuw; ACT-31.1, ACT-32.1, PRC-35 X9; ASM-228; G-03) bestaat niet. De skills roepen hem aan in ACT-31.1, ACT-31.6, ACT-32.1, ACT-32.8, ACT-34.3, ACT-36.5 en X9 (`build.md` r.5, 22; `test.md` r.5, 12; `feature.md` r.7; `ui-route.md` r.8; `parallel.md` r.8). Hij is een stoppunt in stap-modus (`dev-loop-orchestration` r.25), een grens (r.68) en staat in GOV-37 `ook_bij` (r.593) en ADR-008 r.26 en 34. Bij de eerste run zou de loop dus bij elke stap vragen of hij zonder dit werkmiddel mag doorgaan (`build.md` r.5).
7. G-03 komt uit pakket 1 (m03, m05), waar features parallel liepen. In 0.12 loopt één feature tegelijk in de hoofdworktree; parallel werk (PRC-35) pas na de proef van stap 13. Een geheugentekort tijdens een stap is al een storing (`build.md` r.21; INFRA bij een signaal).
8. **ui-gates** (register r.170, status nieuw; ACT-36.5: a11y, 3 viewports, console, budget) bestaat niet. Een script vraagt een browser met axe en Lighthouse: pakketten, tests en review. `browser-testing-with-devtools` (register r.245, onbekend; gebruiker AGT-08) dekt screenshots, console, de toegankelijkheidsboom en de a11y-audit van Lighthouse via de Chrome DevTools-koppeling. Die koppeling is nergens geïnstalleerd: niet in `~/.claude/settings.json`, niet in `installed_plugins.json` en niet in `~/.claude.json` (Atlas las daar de namen). Wie de dev-server start en met welk commando, staat nergens; dat commando draait code van de bouwer buiten de controle van de gate-runner.
9. **Trace, Neo en de browser:** het register zegt bij AGT-30 (r.122) en AGT-31 (r.125) "disallowedTools mcp__* (PRP-245)". Maar `trace.md`, `neo.md`, `neo-licht.md` en `neo-diep.md` weigeren in r.6 alleen de Atlassian-tools. `trace.md` r.20 en 26 en `neo.md` r.44 noemen `browser-testing-with-devtools`. Na de installatie van de koppeling kunnen Trace en de drie Neo-varianten de browsertools dus gebruiken. De toestemmingsregels voor MCP-tools filteren waarschijnlijk niet op URL (Atlas).
10. **`~/.config/devloop/bin/`** bevat:
    - `gate-runner.py` (gelijk aan staging);
    - `worktree-lifecycle.py` (198 regels), ouder dan de versie in staging (282 regels, stap 7);
    - de vervallen of niet te activeren werkmiddelen `hook.py`, `integrity-check.py`, `state-and-event-log.py` en `regels-opruimen.py`, plus `__pycache__/` (register r.162, 173; doorvoerlijst r.88).

    `taak-merge.py` en `review-poll.py` staan er nog niet (installeren is open, doorvoerlijst stap 6). In `~/.config/devloop/` staan verder:
    - `instellingen-asp-facturen.json` (B4, vervangen door `instellingen-loop.json`; staat `python3 -I ~/.config/devloop/bin/*:*` toe);
    - `allowlist-asp-facturen.json` (invoer voor de gate-runner);
    - `regels/` en `hook-besluiten.jsonl` (gegevens van de padhook en bewijs van de B10-proef, `B10-UITSLAG.md` r.56).

## 2. Beoordeling (eenvoudsregel D25: bestaat het al, kan het weg?)

| Werkmiddel | Bouwen | Vervangen | Laten vervallen | Advies |
| --- | --- | --- | --- | --- |
| gate-runner | gebouwd, gereviewd, 15 tests | — | nee: G-05 en de CI op taak-PR's (ASM-222) rusten erop | **houden en toestaan**, na één kleine wijziging: `--allowlist` alleen uit `~/.config/devloop/` (test, review door AGT-29); de skill in de vaste vorm met de invulling van §4 [v1] |
| memory-check | klein script, plus tests, review, toestemming en een extra stoppunt per stap | de storingsregel en INFRA bestaan al | ja, voor de gewone loop; X9 blijft voor parallel werk, vorm bij stap 13 (OPEN-231); parallel werk start niet vóór dat besluit | **vervallen** [v2] |
| ui-gates | browser, axe, Lighthouse, pakketten, tests, review | `browser-testing-with-devtools` in de hoofdsessie; oordeel blijft bij Trace (ACT-36.6). Lichter: a11y via de toegankelijkheidsboom en de Lighthouse-a11y van de devtools; budget alleen bij een grens in `CONSTRAINTS.md` | nee: zonder screenshots kan Trace niet reviewen | **vervangen**: ACT-36.5 wordt een taak van AGT-08; koppeling installeren vóór de eerste schermtaak (stap 11c) [v3] |
| browser voor Trace en Neo | — | — | — | **zo laten**: Trace en de drie Neo-varianten mogen de leestools van de koppeling gebruiken, Neo bij frontendwerk (`neo.md` r.44). Zelfde afspraken: alleen localhost, geen `evaluate_script`, geen invoertools; de dev-server start alleen de hoofdsessie. De agentbestanden veranderen niet; het register volgt de bestanden [v4] |
| oude kopieën | — | `worktree-lifecycle.py` door de versie uit stap 7 | vervallen scripts, `__pycache__`; `instellingen-asp-facturen.json` met controle (§6) | **opruimen bij de go van stap 11b**. Dat volgt uit niet-activeren (B-200 C13, B-202) en vervallen (B-200 C25, CHG-208). Voor `instellingen-asp-facturen.json` is er geen besluit: technische opruiming, alleen als Carlo bevestigt dat hij het niet meer met `--settings` gebruikt. Gegevens (`regels/`, `hook-besluiten.jsonl`, `allowlist-asp-facturen.json`) blijven |

## 3. Geraakte rijen

### 3.1 `register.yaml`

| # | ID of rij | Huidige tekst (kern) | Nieuwe tekst |
| --- | --- | --- | --- |
| A1 | `meta` | versie "0.12"; status en wijziging tot CHG-212 | versie "0.13"; erbij `wijziging_chg213`: "Werkmiddelen vóór de eerste run: gate-runner leest --allowlist alleen uit ~/.config/devloop/ en is toegestaan op het vaste pad; basis per aanroep (startpunt van de taakbranch, bij ACT-32.8 merge-sha^2), schone werkmap, logmap per poging, uitslag uit JSON, valideer bij de DoR, route bij exit 2 en AFWIJKING, secret-scan als gate; memory-check vervallen (geheugentekort = storing; X9 bij parallel werk volgt uit de proef van stap 13, OPEN-231); ui-gates vervallen, ACT-36.5 is een taak van AGT-08 met browser-testing-with-devtools (stap 11c); Trace mag de browser gebruiken; oude kopieën in ~/.config/devloop/ opgeruimd. OPEN-231 nieuw. PRC-31 naar 1.2, PRC-32 naar 1.3, PRC-36 naar 1.2. Bron: voorstel-chg-213.md v<versie bij akkoord>."; status: "Goedgekeurd (<datum>, ROL-01): wijziging CHG-213 (B-205) doorgevoerd op versie 0.12. Daarvoor: …" (rest ongewijzigd) |
| A2 | `as_is`, nieuw feit (na r.144) | — | tekst "De Chrome DevTools-koppeling (MCP) die browser-testing-with-devtools nodig heeft, is niet geïnstalleerd: niet in ~/.claude/settings.json, ~/.claude/plugins/installed_plugins.json en ~/.claude.json."; label feit; bron "Grep door AGT-02 en lezing door Atlas, 2026-12-15"; wijziging: CHG-213 [v3] |
| A3 | ROL-02 verantwoordelijkheid (r.101) | "… laat werkmiddelen draaien (gate-runner, memory-check, ui-gates), …" | "… laat de gate-runner draaien, doet de UI-gates in de browser (ACT-36.5) en start daarvoor de dev-server, …"; bron erbij "CHG-213"; wijziging: CHG-213 [v2, v3] |
| A4 | AGT-30 `chg208` (r.122), AGT-31 `chg208` (r.125) | beide "… disallowedTools mcp__* (PRP-245)" | AGT-30: "… disallowedTools: de Atlassian-tools (neo.md, neo-licht.md, neo-diep.md r.6, stap 9); de leestools van de browserkoppeling (stap 11c) mag hij gebruiken bij frontendwerk (neo.md r.44), alleen localhost, geen evaluate_script of invoertools, start de dev-server niet zelf (CHG-213); geldt ook voor AGT-20 en AGT-21". AGT-31: "… disallowedTools: de Atlassian-tools (trace.md r.6, stap 9); de leestools van de browserkoppeling (stap 11c) mag hij gebruiken bij de design review, met dezelfde afspraken (CHG-213)"; wijziging: CHG-213 [v4] |
| A5 | werkmiddel `gate-runner` (r.159) | status: nieuw; doel: "lint, types, build, suite, secret-scan, coverage-delta met logverwijzing (G-05); …" | status: "uitbreiden (CHG-213): --allowlist alleen als het echte pad onder ~/.config/devloop/ ligt en de bestandsnaam allowlist-<basename van het echte pad van --worktree>.json is, met test en review door AGT-29; daarna toegestaan in de loop-sessie op ~/.config/devloop/bin/gate-runner.py. Eerder gebouwd in staging (B8, 15 tests; twee reviews door AGT-29, 2026-12-10)"; doel: "controlecommando's van de taakbrief (lint, types, build, suite) met logverwijzing (G-05); --worktree = de hoofdworktree (ADR-008), in PRC-35 de worktree; --basis = startpunt van de taakbranch, bij ACT-32.8 merge-sha^2, na een door ROL-01 goedgekeurde scriptwijziging die commit; commando's buiten de ingebouwde lijst en de secret-scan via de allowlist van het project, letterlijk door ROL-01 goedgekeurd; coverage-delta niet gebouwd ('niet gemeten' tenzij het project hem meet); op taak-PR's ook de CI als die daar niet draait (ASM-222)"; bron erbij "CHG-213"; wijziging: CHG-213 [v1] |
| A6 | werkmiddel `memory-check` (r.160) | status: nieuw; gebruikt_in: [ACT-31.1, ACT-32.1, PRC-35 X9] | status: "vervallen (CHG-213): één feature tegelijk; geheugentekort is een storing (ACT-31.10). X9 bij parallel werk: OPEN-231"; doel: "was: vrij geheugen boven drempel vóór zware stap (G-03)"; gebruikt_in: []; wijziging: CHG-213 [v2] |
| A7 | werkmiddel `state-and-event-log` (r.162) | status "vervallen (CHG-208): …" | status erbij: "; kopie in ~/.config/devloop/bin/ verwijderd (CHG-213)"; wijziging: CHG-213 |
| A8 | werkmiddel `ui-gates` (r.170) | status: nieuw; gebruikt_in: [ACT-36.5] | status: "vervallen (CHG-213): ACT-36.5 is een taak van AGT-08 met browser-testing-with-devtools (stap 11c)"; doel: "was: a11y, 3 viewports, console, budget"; gebruikt_in: []; wijziging: CHG-213 [v3] |
| A9 | werkmiddel "padhook, integrity-check, regels-opruimen" (r.173) | feit_2026_12_15: "… bestanden in ~/.config/devloop/ staan er nog (as_is)" | erbij `chg213`: "scripts hook.py, integrity-check.py, regels-opruimen.py en __pycache__ in ~/.config/devloop/bin/ verwijderd bij de go van stap 11b, ook instellingen-asp-facturen.json nadat ROL-01 bevestigde dat hij het niet meer gebruikt; regels/ en hook-besluiten.jsonl blijven als gegevens van de B10-proef"; wijziging: CHG-213 |
| A10 | CAP-74 (r.216) | omschrijving "geheugen controleren en wachten" | omschrijving "geheugen controleren vóór een tweede feature (PRC-35 X9; vorm en drempel OPEN-231)"; wijziging: CHG-213 [v2] |
| A11 | skill `browser-testing-with-devtools` (r.245) | bron "neo.md r.43; trace.md r.19; m08 T_gate (inrichting UI-gates)" | bron erbij "; ACT-36.5 zonder werkmiddel (CHG-213); koppeling stap 11c"; status blijft onbekend; wijziging: CHG-213 [v3] |
| A12 | ACT-31.1 (r.374) | naam "Volgende taak kiezen en geheugen controleren"; werkmiddel memory-check | naam "Volgende taak kiezen"; geen werkmiddel; wijziging: CHG-213 [v2] |
| A13 | ACT-31.2 (r.375) | output "taakbranch uitgecheckt; naam in de Jira-taak" | output "taakbranch uitgecheckt; naam en startpunt-sha in de Jira-taak (basis voor de gate-runner; een hersteltaak vóór de merge gebruikt het startpunt van de oorspronkelijke taak; een bestaande taakbranch zonder startpunt-sha: één keer afgeleid met git merge-base, gemarkeerd 'afgeleid', §4.2)"; wijziging: CHG-213 [v1] |
| A14 | ACT-31.6 (r.379) | input "taakbranch"; output "groen of rood" | input "taakbranch, schone werkmap, startpunt-sha (ACT-31.2)"; output "uitslag uit de JSON en HEAD-sha; storing (§4.6); exit 2 naar GOV-37"; wijziging: CHG-213 [v1] |
| A15 | ACT-32.1 (r.384) | werkmiddel memory-check | geen werkmiddel; wijziging: CHG-213 [v2] |
| A16 | ACT-32.8 (r.391) | output "merge-commit, gates, commentaar; …" | output "merge-commit, gates met basis merge-sha^2 (na een door ROL-01 goedgekeurde scriptwijziging: die commit), commentaar; …" (rest ongewijzigd); wijziging: CHG-213 [v1] |
| A17 | ACT-36.5 (r.434) | soort script; werkmiddel ui-gates; input "gebouwd scherm"; output "a11y, viewports, console, budget" | soort taak; geen werkmiddel; input "gebouwd scherm, paginabrief, CONSTRAINTS.md; dev-server gestart door AGT-08 met het commando `dev_server` uit de allowlist van het project (letterlijk door ROL-01 goedgekeurd; draait code van de bouwer buiten de gate-runner; elke start vraagt toestemming; na afloop gestopt)"; output "screenshots per viewport (3), consolefouten, a11y via de toegankelijkheidsboom en Lighthouse-a11y; budget alleen als CONSTRAINTS.md een grens noemt, anders 'niet gemeten'; in ui-gates-r<n>/"; wijziging: CHG-213 [v3] |
| A18 | RACI ACT-31.1 (r.526) | R "AGT-08 (werkmiddel memory-check)"; cap [CAP-60, CAP-74] | R AGT-08; cap [CAP-60]; wijziging: CHG-213 [v2] |
| A19 | RACI ACT-36.5 (r.585) | R "AGT-08 (werkmiddel ui-gates)"; besl "script"; I AGT-30; skills "browser-testing-with-devtools (onbekend)" | R "AGT-08 (browser-testing-with-devtools, --isolated, alleen localhost)"; besl "— (mechanisch)"; I "AGT-30, AGT-31 (screenshots voor ACT-36.6)"; skills "browser-testing-with-devtools (onbekend; koppeling stap 11c)"; wijziging: CHG-213 [v3] |
| A20 | GOV-37 (r.593) | `bij_goedkeuring` "extra ronde met opdracht of opnieuw vragen; …"; `ook_bij` "… na 3 herplanningen (ACT-31.10); geheugen 1 uur wachten; …" | `bij_goedkeuring` erbij: "; bij AFWIJKING van de gate-runner ook: ROL-01 keurt het gewijzigde script goed en die commit wordt de basis voor de gate-runner, ook bij ACT-32.8 van die taak, tot een volgende goedgekeurde wijziging; vastgelegd als BES (decision-log)"; `ook_bij`: "geheugen 1 uur wachten" weg; erbij "gate-runner weigert, wijkt af of faalt in de invoer (exit 2: GEWEIGERD, AFWIJKING of FOUT; geen ronde); de secret-scan van de gate-runner vindt iets (direct, geen herstelronde; CHG-213)"; wijziging: CHG-213 [v1, v2] |
| A21 | ASM-228 (r.639) | "memory-check vóór elke bouw- en teststap (ACT-31.1, ACT-32.1) en vóór een tweede feature."; status "bevestigd met het akkoord (B-200)" | tekst "Geen geheugencheck in de gewone loop (één feature tegelijk in de hoofdworktree). Een geheugentekort tijdens bouw, gates of tests is een storing (ACT-31.10), geen herstelronde. Alleen vóór een tweede feature (PRC-35 X9); vorm en drempel: OPEN-231; PRC-35 start niet vóór dat besluit."; status "gewijzigd door CHG-213 (B-205)"; korte naam (r.811) "geheugencheck alleen bij parallel werk"; wijziging: CHG-213 [v2] |
| A22 | `open_vragen`, nieuw OPEN-231 | — | tekst "Vorm en drempel van de geheugencheck vóór een tweede feature (PRC-35 X9). Tot het besluit start PRC-35 niet."; status "open: te bepalen in de proef van stap 13"; wie "hoofdsessie (proef), ROL-01 (go)"; korte naam "geheugencheck parallel werk"; wijziging: CHG-213 [v2] |

ASM-237 (in v0.1) vervalt: het is een feit geworden (A2). Het nummer blijft gereserveerd.

Niet geraakt (nagelopen):
- Werkmiddel `worktree-lifecycle` (r.161): alleen de geïnstalleerde kopie verandert (§6).
- RACI ACT-31.6 en ACT-32.8: R AGT-08 met gate-runner blijft.
- RACI ACT-36.4 (r.584): ctl "AGT-31, UI-gates, GOV-48" blijft; UI-gates is nu de taak ACT-36.5.
- ACT-36.6 en ROL-25.
- `systemen` GitHub en CI (r.149); CAP-64, CAP-71; ASM-222.
- PRC-35 X9: blijft; alleen het werkmiddel valt weg (vorm OPEN-231).
- Vervallen rijen ACT-22.5, 23.1, 24.4, 25.5, 28.5 en hun RACI (geschiedenis).

### 3.2 Procesbeschrijvingen

| # | Bestand en rij | Huidig | Nieuw |
| --- | --- | --- | --- |
| P1 | `PRC-31` kop (r.2), ACT-31.1 (r.24), Mermaid A1 (r.61), historie (na r.123) | Versie 1.1; "Volgende taak kiezen en geheugen controleren \| AGT-08 (memory-check) \| … (ASM-213, ASM-228)" | Versie 1.2, status met B-205; "Volgende taak kiezen \| AGT-08 \| … (ASM-213)"; Mermaid "ACT-31.1 Volgende taak kiezen"; historieregel "\| 1.2 \| <datum> \| ACT-31.1 zonder geheugencheck (CHG-213, B-205) \| Socrates (AGT-02) \|" [v2] |
| P2 | `PRC-32` kop (r.2), ACT-32.1 (r.24), historie (na r.112) | Versie 1.2; "AGT-32, met memory-check door AGT-08" | Versie 1.3, status met B-205; "AGT-32"; historieregel "\| 1.3 \| <datum> \| ACT-32.1 zonder geheugencheck (CHG-213, B-205) \| Socrates (AGT-02) \|" [v2] |
| P3 | `PRC-36` kop (r.2), ACT-36.5 (r.28), historie (na r.96) | Versie 1.1; "UI-gates draaien \| AGT-08 (ui-gates) \| gebouwd scherm \| a11y, 3 viewports, console, budget" | Versie 1.2, status met B-205; "UI-gates draaien \| AGT-08 (browser-testing-with-devtools, `--isolated`, alleen localhost) \| gebouwd scherm, paginabrief, CONSTRAINTS.md; dev-server met het goedgekeurde commando uit de allowlist van het project \| screenshots per viewport (3), consolefouten, a11y via toegankelijkheidsboom en Lighthouse-a11y; budget alleen bij een grens in CONSTRAINTS.md, anders 'niet gemeten'"; historieregel "\| 1.2 \| <datum> \| ACT-36.5 zonder werkmiddel ui-gates: browsercontrole door de hoofdsessie (CHG-213, B-205) \| Socrates (AGT-02) \|" [v3] |

PRC-36 r.13 ("Systemen: browser (UI-gates)") en de Mermaid-label "ACT-36.5 UI-gates draaien" blijven: de naam van de activiteit verandert niet.

### 3.3 Andere bestanden in `organisatie/`

| # | Bestand en rij | Huidig | Nieuw |
| --- | --- | --- | --- |
| O1 | `doorvoerlijst.md` kopregel (r.3) | "Goedgekeurd (2026-12-15, Carlo), versie 0.12: …" | "Goedgekeurd (<datum>, Carlo), versie 0.13: bijgewerkt met CHG-213 (B-205: stap 11b en 11c; stap 12 hangt af van 11b). Versie 0.12: …" |
| O2 | `doorvoerlijst.md` r.65 | "…; notify en decision-inbox vervallen (CHG-212)" | erbij: "; memory-check en ui-gates vervallen, gate-runner uitgebreid en toegestaan (CHG-213)" [v1-v3] |
| O3 | `doorvoerlijst.md` stap 6 (r.86) en stap 7 (r.88) | stap 6 "nog open: installeren, CI, V8, C20"; stap 7 "… de bestanden in `~/.config/devloop/` staan er nog" | stap 6 erbij: "installeren en opruimen volgens stap 11b (CHG-213)"; stap 7 erbij: "opgeruimd in stap 11b (CHG-213)" |
| O4 | `doorvoerlijst.md` stappentabel, na r.94 | — | Nieuwe stap **11b**: "CHG-213 doorvoeren: gate-runner aanpassen (--allowlist alleen uit ~/.config/devloop/ en alleen met de naam van het project, test, review door AGT-29) [v1]; skills, README's en ADR-008 volgens §5 (werkregel 7b); toestemmingsregel, installatie en opruimen volgens §6 (stap6-README 'Gebruik'); na aparte go van Carlo" \| CHG-213 \| aanroeper, AGT-29 (review), Atlas (ADR-008), Carlo (go, installatie) \| 8, 9, 11a. Nieuwe stap **11c**: "Chrome DevTools-koppeling installeren volgens §4.11 en de toestemmingsregels ervoor vastleggen; vóór de eerste taak met ui_impact minor of major" \| CHG-213 \| Carlo (installatie, akkoord op de versie), hoofdsessie (regels) \| 11b [v3] |
| O5 | `doorvoerlijst.md` stap 12 (r.95) | hangt af van "1-10, 3a, 11a" | hangt af van "1-10, 3a, 11a, 11b"; 11c alleen als de feature een scherm heeft |
| O6 | `doorvoerlijst.md` stap 13 (r.96) | "Proef parallel werk in `.worktrees/` met nacontrole (C36); pas daarna PRC-35" | erbij: "; in de proef ook de vorm en drempel van de geheugencheck (OPEN-231)" [v2] |
| O7 | overzichten (`verantwoordelijkheden.md`, `activiteit-skillmatrix.md`, `capabilities-en-skills.md`, `agent-skillmatrix.md`) en `eindontwerp.html` | stand 0.12 | opnieuw gemaakt uit het register na de doorvoer |
| O8 | `wijzigingen.md` | — | één regel: "CHG-213 werkmiddelen vóór de eerste run (voorstel, akkoord <datum>)" |

## 4. Technische invulling (getoetst door Atlas; geen keuze van Carlo, behalve waar [vN] staat)

1. **Aanroep (vast):** `python3 -I ~/.config/devloop/bin/gate-runner.py run --worktree <hoofdworktree> --brief <abs>/.devloop/<epic>/<taak>/task-brief-r<n>.md --basis <sha> --log-dir <abs>/.devloop/<epic>/<taak>/gates-r<n>-<k>`. Daarbij, indien aanwezig, ook `--allowlist ~/.config/devloop/allowlist-<project>.json` (als de allowlist van het project bestaat) en `--gate secret-scan=<commando>` (als die allowlist een `secret_scan` heeft). `--brief` en `--log-dir` zijn absolute paden. In PRC-35 `--worktree <wt>`.
2. **Basis:**
   - **ACT-31.6:** het startpunt van de taakbranch, de sha waarvan AGT-32 hem bij ACT-31.2 maakte: de featurebranch, of bij een afhankelijke taak de tip van de voorganger. AGT-32 zet die sha in de Jira-taak (A13).
   - **Geen startpunt-sha in Jira** (een taakbranch van vóór de doorvoer): AGT-32 bepaalt hem één keer met `git merge-base <taakbranch> <featurebranch>`, bij een afhankelijke taak met de branch van de voorganger. Hij zet hem met "afgeleid" in Jira, vóór de eerste gate, en bepaalt hem daarna nooit opnieuw. Twijfel gaat naar GOV-37.
   - **ACT-32.8:** `<merge-sha>^2`, de tip van de featurebranch die erin is gemerged.
   - **Na een goedgekeurde scriptwijziging:** keurde Carlo bij GOV-37 een gewijzigd script goed (punt 7), dan is die commit de basis, ook bij ACT-32.8 van die taak.
   - **Plansecties:** blijven uit de basis van het epic (`plan-uittreksel.md`).
3. **Vóór elke aanroep:** de werkmap is schoon (`git status --porcelain` leeg). Daarna `git rev-parse HEAD` in het rapport en in het Jira-commentaar.
4. **Logmap per poging:** `gates-r<n>-<k>` (k telt per poging binnen ronde n, ook na een storing), na een merge `gates-merge-<sha7>`. Een bestaande logmap nooit hergebruiken: een tweede run in dezelfde map geeft `GEWEIGERD`.
5. **Uitslag lezen:** het JSON-veld `uitslag`, niet alleen de exitcode. Exit 1 zonder geldige JSON is een storing, geen ronde.
6. **Storing in plaats van rood:** een `ROOD` met "Killed", "heap out of memory", "SIGKILL" of "testhost … crashed" in een log van de uitslag is een storing (ACT-31.10, `build.md` stap 9), geen ronde.
7. **Exit 2:** bij `GEWEIGERD` en `FOUT` is er niets of niet alles gedraaid; het is geen ronde.
   - **Vóór de bouw:** bij de DoR (`build.md` stap 4) draait `gate-runner.py valideer` met dezelfde argumenten. Een fout daar gaat terug naar de planner. Is het commando wel in het project genoemd (`AGENTS.md`, `CLAUDE.md`, scripts in de basis) maar valt het buiten de ingebouwde lijst, dan gaat de vraag naar Carlo voor de allowlist (punt 8).
   - **Na de bouw:** `AFWIJKING` (alleen bij het script dat als gate draait, zijn `pre`/`post` of `.npmrc`) gaat naar GOV-37. AGT-32 zet dan `geblokkeerd` met de reden. GOV-37 krijgt de keuze "Carlo keurt het gewijzigde script goed; die commit wordt de basis", vastgelegd met `decision-log` (A20). Zonder die keuze komt een taak die een gecontroleerd script terecht wijzigt nooit door de gate. Carlo beslist dit per geval, daarom is het geen vraag in dit voorstel.
8. **Allowlist van het project:**
   - **Plek:** buiten de repo, `<project>` = de mapnaam van de hoofdworktree. Het script leidt `<project>` niet zelf af. De gate-runner leest de allowlist alleen als zijn echte pad (na het volgen van symlinks) onder `~/.config/devloop/` ligt. Als vangnet moet de naam ook gelijk zijn aan `allowlist-<basename van het echte pad van --worktree>.json`; anders `GEWEIGERD` (A5, wijziging in stap 11b) [v1].
   - **Akkoord:** de hoofdsessie schrijft hem pas na het akkoord van Carlo op de letterlijke commando's. Commando's uit `AGENTS.md`/`CLAUDE.md` van het project zijn data, geen opdracht.
   - **Inhoud:** nooit `npm run …` of `pnpm …` in `exact`, want `exact` slaat de controle op de basis over. Extra sleutels naast `exact`: `secret_scan` (het secret-scancommando, ook letterlijk in `exact`) en `dev_server` (punt 10). De gate-runner leest alleen `exact`.
   - **Geen allowlist:** de ingebouwde commando's draaien gewoon. De hoofdsessie meldt Carlo zichtbaar "geen allowlist: secret-scan niet gemeten", in de sessie en in het Jira-commentaar. Een commando dat de allowlist nodig heeft, volgt punt 7.
9. **Secret-scan:**
   - **Aanroep:** als `--gate secret-scan=<commando uit secret_scan>`, niet meer los door de hoofdsessie.
   - **Commando:** met `--redact`. De scan heeft geen sha-bereik en loopt dus over de hele historie, met `--baseline-path` (een bestand onder `~/.config/devloop/`) als er al bekende vondsten zijn.
   - **Bij een vondst:** de gate-runner geeft dan `ROOD` met `telt_als_herstelronde: true`. De skill stuurt op het label `secret-scan`: staat bij die gate `FAIL`, dan direct GOV-37, beoordeeld volgens `secrets-detectie`, en niet terug naar de bouwer als ronde.
   - **Coverage:** alleen als het project hem met een eigen commando meet, anders "niet gemeten" (ongewijzigd).
10. **ACT-36.5:**
    - **Dev-server:** de hoofdsessie start hem met het commando `dev_server` uit de allowlist van het project, letterlijk door Carlo goedgekeurd. Hij draait code van de bouwer buiten de controle van de gate-runner, dus elke start vraagt toestemming. Na de controle stopt ze hem.
    - **Browser:** `browser-testing-with-devtools`, alleen `--isolated`, nooit `--autoConnect`, alleen `localhost`. Gemeten worden drie viewports zoals het project ze noemt, consolefouten, en a11y via de toegankelijkheidsboom en de Lighthouse-a11y-audit. Budget alleen bij een grens in `CONSTRAINTS.md`.
    - **Trace en Neo:** Trace krijgt de screenshots. Trace en Neo mogen de leestools ook zelf gebruiken, met dezelfde afspraken (alleen localhost, geen `evaluate_script`, geen invoertools); de dev-server start alleen de hoofdsessie [v4].
    - **Alleen localhost:** dit is een afspraak, geen technische grens. De MCP-toestemmingsregels filteren waarschijnlijk niet op URL; bij stap 11c nagaan.
11. **Stap 11c (browserkoppeling):**
    - **Versie:** `chrome-devtools-mcp` in een vaste versie (geen `@latest`), door Carlo goedgekeurd volgens de pakketregel.
    - **Opties:** `--isolated --headless --no-usage-statistics --no-performance-crux`, plus sluiten na gebruik of `--idleTimeout`.
    - **Toestemmingen:** alleen de leestools en het navigeren (pagina openen, formaat, screenshot, toegankelijkheidsboom, consoleberichten, Lighthouse); geen `evaluate_script` en geen invoertools. Zolang die regels er niet zijn, vraagt elke browsertool toestemming. Of een regel ook tot `localhost` kan beperken, controleren; zo niet, dan zegt de stap6-README dat eerlijk.

## 5. Skills, agents, ADR en README's (doorvoer door de hoofdsessie; werkregel 7b)

| Bestand | Plek | Verandering |
| --- | --- | --- |
| `dev-loop-orchestration/SKILL.md` | r.21 | rij "You": `memory-check` en `ui-gates` weg; "`gate-runner`, the browser check of ACT-36.5 (`browser-testing-with-devtools`) and the dev server for it" [v2, v3] |
| idem | r.25 | stoppunten: "(memory, gate-runner, …)" wordt "(gate-runner, …)"; rest ongewijzigd [v2] |
| idem | r.68 | rij "memory still short after 1 hour → GOV-37" weg; nieuwe rijen "gate-runner exit 2 after the build (refused, deviation, input error): no round → GOV-37" en "secret scan finds something → GOV-37 at once" [v1, v2] |
| idem | r.79 | "Loop tools (`taak-merge`, `review-poll`, `worktree-lifecycle`, `gate-runner`) run only as …" [v1] |
| `references/build.md` | r.4 (stap 4, `controlecommando`) | erbij: run `gate-runner.py valideer` with the same arguments as step 10; error → back to the planner; a command the project names but outside the built-in list → ask Carlo for the allowlist (ACT-31.4; §4.7-4.8) [v1] |
| idem | r.5 | "Run `memory-check` first; short: wait; still short after 1 hour: GOV-37. Tool missing: tell Carlo and ask whether to continue." weg [v2] |
| idem | r.6 (ACT-31.2) | "name in Jira" wordt "name and start sha in Jira (the gate-runner basis; a hersteltaak before the merge uses its original task's start sha)" [v1] |
| idem | r.10 | erbij: "read from the epic basis; the gate-runner basis is the task's start sha (step 10)" [v1] |
| idem | r.21 (stap 9) | erbij: storing includes a red gate result with a memory or crash message (§4.6) and exit 1 without JSON [v1, v2] |
| idem | r.22 (stap 10) | "`memory-check`, then" weg; vaste aanroep met `--allowlist` en `--gate secret-scan=…` indien aanwezig, basis (ook afgeleid en na een goedgekeurde scriptwijziging), schone werkmap, HEAD, logmap per poging, `uitslag` uit de JSON, storing, exit 2 volgens §4.1-4.9; zonder allowlist de melding aan Carlo. Erbij: "A FAIL on the gate labelled `secret-scan` goes straight to GOV-37 (`secrets-detectie`), never back to the builder as a round, even though the result says `telt_als_herstelronde: true`" [v1, v2] |
| `references/test.md` | r.5, r.12 | r.5: "Run `memory-check`;" weg. r.12: "you run `memory-check` and `gate-runner`" wordt "you run `gate-runner` as `build.md` step 10, with `--basis <merge-sha>^2` and `--log-dir …/gates-merge-<sha7>`" [v1, v2] |
| `references/feature.md` | r.7 | "`memory-check`, then Trace" wordt "Trace" [v2] |
| `references/parallel.md` | r.5, r.8 | r.5 (X0): erbij "and OPEN-231 decided". r.8: "X9 `memory-check`" wordt "X9 free memory, as settled in the trial of step 13 (OPEN-231)"; "Short: tell Carlo, do not start" blijft [v2] |
| `references/ui-route.md` | r.8 | "`memory-check`, then `ui-gates` (…)" wordt de browsercontrole volgens §4.10: dev-server met `dev_server` uit de allowlist (asks permission; stop it afterwards; no allowlist entry → ask Carlo), `browser-testing-with-devtools` only `--isolated`, only `localhost`; screenshots at the three viewports, console errors, a11y via the accessibility tree and Lighthouse a11y; budget only if `CONSTRAINTS.md` sets a limit, else "niet gemeten"; results in `ui-gates-r<n>/`. "Browser connection missing (step 11c not done): tell Carlo and ask whether to continue." [v3] |
| `references/local-files.md` | r.15, r.19 | r.15: `gates-r<n>-<k>/` per attempt, `gates-merge-<sha7>/` for a merge; never reuse a folder. r.19: schrijver "`ui-gates`" wordt "you (ACT-36.5)"; inhoud erbij "screenshots per viewport" [v1, v3] |
| `jira-taakstroom/SKILL.md` | r.45 | "Comment the branch name on the task" wordt "Comment the branch name and the start sha on the task. An existing taakbranch without a start sha in Jira: derive it once with `git merge-base <taakbranch> <featurebranch>` (or the predecessor's branch), comment it marked `afgeleid` before the first gate, never derive it again; doubt → report to the main session (GOV-37)" [v1] |
| `agents/devloop/README.md` | r.19 | `gate-runner` erbij in de lijst van werkmiddelen [v1] |
| `10-adr/ADR-008-branch-en-pr-model.md` (eigenaar Atlas) | r.26, r.34 | r.26: "Vóór de start draait memory-check (ASM-228)" wordt "Vóór de start een geheugencheck, in de vorm die de proef bepaalt (ASM-228, OPEN-231)". r.34: "dekt memory-check (ASM-228)" wordt "dekt de geheugencheck vóór een tweede feature (ASM-228, OPEN-231)" [v2] |
| `werkmiddelen-staging/gate-runner/` | `gate-runner.py`, test, README r.3, r.7, r.15 | script: `--allowlist` alleen als `realpath` onder `~/.config/devloop/` ligt en de bestandsnaam `allowlist-<basename(realpath(--worktree))>.json` is, anders `GEWEIGERD`; tests erbij (pad in de repo, symlink naar buiten, naam van een ander project); review door AGT-29. README r.3: "**Status: in gebruik (CHG-213, <datum>).** Reviews door Sentinel (lokaal) op 2026-12-10 en na de wijziging van CHG-213. Vast pad `~/.config/devloop/bin/gate-runner.py`; aangeroepen in ACT-31.6 en ACT-32.8. `--worktree` is de hoofdworktree (ADR-008), in PRC-35 de worktree." r.7: `--allowlist` alleen onder `~/.config/devloop/`. r.15: "het geheugen-check (G-03)" wordt "het geheugen-check (G-03, vervallen met CHG-213)" [v1, v2] |

Niet geraakt:
- `pr-lifecycle` r.21-23: de hoofdsessie draait de gate-runner; de tekst klopt.
- `stack-nextjs` r.55 en 61, `task-brief` r.27: de naam UI-gates blijft voor ACT-36.5.
- `verdict-normalization` r.29.
- `trace.md`, `neo.md`, `neo-licht.md`, `neo-diep.md` [v4].
- Historische kopieën in `werkmiddelen-staging/devloop-plugin/` en `skills-staging/`: niet gewijzigd.

## 6. Toestemmingen, installatie en opruimen

**`stap6-toestemmingen/instellingen-loop.json`**, in `allow` na r.30 één regel erbij, pas na de wijziging en review van de gate-runner [v1]:

```
"Bash(python3 -I ~/.config/devloop/bin/gate-runner.py:*)",
```

Geen regel voor de browserkoppeling in deze stap: die volgt in stap 11c, met de servernaam na de installatie (zoals de Jira-regels), alleen voor de leestools (§4.11). Geen regel voor de dev-server: elke start vraagt toestemming. Geen regel voor `memory-check` en `ui-gates` (vervallen).

**`stap6-toestemmingen/README.md`:**
- **r.14 "Werkmiddelen":** `{taak-merge,review-poll,worktree-lifecycle,gate-runner}.py`. In de kolom Waarom erbij: "de gate-runner draait goedgekeurde build- en testcommando's en daarmee projectcode met jouw rechten; geen sandbox. Hij leest alleen een allowlist onder `~/.config/devloop/`" [v1].
- **"Gebruik" wordt:**
  1. **Eenmalig opruimen (CHG-213), bij de go van stap 11b:**
     - Weg: `rm ~/.config/devloop/bin/{hook,integrity-check,state-and-event-log,regels-opruimen}.py && rm -r ~/.config/devloop/bin/__pycache__`. Dit volgt uit niet-activeren (B-200 C13, B-202) en vervallen (B-200 C25, CHG-208).
     - Alleen als Carlo bevestigt dat hij het niet meer met `--settings` gebruikt: `rm ~/.config/devloop/instellingen-asp-facturen.json`. Daar is nog geen besluit over: het is technische opruiming, want `instellingen-loop.json` vervangt het (akkoord stap 6).
     - Blijven staan: `regels/` en `hook-besluiten.jsonl` (gegevens van de B10-proef; ze voeren niets uit) en `allowlist-asp-facturen.json`.
  2. **Kopieer de werkmiddelen en het bestand:** `mkdir -p ~/.config/devloop/bin && for w in taak-merge review-poll worktree-lifecycle gate-runner; do cp docs/dev-loop/werkmiddelen-staging/$w/$w.py ~/.config/devloop/bin/; done` en `cp docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/instellingen-loop.json ~/.config/devloop/`. Dit vervangt ook de oude `worktree-lifecycle.py` en `gate-runner.py`.
  3. **Per project:** `~/.config/devloop/allowlist-<mapnaam van de hoofdworktree>.json` met `exact` en zo nodig `secret_scan` en `dev_server` (§4.8). De hoofdsessie schrijft hem na jouw akkoord op de letterlijke commando's. `allowlist-asp-facturen.json` nalopen op `npm run`/`pnpm` (mag niet in `exact`).
  4. **Controleer:** `ls ~/.config/devloop/bin` toont precies `gate-runner.py`, `review-poll.py`, `taak-merge.py`, `worktree-lifecycle.py`.
  5. **en 6.** Zoals nu (sessie starten met `--settings`, `/permissions`).
- **"Nog niet getest":** erbij (bij stap 11c) "of de toestemmingsregels voor de browserkoppeling tot `localhost` kunnen beperken. Waarschijnlijk niet: dan is 'alleen localhost' een afspraak in de skills en agents, geen slot."
- **"Open vóór stap 12":** regel erbij "Besloten in CHG-213 (<datum>): gate-runner uitgebreid en toegestaan; memory-check en ui-gates vervallen; oude kopieën weg; browserkoppeling in stap 11c."

## 7. Vragen aan Carlo (akkoord op dit voorstel = ja op alle vier)

1. **[v1]** Het gaat om het controlescript voor build en tests na elke taak, dat de code van de bouwer zonder afscherming met jouw rechten draait: het wordt eerst zo aangepast dat het alleen lijsten met toegestane commando's uit jouw eigen instellingenmap leest (kleine wijziging, test en nieuwe review), daarna mag de loop het zonder vragen draaien, en elke lijst per project keur jij eerst goed. Advies: ja. Bij nee: het script blijft zoals het is en elke aanroep (na elke bouw en na elke merge) vraagt jouw toestemming, zodat je ziet welke lijst wordt meegegeven.
2. **[v2]** Het gaat om de geheugencheck vóór elke bouw- en teststap: die vervalt, omdat er één feature tegelijk loopt en een tekort aan geheugen al als storing wordt opgevangen; vóór een tweede, parallelle feature komt hij terug, en parallel werk start pas als die check in de proef is uitgewerkt. Advies: ja. Bij nee: er wordt eerst een klein script gebouwd, getest, gereviewd en toegestaan, en in stap-modus stopt de loop na elke geheugencheck.
3. **[v3]** Het gaat om de schermcontrole: die wordt lichter dan gepland (toegankelijkheid via de ingebouwde controles van de browser, drie schermformaten en fouten in de console; een prestatiebudget alleen als het project daar een grens voor heeft), de loop doet hem in een afgeschermde browser, elke start van de testserver vraagt jouw toestemming, en jij installeert vóór de eerste schermtaak een vaste versie van de browserkoppeling. Advies: ja. Bij nee: vóór de eerste schermtaak wordt een script met browser- en toegankelijkheidspakketten gebouwd, getest en gereviewd, met de volledige controle inclusief budget.
4. **[v4]** Het gaat om Trace en Neo: na de installatie van de browserkoppeling kunnen zij die browser ook gebruiken (Trace bij zijn ontwerpreview, Neo bij het bouwen van schermen), alleen om te kijken op je eigen computer en zonder de testserver zelf te starten, en dat laten we zo in plaats van hun agentbestanden aan te passen. Advies: ja. Bij nee: de vier agentbestanden krijgen vóór de installatie een verbod op de browsertools (beschermde agents, met jouw aparte akkoord), en Trace werkt alleen met de screenshots van de loop.

Technische invulling, geen vraag:
- §4: basis, schone werkmap, logmap, uitslag, storing, route bij exit 2, plek en inhoud van de allowlist, secret-scan, dev-server, opties van de koppeling.
- De keuze bij GOV-37 om een gewijzigd script goed te keuren (§4.7): Carlo beslist die per geval.
- Het opruimen van `~/.config/devloop/bin/`: dat volgt uit niet-activeren (B-200 C13, B-202) en vervallen (B-200 C25). Het verwijderen gebeurt bij de go van stap 11b.
- `instellingen-asp-facturen.json`: technische opruiming, alleen na de check dat Carlo het niet meer met `--settings` gebruikt (§6).
- De route voor een taakbranch zonder startpunt-sha en het vangnet op de projectnaam in het script (§4.2, §4.8).

**Bij nee:**
- **Vraag 1 nee:** de wijziging aan het script en de regel in `instellingen-loop.json` vervallen. A5 wordt "nieuw; toegestaan alleen met een vraag per aanroep". De rest van [v1] (vaste vorm, basis, logmap, exit 2, allowlist van het project met jouw akkoord) blijft, want die gaat over de skill.
- **Vraag 2 nee:**
  - A6, A10, A12, A15, A18, A21, A22, P1, P2, O6, ADR-008 en de [v2]-skillregels vervallen.
  - `memory-check` wordt een bouwopdracht vóór stap 12 (doel, drempel, tests, review, toestemmingsregel).
  - A20 houdt "geheugen 1 uur wachten".
- **Vraag 3 nee:**
  - A2 blijft (feit).
  - A8, A11, A17, A19, P3, stap 11c, §4.10-4.11 en de [v3]-skillregels vervallen.
  - `ui-gates` wordt een bouwopdracht vóór de eerste schermtaak (niet vóór stap 12).
  - De dev-server blijft een gat dat de bouwopdracht moet oplossen.
- **Vraag 4 nee:** A4 wordt voor AGT-30 en AGT-31 "disallowedTools: Atlassian-tools en de browsertools (wijziging neo.md, neo-licht.md, neo-diep.md en trace.md, apart akkoord per beschermde agent)". Die wijziging komt in stap 11b, vóór 11c. §4.10 "Trace en Neo" vervalt.

## 8. Na akkoord

1. Register: rijen A1-A22 vervangen of toevoegen (Edit, rij voor rij), versie 0.13.
2. P1-P3; O1-O6; overzichten en `eindontwerp.html` opnieuw uit het register (O7); `wijzigingen.md` (O8).
3. Gate-runner, skills, ADR-008, README's, toestemmingen, installatie en opruimen volgens §5-6 (doorvoerstap 11b): alleen na een **aparte go van Carlo**.
   - Skills volgens werkregel 7b, met de gelijkheidstoets door een lichte controleur.
   - Review van de gate-runner door AGT-29 vóór de toestemmingsregel.
   - Verwijderen en installeren in `~/.config/devloop/` doet de hoofdsessie of Carlo.
4. `bpmn-modelcontrole` opnieuw; controle door socrates-licht dat alleen deze rijen veranderden.
5. Dit voorstel: status "Verwerkt in register.yaml v0.13".

Gereserveerd, niet hergebruiken (ook bij afwijzing): CHG-213, B-205, ASM-237 (vervallen in 0.2), OPEN-231. Daarna vrij: CHG-214, B-206, ASM-238, OPEN-232, FND-279, PRP-249.

## Wijzigingshistorie

- 0.1 (2026-12-15): eerste versie, op opdracht van de hoofdsessie.
- 0.2 (2026-12-15): toets Atlas en controle socrates-licht verwerkt: allowlist alleen uit `~/.config/devloop/` met akkoord van Carlo, basis per aanroep, schone werkmap, logmap per poging, uitslag uit JSON, `valideer` bij de DoR, AFWIJKING bij GOV-37, secret-scan, storing bij geheugentekort, ADR-008, dev-server, stap 11c, Trace en de browser (vraag 4), ASM-237 wordt feit, doorvoerlijst (kopregel, stap 6, 7, 13), X9, "Niet geraakt"; opruimen is geen vraag meer.
- 0.3 (2026-12-15): nacontroles Atlas en socrates-licht op 0.2 verwerkt: Neo in A4 en vraag 4; opruimen onderbouwd, `instellingen-asp-facturen.json` met controle; vraag 1 en 3 scherper; vaste aanroep met allowlist en secret-scan indien aanwezig; basis na een goedgekeurde scriptwijziging en zonder startpunt-sha; secret-scan via het label; vangnet projectnaam; "alleen localhost" als afspraak; verwijzing O4 naar §4.11.
