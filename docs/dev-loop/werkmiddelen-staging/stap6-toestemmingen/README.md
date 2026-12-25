# Stap 6: toestemmingsregels voor de loop-sessie

**Status:** Goedgekeurd (2026-12-15, Carlo): apart bestand met `--settings`, pad `~/.config/devloop/bin/`, `acceptEdits` en de extra weigerregels, alle vier volgens advies. Bijgewerkt in fase 4D (2026-12-20, CHG-214..218): itemplan, test- en buildcommando's, weigerregels `git -C`, `claude` en de hoofdworktree (ASM-142); nieuw [instellingen-proef.json](instellingen-proef.json) met de limiet-poort voor de proef. Aangevuld op 2026-12-25 (devloop-sneller): `afzwak-feiten` en `slice-meting`, nog niet geïnstalleerd. Installeren doet Carlo.

Het bestand [instellingen-loop.json](instellingen-loop.json) bevat de regels voor de loop-sessie in een klantproject. Je gebruikersinstellingen (`~/.claude/settings.json`) blijven ongewijzigd. Hun 14 weigerregels gelden ook in de loop: geen merge, niets naar main of master, geen force en geen `.env`, `~/.ssh` of `~/.config/gh` lezen.

## Wat het bestand doet

| Onderdeel | Inhoud | Waarom |
|---|---|---|
| `defaultMode: acceptEdits` | bestanden wijzigen in het project zonder vraag | anders stopt de loop bij elke wijziging van Neo of Trace |
| Toegestaan zonder vraag: git | status, diff, log, show, rev-parse, merge-base, check-ignore, worktree list, fetch, switch, add, commit, `merge --no-ff`, `merge --abort`, `push`, `push -u origin`, `push origin --delete`, `branch -d` (alleen gemergde branches; ACT-34.9) | de stappen van `pr-lifecycle` en `jira-taakstroom` |
| Toegestaan zonder vraag: gh | `pr create`, `view`, `list`, `checks`, `comment` (dit is ook het reviewverzoek `@<APP_SLUG> <type> review`), en het lezen van het tijdstip van een comment | idem; review-poll |
| Werkmiddelen | `python3 -I ~/.config/devloop/bin/{taak-merge,review-poll,worktree-lifecycle,gate-runner,itemplan,afzwak-feiten,slice-meting}.py` (limiet-poort alleen in de proefinstellingen) | ook het vaste installatiepad (open punt vóór stap 12); de gate-runner draait goedgekeurde build- en testcommando's en daarmee projectcode met jouw rechten; geen sandbox. Hij leest alleen een allowlist onder `~/.config/devloop/`. `afzwak-feiten` en `slice-meting` lezen alleen |
| Testen en bouwen (Neo, Trace) | `npm test`, `npm run`, `npx --no-install vitest`, `npx --no-install playwright test`, `dotnet test --no-restore`, `dotnet build --no-restore` | CHG-214 vragen 43 en 47: niets stil ophalen; kale `npx` blijft vragen |
| Jira | 14 Jira-tools van de Atlassian-connector, alleen Jira en niet Confluence | backlog-manager |
| Extra weigerregels | push naar main of master in andere vormen (`-u`, `HEAD:main`, `:main`, `+`, `--delete`), `git rebase`, `git reset --hard`, `gh pr review` (goedkeuren), `gh api` met merge, auto-merge | vormen die de bestaande 14 regels niet vangen; ADR-008 verbiedt ze |
| Weigerregels CHG-214/215 | `git -C` (PRC-37 werkregel 5: subagents gebruiken `cd <pad> && ...`), `claude` (vraag 49), Edit en Write in de hoofdworktree op `./docs/**`, `./CLAUDE.md`, `./AGENTS.md`, `./CONSTRAINTS.md`, `./GLOSSARY.md`, `./.claude/rules/**` (ASM-142: Loop 1 schrijft in de plan-werkmap `.worktrees/plan-*`) | padvorm relatief aan de map waarin de sessie start; werking toetsen in de proef (P-10) |

