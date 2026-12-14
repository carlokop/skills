# Testuitslag regels-opruimen (B8, opruimstap), concept

Gedraaid op 2026-12-10 met Python 3.14.4, `python3 -I test_regels_opruimen.py`, in een kopie van script en test in `/tmp/claude-1000/s/316619842134/scratchpad/regels-opruimen-kopie/`. Twee keer: met de tijdelijke map van het systeem en met `DEVLOOP_TESTMAP=/tmp/claude-1000/s/316619842134/scratchpad/regels-opruimen-testmap`. Geen git, geen netwerk, niets in `~/.config/devloop`, `~/.claude` of een project.

**Samenvatting: 20 tests, 20 PASS, 0 FAIL** (beide runs).

**Eerst falen:** de tests zijn als eerste gedraaid zonder `regels-opruimen.py` in de map: 17 FAIL en 2 ERROR, 1 PASS (de test dat het archief geen `.json`-bestanden en geen submappen bevat, die slaagt triviaal als er niets is aangemaakt). Daarna met het script: alles PASS.

| Gevraagd | Test(s) | Uitslag |
|---|---|---|
| dry-run verandert niets | `test_dry_run_verandert_niets` (bestanden voor en na gelijk, geen archiefmap), `test_lijst_is_alleen_lezen...` | PASS |
| lopende feature niet geraakt | `test_lopende_feature_niet_geraakt` (dry-run en `--toepassen`, worktree bestaat), `test_andere_features_blijven_staan`, `test_zonder_expliciete_feature_en_reden_niets` | PASS |
| symlink buiten de regelmap geweigerd | bestand, projectmap, archiefmap als symlink; hardlink | PASS (4 tests) |
| verkeerde naam of schema geweigerd | 7 schemagevallen (kapotte JSON, lijst, versie, andere feature, ontbrekende velden, verkeerd type), `.txt`, ontbrekend bestand | PASS |
| pad-omleiding met `..` | featurenaam en projectnaam met `..`, `/`, absoluut pad, `.json`; bestand buiten de regelmap blijft | PASS |
| archiveren werkt | kopie gelijk aan origineel, sha256 klopt, origineel weg, archief direct onder `<regelmap>/archief/` | PASS |
| herstellen handmatig | kopie terugzetten onder de oorspronkelijke naam; dry-run ziet weer een geldig bestand | PASS |
| logregel | alle negen velden van de `events.jsonl`-conventie, eigen `--events` pad, verkeerde naam en symlink geweigerd met origineel intact | PASS (3 tests) |
| archief veilig voor de padhook | geen `.json`-eind, geen submappen (test op de regels van `lijst_regelbestanden`, niet met de hook zelf) | PASS |

## Niet getest

- De echte padhook (`hook.py`) met een regelmap waar `archief/` in staat: alleen de regels van `lijst_regelbestanden` zijn nagelezen en nagebootst, de hook is er niet tegenaan gedraaid.
- Claude Code, een echte `~/.config/devloop/regels/`, de hoofdsessie die het script aanroept, een echte worktree-lifecycle-opruiming vooraf.
- Gelijktijdige aanroepen, een wijziging tussen controle en verwijderen (TOCTOU; alleen de hash-controle vlak voor het verwijderen is er), een vol bestandssysteem, een ander bestandssysteem voor de archiefmap, Windows.
- Rechtenfouten (alleen-lezen map) en `--events` in een andere map dan de regelmap behalve de ene test.
- Git-detectie van "gemerged": bewust niet gebouwd (zie README).
