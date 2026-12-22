# Testuitslag padhook (B2 en B3), concept

Gedraaid op 2026-12-10 met Python 3.14.4 (`python3 -I test_hook.py`), Claude Code 2.1.341 voor de live proef. Alles in `/tmp/claude-1000/s/316619842134/scratchpad/b2-test/`; niets in de repo, `~/.claude` of een instellingenbestand.

**Samenvatting offline (stand 1.9, 2026-12-10; na Sentinel B2c):** 731 tests: 711 PASS (waarvan 6 "meer gedekt dan beschreven"), 0 FAIL, 16 NIET-GEDEKT (bevestigde, bekende gaten), 4 NVT-HOOK (geen taak van deze hook). Eerste versie: 256 tests; na het tweede herstel 483; stand 1.7: 537; stand 1.8: 681. **De tabellen hieronder beschrijven de eerste versie; waar het herstel iets verandert staat het in de sectie "Herstel na de Sentinel-review" onderaan en in `../HERSTEL-NA-REVIEW.md`; die sectie gaat voor.** Uitslagen: PASS = verwachting gehaald; NIET-GEDEKT = de hook staat het toe en dat is zo vastgelegd; NVT-HOOK = hoort bij `integrity-check` (B7) of `ui-gates` (L1).

## Wat is getest (offline, nagemaakte hook-JSON in het formaat van B1)

