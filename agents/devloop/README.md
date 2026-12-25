# devloop: plugin voor de dev-loop

**Status: versie 0.6.3, in de marketplace `carlokop` (`/.claude-plugin/marketplace.json`).** Inhoud volgens CHG-214..218, CHG-224, CHG-225 en CHG-226 (fase 4, 2026-12-20; CHG-225 2026-12-22; CHG-226 2026-12-23); nog niet beproefd (fase 5).

## Wat zit erin

| Onderdeel | Inhoud |
|---|---|
| `.claude-plugin/plugin.json` | manifest: naam `devloop`, versie `0.6.3` |
| `agents/` | `backlog-manager.md` (AGT-32) |
| `skills/` | 12 skills; naam in de frontmatter = mapnaam |
| `TERMS.md` | taalregel en vaste Nederlandse termen |

Bewust **niet** aanwezig: `hooks/`, `hooks.json`, `bin/`, `.mcp.json`. Een `bin/` komt op de PATH en `hooks/hooks.json` wordt vanzelf actief zodra de plugin aan staat; daarom staan de werkmiddelen er niet in.

## De werkmiddelen (verwijzing, geen kopie)

De loop gebruikt acht werkmiddelen: `gate-runner`, `worktree-lifecycle`, `taak-merge`, `review-poll`, `itemplan`, `limiet-poort`, `afzwak-feiten` en `slice-meting`. Bron en tests: `docs/dev-loop/werkmiddelen-staging/<naam>/`. Vast installatiepad: `~/.config/devloop/bin/<naam>.py`, aangeroepen als `python3 -I ~/.config/devloop/bin/<naam>.py …`. Installeren (met sha256) en de toestemmingsregels: `docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/README.md`.

## Installeren door Carlo
- Proefsessie zonder installatie: `claude --plugin-dir <pad naar deze map>`.
- Blijvend: `claude plugin install devloop@carlokop`; daarna in een nieuwe sessie `claude plugin validate`.

## Terugdraaien
`claude plugin disable devloop` of `claude plugin uninstall devloop` (nieuwe sessie).

## Bekende open punten
- Sentinel (`sentinel:sentinel`) kan geen `devloop:`-skills laden: hij heeft geen Skill-tool.
