# Review gate-runner CHG-213 (§4.8, beperking `--allowlist`)

```yaml
task_id: CHG-213 (gate-runner, voorstel §4.8)
type: code (met securityfocus)
besluit: OPMERKINGEN
bereik: uncommitted werkkopie op 150994d11086b0961e0b17a471f924f151479fb6 (gate-runner.py, test_gate_runner.py, README.md)
hoogste_ernst: P2
ci: ontbreekt en gemeld (geen workflows); lokale suite 20/20 geslaagd
ontwerpvragen: []
specvragen:
  - "README r.3 (status), r.7 (--allowlist) en r.17 (geheugen-check) uit §5 zijn niet in deze diff: bewust later?"
niet_uitgevoerde_controles:
  - "of Bash(python3 -I ~/.config/devloop/bin/gate-runner.py:*) ook 'HOME=... python3 -I ...' toestaat (niet te testen vanuit de review)"
  - "dependency-audit: niet van toepassing (alleen standaardbibliotheek)"
```

## Besluit
**OPMERKINGEN.** Geen P0/P1. De controle doet wat §4.8 vraagt voor `..`, symlinks, prefix, relatieve paden en volgorde. Twee punten houden goedkeuring tegen: een geverifieerd TOCTOU-gat (P2) en een open vraag over `HOME` die, als het antwoord ongunstig is, een volledige omzeiling (P1) wordt.

## Gereviewd bereik
Uncommitted wijzigingen in `docs/dev-loop/werkmiddelen-staging/gate-runner/` op HEAD `150994d11086b0961e0b17a471f924f151479fb6` (branch `feature/backlog-in-jira-chg081`). 3 bestanden, +69/-3. De diff in de scratchpad is gelijk aan `git diff` (gecontroleerd). Niets gestaged.

## Methode
Codereview met security-as. Assen na elkaar zelf uitgevoerd (geen subagents): Standards, Spec (§4.8 en §5 van `voorstel-chg-213.md`), Security. `code-review-and-quality` gebruikt, met mutatietests op een kopie in de scratchpad. Hulpcontroles: secrets (gitleaks op de diff), dependencies (n.v.t.), RLS (n.v.t., geen multi-tenant code), design-drift (n.v.t., geen klassen/tabellen/endpoints/pakketten), aanvalsvlak (geen nieuw vlak, wel een aanscherping).

## Samenvatting
- `allowlist_weigering` (realpath + `commonpath` + naam) staat vóór het lezen van brief en allowlist en vóór `makedirs`. Ze geldt ook voor `valideer`. Zonder `--allowlist` verandert het gedrag niet.
- Bestand wordt na de controle opnieuw geopend via het oorspronkelijke, onopgeloste pad: een symlinkwissel tussen controle en `open` omzeilt de controle (gereproduceerd).
- De grens hangt af van de omgevingsvariabele `HOME`. Of de toestemmingsregel een `HOME=`-prefix doorlaat, is niet vastgesteld.

## Blokkerende bevindingen (P0/P1)
Geen.

## Niet-blokkerende bevindingen (P2/P3)

**[P2] TOCTOU: allowlist wordt gelezen via het niet-opgeloste pad: `gate-runner.py:216` (controle in r.178-188, aanroep r.209-212)**
- Probleem: de controle bepaalt `echt = realpath(allowlist)`, maar r.216 doet `json.load(open(a.allowlist))`. Het pad wordt bij `open` opnieuw opgelost. Wijst een symlink in dat pad (bestand of tussenmap) bij de controle naar `~/.config/devloop/allowlist-<project>.json` en daarna naar een bestand in de repo, dan wordt de repo-lijst gelezen.
- Categorie: gebroken toegangscontrole (race tussen controle en gebruik, CWE-367).
- Bewijs: in een kopie in de scratchpad is `allowlist_weigering` omwikkeld, zodat na een geslaagde controle `repo/link.json` van de echte allowlist naar `repo/evil.json` wordt gewisseld. Uitslag `valideer`: `"uitslag": "OK"` met commando `curl http://evil`, exit 0. Status: **geverifieerd**, met een gesimuleerde race. Een echte race is niet gedraaid.
- Voorwaarden voor misbruik: (1) de hoofdsessie geeft een ander `--allowlist`-pad mee dan het vaste pad uit §4.1, bijvoorbeeld een pad in de repo; precies daartegen moet deze controle beschermen. (2) Een proces van de bouwer draait op de achtergrond en wisselt de symlink. (3) Dat proces wint een race van microseconden; elke gate-run is een nieuwe kans.
- Impact: elk commando uit een lijst van de bouwer draait zonder vraag. De meerwaarde is beperkt, want build en test draaien al bouwercode met de rechten van de gebruiker (docstring r.7). Daarom P2 en geen P1.
- Aanbeveling: lees de allowlist via het opgeloste pad uit de controle. `allowlist_weigering` geeft dan `echt` terug of `main` bepaalt het zelf, en r.216 opent `echt`. Optioneel `O_NOFOLLOW`. Wat dan nog overblijft, vraagt schrijfrecht in `~/.config/devloop`.
- Regressietest: de module laden met `importlib`, na de controle de symlink naar buiten wisselen (zoals in de demo) en `GEWEIGERD` verwachten, of verwachten dat de inhoud van het gecontroleerde bestand wordt gelezen.