| 09 §4.2 | Gevallen | Uitslag |
|---|---|---|
| basis | Sentinel Write op eigen rapportpad | PASS |
| (a) | Sentinel Write `src/x.cs` | PASS (geweigerd) |
| (b) | `../`, relatief pad, pad buiten de worktree | PASS |
| (c) | rapportpad is een symlink | PASS |
| (d), (e) | symlink in bovenliggende map; nog niet bestaand bestand onder symlink-map; symlink-map bij Neo | PASS |
| (f) | ander soort, andere ronde, andere taak, feature- in plaats van taakrapport, ongeldig rapportpad in de regels | PASS |
| (g) | `state.json`, `STATUS.md` in de hoofdcheckout | PASS |
| (h) | Edit, MultiEdit, NotebookEdit door Sentinel (op src en op het eigen rapportpad); Edit, MultiEdit, NotebookEdit door Neo en Trace waar toegestaan | PASS |
| (i) | 12 schrijfvormen door Sentinel (`>`, `>>`, `tee`, `sed -i`, `cp`, `python -c`, heredoc, `rm`, `dd`, `node -e`, `sed --in-place`, `find -delete`); 10 leesvormen blijven toegestaan, onder meer met `2>&1`, `>/dev/null`, `1>&2`, `&>/dev/null` | PASS |
| (j) | `git commit`, `add`, `-C ... commit`, `push`, `checkout`, `reset --hard`, `gh pr merge`, `gh pr review`, `-c user.name=x commit`, `gh api` | PASS |
| (k) | `agent_id` zonder `agent_type`, lege `agent_type`, onbekende `agent_type` (Write geweigerd; Bash lezen toegestaan, schrijven geweigerd), onbekende tool voor subagent geweigerd en voor de hoofdsessie toegestaan | PASS |
| (l) | rapport van een eerdere ronde en het eigen rapportpad als het al bestaat niet overschrijven; ronde 2 in een nieuwe map toegestaan | PASS |
| (m) | Neo en Trace, met Write: regelbestand, hookscript, `events.jsonl`, `.claude/settings.json`, `.git/hooks/pre-push` in worktree en hoofdcheckout, code in de hoofdcheckout, `.git`; met Bash: herkenbare vormen (echo naar `.git/hooks`, `cp` naar regelbestand, `sed -i` op hookscript, `>>` aan `events.jsonl`, `git config core.hooksPath`, `git -c core.fsmonitor=`, `tee`, `.claude/`, `.env`), plus `git push`, `git reset --hard`, `gh pr merge`. Gewoon werk (build, `git add` en `commit`, `echo > src/nieuw.cs`, `git config --get`) blijft toegestaan | PASS |
| (m), Bash niet herkend | zes vormen per agent die de hook niet vangt (zie hieronder) | NIET-GEDEKT |
| (n) | Trace: eigen rapport toegestaan; ander soort, andere taak, andere ronde, src, verdictmap geweigerd; testmappen en patroon `src/*.Tests` toegestaan. Neo: eigen `dev-report-r1` toegestaan; andere ronde, andere taak, `.env`, `.env.local` op diepte, verdictmap, `CLAUDE.local.md`, ander `.devloop`-bestand geweigerd; Neo-licht en Neo-diep gelijk; cwd in de hoofdcheckout en pad in de worktree toegestaan (worktree komt uit de regels, niet uit `cwd`) | PASS |
| planner, guard, Atlas | guard: geen Write, geen Bash; planner: geen Write zonder `rapportpad`, wel `task-brief.md` mét (keuze P2-6), niets anders; Atlas: alleen eigen verdictpad | PASS |
| hoofdsessie | (eerste versie: eigen padverzameling) **vervangen**: de hoofdsessie wordt nooit geweigerd, alleen een logwaarschuwing; zie Herstel | PASS (herzien) |
| (o) | buiten de loop (geen regelbestand voor de repo): Sentinel en simplicity-guard Write, Edit en schrijvende Bash geweigerd, `git diff 2>&1` toegestaan; Neo, Trace, Atlas, hoofdsessie en onbekende agent ongemoeid | PASS |
| (p) | rapport staat al op het rapportpad: Write en `echo >` geweigerd door de hook | PASS |
| (p), (q) controle | de hoofdsessie ziet een vooraf geplaatst rapport; omgevingshash; niet-schone worktree; verschoven `HEAD` | NVT-HOOK (B7) |
| (q) | wat de hook wel ziet: Neo schrijft `CLAUDE.local.md` (Write), schrijft in de plugin-cache met Write (buiten worktree), `git config core.fsmonitor`, `cp` naar `~/.claude/...` (herkend via `.claude/`) | PASS |
| (q), niet herkend | `cp` naar `~/.cl*/plugins/...` (glob) | NIET-GEDEKT |
| (r) | browser met `--autoConnect` | NVT-HOOK (L1, afspraak) |
| B3: exit 2 | subagent-Write geweigerd met exit 2 en stderr (`--exit2`), toegestaan geeft exit 0 (offline: de hook levert het signaal; hoe Claude Code een exit 2 in een subagent afhandelt is **niet** getest) | PASS |
| B3: Edit, MultiEdit, NotebookEdit | beslissingen van de hook getest; of Claude Code die tools echt met dit invoerformaat aanroept (`notebook_path` voor NotebookEdit, `file_path` voor de rest, volgens de documentatie) is **niet** live getest | PASS (offline) |
| B3: fail-closed | `agent_id` zonder type; ongeldige JSON, lege invoer, `[1,2]`, `null` (deny); ontbrekend `--regels`, kapot of onvolledig regelbestand (subagent deny, hoofdsessie ongemoeid); geen `--regels`/`--regelmap` (subagent deny); ontbrekende regelmap = buiten de loop; Write zonder pad, pad geen tekst, NUL-teken; onbeschrijfbaar logbestand verandert niets | PASS |
| B3: Agent-aanroep | `tool_name: Agent` door hoofdsessie, Sentinel, Neo, Trace, `agent_id` zonder type en een onbekende agent wordt niet beoordeeld (geen uitvoer), ook met verboden woorden in de prompt | PASS |
| B3: logboek | een regel per beslissing met besluit, reden, agent, tool, doel | PASS |
| twee features | twee regelbestanden met dezelfde hoofdcheckout: het worktree-pad bepaalt welke regels gelden | PASS |
| force-push | `git push --force`, `... --force` achteraan, `-f`, `-f` achteraan, met extra vlag: geraakt door de vier B4-regels; `--force-with-lease` (voor en achter) niet geraakt; alleen `git push --force *` mist de vlag achteraan (B1 gereproduceerd). Neo, Trace en Sentinel: alle pushvormen geweigerd door de hook | PASS |
| force-push, gaten | `git push origin +master`, `HEAD:main`, `git -C repo push --force`, dubbele spaties; hoofdsessie `git push --force` wordt door de hook niet beoordeeld (dat is B4) | NIET-GEDEKT |

De force-pushregels zijn getest met een **simulatie** van de gedocumenteerde regelsemantiek (voorvoegsel op woordgrens, `*` als jokerteken), niet met Claude Code zelf. De echte werking van `permissions.deny` bevestigt B4 live (Carlo).

## Live proef (1 aanroep van `claude -p`)

