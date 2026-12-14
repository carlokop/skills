# ADR-001: Orkestratie van Loop 2

**Status:** voorgesteld, wacht op goedkeuring van pakket 1. **Context:** §4.6 van de opdracht.

## Feiten (geverifieerd)
- Subagents **kunnen** subagents starten (standaard tot 3 lagen, `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH`); bron `code.claude.com/docs/en/sub-agents.md`, ook in `organisatie/bronnen/claude-code-feiten.md`. De aanname in de opdracht ("subagents kunnen geen subagents starten") klopt dus niet.
- `AskUserQuestion` werkt niet in een subagent: vragen aan Carlo lopen via bestanden en de Decision Inbox.
- `isolation: worktree` bestaat voor subagents (vertrekt standaard van de default branch, niet van HEAD), en `claude --worktree <naam>` voor sessies. Headless: `claude -p` met `--max-budget-usd`, `--max-turns`, `--allowedTools`, `--resume`; subagents en skills werken headless.
- tmux 3.6 is beschikbaar op de machine.

## Opties
| | Voor | Tegen |
|---|---|---|
| **A** feature-worker als subagent met worktree | Eenvoudig | Verliest onafhankelijkheid van reviewers (R6) |
| **B** per feature een headless sessie in de worktree die rol-subagents aanroept | Procesisolatie, scriptbaar | Extra opzet, overdracht alleen via bestanden |
| **C** hoofdvenster als enige orchestrator, korte bestanden | Past bij je werkwijze, geen extra opzet | Een OOM of crash van VS Code stopt alles |
| **D** loop op eigen server | Werkt zonder jou | Veel complexiteit; later |

## Besluit (jouw antwoord op Checkpoint 1)
**Eerst C**: hoofdsessie met rol-subagents; **B in tmux alleen als de pilot erom vraagt**. Omdat subagents wel subagents kunnen starten, is tmux niet nodig om dat te omzeilen; het blijft alleen een keuze voor procesisolatie.

**Meetpunten voor de overstap** (in de pilot): VS Code-crash of OOM tijdens een feature · twee features tegelijk · piekgeheugen per zware stap · tokens en geheugen per extra sessie. D is later.

**Hervatten:** alle voortgang staat in bestanden; na een onderbreking hervat de orchestratie vanaf de laatste voltooide stap met lage parallelliteit (m05).