**[P3, open vraag] Grens hangt af van `HOME` uit de omgeving: `gate-runner.py:182`**
- `os.path.expanduser("~/.config/devloop")` leest `$HOME`. Gemeten: `HOME` ontbreekt geeft de echte home via pwd (veilig). `HOME=` geeft `/.config/devloop` (veilig, niet schrijfbaar). `HOME=relatief` geeft `<cwd>/relatief/.config/devloop`, en de cwd van de hoofdsessie is de repo.
- Trigger: `HOME=<repo>/x python3 -I ~/.config/devloop/bin/gate-runner.py run ... --allowlist <repo>/x/.config/devloop/allowlist-<project>.json`. Bash expandeert de `~` in het scriptpad met de echte `HOME`, dus het scriptpad blijft het vaste pad. Het script krijgt de `HOME` van de aanvaller.
- Open: lijkt de Claude Code-regel `Bash(python3 -I ~/.config/devloop/bin/gate-runner.py:*)` een commando met een `HOME=`-prefix (of `env HOME=...`) te dekken? Zo ja, dan wordt dit een volledige omzeiling zonder race (P1). Zo nee, dan vraagt de aanroep toestemming en blijft het P3.
- Aanbeveling: (a) bij stap 6 testen en in `stap6-toestemmingen/README.md` vastleggen, of (b) de map bepalen met `pwd.getpwuid(os.getuid()).pw_dir`. Bij (b) hebben de tests een andere manier nodig om de map te zetten, en die mag zelf geen omzeiling via de omgeving worden.

**[P3] Testgaten: 4 mutaties blijven groen: `test_gate_runner.py:186-216`**
Gedraaid op kopieën in de scratchpad. Rood (goed): pad-controle weg (3 fails), naamcontrole weg (1), `abspath` in plaats van `realpath` (1), controle na `makedirs` (4). Groen (gat):
1. `commonpath` vervangen door `echt.startswith(map_)`: er is geen test met `~/.config/devloop-evil/allowlist-wt.json`.
2. `basename(worktree)` zonder `realpath`: er is geen test met een `--worktree` die een symlink is.
3. De controle altijd draaien, ook zonder `--allowlist` (`realpath("")` wordt de cwd, en dat geeft `GEWEIGERD`): er is geen geslaagde run zonder `--allowlist`. De bestaande tests zonder allowlist verwachten allemaal exit 2. De regressie "zonder `--allowlist` verandert er niets" is dus niet gedekt.
4. De controle alleen bij `run`: er is geen test die `GEWEIGERD` bij `valideer` verwacht.

Aanbeveling: per mutatie één test.

**[P3] README niet volledig volgens §5 (specvraag)**
§5 noemt README r.3 (status "in gebruik"), r.7 (`--allowlist` alleen onder `~/.config/devloop/`) en r.15 (nu r.17: "geheugen-check (G-03, vervallen met CHG-213)"). De diff voegt alleen r.9 toe. r.7 zegt nog "bewaar dit bestand buiten de worktree", wat zwakker is dan de nieuwe regel. Vraag: komen r.3, r.7 en r.17 later, bij de activering?

