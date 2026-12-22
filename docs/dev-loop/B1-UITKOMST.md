# B1 uitkomst: wat ontvangt een PreToolUse-hook

Gedraaid op 2026-12-10 met Claude Code 2.1.341. Bronnen: [hooks](https://code.claude.com/docs/en/hooks) (alleen de eerste 100.000 van 305.000 tekens gelezen), [permissions](https://code.claude.com/docs/en/permissions). Proef: `werkmiddelen-staging/b1-hook-proef/` (logs: `uitkomst-log.jsonl`, `uitkomst-deny.jsonl`). Labels: **doc** = uit de documentatie, **proef** = zelf waargenomen, **open** = niet vastgesteld.

## Antwoorden

| | Antwoord | Label |
|---|---|---|
| a | Ja. Binnen een subagent bevat de invoer `agent_id` en `agent_type`. Waargenomen: `Explore`, `sentinel:sentinel` (plugin-agent: `<plugin>:<agent>`), `schrijver` (projectagent), `wtschrijver`. In de hoofdsessie ontbreken beide velden. | doc + proef |
| b | Velden voor Write, Edit en Bash: `session_id`, `prompt_id`, `transcript_path`, `cwd`, `scratchpad_dir`, `permission_mode`, `effort`, `hook_event_name`, `tool_name`, `tool_input`, `tool_use_id`; in een subagent erbij `agent_id`, `agent_type`. Waargenomen: Write (`file_path`, `content`), Bash (`command`, `description`). Edit, MultiEdit en NotebookEdit zelf niet geprobeerd. De aanroep van een subagent heet `tool_name: "Agent"` (niet `Task`), met `tool_input.prompt`, `description`, `subagent_type`. `cwd` van de subagent is de map van de hoofdsessie (zonder worktree). Het hookproces draait ook in die map. | doc + proef |
| c | Ja. Bij `isolation: worktree` is `cwd` `<proefmap>/.claude/worktrees/agent-<id>`, ook het werkmap van het hookproces; `file_path` van de Write is absoluut in die worktree. `CLAUDE_PROJECT_DIR` stond in de omgeving van de hook en bleef de proefmap (projectwortel), ook voor de worktree-agent. | doc + proef |
| d | Ja voor de hoofdsessie en voor een subagent met JSON `permissionDecision: deny` (Write door `schrijver` geweigerd, bestand niet aangemaakt, daarna ging een toegestane Write gewoon door). Exit 2: waargenomen voor de hoofdsessie (Write en Agent geweigerd, stderr als weigertekst); voor een subagent-Write met exit 2 niet apart gedraaid (doc: exit 2 blokkeert elke PreToolUse). Een hook kan ook de Agent-aanroep zelf weigeren (zo gebeurde per ongeluk, omdat het woord in de prompt stond). Weigering is een melding aan het model; het model gaat er in de proef niet omheen. | doc + proef |
| e | Doc: alleen letters, cijfers, `_`, `-`, spatie, `,` en `|` is een exacte lijst; andere tekens maken er een JavaScript-regex van (niet verankerd). `Write\|Edit\|MultiEdit\|NotebookEdit\|Bash` is dus een geldige lijst. Proef: `Write\|Edit\|MultiEdit\|NotebookEdit\|Bash\|Agent\|Task` vuurde voor Write, Bash en Agent. Een bare naam van MCP-server matcht niets (`mcp__x__.*` nodig). | doc + proef |
| f | Doc: bewerkingen van hooks in settingsbestanden worden "normaal" door de bestandswatcher opgepakt; er is een `ConfigChange`-event. Niet getest, ook niet voor het `--settings`-bestand. Ontwerp niet laten steunen op herladen: hoofdsessie start na wijziging een nieuwe sessie. | doc, proef open |
| g | Doc: `Bash(git push --force *)` met een spatie voor `*` is een prefix op woordgrens; `:*` is gelijkwaardig; zonder spatie (`--force*`) matcht ook `--force-with-lease`. Proef met `Bash(git push --force *)`: `git push --force origin master` geweigerd; `git push --force-with-lease origin master` NIET geweigerd (goed); `git push origin master --force` NIET geweigerd (gat: vlag achteraan). | doc + proef |

Extra: de hook werkt voor een plugin-subagent (`sentinel:sentinel`, geladen met `--plugin-dir`). `--settings` met `--setting-sources project` werkte om user-instellingen buiten de proef te houden. Bovendien: PreToolUse-hooks uit `--settings` draaien in subagents (alle waargenomen).

## Wat dit betekent voor 02 §3

- **Klopt:** de hook kan per agent beslissen op `agent_type`, ook voor plugin-agents en in worktrees; matcher `Write|Edit|MultiEdit|NotebookEdit|Bash` is geldig; weigeren werkt voor subagents. De hoofdsessie herkenbaar als "geen `agent_id` en geen `agent_type`" (fail-closed-regel van §3.2 over "aantoonbaar hoofdsessie" is dus uitvoerbaar).
- **Aanpassen:** (1) de agentnaam van een plugin-agent is `plugin:agent` (`sentinel:sentinel`); de regels moeten die volledige naam gebruiken (en eventueel de korte naam voor projectagents). (2) `cwd` is voor een subagent zonder `isolation` gelijk aan de hoofdmap; de worktree van de feature moet dus via het absolute `file_path` en de regels worden bepaald, niet uit `cwd`, tenzij de hoofdsessie zelf in die worktree werkt (niet getest: `EnterWorktree`). (3) Padnormalisatie moet op `tool_input.file_path` (Write/Edit) werken; bij Bash alleen op de commandotekst. (4) Een hook die op "verboden" in `tool_input` van `Agent` zoekt blokkeert ook de start van de subagent: de padhook mag alleen de schrijftools en Bash beoordelen (of Agent bewust apart).
- **Terugval als de agentnaam ontbreekt:** niet nodig gebleken voor de geteste vier agents. Voor de zekerheid blijft fail-closed: zonder `agent_type` én zonder `agent_id` geldt de hoofdsessie, met `agent_id` maar zonder bekende `agent_type` weigeren. Wie dat anders wil (bijv. een oudere versie) kan de agent afleiden uit `transcript_path` of een regelbestand per `agent_id` dat de hoofdsessie bij SubagentStart vastlegt (niet getest).
- **Deny-regels (§3.3):** schrijf `Bash(git push --force *)`, `Bash(git push * --force *)` en `Bash(git push * -f *)` (en varianten met `-f`) apart, laat `--force-with-lease` toe en zet `git push` voor het overige achter de hook. Deny-regels in `permissions` gelden voor de hele sessie, niet per agent (niet apart getest).

## Voorstel voor BOUWPLAN.md (alleen voorstel)

- B1: markeer als uitgevoerd (proef 2026-12-10, kosten circa 0,7 dollar, vier korte aanroepen); vervang "C draait de proef" door "P heeft de proef gedraaid; C hoeft niets".
- B2: hook bepaalt de agent met `agent_type` (volledige naam, ook `plugin:agent`); hoofdsessie is "geen `agent_id`"; padregels op `tool_input.file_path`; matcher zonder `Agent`; deny bij `permissionDecision` JSON (of exit 2).
- B3: voeg weigertests toe voor een subagent-Write met exit 2 en voor Edit, MultiEdit en NotebookEdit (hier niet gedraaid), en voor `git push origin x --force`.
- B4: deny-regels uitbreiden met de achteraan-vlag-vormen; de onzekerheid "raakt `--force` het bedoelde commando" in §1 is daarmee grotendeels opgelost.
- Open houden: herladen van hook-config tijdens een sessie (f) en `EnterWorktree`.

## Wat niet is getest

Edit, MultiEdit, NotebookEdit; exit 2 binnen een subagent; herladen tijdens een sessie; `EnterWorktree`; de `.claude/worktrees`-map blijft als resten in de proefmap (buiten de repo). Verbruik: 4 `claude -p`-aanroepen (sonnet, elk een hoofdsessie met 1 tot 4 subagents), totaal circa 0,7 dollar (0,42 + 0,08 + 0,08 + 0,09). Twee proefontwerpfouten (woord in Agent-prompt; hoofdlettergevoelig) kostten twee extra aanroepen.
