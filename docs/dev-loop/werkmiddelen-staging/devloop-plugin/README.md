# devloop: conceptplugin voor de dev-loop (BOUWPLAN B9)

**Status: concept, versie 0.1.0, NIET geactiveerd, NIET geinstalleerd.** Deze map staat niet in `~/.claude`, `.claude/` of een marketplace. Niet gecommit.

## Wat zit erin

| Onderdeel | Inhoud |
|---|---|
| `.claude-plugin/plugin.json` | manifest: naam `devloop`, versie `0.1.0`, Nederlandse beschrijving |
| `agents/` | `task-planner.md` (AGT-22) en `simplicity-guard.md` (AGT-23), ongewijzigde kopieen uit `../../agents-staging/` |
| `skills/` | de 14 skills uit `../../skills-staging/` (alleen `SKILL.md`; `SOURCE.md` blijft in staging, want de links daarin wijzen buiten de plugin). Naam in frontmatter = mapnaam |
| `tests/controle.py` | eigen controle (`python3 -I tests/controle.py`): manifest, frontmatter, namen, verwijzingen |
| `TESTUITSLAG-B9.md` | wat is getest en wat niet |

Bewust **niet** aanwezig: `hooks/`, `hooks.json`, `bin/`, `.mcp.json`. Een `bin/` komt op de PATH en `hooks/hooks.json` wordt vanzelf actief zodra de plugin aan staat; daarom staan de werkmiddelen er niet in.

## De werkmiddelen (verwijzing, geen kopie)

Ze blijven in `../` (`docs/dev-loop/werkmiddelen-staging/`) en zijn geen onderdeel van de plugin: `padhook/` (hook.py), `integrity-check/`, `worktree-lifecycle/`, `state-and-event-log/`, `gate-runner/`, `rebase-push/`, `decision-inbox/`. Het ontwerp (BOUWPLAN B2, B7, B8) plaatst ze onder `~/.config/devloop/` (buiten de repo en buiten `~/.claude`; plek te bevestigen, GOEDKEURING vraag 14). De skills en agents noemen ze bij naam; er is geen pad in de plugin dat ernaar wijst.

## De padhook aanzetten (alleen beschreven, door Carlo)

De hook hoort NIET in de plugin: een plugin-hook geldt voor de hele sessie, de weigertests (B3, B5) zijn nog niet geaccepteerd en de regel hoort bij de gebruiker. Voorgestelde stappen, nu niet uitvoeren:
1. Na akkoord B5: kopieer `../padhook/hook.py` naar `~/.config/devloop/bin/` en maak `~/.config/devloop/regels/` aan.
2. Voeg in `~/.claude/settings.json` de `PreToolUse`-regel toe volgens `../padhook/settings-voorbeeld.json` (plaatshouders vervangen, het veld `_opmerking` weghalen).
3. Start een nieuwe sessie (de hook wordt niet tijdens een sessie herladen; niet getest).

## Installeren door Carlo (niet gedaan)

Pas nadat `planning-and-task-breakdown` (U7) is beoordeeld en de padhook staat:
- Proefsessie zonder installatie: `claude --plugin-dir <pad naar deze map>`.
- Blijvend: de map in een marketplace van Carlo opnemen (bv. `carlokop/skills`) en `claude plugin install devloop@<marketplace>`. Een marketplace-bestand is hier niet aangemaakt.
- Daarna in een nieuwe sessie `claude plugin validate` en een korte proef (zie TESTUITSLAG-B9.md).

## Terugdraaien

Niet geinstalleerd: niets te doen, de map verwijderen volstaat. Geinstalleerd: `claude plugin disable devloop` of `claude plugin uninstall devloop`, en de hook-regel uit `~/.claude/settings.json` halen (nieuwe sessie).

## Bekende open punten

- `task-planner` laadt `planning-and-task-breakdown` voor; die skill zit niet in deze plugin en is extern en niet beoordeeld (U7). Vastgesteld is niet wat Claude Code doet met een niet-vindbare voorgeladen skill (de documentatie zegt: overslaan en loggen in het debuglog).
- Sentinel (`sentinel:sentinel`) kan geen `devloop:`-skills laden: hij heeft geen Skill-tool (zie TESTUITSLAG-B9.md).