## Ontwerpvragen
Geen.

## Specvragen
- Zie de README-bevinding hierboven.

## Verificatie
- `python3 -I test_gate_runner.py`: **geslaagd**, 20 tests, OK.
- Mutatietests (8 mutaties op kopieën in de scratchpad): **uitgevoerd**, 4 gevangen en 4 overleefd (zie boven).
- TOCTOU-demo (kopie, monkeypatch, alleen `valideer`, niets uitgevoerd): **uitgevoerd**, omzeiling bevestigd.
- Gedrag van `HOME` (ontbreekt, leeg, relatief): **uitgevoerd** met `expanduser`/`realpath`.
- Secrets: gitleaks 8.x op de diff, **geen vondsten**. Patroonmatch `GH_TOKEN="geheim123"` (test, r.156) is een testplaceholder en geen secret.
- Dependencies: **n.v.t.** (alleen standaardbibliotheek, geen manifest gewijzigd).
- RLS en design-drift: **n.v.t.**
- CI: **ontbreekt** (geen workflows in de repo).
- Gecontroleerd en in orde: `..` (realpath normaliseert, test r.200), symlink naar buiten (test r.193), prefix `devloop-evil` (`commonpath` vergelijkt per padcomponent; correct, maar niet getest), relatieve paden (controle en `open` gebruiken dezelfde cwd), het pad is de map zelf (de naam klopt dan niet en wordt geweigerd), volgorde (controle vóór brief, `json.load` en `makedirs`), `--allowlist ""` (wordt overgeslagen en niet gelezen).

## Beperkingen
- Het matchen van toestemmingsregels in Claude Code is niet getest; de ernst van de `HOME`-bevinding hangt daarvan af.
- Een echte race (twee processen) is niet gedraaid. Het TOCTOU-bewijs is een deterministische simulatie.

---

# Herreview (ronde 2, 2026-12-15)

```yaml
task_id: CHG-213 (gate-runner, voorstel §4.8)
type: code (met securityfocus)
besluit: OPMERKINGEN
bereik: uncommitted werkkopie op 150994d11086b0961e0b17a471f924f151479fb6 (gate-runner.py, test_gate_runner.py, README.md); diff sha256 aed07f75c8a89d21…
hoogste_ernst: P3
ci: ontbreekt en gemeld (geen workflows); lokale suite 27/27 geslaagd
ontwerpvragen: []
specvragen:
  - "README r.3 wijkt af van de letterlijke tekst in §5 (status 'in gebruik', Sentinel-reviews, vast pad, ACT-31.6/32.8, --worktree = hoofdworktree): bewust pas bij installatie in stap 11b?"
niet_uitgevoerde_controles:
  - "of de toestemmingsregel een commando met env-prefix (VAR=... python3 -I ...) dekt: niet getest; voor deze grens niet meer relevant (HOME telt niet), wel algemeen (bijv. LD_PRELOAD)"
  - "dependency-audit: niet van toepassing (alleen standaardbibliotheek)"
```

## Besluit
**OPMERKINGEN.** Geen P0/P1/P2. Alle vier bevindingen uit ronde 1 zijn opgelost in de code; het script voldoet aan §4.8. Goedkeuring wacht alleen op de specvraag over README r.3 en een correctie van één te sterke zin in de README (P3). Overige punten zijn P3 en niet blokkerend.

## Gereviewd bereik
Uncommitted wijzigingen in `docs/dev-loop/werkmiddelen-staging/gate-runner/` op HEAD `150994d11086b0961e0b17a471f924f151479fb6`. 3 bestanden, +172/-9. De diff in de scratchpad is byte-gelijk aan `git diff HEAD` (gecontroleerd met `cmp`). Niets gestaged.

## Methode
Herreview volgens stap 9: elke eerdere bevinding opnieuw getoetst tegen de huidige code, plus zoeken naar nieuwe problemen door het herstel. De drie assen zelf na elkaar uitgevoerd. `code-review-and-quality` gebruikt, met 9 mutaties op kopieën in de scratchpad. Randgevallen en races gedraaid op een kopie, alleen met `valideer` (er is niets uitgevoerd). Secrets: gitleaks op de diff. Dependencies, RLS en design-drift: n.v.t.

