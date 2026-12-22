# Testuitslag B7 en B8 (werkmiddelen, concept)

**Datum:** 2026-12-10. **Status:** CONCEPT in staging, niet geactiveerd, niets geinstalleerd, niets in `~/.claude`, geen commit.
**Omgeving:** Python 3.14.4, git op deze machine, `python3 -I`, alleen standaardbibliotheek. Elke test maakt een tijdelijke map (en repo) onder `/tmp/claude-1000/s/316619842134/scratchpad/b7-test/` en ruimt die op (alleen `integrity-check` en de padhook nemen sinds 1.8 een andere plek aan via `DEVLOOP_TESTMAP`; de vier andere testbestanden hebben nog dit vaste pad); git draait met `GIT_CONFIG_GLOBAL=/dev/null`. Geen netwerk (remote in `rebase-push` is een lokale bare repo).

## Uitslag

Deze tabel geeft de stand na het tweede herstel (tweede Sentinel-review; per bevinding in `HERSTEL-NA-REVIEW.md`). De eerste run van deze middelen had 59 tests; de testbestanden zijn sindsdien uitgebreid.

| Werkmiddel | Map | Tests | Uitslag |
|---|---|---|---|
| integrity-check (B7) | `integrity-check/` | 32 | geslaagd |
| worktree-lifecycle | `worktree-lifecycle/` | 15 | geslaagd |
| state-and-event-log | `state-and-event-log/` | 17 | geslaagd |
| gate-runner | `gate-runner/` | 15 | geslaagd |
| rebase-push | `rebase-push/` | 15 | geslaagd |
| decision-inbox | `decision-inbox/` | 10 | geslaagd |
| **Totaal (zonder padhook)** | | **104** | **104 van 104 geslaagd** |

De padhook (731 tests) heeft een eigen `padhook/TESTUITSLAG.md`; samen met de padhook is het totaal 835 (stand 1.9: 50 extra padhooktests; stand 1.8: 785 met 4 nieuwe integrity-checktests en 144 nieuwe padhooktests voor Sentinel B2b; 1.7 had 637). Tegen de door Sentinel gereviewde scripts van 1.7 falen 4 van de 32 integrity-checktests (de nieuwe). De actuele stand van het hele pakket staat in BOUWPLAN.md (onderdeel Stand).