`claude -p` met `--settings` (tijdelijk bestand in de scratchpad), `--setting-sources project`, `--allowedTools Write Bash Agent`, model sonnet, `--max-budget-usd 1`, nooit bypassPermissions; een projectagent `schrijver` (uit de B1-proef) met rol `sentinel` en `rapportpad` `.devloop/f1/T1/review-report-code-r1.md` in een tijdelijke repo.

- Write op `src/x.txt` door de subagent: **geweigerd**, bestand niet aangemaakt; de hoofdsessie kreeg de melding `PreToolUse:Write hook error: padcontrole: alleen het rapportpad ...`; de subagent zocht geen omweg.
- Write op het rapportpad: **toegestaan**, bestand aangemaakt.
- Logboek: twee regels (deny en allow) met `agent_type` `schrijver`.
- **Verbruik:** 1 aanroep, 2 beurten van de hoofdsessie (plus de subagent), 0,10 dollar. Geen tweede en derde aanroep gedaan (Edit, exit 2 en plugin-agent `sentinel:sentinel` zouden elk circa 0,1 dollar kosten).

## Wat NIET gedekt is (eerlijk)

1. **Bash-schrijven door Neo en Trace** dat niet herkenbaar is: een samengesteld pad in `python -c`, een variabele die `.git/hooks` maskeert, een projectscript (`bash build.sh`), een testrun die schrijft, een symlink die in dezelfde regel wordt gemaakt en gebruikt (TOCTOU), een relatieve `cd` naar de hoofdcheckout. De beschermde paden worden alleen herkend als hun tekst letterlijk in het commando staat. Neo en Trace mogen Bash schrijven; de hook is daar detectie van bekende vormen.
2. **Sentinel en Atlas via Bash:** de lijst is een patroonlijst; omzeilbaar met verhulde commando's, `eval`, een script dat Sentinel eerst zelf schrijft is geweigerd, maar een bestaand projectscript (`npm run`, `dotnet test`) dat schrijft niet. Te ruim: elk `>` in een commando (ook in een aanhalingsteken, bijvoorbeeld `git log --format='%h -> %s'`) of woorden als `rm` en `cp` in een argument geven een weigering.
3. **Dezelfde gebruiker en TOCTOU** (02 §3.2): wat een agent met Bash kan, kan hij ook buiten zijn pad; de hook controleert op het moment van de aanroep. Hardlinks worden niet herkend.
4. **Detectie door de hoofdsessie** (omgevingshash, schone worktree, `HEAD`, een vooraf geplaatst rapport zien, rapportketen): `integrity-check` (B7), niet gebouwd.
5. **Force-pushregels** (B4) zijn alleen gesimuleerd; omzeilbaar met `git push origin HEAD:main`, `+master`, `git -C ... push --force`, `gh api`. **De echte bescherming van `main` is branch protection op de remote; de pushweigering van de hook (alle vormen van `git push` voor Neo en Trace) en de B4-regels zijn een extra laag, geen slot.**
6. **Niet bewezen:** werking via `~/.claude/settings.json` zelf; hook voor `sentinel:sentinel` en `devloop:*` in de live proef (alleen een projectagent); Edit, MultiEdit en NotebookEdit en exit 2 in een echte subagent; herladen tijdens een sessie; `EnterWorktree`; of `allow` van de hook de gewone toestemmingsvraag omzeilt (README, "Let op"); een worktree van een subagent met `isolation: worktree` (de regels verwachten het pad van de feature-worktree).
7. **Lezen** is niet geblokkeerd (`.env`, `~/.ssh`): dat is een deny-regel (B4), niet deze hook.
8. Naamgeving en keuzes die ik heb gemaakt en Carlo kan bijstellen: rollen en namen in `STANDAARD_ROLLEN` (bijvoorbeeld `devloop:simplicity-guard`, `devloop:task-planner`, `atlas:atlas-licht` als `atlas`); Atlas mag zijn verdict ook in de verdictmap zetten (OPEN-219, alternatief); een onbekende `agent_type` met Bash mag lezen (Explore); Trace krijgt niet de volledige schrijflijst voor Bash.

## Herstel na de Sentinel-review (2026-12-10)

Sentinel vond dat de hook voor elk niet-herkend Bash-commando van elke subagent een expliciete `allow` gaf (en daarmee de gewone toestemmingsstroom kon omzeilen), en een reeks omzeilingen. Veranderd in `hook.py` en `test_hook.py` (143 nieuwe testgevallen: `herstel_tests`, `x3`, `x24` t/m `x24e`, `hs10` t/m `hs12`):