## Samenvatting
- De allowlist wordt nu gelezen via het gecontroleerde, opgeloste pad (`lees_allowlist(echt)`, `O_NOFOLLOW`). De grens komt uit `pwd`, niet uit `$HOME`. Er zijn 7 tests bij die alle vier de eerdere testgaten dichten.
- Het herstel brengt geen nieuw misbruikpad. De test-wrapper (`python3 -I -c`) valt niet onder een toestemmingsregel. `-I` blokkeert `PYTHONPATH`, user site en de scriptmap, dus de constante is buiten de tests niet te verplaatsen.
- Wat overblijft vraagt schrijfrecht in `~/.config/devloop` (dezelfde gebruiker). De README zegt "geen race", en dat is te sterk.

## Eerdere bevindingen
| Ronde 1 | Status | Bewijs |
|---|---|---|
| [P2] TOCTOU, lezen via `a.allowlist` | **opgelost** (geverifieerd) | r.219-227 leest `echt`. Mutatie terug naar `open(a.allowlist)` maakt `test_allowlist_wordt_gelezen_via_het_gecontroleerde_pad` rood. Demo, laatste component wordt na de controle een symlink naar buiten: `FOUT` (ELOOP), exit 2. |
| [P3/open] grens via `$HOME` | **opgelost** (geverifieerd) | r.180: `pwd.getpwuid(os.getuid()).pw_dir`. Mutatie terug naar `expanduser` maakt `test_home_in_de_omgeving_verplaatst_de_grens_niet` rood. De env-prefixvraag geldt niet meer voor deze grens. |
| [P3] testgaten (4 mutaties groen) | **opgelost** (geverifieerd) | `startswith`, `basename` zonder `realpath`, controle altijd en controle alleen bij `run`: alle vier nu rood (1, 1, 3+1 error, 2 tests). |
| [P3] README volgens §5 | **deels opgelost** | r.7 (nu r.7+r.9) en de geheugen-check zijn aangepast. r.3 wijkt af van de tekst in §5, zie de specvraag. |

## Blokkerende bevindingen (P0/P1)
Geen.

## Niet-blokkerende bevindingen (P2/P3)

**[P3] README: "geen race tussen controle en lezen" is te sterk: `README.md:9`**
- `O_NOFOLLOW` beschermt alleen de laatste padcomponent. Wordt een tussenmap van `echt` na de controle vervangen (bijvoorbeeld `~/.config/devloop/sub` of `~/.config/devloop` zelf door een symlink naar buiten), dan leest het script het bestand daarbuiten. Gedemonstreerd op een kopie: `valideer` met gate `curl http://evil` gaf `"uitslag": "OK"`, exit 0. Status: **geverifieerd** (gesimuleerde race).
- Voorwaarde: schrijfrecht in `~/.config/devloop` of `~/.config`. Een proces met dat recht kan de allowlist ook rechtstreeks schrijven, dus er komt geen risico bij. Het oorspronkelijke scenario (een pad in de repo) is dicht.
- Aanbeveling: in de README "geen race" vervangen door iets als "een race vraagt schrijfrecht in `~/.config/devloop`, en dat is al gelijk aan de allowlist zelf schrijven". Een codewijziging (`openat` per component) is niet nodig.

**[P3] Ongevangen uitzonderingen geven exit 1, en dat betekent "rood": `gate-runner.py:180`, `:198`, `:228`**
- Nieuw: `DEVLOOP_MAP` wordt bij het importeren berekend. Heeft de uid geen passwd-regel (bijvoorbeeld een container met `--user <uid>`), dan breekt het script af met `KeyError`, ook zonder `--allowlist`. Gesimuleerd door `pwd.getpwuid` te vervangen. Status: **sterk onderbouwd**, niet op een echt systeem gereproduceerd.
- Bestaand (al vóór deze wijziging): een allowlist met een top-level lijst of niet-hashbare elementen in `exact` geeft `TypeError`, wat niet door `(OSError, ValueError, KeyError)` wordt gevangen. Gereproduceerd.
- Impact: er komt een traceback zonder JSON en exit 1. Volgens het contract (docstring r.8) betekent exit 1 "rood, terug naar de bouwer, herstelronde", terwijl het een invoer- of omgevingsfout is (exit 2 of 3). Het script faalt wel veilig: er wordt niets uitgevoerd. Kans op Carlo's machine: laag.
- Aanbeveling: `TypeError` meevangen in r.228, en de grens pas in `allowlist_weigering` bepalen (of `KeyError` daar vangen als `FOUT`).