Wat **wel om toestemming blijft vragen:** alles wat niet in de lijst staat. Dat is onder meer `git branch -D` en een losse `npm install` of `dotnet add package`. Installeren in een taakworktree loopt via `worktree-lifecycle installeer` (AGT-08, vaste commando's; CHG-214 vragen 42 en 50), zonder vraag.

## Gebruik

1. **Eenmalig opruimen (CHG-213), bij de go van stap 11b:**
   - Weg: `rm ~/.config/devloop/bin/{hook,integrity-check,state-and-event-log,regels-opruimen}.py && rm -r ~/.config/devloop/bin/__pycache__`. Dit volgt uit niet-activeren (B-200 C13, B-202) en vervallen (B-200 C25, CHG-208).
   - Alleen als Carlo bevestigt dat hij het niet meer met `--settings` gebruikt: `rm ~/.config/devloop/instellingen-asp-facturen.json`. Daar is nog geen besluit over: het is technische opruiming, want `instellingen-loop.json` vervangt het (akkoord stap 6).
   - Blijven staan: `regels/` en `hook-besluiten.jsonl` (gegevens van de B10-proef; ze voeren niets uit) en `allowlist-asp-facturen.json`.
2. Kopieer de werkmiddelen en het bestand:
   `mkdir -p ~/.config/devloop/bin && for w in taak-merge review-poll worktree-lifecycle gate-runner itemplan limiet-poort afzwak-feiten slice-meting; do cp docs/dev-loop/werkmiddelen-staging/$w/$w.py ~/.config/devloop/bin/; done` en `cp docs/dev-loop/werkmiddelen-staging/stap6-toestemmingen/instellingen-{loop,proef}.json ~/.config/devloop/`. Vergelijk daarna de sha256 met staging (`sha256sum`). Dit vervangt ook de oude `worktree-lifecycle.py` en `gate-runner.py`.
3. Per project: `~/.config/devloop/allowlist-<mapnaam van de hoofdworktree>.json` met `exact`, `gates_snel`, `gates_volledig` (CHG-216 §6.3), `omgeving` (bouwspecificatie §2.4, CHG-217) en zo nodig `secret_scan` en `dev_server` (§4.8 van voorstel CHG-213). De hoofdsessie schrijft hem na jouw akkoord op de letterlijke commando's. `allowlist-asp-facturen.json` nalopen op `npm run`/`pnpm` (mag niet in `exact`).
4. Controleer: `ls ~/.config/devloop/bin` toont `afzwak-feiten.py`, `gate-runner.py`, `itemplan.py`, `limiet-poort.py`, `review-poll.py`, `slice-meting.py`, `taak-merge.py`, `worktree-lifecycle.py` (plus reservekopieën `*.bak-*`).
5. Start de loop-sessie in de hoofdworktree van het klantproject met `claude --settings ~/.config/devloop/instellingen-loop.json`. Tijdens de proef (fase 5) start je in plaats daarvan met `claude --settings ~/.config/devloop/instellingen-proef.json`: dat bestand bevat de loopregels plus het limiet-poort-blok. Na een geslaagde proef komt dat blok in `instellingen-loop.json` (limiet-poort SPEC §9). Testdrempels: `~/.config/devloop/limiet-poort.json`, door Carlo bij de start van de proef.
6. Controleer daar met `/permissions` dat de regels er staan.

## Nog niet getest (bij stap 12)

- Of de schrijfwijze met `*` midden in een regel (`git push * HEAD:main*`) werkt.
- Of `~` in een toegestaan commando overeenkomt. De agents en skills roepen de werkmiddelen nu precies zo aan (backlog-manager, pr-lifecycle, dev-loop-orchestration).
- Of `afzwak-feiten` zonder vraag draait: `slice-build` roept hem aan in een samengesteld commando dat de uitvoer naar `.devloop/` schrijft.
- Of de leeslus na "wacht op merge" (`timeout 43200 bash -c …`, `pr-lifecycle`) en `gh run rerun` zonder vraag draaien; er staat geen regel voor. Blijft de vraag open terwijl Carlo weg is, dan wordt de merge niet vanzelf opgemerkt.
- De servernaam van de Atlassian-connector in een klantsessie. Na de overstap naar v2 kan de naam veranderen, en dan moeten de Jira-regels mee.
- (bij stap 11c) Of de toestemmingsregels voor de browserkoppeling tot `localhost` kunnen beperken. Waarschijnlijk niet: dan is 'alleen localhost' een afspraak in de skills en agents, geen slot.
- **Patroonlaag, geen slot.** De weigerregels vangen de bekende vormen. Echte bescherming van main is de branch protection op GitHub (V8).

## Open vóór stap 12

- `notify` bestaat niet als werkmiddel, terwijl `feature.md` en `status-report` het noemen voor het bericht bij Klaar voor merge. `decision-inbox` bestaat wel, maar kent nog de vervallen inbox-soorten en STATUS.md. Geen van beide staat in de toestemmingen. Te beslissen: bijwerken, of vervangen door een Jira-comment en de chat.

Besloten in CHG-212 (2026-12-15): beide vervallen; Jira-commentaar en de sessie.

Besloten in CHG-213 (2026-12-15): gate-runner uitgebreid en toegestaan; memory-check en ui-gates vervallen; oude kopieën weg; browserkoppeling in stap 11c.