Draaien per map: `python3 -I test_<naam>.py`. De interface (commando's, invoer, JSON-uitvoer, exitcodes) staat per middel in de `README.md` van de map.

## Wat de tests aantonen

- **integrity-check (1.8, `test_18_*` en `test_v22_*`):** een worktree van Claude Code met 21.000 bestanden onder `.claude/worktrees/` verdringt de hash van hookscript, regels, `.claude/` van de worktree, `~/.claude/settings.json` en git hooks niet meer (wijzigingen worden gezien), een bereikte grens (aantal, diepte) is FOUT bij `snapshot` en `vergelijk` en schrijft geen referentie, `--hoofdcheckout` is verplicht, en alleen de instructiebronnen van een worktree onder `.claude/worktrees/` tellen mee. Daarvoor:
- **integrity-check:** omgevingshash meet wijziging, toevoeging en verwijdering (extra bestand, nieuw `.claude/x.md`, nieuw `AGENTS.md`, nieuwe git-hook, gewijzigde `core.fsmonitor`); hash staat in `events.jsonl`; schone worktree negeert `.devloop/` en `--sta-toe`, maar meldt ongevolgde, gewijzigde en genegeerde bestanden (`!!`); vaste head-sha; pad-bestaat-al; rapportvergelijking is byte-exact (een extra spatie, een ontbrekende lijstregel, ontbrekend kopblok, tekst vóór het kopblok, verplichte velden per soort, `commit`/`bereik` tegen de vaste head); de rapporthash is die van de gelezen bytes.
- **worktree-lifecycle:** worktree vertrekt van de default branch, weigert bestaand pad/branch, default als featurebranch en een ongeldige naam; ignore-regel alleen als voorstel; opruimen weigert bij gewijzigd of ongevolgd bestand, overschrijft geen archief, kopieert `.devloop/` naar het archief, gebruikt `git worktree remove` zonder `--force`; ongemergde branch blijft staan; installeren geeft alleen commando's (`--ignore-scripts`) en maakt geen `node_modules`.
- **state-and-event-log:** schema van `state.json` en `events.jsonl`; `init` overschrijft niet; maximaal 3 herstelrondes (vierde: ESCALATIE, herstelronde 3 adviseert neo-diep); herplanning telt niet als ronde en escaleert bij 3; `hervat` leest en wijzigt niets (`index.lock` en rebase-map worden gemeld, niet opgeruimd); trailer-zoeken (ook geen deelmatch); STATUS.md maximaal 25 regels met 40 features (rood en geel eerst).
- **gate-runner:** groen/rood/infrastructuur met `telt_als_herstelronde`; time-out en "programma niet gevonden" zijn infrastructuur; "geen tests gedraaid" is rood; 13 weigeringen (shell-tekens, `$()`, absoluut pad, `..`, onbekende dotnet-subopdracht, `curl`, `python3 -c`, `npm install`, onbekend npm-script, pipes, `bash`) waarbij **niets** wordt uitgevoerd en geen logmap ontstaat; npm-scripts worden uit de basis gelezen (een script dat alleen in de werkmap staat wordt geweigerd); `GH_TOKEN` komt niet in het commando; `controlecommando` uit een brief (tekst en lijst); logbestanden worden niet overschreven.
- **rebase-push:** eerste push zonder force; rebase en push met lease; idempotent; de lease weigert als een ander de remote-branch wijzigde (remote blijft onaangetast); conflict breekt de rebase af en laat de worktree ongewijzigd; weigert `main`, `master`, de default branch, verkeerde branch, vuile worktree en `+`/`:` in de naam; `--droog` pusht niet; het script bevat geen merge en geen `--force`/`-f`.
- **decision-inbox:** schema en sjabloon van het item; weigert zonder aanbeveling, met een optie, met standaardantwoord bij risicovol of bij besluiten die de gebruiker neemt, tweede open backlog-verzoek; vragenpakket (budget 6, "Het gaat om", geen standaard bij product of risicovol); `lijst` en `beantwoord` (geen tweede antwoord); een titel met `../` en aanhalingstekens blijft binnen `--dir`.

## Een assumptie uit 02 par. 3.1 die nu getest is

"Genegeerde bestanden maken een worktree niet dirty voor `git worktree remove`": met `.devloop/` in `info/exclude` verwijdert `git worktree remove` (zonder `--force`) de worktree. Dit geldt voor de git-versie op deze machine; voor `.gitignore` niet apart getest.

## Wat niet gedekt is

- **Geen live proef** met Claude Code, de hook of echte agents; geen aanroep door de hoofdsessie. Of de hoofdsessie (Sonnet) de JSON-uitvoer en exitcodes goed verwerkt is niet getest.
- **Geen `dotnet` of `npm` gedraaid.** De gate-runner is getest met `python3 -I x.py` via de extra allowlist. De ingebouwde allowlist is alleen op validatie getest (`valideer`), niet op een echte `dotnet build -warnaserror` of `dotnet test`. De detectie van "geen tests gedraaid" (`No test is available`, `Total tests: 0`) is een gok op de uitvoertekst van dotnet.
- **Niet gebouwd:** coverage-delta en secret-scan als ingebouwde gate; poort, testdatabase en `.env` per feature (register bij `worktree-lifecycle`); PR aanmaken, CI starten en `ready` zetten (`gh`, netwerk); `memory-check`, `notify`, `pause-and-stop`, `admission-queue`, `rework-task`, `runway-metrics`, `ui-gates` (niet in B7 en B8); de inbox-status `aanname`; kolommen PR en kosten in STATUS.md.
- **Echte omgeving niet gecontroleerd:** plugin-cache van sentinel/atlas/trace, managed settings (pad niet geverifieerd), `origin/HEAD`, Windows. De `--extra`-lijst van `integrity-check` moet bij het activeren door Carlo of de aanroeper worden ingevuld.
- **Gelijktijdigheid:** geen lock op `state.json`; `events.jsonl` krijgt per regel een append, maar twee schrijvers tegelijk zijn niet getest.
- **Beveiligingsgrenzen blijven die van 02 par. 3.1:** agents met Bash kunnen `events.jsonl`, `state.json`, de scripts en de inbox wijzigen; `integrity-check` ziet een deel daarvan (scripts en regels zitten in de hash als ze met `--extra` worden meegegeven), `events.jsonl` en `state.json` niet. De gate-runner draait projectcode met gebruikersrechten (zie de README: geen sandbox).

## Aannames

1. Alle scripts zijn zelfstandig (geen gedeelde module) zodat ze los in `~/.config/devloop/bin/` kunnen staan; kleine helpers zijn daarom gedupliceerd.
2. Commit-trailer `Taak: <id>` en `Stap: <stap>` (de bron noemt alleen "taak-id en stap").
3. Exitcodes: 0 OK, 1 afwijking of geweigerd, 2 invoerfout; bij gate-runner 3 voor infrastructuur.
4. Eindbericht: het kopblok begint na lege regels, eventueel binnen een codeblok-omheining, met `---` (02 par. 3.1 zegt "bovenaan"; een inleidende zin ervoor geldt als afwijking).
5. De kopvelden van een rapport zijn top-level `veld: waarde` met eventuele inspringende of `-`-regels; geen geneste YAML-structuren buiten die vorm.
6. Het register (`organisatie/register.yaml`, sectie `werkmiddelen`) is niet gewijzigd; het noemt dertien regels, waarvan hier vijf zijn gebouwd (plus `integrity-check` en `padhook`, die in het register niet voorkomen). Dat `integrity-check` geen regel in het register heeft is een open punt voor wie het register bijhoudt.
7. Keuze voor `status`-regels in STATUS.md: rood bij escalatie (drie herplanningen of meer dan drie herstelrondes), geel bij een wachtende taak of een herstelronde, anders groen.
8. Tijd en Windows-compatibiliteit zijn niet beoordeeld; alles is op Linux met `git` en `python3` getest.

## Bijzonderheid van deze run

Bij het draaien van alle testbestanden met een glob werd ook `padhook/test_hook.py` (van een andere agent) een keer uitgevoerd; daarbij is `padhook/__pycache__/` aangemaakt (alleen een gecompileerd testbestand). Het opruimen daarvan is door de rechtencontrole geweigerd, dus die map staat er nog en kan zonder bezwaar worden verwijderd. Verder is in `padhook/` niets gewijzigd.
