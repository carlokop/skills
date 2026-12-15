# Stap 6: toestemmingsregels voor de loop-sessie

**Status:** Goedgekeurd (2026-12-15, Carlo): apart bestand met `--settings`, pad `~/.config/devloop/bin/`, `acceptEdits` en de extra weigerregels, alle vier volgens advies. Er is niets ingesteld; installeren doet Carlo.

Het bestand [instellingen-loop.json](instellingen-loop.json) bevat de regels voor de loop-sessie in een klantproject. Je gebruikersinstellingen (`~/.claude/settings.json`) blijven ongewijzigd. Hun 14 weigerregels gelden ook in de loop: geen merge, niets naar main of master, geen force en geen `.env`, `~/.ssh` of `~/.config/gh` lezen.

## Wat het bestand doet

| Onderdeel | Inhoud | Waarom |
|---|---|---|
| `defaultMode: acceptEdits` | bestanden wijzigen in het project zonder vraag | anders stopt de loop bij elke wijziging van Neo of Trace |
| Toegestaan zonder vraag: git | status, diff, log, show, rev-parse, merge-base, check-ignore, worktree list, fetch, switch, add, commit, `merge --no-ff`, `merge --abort`, `push`, `push -u origin`, `push origin --delete` | de stappen van `pr-lifecycle` en `jira-taakstroom` |
| Toegestaan zonder vraag: gh | `pr create`, `view`, `list`, `checks`, `comment` (dit is ook het reviewverzoek `@<APP_SLUG> <type> review`), en het lezen van het tijdstip van een comment | idem; review-poll |
| Werkmiddelen | `python3 -I ~/.config/devloop/bin/{taak-merge,review-poll,worktree-lifecycle}.py` | ook het vaste installatiepad (open punt vóór stap 12) |
| Jira | 14 Jira-tools van de Atlassian-connector, alleen Jira en niet Confluence | backlog-manager |
| Extra weigerregels | push naar main of master in andere vormen (`-u`, `HEAD:main`, `:main`, `+`, `--delete`), `git rebase`, `git reset --hard`, `gh pr review` (goedkeuren), `gh api` met merge, auto-merge | vormen die de bestaande 14 regels niet vangen; ADR-008 verbiedt ze |

Wat **wel om toestemming blijft vragen:** alles wat niet in de lijst staat. Dat zijn onder meer het installeren van packages (`npm install`, `dotnet add package`), wat bij ACT-31.11 (V15) zo hoort, en `git branch -D`.

## Gebruik

1. Kopieer de werkmiddelen en het bestand:
   `mkdir -p ~/.config/devloop/bin && for w in taak-merge review-poll worktree-lifecycle; do cp docs/dev-loop/werkmiddelen-staging/$w/$w.py ~/.config/devloop/bin/; done` en `cp docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/instellingen-loop.json ~/.config/devloop/`.
2. Start de loop-sessie in de hoofdworktree van het klantproject met `claude --settings ~/.config/devloop/instellingen-loop.json`.
3. Controleer daar met `/permissions` dat de regels er staan.

## Nog niet getest (bij stap 12)

- Of de schrijfwijze met `*` midden in een regel (`git push * HEAD:main*`) werkt.
- Of `~` in een toegestaan commando overeenkomt. De agents en skills roepen de werkmiddelen nu precies zo aan (backlog-manager, poll-subagent, pr-lifecycle, dev-loop-orchestration).
- De servernaam van de Atlassian-connector in een klantsessie. Na de overstap naar v2 kan de naam veranderen, en dan moeten de Jira-regels mee.
- **Patroonlaag, geen slot.** De weigerregels vangen de bekende vormen. Echte bescherming van main is de branch protection op GitHub (V8).

## Open vóór stap 12

- `notify` bestaat niet als werkmiddel, terwijl `feature.md` en `status-report` het noemen voor het bericht bij Klaar voor merge. `decision-inbox` bestaat wel, maar kent nog de vervallen inbox-soorten en STATUS.md. Geen van beide staat in de toestemmingen. Te beslissen: bijwerken, of vervangen door een Jira-comment en de chat.

Besloten in CHG-212 (2026-12-15): beide vervallen; Jira-commentaar en de sessie.
