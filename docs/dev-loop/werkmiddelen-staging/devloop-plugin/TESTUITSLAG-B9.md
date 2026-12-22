# TESTUITSLAG B9: plugin devloop 0.1.0 (concept)

Datum 2026-12-10, Claude Code 2.1.341. Niets geinstalleerd, niets in `~/.claude`, `.claude/` of settings-bestanden van repo of projecten gewijzigd; geen commits.

## 1. Validatie

| Controle | Uitslag |
|---|---|
| `claude plugin validate <map>` | Validation passed. Herkent 14 skills (`devloop:<naam>`) en 2 agents (`devloop:task-planner`, `devloop:simplicity-guard`); geen fouten of waarschuwingen in het manifest |
| `claude plugin validate <map> --profile directory` | alleen een waarschuwing: geen icoon (ICON_MISSING). Telt niet voor een lokale plugin; niet opgelost. De README van de repo-root werd als README genomen |
| `python3 -I tests/controle.py` | manifest (naam, versie 0.1.0, beschrijving, geen hooks/mcp), 14 skills met `name` = mapnaam en description, 2 agents met vereiste velden en zonder genegeerde velden, verwijzingen in Markdown: alles OK, op een punt na: `task-planner` noemt `planning-and-task-breakdown`, die niet in de plugin zit (verwacht, U7) |

## 2. Officiele documentatie (WebFetch, code.claude.com: plugins-reference, plugins/components, sub-agents)

- Componenten krijgen de naam `<plugin>:<naam>`; skills `/<plugin>:<map>`, agents `<plugin>:<naam>`.
- Subagent-veld `skills:` laadt de volledige skilltekst bij de start. Het veld regelt alleen het voorladen; zonder dit veld kan een subagent "project, user and plugin skills" via de Skill-tool zelf vinden en aanroepen. Is een voorgeladen skill niet te vinden, dan wordt hij overgeslagen met een regel in het debuglog.
- Het weglaten van `Skill` uit `tools` voorkomt dat een subagent skills aanroept.
- Plugin-agents negeren `permissionMode`, `hooks`, `mcpServers`, `initialPrompt` (de twee conceptagents gebruiken ze niet).
- `bin/` komt op de PATH en `hooks/hooks.json` wordt geladen zodra de plugin aan staat; reden voor de keuze in README.
- De documentatie zegt niet of `skills:` een naam met plugin-voorvoegsel (`devloop:x`) accepteert, noch hoe korte namen over plugins heen worden opgelost: niet vastgesteld uit de documentatie.

## 3. Proef (2 aanroepen van `claude -p`, tijdelijke map buiten de repo, `--plugin-dir`, `--settings` met `{}`, `--setting-sources project`, `--allowedTools "Agent[,Skill]"`, geen bypassPermissions)

| Nr | Opzet | Uitkomst |
|---|---|---|
| 1 | alleen devloop; subagent `devloop:simplicity-guard` (voorgeladen `simplicity-review`, korte naam) | De agent had de skilltekst in zijn context en citeerde de eerste kop "# Eenvoudstoets"; dat klopt met `skills/simplicity-review/SKILL.md`. De korte naam in `skills:` wordt dus binnen de eigen plugin opgelost |
| 2 | devloop + sentinel + atlas geladen; `sentinel:sentinel` en `atlas:atlas-licht` vragen skill `devloop:decision-log` te laden | `atlas:atlas-licht` (heeft Skill-tool): geladen, eerste kop "# Besluitenlogboek" (klopt). `sentinel:sentinel`: heeft GEEN Skill-tool (Read, Bash; Grep en Glob noemde hij niet), dus kon hij de skill niet laden. Er is niets bijgewerkt of gelezen |

**Conclusie:** een agent van een andere plugin kan een `devloop:`-skill laden via de Skill-tool als hij dat tool heeft (vastgesteld voor atlas-licht). Voor Sentinel kan dat niet zonder Skill-tool in zijn `tools`, of een `skills:`-regel in `sentinel.md`; beide zijn wijzigingen van het beschermde bestand (02 §6 sluit die voor nu uit). Sentinel krijgt dus geen `skills_required`, zoals 02 al aannam.

**Verbruik:** aanroep 1 circa 0,32 dollar, aanroep 2 circa 0,42 dollar; samen circa 0,74 dollar (opgave `total_cost_usd`).

## 4. Niet vastgesteld

- Of `skills:` met `devloop:<naam>` in een agent van een andere plugin werkt (niet getest, niet in de documentatie).
- Wat er gebeurt met `planning-and-task-breakdown` bij de planner (niet getest; de skill ontbreekt in de plugin). De task-planner is zelf niet gestart.
- Gedrag bij een blijvende installatie via een marketplace, `/reload-plugins`, en naamconflicten met een gelijknamige gebruikers- of projectskill.
- Of de agents inhoudelijk goed werken (de conceptteksten zijn niet getest), en of de hook (niet in de plugin) werkt met subagents van deze plugin: `agent_type` zal `devloop:task-planner` zijn (B1 liet dit zien voor `sentinel:sentinel`; voor devloop niet gemeten).
- Dat de proef met Skill-tool ook zonder `Skill` in `--allowedTools` werkt (wel meegegeven).
