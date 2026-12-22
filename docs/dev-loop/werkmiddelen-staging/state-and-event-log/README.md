# state-and-event-log (B8)

> **Vervallen (CHG-208, doorvoerstap 7, 2026-12-15).** De stand en het geheugen van de loop staan nu in Jira (comment per taak); `state.json`, `events.jsonl` en STATUS.md vervallen. Niet activeren; de map blijft als archief.

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd.** Bron: 02-agents.md par. 3.1 en 4 (schema `state.json`, `events.jsonl`), 04 par. 4 en 7 (STATUS.md, hervatten, rondes, herplanningen), skill `status-report`.

Python 3, alleen standaardbibliotheek. `python3 -I state-and-event-log.py --dir <hoofdcheckout>/.devloop [--bestand state.json] <opdracht> ...`. Schrijft binnen `--dir`: `--bestand` moet een kale naam `.json` zijn en elk pad waarvan de realpath buiten `--dir` valt geeft exit 2 (gecontroleerd op het moment van de aanroep, geen slot tegen TOCTOU). Bestanden worden via een nieuw tijdelijk bestand (`mkstemp`) en `os.replace` geschreven, `events.jsonl` met `O_NOFOLLOW`: een symlink wordt vervangen of geweigerd, niet doorgeschreven. Git (`hervat`, `trailer-gevonden`) draait met `--no-optional-locks -c core.fsmonitor=false -c core.hooksPath=/dev/null`; het worktreepad in `state.json` is door agents wijzigbaar. `hervat` draait geen `git status` als de config van de worktree riskante sleutels heeft (`filter.*`, ...; zie `git.riskante_config` in de uitvoer). Alleen de hoofdsessie hoort dit aan te roepen (de hook en de afspraken in 02 par. 3.2 regelen dat; dit script dwingt het niet af).

**Uitvoer:** JSON op stdout. **Exitcode:** 0 = OK, 1 = geweigerd of ESCALATIE, 2 = invoerfout.

| Opdracht | Gedrag |
|---|---|
| `init --feature F --branch B --worktree W --basis SHA [--modus stap\|begeleid\|doorlopend]` | maakt `state.json` (velden `feature, branch, worktree, modus, basis, laatste_stap, taken[]`); weigert te overschrijven |
| `zet --taak T [--stap STAPSTATUS] [--act ACT-id] [--variant V] [--laatste-commit SHA] [--wacht-op TEKST] [--modus M]` | maakt of wijzigt de taak (`id, stap, ronde, herplanningen, variant, laatste_commit, wacht_op`); `--act` zet `laatste_stap`. `stap` is **stapstatus**, nooit taakstatus (besluit 32). Schrijft atomair (`os.replace`) en voegt een event toe |
| `ronde --taak T` | nieuwe herstelronde: ronde 1 = eerste bouw, 2 t/m 4 = herstelronde 1 t/m 3 (P2-30). Een vierde herstelronde: `ESCALATIE`, exit 1. Herstelronde 3 geeft `variant_advies: neo-diep` (19b) |
| `herplan --taak T [--reden R]` | infrastructuurfout: telt **niet** als herstelronde; na 3 herplanningen `ESCALATIE`, exit 1 (04 par. 7) |
| `event --taak --stap --agent --actie [--verwijzing --resultaat --sha256]` | een regel `{ts, feature, taak, stap, agent, actie, verwijzing, resultaat, sha256}` aan `events.jsonl` (append, een write) |
| `hervat` | **alleen lezen:** `laatste_stap`, taken, laatste 5 events, en van de worktree `vuil`, `index_lock`, `rebase_bezig`, plus `voorgestelde_acties` (index.lock opruimen, rebase afbreken). Voert die acties niet uit |
| `trailer-gevonden --repo R --taak T --stap S` | idempotent hervatten: bestaat een commit met regels `Taak: T` en `Stap: S` (`git log --all --grep`) |
| `status-md` | schrijft `STATUS.md` volgens 04 par. 4: kopregel `Wacht op jou: N \| Bijgewerkt \| Modus`, per `state*.json` een regel (status groen/geel/rood, taken klaar/totaal, stap, wacht op, rondes), regel met open aannames; **maximaal 25 regels** (rood en geel eerst, daarna afkappen met "... en N regels meer"). "Wacht op jou" telt inbox-bestanden waarvan de regel `status: open` in het kopblok staat (niet in de titel of de tekst) |

**Aannames:** de commit-trailer heet `Taak: <id>` en `Stap: <stap>` (04 par. 7 noemt alleen "taak-id en stap"); een feature heeft een eigen statusbestand (`--bestand state-<x>.json`), het pad `state.json` in de hoofdcheckout volgt 02 par. 3.1. Kolommen PR en kosten van de STATUS-sjabloon staan er nog niet in (geen bron in `state.json`).

**Eerlijk:** `events.jsonl` en `state.json` zijn voor elke agent met Bash schrijfbaar; append-only is een afspraak. Na hervatten is `events.jsonl` geen bewijs (zie integrity-check).

**Testen:** `cd state-and-event-log && python3 -I test_state_and_event_log.py`.

**Niet bewezen:** gelijktijdige schrijvers (geen lock; een sessie schrijft); hervatten na een echte crash; STATUS.md op een smal scherm.

## Herstel na Sentinel-review

Zie `../HERSTEL-NA-REVIEW.md` (per bevinding: opgelost, deels of niet; test; wat niet gedekt blijft). Kern voor dit werkmiddel staat hierboven in de beschrijving.