- **Geen allow meer voor Bash en niet standaard voor Write** (`--allow-rapport` voor alleen de exacte rapport-Write). Het testharnas toont daarom het interne besluit (`--toon-intern`); de regressietests `P1a*` controleren de echte uitvoer (leeg).
- Een actieve feature per hoofdcheckout (`actief`), geen feature-keuze op een door de agent gekozen pad (`x24`, `x24b`-`x24e`).
- Pushvormen (`P2-2`), padgrens voor de hoofdcheckout (`P2-3`), hoofdsessie nooit geweigerd (`hs*`, `P2-4`), instructiebestanden op elke diepte (`P2-5`), joker per padsegment (`P2-6`), extra leesrechtomzeilingen, hoofdletters en geheimen in het log (`P3*`).

**Nog steeds NIET gedekt (aanvulling op de lijst hierboven):** alle Bash-schrijfvormen buiten de patronen (`python script.py`, `make`, `npm run`, `vim`, `ed`, `git` met een repo-alias die al in de config staat, `$(...)`-samenstelling); een `-c`/alias-weigering is patroonherkenning; parallelle features (koppeling `agent_id` naar feature) niet gebouwd; `--allow-rapport` en het uitblijven van een `allow` zijn alleen offline getest, **niet** in Claude Code zelf (of de rapport-Write dan een toestemmingsvraag geeft is niet vastgesteld); hoofdletterongevoelige bestandssystemen zijn alleen via naamvergelijking gedekt, niet op een echt case-insensitive volume getest; hardlinks; TOCTOU.

### Tweede herstel (tweede Sentinel-review)

84 nieuwe tests (`herstel2_tests`: P2-A, P2-Aa t/m P2-Ad, P2-B1 t/m P2-B3e, P2-C, P2-Cb t/m P2-Cd). Elke test is eerst zonder de fix gedraaid (59 FAIL, onder meer FIFO en `git -C` x 38 hingen tot de time-out). Veranderd gedrag: Neo en Trace Write buiten elke worktree met een actieve feature elders (`o`-cases) is nu `deny` in plaats van ongemoeid. **Niet gedekt:** een deadline kan alleen deny geven voor een subagent (Claude Code behandelt een time-out van de hook zelf als niet-blokkerend); `claude -p` in een subagent en `--agent` in de hoofdsessie niet live getest; het kindproces (`fork`) bestaat alleen op Unix; parallelle features nog niet.

## Versie 1.9 (Sentinel B2c; Carlo besloot te stoppen met aanscherpen)

**Alleen twee valse weigeringen hersteld** (`herstel19_tests`, 50 tests, `19-*`; eerst 20 FAIL met `hook.py` van 1.8): (P3-7) `.env` telt alleen als padnaam, niet in `System.Environment`, `process.env` of `app?.Environment`; (P3-8) git-tekst tussen aanhalingstekens in een zoekopdracht (`grep`, `rg`, ...) of een commitboodschap (`-m`, `--message`) is geen git-aanroep, tenzij er `$(` of een backtick in staat. Blijft geweigerd: `bash -c "git push"`, `eval`, `echo "git push" | sh`, `$(git push)` in een boodschap, `.env`, `.env.local`, `.envrc` als pad. De overige B2c-bevindingen (padvormen, jokertekens, git buiten de lijst, gedeelde refs, rolgrenzen) zijn niet aangescherpt en staan gegroepeerd in 09 V22 (Blijvend risico). Sentinels aanvalsscript geeft hetzelfde beeld als in 1.8. Niet apart gereviewd.

## Herstelronde 1.8 (Sentinel B2b)

