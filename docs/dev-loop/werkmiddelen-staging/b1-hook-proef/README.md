# B1 hook-proef (uitgevoerd, 2026-12-10)

Doel: zie ../../B1-UITKOMST.md. Alles draait in een wegwerpmap buiten de repo; niets in `~/.claude` of projectinstellingen.

## Bestanden
- `hook-log.py`: logt de hook-invoer (`log`) of weigert als "verboden" in `tool_input` staat (`deny`; exit 2, of JSON met `B1_DENY_STIJL=json`). Python 3, alleen stdlib, geen netwerk.
- `settings-log.json`, `settings-deny.json`: bevatten het absolute pad naar `hook-log.py` in deze map; pas dat pad aan als je de map verplaatst. `settings-deny.json` bevat ook `permissions.deny: Bash(git push --force *)`.
- `proef-agents/`: twee proefagents (`schrijver`, `wtschrijver` met `isolation: worktree`) voor `<proefmap>/.claude/agents/`.
- `uitkomst-log.jsonl`, `uitkomst-deny.jsonl`: de gelogde hook-invoer van de proef (een regel per aanroep).

## Herhalen
```
P=/tmp/b1-proef; mkdir -p $P/.claude && cp -r proef-agents $P/.claude/agents
cd $P && git init -q . && git commit -q --allow-empty -m init
B1_PROEF_DIR=$P claude -p "<prompt>" --settings <pad>/settings-log.json --setting-sources project \
  --plugin-dir <repo>/agents/sentinel --model sonnet --allowedTools Write Bash Agent --max-budget-usd 2 --output-format json
```
Let op: `--permission-mode bypassPermissions` werd door de auto-modus geweigerd; `--allowedTools` werkt. Prompts die de proef deed staan in B1-UITKOMST.md (samengevat).
