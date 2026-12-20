# devloop: plugin voor de dev-loop

**Status: versie 0.4.0, in de marketplace `carlokop` (`/.claude-plugin/marketplace.json`).** Inhoud volgens CHG-214..218 (fase 4, 2026-12-20); nog niet beproefd (fase 5).

## Wat zit erin

| Onderdeel | Inhoud |
|---|---|
| `.claude-plugin/plugin.json` | manifest: naam `devloop`, versie `0.4.0` |
| `agents/` | `morpheus.md` (AGT-22, tech lead; was `task-planner`), `backlog-manager.md` (AGT-32), `simplicity-guard.md` (AGT-23) |
| `skills/` | 17 skills; naam in de frontmatter = mapnaam |
| `TERMS.md` | taalregel en vaste Nederlandse termen |

Bewust **niet** aanwezig: `hooks/`, `hooks.json`, `bin/`, `.mcp.json`. Een `bin/` komt op de PATH en `hooks/hooks.json` wordt vanzelf actief zodra de plugin aan staat; daarom staan de werkmiddelen er niet in.

## De werkmiddelen (verwijzing, geen kopie)

De loop gebruikt zes werkmiddelen: `gate-runner`, `worktree-lifecycle`, `taak-merge`, `review-poll`, `itemplan` en `limiet-poort`. Bron en tests: `docs/dev-loop/werkmiddelen-staging/<naam>/`. Vast installatiepad: `~/.config/devloop/bin/<naam>.py`, aangeroepen als `python3 -I ~/.config/devloop/bin/<naam>.py …`. Installeren (met sha256) en de toestemmingsregels: `docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/README.md`.

## Installeren door Carlo
- Proefsessie zonder installatie: `claude --plugin-dir <pad naar deze map>`.
- Blijvend: `claude plugin install devloop@carlokop`; daarna in een nieuwe sessie `claude plugin validate`.

## Terugdraaien
`claude plugin disable devloop` of `claude plugin uninstall devloop` (nieuwe sessie).

## Bekende open punten
- Morpheus laadt `socrates:vragen-en-akkoordrondes` (plugin socrates) en `planning-and-task-breakdown` (extern, U7). Niet bewezen dat een agent een skill uit een andere plugin of een externe skill voorlaadt; proefpunt in fase 5.
- Sentinel (`sentinel:sentinel`) kan geen `devloop:`-skills laden: hij heeft geen Skill-tool.