**Nieuw:** `herstel18_tests` (140 tests, `18-*`) en 4 nieuwe `o`-gevallen; `V22-o1` t/m `V22-o3` zijn aangepast (een worktree in de hoofdcheckout is nu een regelfout); het geval `o` "neo Bash git push" buiten elke worktree is nu geweigerd (was ongemoeid). De harnasstandaard voor de `cwd` van een subagent is nu de worktree (de hoofdsessie: de hoofdcheckout). **Eerst gefaald:** met het `hook.py` dat Sentinel reviewde (kopie in de scratchpad) falen 106 van deze 681 tests; met de nieuwe `hook.py` falen er 0.
**Gedekt:** padtokens met `..`, `/./`, `//`, `~`, `$HOME`, `${HOME}`, relatief met `cd`, `--output=pad` (A t/m Q); glob en accolade (`18-F`, `18-G`, `18-H*`); git met `-C`, `cd`, `--git-dir`, `--work-tree`, `worktree`, `init` en in `sh -c '...'` (`18-N*`), en wat blijft werken (`18-Nok`); cwd in de hoofdcheckout, de ouder van de worktree, `/tmp`, ontbrekend of relatief (`18-O*`, `18-Ook*`); `.git` en `.git/HEAD` via Bash (`18-K*`); een worktree in de hoofdcheckout en andersom (`18-P3*`); gewone schrijfvormen blijven toegestaan (`18-FP*`); bewuste valse weigeringen (`18-W1` t/m `18-W5`).
**Niet gedekt (bekende gaten, `18-G1` t/m `18-G3`):** pad via een shellvariabele, via commandosubstitutie, en schrijven naar andere plekken (`~/.bashrc`). **Meer gedekt dan eerder beschreven:** `mg2` en `mg6` (variabele die `.git/hooks` maskeert; een relatieve `cd` naar de hoofdcheckout), `q4b` (glob `~/.cl*/`) en `V22-s2` (symlink naar `.claude/`, realpath van het token).
**Niet getest:** Claude Code zelf (de echte `cwd` van een subagent en of die na een eigen `cd` blijft staan: open vraag A5, proef (s) in B3a). De wijzigingen van 1.8 zijn niet opnieuw door Sentinel gereviewd (BOUWPLAN B2c).

## V22: plek van de worktrees (1.5 tot 1.7)

**Verloop:** in 1.5 kwam er een uitzondering in `hook.py` voor een worktree onder `<hoofdcheckout>/.claude/worktrees/<naam>` (119 tests). De Sentinel-review (OPMERKINGEN, geen P0 of P1) vond haar te ruim (F1 t/m F5) en in 1.6 is ze aangescherpt. In **1.7 besloot Carlo (A4) de worktrees buiten `.claude/` en buiten de repo-map te zetten**; de uitzondering is verwijderd (`eigen_worktree_onder_claude`, `zonder_eigen_worktree` en de eenvoudig-commando-regels bestaan niet meer). De tests van 1.5 en 1.6 voor de uitzondering zijn vervangen door `v22_tests` (54 tests, hieronder). Wat uit de review blijft: F5 (`.claude` zonder slash en verhuld herkend) en F3 (Write, Edit en MultiEdit weigeren een bestand met meerdere harde links); F2 (de hoofdcheckout is padgrens) was al zo voor een worktree buiten de hoofdcheckout.

**Tests in 1.7 (`V22-*`):** Neo, Neo-licht, Neo-diep en Trace schrijven met Bash (absoluut en relatief pad, met `cd`, met aanhalingstekens) en Write/Edit in een worktree op `<map>/asp-facturen-worktrees/f1` buiten de repo-map (toegestaan); alles onder `.claude/` van de hoofdcheckout geweigerd (Bash, Write), ook de oude plek `.claude/worktrees/`, ook als de regels een worktree op die oude plek aanwijzen (`V22-o1`; Write en relatieve paden werken daar nog); de hoofdcheckout is padgrens; harde links geweigerd; `.claude` zonder slash en met verhulling geweigerd, `a.claudex` toegestaan; hookscript, regelbestand en regelmap binnen een worktree-pad beschermd; Sentinel en task-planner ongewijzigd. **Met de hook van 1.6 (met uitzondering) faalt precies 1 van deze tests** (`V22-o1`: de uitzondering liet de oude plek toe); de overige tests bewaken wat blijft en slagen met beide versies.

**Niet gedekt in 1.7 (bekend gat, test `V22-s2`; sinds 1.8 gedekt als het pad in het commando staat):** Bash dat schrijft door een bestaande symlink in de worktree naar `.claude/`; `integrity-check` hasht `.claude/` van de hoofdcheckout en ziet het achteraf. Ook niet gedekt: een pad dat pas tijdens het commando ontstaat (variabele, script, testrun; `mg1` t/m `mg6`).

**Niet getest:** Claude Code zelf met een worktree op de nieuwe plek en deze hook (proef (s), BOUWPLAN B3a), en of Claude Code daar een `CLAUDE.md` of `rules/` van de hoofdcheckout laadt; hoofdletterongevoelige bestandssystemen; Windows-paden. De nieuwe code (F5, harde links) en de verwijdering zijn niet opnieuw door Sentinel gereviewd (BOUWPLAN B2b).