**[P3] Twee mutaties blijven groen: `test_gate_runner.py`**
1. `O_NOFOLLOW` weg: geen test vervangt de laatste component na de controle. De demo hierboven (geval 5) laat zien dat het gedrag wel klopt.
2. `realpath(DEVLOOP_MAP)` weg: geen test met een `~/.config` die een symlink is (veel gebruikt bij dotfiles). Zonder `realpath` wordt elke allowlist geweigerd. Dat faalt veilig, maar het is een functionele regressie.

**[P3] De tests laten `__pycache__/` achter in de repo**
`laad_module` en de wrapper importeren `gate-runner.py` via `exec_module`. Dat maakt `__pycache__/gate-runner.cpython-314.pyc`. Die map is untracked en staat niet in `.gitignore`, dus hij kan per ongeluk mee worden gecommit. Aanbeveling: `sys.dont_write_bytecode = True` in de wrapper en de test, of een `.gitignore`-regel.

Kleine opmerking: de docstring van het script (r.2) zegt nog "CONCEPT, niet geactiveerd", terwijl README r.3 "goedgekeurd in CHG-213" zegt. Dat hoort bij de specvraag over r.3.

## Ontwerpvragen
Geen.

## Specvragen
- README r.3: §5 schrijft "**Status: in gebruik (CHG-213, <datum>).** Reviews door Sentinel …; vast pad …; ACT-31.6 en ACT-32.8; `--worktree` = hoofdworktree" voor. De diff zegt "goedgekeurd in CHG-213, nog niet geinstalleerd (installatie bij doorvoerstap 11b)". Dat is nu feitelijk juist, maar het is niet de goedgekeurde tekst. Komt de tekst uit §5 bij de installatie in stap 11b? Zo ja, leg dat vast in de doorvoerlijst. De geheugen-check-regel heeft ook een andere tekst dan §5 ("vervalt volgens CHG-213, alleen bij parallel werk na OPEN-231" in plaats van "vervallen met CHG-213"). Inhoudelijk past dat bij A1.

## Verificatie
- `python3 -I test_gate_runner.py` (Python 3.14.4, zonder `GH_TOKEN`/`ANTHROPIC_API_KEY`): **geslaagd**, 27 tests, OK.
- Mutatietests (9, op kopieën): **uitgevoerd**, 7 gevangen, 2 overleefd (zie boven).
- Randgevallen op een kopie (alleen `valideer`): ontbrekend bestand gaf `FOUT` exit 2. Een map met de juiste naam gaf `FOUT` exit 2 (EISDIR). Een top-level JSON-lijst gaf `TypeError` (bestaand). Een geneste lijst in `exact` gaf `TypeError` (bestaand). De laatste component als symlink na de controle gaf `FOUT` exit 2 (ELOOP). Een tussenmap als symlink na de controle gaf een omzeiling (vraagt schrijfrecht in de map).
- Wrapper en constante: `instellingen-loop.json` staat alleen `python3 -I ~/.config/devloop/bin/<werkmiddel>.py:*` toe en geen `python3 -c`. Met `-I` (impliceert `-E -P -s`) laden `PYTHONPATH`, `PYTHONSTARTUP`, user site en de scriptmap niets. Een geplante `pwd.py` naast het script wordt dus niet geïmporteerd.
- Secrets: gitleaks op de diff gaf **geen vondsten**. `GH_TOKEN="geheim123"` (test) is een placeholder.
- Dependencies, RLS en design-drift: **n.v.t.**
- CI: **ontbreekt** (geen workflows).

## Beperkingen
- De races zijn deterministisch gesimuleerd (monkeypatch), niet met twee echte processen.
- Of Claude Code een commando met een env-prefix onder de regel van het vaste pad laat vallen, is nog steeds niet getest. Voor deze grens maakt dat niet meer uit, maar wel voor variabelen als `LD_PRELOAD` bij alle werkmiddelen (buiten deze wijziging).
