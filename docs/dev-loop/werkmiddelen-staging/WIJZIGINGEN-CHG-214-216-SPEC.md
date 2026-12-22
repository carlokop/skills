# Bouwspecificatie: wijzigingen aan worktree-lifecycle, taak-merge, review-poll en gate-runner (CHG-214, CHG-215, CHG-216)

**Status:** Goedgekeurd (2026-12-18, Carlo; v0.3: vragen 1 en 2 met ja; v0.4: de drie wijzigingen na de Sentinel-review met ja) · Versie 0.4 · 2026-12-18 · Door: Atlas (AGT-03)

**Rust op:** voorstel-chg-214.md v0.11 (§2a; §4.1 ASM-242, 248, 249, 252, 254, 255; §4.2 ACT-31.6, 31.11, 33.2, 33.10, 33.12, 33.18, 34.9, 34.10, 35.8; §4.5; §6 punt 4, 5 en 7), voorstel-chg-215.md v0.9 (§7.1; §9.1 ACT-30.7, 30.12, 25.1/35.8; §9.7; §13 punt 4), voorstel-chg-216.md v0.3 (§6.2 ACT-34.3; §6.3; §12 punt 3), PRC-37 v0.10 (werkregels 1, 4, 5 en 12; ACT-37.4, 37.10, 37.11, 31.6), limiet-poort/SPEC.md (Goedgekeurd; §2, §4.1, §4.6), ADR-008, en de lessen uit itemplan/REVIEW-ITEMPLAN.md, limiet-poort/REVIEW-LIMIET-POORT.md en gate-runner/REVIEW-CHG-213.md. Code: de vier scripts in staging; die zijn gelijk aan `~/.config/devloop/bin` (gecontroleerd 2026-12-18).

**Bouw:** Neo, test-first, per werkmiddel. Daarna Sentinel-review en herreview, installatie met sha256 (zet-werkmiddelen.py). Bouw alleen wat hier staat; §9 noemt wat buiten de scope valt. Een wijziging na de Sentinel-review die van deze specificatie afwijkt, gaat eerst als vraag naar Carlo; pas na zijn antwoord wordt ze gebouwd. Vraag 1 (ja) wijzigt CHG-214; Socrates maakt daarvoor het wijzigingsverzoek (§10).

**Wijzigingen na de review** (REVIEW-CHG-214-216-WERKMIDDELEN.md; punten 1-3 goedgekeurd door Carlo op 2026-12-18, punt 4 volgt daaruit):
1. **O1, optie b:** `opruim` en `verzet` weigeren (`loopt_nog`) zolang er een levend lopend-merkteken met dezelfde key is. Dit draait A11 deels terug (§2.7, §2.10).
2. **S1:** een brief zonder veld `pakketten` geldt als `pakketten: []`, zoals itemplan het veld weglaat bij een item zonder pakketten (§2.9).
3. **S2:** `opruim` van een geregistreerde worktree zonder map ruimt alleen die ene ingang op (variant van de bouwer, O2, aanvaard door Carlo 2026-12-18) en geeft poortblok en omgevingsbestand vrij (`ontbrak_opgeruimd`) (§2.10).
4. **Technisch:** G-8 is één merkteken-blok, gelijk in alle drie de werkmiddelen; `al_aanwezig` schrijft het omgevingsbestand altijd opnieuw; review-poll ververst de hartslag vóór elke gh-aanroep; de logmap mag niet `.devloop`, `.devloop/lopend` of `.devloop/omgeving` zijn (of eronder liggen); een overgeslagen lockfile wordt gemeld; een time-out van de push in taak-merge meldt `push: mislukt` met `feature_nieuw`.

ID's na CHG-215: ACT-37.15 heet ACT-30.10, ACT-37.16 heet ACT-25.9, ACT-37.18 heet ACT-30.12.

## 0. Afwijkingen en extra's ten opzichte van de voorstellen

Uitgangspunt: binnen de goedgekeurde voorstellen blijven. Een technische uitwerking die een eis uit een voorstel uitvoerbaar maakt, staat hieronder met die eis als bron. Wat daarbuiten viel, is geschrapt.

| # | Punt | Bron | Soort | Oplossing in 0.2 |
|---|---|---|---|---|
| A1 | Twee omgevingsbestanden (canoniek en `.env.devloop`) | ASM-254: één bestand per worktree | afwijking | Terug naar één bestand, `<hoofd>/.devloop/omgeving/<naam>.env` (§2.4). Het staat buiten de worktree, zodat de bouwer niet kan veranderen wat de gate-runner krijgt; dat is een technische uitwerking binnen ASM-254 |
| A2 | Logmap moet nieuw zijn, plus `uitslag.json` | PRC-37 werkregel 4 | afwijking en extra | Paden volgens werkregel 4 (`gates-r<n>/`, `_integratie/<sha>/`). Elke run schrijft in een eigen submap met volgnummer (`1/`, `2/`): technische uitwerking van "nooit overschrijven". `uitslag.json` vervalt |
| A3 | Exitcode 4 (`VUIL`) | PRC-31 X3 | extra | Geschrapt: `uitslag: VUIL`, exit 1, `telt_als_herstelronde: false` |
| A4 | `--vastzittend` met eindtijd 12 uur en `tijd_op_vastzittend` | ASM-249 ("eigen eindtijd"), ACT-33.18, vraag 18 | technische uitwerking | Blijft. Het voorstel vraagt een eigen eindtijd; de waarde (12 uur) staat niet in het voorstel en is een technische invulling. `vrijgekomen` volgt uit ACT-33.18 ("nog een job voor dat verzoek? nee: label weg") |
| A5 | Werkmiddel stopt na 1800 s zonder hartslag | limiet-poort §4.6 | technische uitwerking | Blijft. Reden: `stand` noemt een merkteken na 2400 s zonder hartslag dood; als het proces dan nog loopt, kan ACT-25.9 een label weghalen terwijl er gebouwd of getest wordt |
| A6 | `--integratiemap`, `--zonder-integratie`, `integratie_open` (taak-merge) | ACT-33.10 | extra | Geschrapt. Het wachten regelen XP15 en het lopend-merkteken; bestaande aanroepen van taak-merge blijven werken |
| A7 | pnpm en yarn niet ondersteund bij `installeer` | huidige werkmiddel | regressie | Blijven ondersteund zoals nu |
| A8 | Controle "minstens N + M + 2 blokken plus marge" | ASM-254 | ontbrak in 0.1 | Gebouwd, eenvoudig (§2.4) |
| A9 | Testdatabase niet door het werkmiddel | ASM-248, ACT-37.4, ACT-37.10, XP19, CHG-214 §6 punt 4 | afwijking | Vraag 1: ja (Carlo, 2026-12-18); wijzigingsverzoek op CHG-214 via Socrates |
| A10 | Veld `featureworktree` bij taak-merge `uitgecheckt` | XP15 | extra | Geschrapt; het bestaande veld `pad` volstaat |
| A11 | `loopt_nog` bij `verzet` en `opruim`; registerwezen in `controleer`; `hersteld_van_origin` bij `featurebranch` | — | extra | Registerwezen en `hersteld_van_origin` geschrapt; bij `featurebranch` weigert het werkmiddel als alleen `origin/F` bestaat (fail-closed, §2.2). `loopt_nog` is na de Sentinel-review terug (O1, optie b; §2.7, §2.10). De weigering van `--branch-verwijderen` op een feature- of plan-werkmap blijft (§2.10): ACT-34.3 laat alleen de featureworktree los, en de planbranch blijft tot ACT-34.9 |
| A12 | Snelle en volledige set in de gate-runner (in de opdracht genoemd) | CHG-216 §6.3 punt 4, §12 punt 3: gate-runner ongewijzigd | afwijking van de opdracht | Niet gebouwd; de hoofdsessie geeft de sets als `--gate` mee |
| A13 | Idempotente uitkomsten `al_aanwezig`, `al_opgeruimd` | ASM-242 (schrijfreeksen idempotent), CHG-214 §6 punt 4 | technische uitwerking | Blijft |
| A14 | Riskante-configcontrole bij `--eis-schoon`, signaalafhandeling, JSON bij `-h`, grenzen op invoer en rekentijd, git-time-out | reviewlessen; limiet-poort §4.6 (merkteken wissen aan het eind) | technische uitwerking | Blijft (§1) |
| A15 | Opruimen van `.devloop/plan-<slice>/` | CHG-215 §7.1 punt 6 (ACT-02.67: "het concept in `.devloop/` gaat weg") | toewijzing | `opruim` van de plan-werkmap (§2.10) |

## 1. Gemeenschappelijk (alle vier)

| # | Regel |
|---|---|
| G-1 | Eén bestand per werkmiddel, alleen de standaardbibliotheek, aanroep `python3 -I <naam>.py <opdracht> …`. Geen shell: `subprocess` met een argv-lijst. git altijd met `GIT_VEILIG = git --no-optional-locks -c core.fsmonitor=false -c core.hooksPath=/dev/null -c protocol.ext.allow=never` (de gate-runner mist nu de laatste vlag). Elke git-aanroep heeft een time-out van 120 s, behalve `git worktree add` en `git checkout --detach`: die schrijven een hele werkmap en mogen lang duren. Time-out: worktree-lifecycle FOUT `git_timeout` exit 2, taak-merge MISLUKT `git_timeout` exit 1 (bij de push: TM-b), gate-runner INFRASTRUCTUUR exit 3. |
| G-2 | Altijd JSON op stdout (`ensure_ascii=False, indent=2`), met minstens `uitslag`. Ook bij `-h`, `--help`, een ontbrekende of onbekende opdracht of optie, en een onverwachte fout: exit 2. Invoerfout: het bestaande uitslagwoord van het werkmiddel (worktree-lifecycle en taak-merge `GEWEIGERD`, review-poll `INVOERFOUT`, gate-runner `FOUT`) met `uitkomst: "invoerfout"`. Onverwachte fout: `uitslag: "FOUT"`, `uitkomst: "interne_fout"`, `reden` alleen het type van de fout, geen traceback. `add_help=False` op parser en subparsers; `error()` overschreven. |
| G-3 | Onbetrouwbare bestanden (allowlist, register, omgevingsbestand, merkteken, taakbrief) openen met `O_RDONLY\|O_NONBLOCK\|O_NOFOLLOW`, daarna `fstat`: alleen een gewoon bestand. Grens 64 KB, taakbrief 256 KB. Strikt UTF-8; JSON met een object als top-level; een `RecursionError` is een gewone invoerfout. Getallen `int` (geen `bool`); strings met een maximale lengte. |
| G-4 | Paden: elke padoptie via `realpath`, en die moet onder de verwachte wortel liggen (`commonpath`). Bij een beheerd pad onder `<hoofd>/.devloop/` of `<hoofd>/.worktrees/` krijgt elke tussenmap vanaf `.devloop` of `.worktrees` een `lstat`: een symlink is een fout. Namen in paden alleen uit gevalideerde keys en namen. |
| G-5 | Atomair schrijven: tijdelijk bestand `.<naam>.<pid>.tmp` in dezelfde map met `O_CREAT\|O_EXCL\|O_NOFOLLOW`, modus 0600, `fsync`, `os.replace`. Een doel dat een symlink is: weigeren. Nieuwe mappen met `os.mkdir(…, 0o700)`. |
| G-6 | Jira-key `^[A-Z][A-Z0-9]+-[0-9]+$`, hoogstens 32 tekens (gelijk aan limiet-poort). Slice `^[A-Za-z0-9][A-Za-z0-9._-]{0,39}$` zonder `..`. Branchnamen: de bestaande regel `geldige_naam` van taak-merge. |
| G-7 | **Key per soort werkmap** (vast, afgedwongen): taakworktree `<E>-<T>` → T; integratieworktree `<E>-integratie` en featureworktree `<E>-feature` → E; hoofdworktree → elke geldige Jira-key. gate-runner `run` en `installeer` weigeren een `--key` die niet past (FOUT `key_past_niet`, exit 2, niets uitgevoerd). Zo staat het merkteken altijd op de key die ACT-25.9 en werkregel 12 verwachten. |
| G-8 | **Lopend-merkteken** (contract limiet-poort SPEC §4.6) voor gate-runner `run`, worktree-lifecycle `installeer` en review-poll `poll`. Pad `<hoofd>/.devloop/lopend/<KEY>-<soort>-<pid>.json`; `<hoofd>` = de eerste `worktree`-regel van `git worktree list --porcelain` (realpath). `.devloop` moet een echte map zijn; `lopend/` maakt het werkmiddel zo nodig aan (G-5); een symlink is een fout. Inhoud precies `{"versie": 1, "key", "soort", "pid": os.getpid(), "pid_start": veld 22 van /proc/self/stat (geteld na de laatste ')'), "start", "hartslag", "verzoek_id"}`. Schrijven vóór de eerste handeling die tijd kost; `hartslag` verversen elke 120 s; wissen in `finally`. SIGTERM, SIGINT en SIGHUP: kindprocesgroep doden, merkteken wissen, JSON-uitvoer, exit volgens het werkmiddel. Niet te schrijven bij de start: niets uitvoeren. Verversen mislukt: opnieuw bij de volgende tik; is de hartslag 1800 s niet ververst, dan stopt het werkmiddel zijn werk en meldt een storing (reden: A5). De code is in de drie werkmiddelen gelijk; elk werkmiddel heeft eigen tests. **Eén blok:** het blok eindigt met de vaste regel `# ---------- einde lopend-merkteken (G-8) ----------`. De merkteken- en hartslagcode (schrijven, `tik`, wissen, signaalafhandeling met de handlers op `SIG_IGN` tijdens het wissen) is één tekstueel gelijk blok tussen vaste markeringsregels in alle drie de werkmiddelen, het blok van gate-runner en review-poll. Er wordt getikt vóór elke wachtstap, tussen de commando's en vóór elke gh-aanroep, zodat de hartslag nooit ouder wordt dan het interval plus één wachtstap. |
| G-9 | Kindprocessen (gate-runner, `installeer`): kleine omgeving (`OMGEVING_BEHOUD` van de gate-runner plus `CI=1`, `DOTNET_NOLOGO`, `DOTNET_CLI_TELEMETRY_OPTOUT`), `start_new_session=True`, stdin `DEVNULL`, uitvoer naar een log (`xb`), time-out per commando (standaard 1800 s), procesgroep doden bij time-out. Wachten in stappen van hoogstens 60 s, zodat de hartslag doorloopt. |
| G-10 | Begrensde rekentijd en invoer: lineair; mapdoorloop hoogstens 20 000 ingangen en slaat `.git`, `node_modules`, `.worktrees`, `bin` en `obj` over; `gh`-uitvoer hoogstens 16 MB per aanroep; lijsten uit git (worktrees, refs) hoogstens 200. Meer: fout, fail-closed. |
| G-11 | **Logmap per run** (werkregel 4): de aanroeper geeft de map uit werkregel 4 (`.devloop/<epic>/<taak>/gates-r<n>/`, `.devloop/<epic>/_integratie/<sha>/`, voor `installeer` `.devloop/<epic>/<taak>/installatie/`). De map moet onder `<hoofd>/.devloop/` liggen (G-4). Het werkmiddel maakt hem zo nodig aan en schrijft elke run in een nieuwe submap met volgnummer (`1/`, `2/`, …; volgende = hoogste + 1, aangemaakt met `os.mkdir`, bij een botsing het volgende nummer, hoogstens 99). Zo wordt een herhaling na een storing nooit overschreven. Uitvoerveld `logmap` = de submap. De logmap mag niet `<hoofd>/.devloop` zelf zijn, en niet `.devloop/lopend`, `.devloop/omgeving` of een map daaronder (anders FOUT, exit 2); de controle gebeurt vóór het aanmaken van een map, zodat een geweigerde logmap niet blijft staan. |
| G-12 | Tests: unittest in `tempfile.mkdtemp()`, het script als proces, `devloop_map()` gepatcht via een wrapper (`python3 -I -c`) zoals bij de gate-runner, nooit in de echte `~/.config` of een echte `.devloop`. Geen `__pycache__` achterlaten (`PYTHONDONTWRITEBYTECODE=1`). Tests draaien met `-W error::ResourceWarning`. Eén geval per test. Elke controle in de code heeft een test die faalt als die controle wordt weggehaald (de reviewer toetst dat met mutaties). Per bevinding uit een review een regressietest. |
| G-13 | De allowlist van het project lezen alle werkmiddelen met de regels van de gate-runner (CHG-213 §4 punt 8): echt pad onder `devloop_map()` (uit `pwd`, niet uit `$HOME`), naam `allowlist-<project>.json`, lezen via het opgeloste pad met `O_NOFOLLOW`. |

## 2. worktree-lifecycle

### 2.1 Opdrachten

| Opdracht | Wie | Stap | Doet |
|---|---|---|---|
| `featurebranch` | AGT-32 | ACT-30.7 | lokale featurebranch van `origin/<basis>`, zonder checkout (CHG-215 §13 punt 4) |
| `maak-plan` | AGT-32 | ACT-02.66 | `.worktrees/plan-<slice>` op de planbranch |
| `maak-integratie` | AGT-32 | ACT-30.10 | losgekoppelde `.worktrees/<epic>-integratie` |
| `verzet` | AGT-32 | ACT-37.11, ACT-30.12 | integratieworktree naar een nieuwe sha |
| `maak-taak` | AGT-32 | ACT-37.4 | `.worktrees/<epic>-<taak>` |
| `maak-feature` | AGT-32 | ACT-34.10 | tijdelijke `.worktrees/<epic>-feature` op de bestaande featurebranch |
| `installeer` | AGT-08, achtergrond | ACT-37.4, 31.11, 33.12, 30.10, 37.11, 34.10, 34.2 | vaste installatie, met merkteken |
| `opruim` | AGT-32 | ACT-37.10, 34.9, 34.3 (featureworktree loslaten), ACT-02.67 | worktree weg, poortblok vrij |
| `controleer` | AGT-08 | ACT-35.8 (in ACT-37.8), ACT-25.1 | alleen lezen |
| `ignore-voorstel` | AGT-32 | start | ongewijzigd |

**Vervallen:** `maak` (met `--epic` en `--pad`; ACT-35.4 vervalt) en `installeer-voorstel` (vervangen door `installeer`).

**Exitcodes:** 0 OK (ook `al_aanwezig`, `al_opgeruimd`), 1 geweigerd of mislukt, 2 invoerfout of FOUT, 3 alleen bij `installeer`: infrastructuur.

**Controles bij elke `maak-*`, `verzet` en `featurebranch`:** `--repo` is de hoofdworktree (gelijk aan de eerste regel van `git worktree list --porcelain`, na realpath), anders invoerfout; riskante config van de repo (bestaande `weiger_bij_risico`) → GEWEIGERD; bij `maak-*`: `.worktrees/` wordt genegeerd (`git check-ignore`) en is geen symlink, anders GEWEIGERD. Het werkmiddel doet geen `git fetch`: AGT-32 doet dat direct vóór de opdracht (toestemming uit CHG-215 §13 punt 4).

### 2.2 `featurebranch --repo H --branch F --basis B`
- F en B geldige namen; F niet `main`, `master` of B → GEWEIGERD. `refs/remotes/origin/B` ontbreekt → GEWEIGERD `basis_onbekend`.
- F bestaat lokaal → `al_aanwezig` met `sha`, niets veranderd. Alleen `origin/F` bestaat → GEWEIGERD `bestaat_op_origin` (niets gemaakt; de aanroeper beslist). Anders `git branch --no-track F refs/remotes/origin/B`, `uitkomst: gemaakt`.
- Nooit checkout, nooit push (de push volgt na de merge van de planbranch, `taak-merge --push`).
- Uitvoer: `uitkomst`, `branch`, `sha`, `van` (`origin/B`).

### 2.3 `maak-plan --repo H --slice S --branch P --basis B --plan-prefix X`
- Pad `.worktrees/plan-<S>`. Geen poortblok, id, database, `.env` of omgevingsbestand (CHG-215 §7.1).
- X `^[A-Za-z0-9][A-Za-z0-9._/-]{0,39}$`; P moet met X beginnen.
- Hoogstens één plan-werkmap: staat er een andere `.worktrees/plan-*` in `git worktree list` → GEWEIGERD `andere_planwerkmap` met `pad`.
- Dezelfde werkmap bestaat al op P → `al_aanwezig`; op een andere branch → GEWEIGERD `andere_branch`.
- **Start:**
  1. `refs/remotes/origin/P` bestaat (planwijziging): lokale P ontbreekt → P van `origin/P`; lokale P gelijk aan `origin/P` → P; anders GEWEIGERD `lokaal_wijkt_af` met beide sha's.
  2. Anders: kandidaten zijn `refs/remotes/origin/<X>*` (zonder P) die geen voorouder zijn van `origin/B`. De nieuwste op committerdatum wint; bij gelijke datum de hoogste naam. Geen kandidaat: `origin/B`. Dan `git worktree add -b P <pad> <start-sha>`.
- Uitvoer: `uitkomst` (`gemaakt` of `al_aanwezig`), `worktree`, `branch`, `start` (`ref`, `sha`), `open_planbranches` (hoogstens 50).

### 2.4 Poortblok, id en omgevingsbestand (bij `maak-taak`, `maak-integratie`, `maak-feature`)
- **Instelling** (vraag 2, ja): sleutel `omgeving` in `allowlist-<project>.json`, `<project>` = mapnaam van het echte pad van H (G-13). Carlo keurt de reeks én de namen van de variabelen goed:
  ```json
  "omgeving": {"basis": 20000, "stap": 10, "aantal": 14,
               "variabelen": {"WORKTREE_ID": "{id}", "WORKTREE_PORT_BASE": "{basis}", "FV_API_PORT": "{basis+1}"}}
  ```
  Geldig: `basis` 1024..65000; `stap` 2..100; `aantal` 1..200; `basis + stap × aantal` ≤ 65535. Hoogstens 50 variabelen. Naam `^[A-Za-z_][A-Za-z0-9_]{0,63}$`: hoofd- en kleine letters mogen, want .NET leest bijvoorbeeld `ConnectionStrings__Default`. De weigerlijst geldt zonder onderscheid tussen hoofd- en kleine letters: `PATH`, `HOME`, `SHELL`, `USER`, `LANG`, `TERM`, `TMPDIR`, `CI`, `ENV`, `IFS`, `PROMPT_COMMAND`, en alles wat begint met `LC_`, `LD_`, `DYLD_`, `PYTHON`, `NODE_`, `NPM_`, `DOTNET_`, `NUGET_`, `GIT_`, `SSH_`, `GH_`, `GITHUB_`, `ANTHROPIC_`, `CLAUDE_`, `BASH_`, of eindigt op `_OPTIONS`. Waarde: letterlijke tekens `[A-Za-z0-9_.:/@=;-]` en de plaatshouders `{id}`, `{basis}` en `{basis+k}` met 1 ≤ k < `stap`; na invullen hoogstens 200 tekens. Ontbreekt `omgeving` of is iets ongeldig → GEWEIGERD `omgeving_ongeldig`, niets gemaakt.
- **N + M + 2 plus marge (ASM-254):** `aantal` moet minstens 14 zijn: 5 + 5 (de maxima van ASM-238) + 2 (integratie- en featureworktree) + marge 2. Zo hoeft het werkmiddel de actuele N en M niet te kennen en blijft de reeks groot genoeg als Carlo verhoogt. Minder → GEWEIGERD `te_weinig_poortblokken`.
- **`id`:** de mapnaam in kleine letters met `_` voor `-`, bijvoorbeeld `ab_10_ab_12`, `ab_10_integratie`, `ab_10_feature`; de basis voor de databasenaam ("database uit de Jira-key", ACT-37.4).
- **Register** `<H>/.devloop/poortblokken.json`, alleen onder `fcntl.flock(LOCK_EX | LOCK_NB)` op `<H>/.devloop/poortblokken.lock`: bezet → elke 0,1 s opnieuw, hoogstens 5 s; daarna FOUT `register_bezet`, niets gewijzigd. Inhoud `{"versie": 1, "blokken": {"3": {"naam": "AB-10-AB-12", "key": "AB-12", "soort": "taak", "sinds": 1797480000.0}}}`. Onleesbaar, ongeldig, groter dan 64 KB of een symlink → FOUT, niets gewijzigd (Carlo herstelt).
- **Toewijzen:** staat de naam al in het register → hetzelfde blok. Anders het laagste vrije blok waarvan elke gebruikte poort (`{basis}` en elke `{basis+k}` in de variabelen) te binden is op `127.0.0.1` (socket openen, binden, sluiten). Een bezette poort: blok overslaan, in `overgeslagen`. Geen vrij blok → GEWEIGERD `geen_vrij_poortblok`, niets gemaakt.
- **Eén omgevingsbestand (ASM-254):** `<H>/.devloop/omgeving/<naam>.env` (G-5, 0600), regels `NAAM="waarde"`; de toegestane tekens in waarden bevatten geen `"`, `$` of `\`, dus de aanhalingstekens zijn veilig. Projectscripts gebruiken het met het absolute pad (stack-skill, bijvoorbeeld `docker compose --env-file .env --env-file <pad>`); de gate-runner leest hetzelfde bestand. Agents lezen het niet; ze geven alleen het pad door. Het bestand staat buiten de worktree, zodat de bouwer niet kan veranderen wat de gate-runner krijgt (A1). De naam begint niet met `.env`, dus de weigerregel `Read(**/.env*)` raakt het niet.
- **Database** (vraag 1, ja): het werkmiddel draait geen databasecommando's. Het geeft alleen `id` en de poorten door; de testscripts van het project starten en wissen hun database zelf. "Database vrij" bij ACT-37.10 betekent hier: naam en poortblok vrij.
- **Volgorde:** controles → blok in het register → `git worktree add` → omgevingsbestand. Mislukt een stap na het register: een net gemaakte, schone worktree en een net gemaakte branch weer weg (`git worktree remove`, `git branch -D` alleen voor de nieuwe branch), blok vrij. Een branch die al bestond, blijft.

### 2.5 `maak-taak --repo H --epic E --taak T --branch B --van F [--env-van PAD]`
- E en T Jira-keys; pad `.worktrees/<E>-<T>`. F bestaat lokaal en is niet `main`, `master` of de default branch (bestaande regel). B geldige naam, niet F.
- Geregistreerde worktree op dat pad: op B → `al_aanwezig` (registerregel hersteld als die ontbreekt; het omgevingsbestand wordt altijd opnieuw geschreven met het blok uit het register, zodat bestand en uitvoer nooit verschillen); op een andere branch of losgekoppeld → GEWEIGERD `andere_branch`. Pad bestaat maar is geen geregistreerde worktree → GEWEIGERD `pad_bestaat`.
- B bestaat lokaal (hersteltaak ASM-223, of na een onderbreking): `git worktree add <pad> B`, `branch_status: bestaand`; staat B elders uitgecheckt → GEWEIGERD `uitgecheckt_elders` met `pad`, niets in het register. Anders `git worktree add -b B <pad> F`, `branch_status: nieuw`.
- Daarna §2.4. `--env-van`: zoals nu (kopie, 0600, `O_EXCL`, `.env` moet genegeerd worden).
- Uitvoer: `uitkomst` (`gemaakt` of `al_aanwezig`), `worktree`, `branch`, `branch_status`, `van`, `start_sha`, `poortblok` (`index`, `basis`), `overgeslagen`, `id`, `variabelen`, `omgeving` (pad), `env` (zoals nu, nooit de inhoud).

### 2.6 `maak-integratie --repo H --epic E --sha S`
- Pad `.worktrees/<E>-integratie`; S 40 hex-tekens en een bestaande commit; `git worktree add --detach <pad> S`.
- Bestaat al losgekoppeld op S → `al_aanwezig` (omgevingsbestand opnieuw geschreven, zoals §2.5); op een andere sha → GEWEIGERD `andere_sha` (daarvoor is `verzet`).
- §2.4 met soort `integratie` en key E.

### 2.7 `verzet --repo H --epic E --sha S`
- De integratieworktree van E bestaat en is losgekoppeld; anders GEWEIGERD `geen_integratieworktree`.
- Levend lopend-merkteken met key E (elke soort; levend volgens de regel van limiet-poort §4.6; een ongeldig merkteken met die key telt als levend) → GEWEIGERD `loopt_nog` met de merktekens.
- Vuil (`git status --porcelain -uall`; genegeerde bestanden tellen niet) → GEWEIGERD `vuil` met hoogstens 50 regels.
- Al op S → `al_aanwezig`. Anders `git -c advice.detachedHead=false checkout --detach S`; uitvoer `oud`, `nieuw`, `uitkomst: verzet`. Daarna installeert AGT-08 opnieuw (ASM-248).

### 2.8 `maak-feature --repo H --epic E --branch F [--env-van PAD]`
- Pad `.worktrees/<E>-feature`. F bestaat lokaal, is niet `main`, `master` of de default branch, en staat nergens uitgecheckt (anders GEWEIGERD `uitgecheckt_elders`). `git worktree add <pad> F`; al op F → `al_aanwezig` (omgevingsbestand opnieuw geschreven, zoals §2.5).
- §2.4 met soort `feature` en key E. Zolang deze worktree bestaat, meldt taak-merge `uitgecheckt` met dit `pad` (XP15: wachten).

### 2.9 `installeer --repo H --pad W --key K --log-dir L [--brief BR --pakket-doel D] [--timeout 1800]`
- W: echt pad direct onder `<H>/.worktrees/`, een geregistreerde gekoppelde worktree, geen `plan-*`; anders FOUT. K past bij W (G-7). L volgens G-11.
- Merkteken soort `installatie` (G-8). Het werkmiddel wijzigt geen refs, register of omgevingsbestand (ASM-242, vraag 50).
- **Vaste commando's, in deze volgorde, cwd binnen W:**
  1. per lockfile (mapdoorloop G-10, hoogstens 20), zoals nu: `package-lock.json` → `npm ci --ignore-scripts`; `pnpm-lock.yaml` → `pnpm install --frozen-lockfile --ignore-scripts`; `yarn.lock` → `yarn install --frozen-lockfile --ignore-scripts`; in de map van de lockfile. Staan er in één map meer lockfiles, dan draait alleen de eerste in deze volgorde en komt elke overgeslagen lockfile met haar pad in `notities`. `package.json` zonder lockfile: niets, met notitie (zoals nu);
  2. .NET, per `.csproj` (hoogstens 20; meer → FOUT, niets uitgevoerd): `dotnet restore <csproj>`, met `--locked-mode` als er naast dat project een `packages.lock.json` staat (per project). Notitie: MSBuild-targets kunnen code draaien (zoals nu);
  3. goedgekeurde pakketten (ACT-31.11), alleen met `--brief`:
     - BR: gewoon bestand onder `<H>/.devloop/` (G-3, 256 KB) met een kopblok tussen `---`-regels. De brief komt van `itemplan brief`, dus de lijst is door Carlo goedgekeurd (XP5).
     - Formaat in het kopblok: `stack: nextjs` of `stack: dotnet`; `pakketten:` gevolgd door regels `  - naam@versie` (optioneel tussen `"` of `'`), of `pakketten: []`. Ontbreekt het veld `pakketten`, dan geldt `pakketten: []` (itemplan laat het veld weg bij een item zonder pakketten). Elk ander formaat → FOUT.
     - Geldig pakket: npm `^(@[a-z0-9][a-z0-9._-]{0,213}/)?[a-z0-9][a-z0-9._-]{0,213}@<semver>$`, NuGet `^[A-Za-z0-9][A-Za-z0-9._-]{0,99}@<semver>$`, met `<semver>` = `[0-9]+\.[0-9]+\.[0-9]+(-[0-9A-Za-z.-]{1,40})?`. Iets ongeldigs → FOUT, niets uitgevoerd.
     - **Doel van de aanroeper** (`--pakket-doel D`, zoals in 0.1): verplicht bij een niet-lege lijst. Bij `nextjs` een relatieve map met `package.json` én een lockfile (`package-lock.json`, `pnpm-lock.yaml` of `yarn.lock`); zonder lockfile → FOUT `doel_zonder_lockfile` met reden "geen vastgezet pakketoverzicht in de map van het doel". Bij `dotnet` een relatief `.csproj`-pad. Beide in W (realpath, geen `..`, geen absoluut pad). Waar AGT-08 het doel vandaan haalt, is een doorvoerpunt (§6).
     - Commando: de pakketbeheerder van de lockfile in de map van het doel (`npm install --save-exact --ignore-scripts`, `pnpm add --save-exact --ignore-scripts` of `yarn add --exact --ignore-scripts`, met `<naam>@<versie>`), of `dotnet add <csproj> package <naam> --version <versie>`.
     - **Terugdraaien:** vóór deze stap kopieert het werkmiddel de bytes van het manifest en van de lockfile in die map (of noteert dat de lockfile ontbreekt). Mislukt een pakket: die bestanden terug zoals ervoor (G-5; een lockfile die er eerst niet was, weer weg). Lukt alles: manifest en lockfile blijven ongecommit; de bouwer commit ze (PRC-31).
- Elk commando volgens G-9, log in de submap van L (`NN-<label>.log`), per commando `PASS`, `FAIL` of `INFRA`. Stoppen bij het eerste commando dat niet `PASS` is; de rest staat in `overgeslagen`.
- **Uitslag:** `GROEN` exit 0 (alles `PASS`, of `niets_te_doen: true`); `MISLUKT` exit 1 (een `FAIL`); `FOUT` exit 2 (invoer, pad, key, brief); `INFRASTRUCTUUR` exit 3 (time-out, gedood, programma ontbreekt, merkteken, signaal).
- Netwerk: het script zelf niet; de pakketbeheerders halen pakketten op (bedoeld).

### 2.10 `opruim --repo H --pad W [--archief DIR] [--branch-verwijderen]`
- Levend lopend-merkteken met de key van W (G-7; elke soort; een ongeldig merkteken met die key telt als levend) → GEWEIGERD `loopt_nog`, niets verwijderd; ook als de map van W ontbreekt. Ook een lopende review-poll met dezelfde key blokkeert, bij `--vastzittend` tot 12 uur; de orchestratie houdt daar rekening mee (§6, §11).
- **Geregistreerde worktree zonder map** (staat in `git worktree list`, de map is weg): alleen de ingang van die ene worktree onder `<gitdir>/worktrees/` wordt verwijderd, geen `git worktree prune` (dat zou ook ingangen van andere, tijdelijk onbereikbare werkmappen weghalen). Een vergrendelde ingang → GEWEIGERD, niets verwijderd. Relatieve gitdir-paden worden ondersteund. Daarna registerregel, omgevingsbestand en (bij `plan-*`) `.devloop/plan-<S>/` opruimen; `uitkomst: ontbrak_opgeruimd`, exit 0.
- **Vuil** = `git status --porcelain -uall` zonder `--ignored`: genegeerde bestanden (`node_modules/`, `bin/`, `obj/`, `.env`) mogen; `git worktree remove` zonder `--force`.
- `.devloop/` in de worktree: regel blijft (`--archief` verplicht, symlink geweigerd).
- Na het verwijderen: blok vrij in het register, omgevingsbestand weg.
- **Plan-werkmap** (`plan-<S>`): daarna ook `<H>/.devloop/plan-<S>/` weg (A15). Is die map of een tussenmap een symlink → GEWEIGERD vóór er iets is verwijderd. Symlinks binnen de map worden verwijderd, niet gevolgd.
- W ligt onder `<H>/.worktrees/` maar bestaat niet en staat niet in `git worktree list`: registerregel, omgevingsbestand en (bij `plan-*`) `.devloop/plan-<S>/` van die naam opruimen als ze er zijn; `uitkomst: al_opgeruimd`, exit 0 (ASM-242). Een pad buiten `.worktrees/` (of de hoofdworktree): GEWEIGERD zoals nu.
- `--branch-verwijderen`: `git branch -d` zoals nu; op een featureworktree (`<E>-feature`) of plan-werkmap (`plan-*`) → invoerfout, niets verwijderd (de featurebranch en de planbranch blijven tot ACT-34.9).
- Volgorde: controles (met `loopt_nog`) → archief → `git worktree remove` → register → omgevingsbestand → plan-concept → branch.

### 2.11 `controleer --repo H [--basis B]` (alleen lezen)
- Per worktree uit `git worktree list --porcelain`: `pad`, `naam`, `soort` (`hoofd`, `taak` volgens `^([A-Z][A-Z0-9]+-\d+)-([A-Z][A-Z0-9]+-\d+)$`, `integratie`, `feature`, `plan`, `onbekend`), `epic`, `taak`, `branch` (of `null`), `losgekoppeld`, `head`, `vuil` (hoogstens 50 regels; genegeerde tellen niet), `ontbreekt` (map weg). `plan-*`: alleen naam en soort, `overgeslagen: true` (CHG-215 §9.1, ACT-25.1/35.8). Met `--basis`: `op_basis` voor de hoofdworktree.
- Worktree met riskante config: geen `git status`, wel `risico` met de sleutels.
- Schrijft niets. Uitslag `OK` exit 0; git faalt → FOUT exit 2.

## 3. taak-merge

**CLI:** `merge --repo H --feature F (--taak B | --remote-bron R) [--bericht …] [--push] [--remote origin]`. Een bestaande aanroep met `--taak` werkt ongewijzigd.

| # | Wijziging | Bron |
|---|---|---|
| TM-a | `--remote-bron R`: merget `refs/remotes/<remote>/R` in F, met dezelfde werkwijze (merge-tree, commit-tree, update-ref met oude waarde). Precies één van `--taak` en `--remote-bron`. R geldige naam; ontbreekt de remote-ref → `onbekende_branch`. Geen fetch (AGT-32 doet het vlak ervoor). Standaardbericht `Merge <remote>/R into F`. Uitvoer: `bron` (volledige ref) en `bron_sha`; bij `--taak` blijft `taak_sha`. | CHG-215 §13 punt 4; ACT-30.7, ACT-30.12 |
| TM-b | `--push` ook bij `al_gemerged`: dezelfde push met refspec; `push` `ok` of `mislukt` (exit 1). Zonder `--push`: `push: niet_gevraagd`. Een time-out van de push (G-1): `push: mislukt`, `push_fout: "time-out"`, met `feature_oud` en `feature_nieuw` (de lokale ref is al verzet), exit 1; de hele procesgroep van git (ook ssh of de https-helper) wordt gedood. Een herhaling geeft `al_gemerged` en pusht opnieuw. | CHG-214 §6 punt 4, ACT-33.10 |
| TM-c | git-time-out (G-1); JSON bij `-h` en bij een onverwachte fout (G-2). | reviewlessen |

**Ongewijzigd:** merge zonder checkout alleen als F nergens uitgecheckt staat (ADR-008 besluit 4.3; `uitgecheckt` met `pad`), beschermde branches, git ≥ 2.38, riskante config, `race`, `conflict`, push met expliciete refspec en nooit force. Het wachten op de uitslag van de vorige integratie (ACT-33.10) regelt de aanroeper via XP15 en het lopend-merkteken van de gates.

**Volgorde van de controles:** invoer, git-versie, config, bestaan, main/default, uitgecheckt, al gemerged (met push), merge.

**Exitcodes:** ongewijzigd (0 `gemerged`/`al_gemerged` met push `ok` of `niet_gevraagd`; 1 geweigerd, gestopt, push mislukt of `git_timeout`; 2 invoerfout).

## 4. review-poll

**CLI:** `poll --repo O/N --pr N --type code|security --head SHA --app-slug S --verzoek-id ID --key K --hoofdworktree H [--eerste-verzoek T] [--na-nieuw-verzoek] [--interval 30] [--eyes-grens 300] [--max 10800] [--vastzittend]`

| # | Wijziging | Bron |
|---|---|---|
| RP-a | `--verzoek-id` verplicht; de plaatsmodus vervalt: `GhCli.plaats` en de takken voor "zelf plaatsen" en "zelf een nieuw verzoek" gaan weg. Het script roept `gh pr comment` nooit aan. Het gedrag met `--verzoek-id` blijft (`geen_eyes`, `eyes_weg`, `fout`, `onvolledig`, `*_herhaald`, `too_big`, `skip_*`, `tijd_op`, `gh_fout` na 5 storingen). | CHG-214 §4.5, vraag 51 |
| RP-b | `--max` blijft 10 800 s vanaf het eerste verzoek, ook met `parts=<n>` in de verzoekregel. | vraag 53 |
| RP-c | **`--vastzittend`** (ASM-249: interval 1800 s, geen nieuw verzoek, eigen eindtijd; ACT-33.18; vraag 18): `--interval` standaard 1800 s; `--max` is de eigen eindtijd, gemeten vanaf de start van deze run, standaard 43 200 s (12 uur; technische invulling, A4); `--eyes-grens` en `--na-nieuw-verzoek` niet toegestaan (invoerfout). Per ronde eerst 👀, dan de berichten (zoals nu). gh-storingen beëindigen de run niet (vraag 18: de loop kijkt opnieuw). Uitkomsten: uitkomst, skip, fout, `too_big` en `onvolledig` zoals nu, met `vastzittend: true`; `vrijgekomen` (geen 👀 op het verzoek en geen uitkomst of fout: de job loopt niet meer, ACT-33.18), exit 1; `tijd_op_vastzittend` bij de eindtijd, exit 1, met `laatste_gh_fout` als de laatste ronde faalde. Nooit een nieuw verzoek. | ASM-249, ACT-33.18, vraag 18 |
| RP-d | Merkteken soort `review-poll`, key K, `verzoek_id` = de tekst van ID (G-8). H: echt pad, gelijk aan de eerste regel van `git worktree list --porcelain` in H; anders invoerfout. `.devloop` ontbreekt of is een symlink, of het merkteken is bij de start niet te schrijven → exit 1 `merkteken_fout`, geen enkele gh-aanroep. Slapen in stappen van hoogstens 120 s met hartslag; vóór elke gh-aanroep een tik (G-8). Hartslag 1800 s niet ververst → exit 1 `merkteken_fout`. SIGTERM, SIGINT, SIGHUP → exit 1 `gestopt`, merkteken weg. | ASM-252, werkregel 4 |
| RP-e | `gh`-uitvoer boven 16 MB → `GhFout` (telt als storing). `-h` → JSON `INVOERFOUT`, exit 2 (nu helptekst met exit 0). | reviewlessen |

**Exitcodes:** ongewijzigd (0 uitkomst, 1 melding, 2 invoerfout).

## 5. gate-runner

**CLI:** `run|valideer --worktree W [--log-dir L] [--key K] [--gate label=commando]… [--brief BR] [--basis SHA] [--allowlist A] [--eis-schoon] [--timeout 1800] [--home DIR] [--env-behoud NAAM]…` (`--log-dir` en `--key` verplicht bij `run`; bij `valideer` is `--log-dir` optioneel en wordt hij genegeerd).

| # | Wijziging | Bron |
|---|---|---|
| GR-a | **Allowlistnaam uit het pad:** is de bovenliggende map van het echte pad van W `.worktrees`, dan `<project>` = de mapnaam daarboven; anders de mapnaam van W. Niet uit `--git-common-dir`. De overige regels (G-13) blijven. | ACT-31.6 |
| GR-b | **Welke werkmap:** dezelfde regel als `installeer`. W is de hoofdworktree (eerste regel van `git worktree list --porcelain` vanuit W), of een geregistreerde gekoppelde worktree direct onder `<hoofd>/.worktrees/` die geen `plan-*` is. Anders FOUT `onbekende_worktree`. `.worktrees` of een tussenmap als symlink → FOUT. K past bij W (G-7). | werkregel 5 |
| GR-c | **`--eis-schoon`:** eerst riskante config van W (zelfde lijst als worktree-lifecycle; `git status` kan een filter laten draaien) → GEWEIGERD `riskante_config`, exit 2; dan `git status --porcelain -uall` in W, genegeerde bestanden tellen niet. Niet leeg → `uitslag: VUIL`, `vuil` (hoogstens 50 regels), `telt_als_herstelronde: false`, `volgende: "terug naar de bouwer (geen gatesronde)"`, niets uitgevoerd, exit 1 (PRC-31 X3). | ACT-31.6 |
| GR-d | `--basis`: code ongewijzigd; de aanroeper geeft hem per moment. ACT-31.6: `git merge-base <taakbranch> <featurebranch>` vanuit de hoofdworktree; ACT-30.10 en ACT-37.11: de geteste head, die AGT-08 met `git rev-parse <featurebranch>` vanuit de hoofdworktree leest; ACT-34.3: de head vóór de commits van Trace; ACT-32.8: de sha die AGT-08 met `git rev-parse <merge-sha>^2` vanuit de hoofdworktree leest, vóór hij `--basis` meegeeft. | CHG-214 ACT-31.6; CHG-216 §6.3 |
| GR-e | **Logmap per run** volgens G-11. `valideer` maakt geen map en negeert `--log-dir`. | werkregel 4 |
| GR-f | **Merkteken** soort `gates`, key K (G-8). Bij een signaal of een niet te verversen hartslag: `INFRASTRUCTUUR`, exit 3. `valideer` schrijft geen merkteken. | ASM-252 |
| GR-g | **Omgevingsbestand:** W onder `.worktrees/` → `<hoofd>/.devloop/omgeving/<mapnaam van W>.env` lezen (G-3; alleen regels `NAAM="waarde"`, naam en waarde volgens §2.4; anders FOUT exit 2). Ontbreekt → `INFRASTRUCTUUR`, `uitkomst: omgeving_ontbreekt`, exit 3, niets uitgevoerd. De variabelen komen in de kleine omgeving, na `--env-behoud` (ze winnen). W = hoofdworktree: geen omgevingsbestand (zoals nu). Uitvoer: `omgeving` (pad) en `variabelen_namen`. Een `.env` in W leest de gate-runner nooit. | ASM-254; CHG-214 §6 punt 4 |
| GR-h | **ResourceWarning:** `commando_uit_brief` leest de brief via de lezer van G-3 (256 KB, `O_NOFOLLOW`) binnen `with`; de twee logleesacties (nu r.262 en r.264) ook met `with`. | itemplan-tests |
| GR-i | `protocol.ext.allow=never` en git-time-out (G-1); JSON bij `-h` en een onverwachte fout (G-2, exit 2). | G-1, G-2 |

**Volgorde:** invoer (K, basis, labels) → werkmap en key → logsubmap aanmaken → merkteken → `--eis-schoon` → allowlist → brief → validatie per commando → omgevingsbestand → uitvoeren → merkteken weg.

**Exitcodes:** ongewijzigd: 0 `GROEN`, 1 `ROOD` of `VUIL`, 2 `GEWEIGERD`/`AFWIJKING`/`FOUT`, 3 `INFRASTRUCTUUR`.

## 6. Wat breekt, en doorvoerpunten

| Werkmiddel | Breekt | Geraakt (doorvoer na de bouw) |
|---|---|---|
| worktree-lifecycle | `maak` en `installeer-voorstel` vervallen; nieuwe opdrachten; de allowlist heeft `omgeving` nodig | `dev-loop-orchestration`: `references/build.md` stap 2 (ACT-31.2 vervalt) en 6a (ACT-31.11 → `installeer`; AGT-08 haalt `--pakket-doel` uit de taakbrief: het manifest van de stack in `verwachte_bestanden`, waar een nieuw pakket als serie-hotspot staat (ASM-139); is dat er niet precies één, dan geen gok maar een vraag via PRC-27; `task-brief` legt vast dat de pakketregel dat manifest noemt), `references/parallel.md` (ACT-35.4 en 35.7 vervallen; ACT-35.8 → `controleer`; een lopende review-poll met dezelfde key blokkeert `opruim` en `verzet`, bij `--vastzittend` tot 12 uur), `references/start-resume.md` (ACT-25.1 met `controleer`), `references/local-files.md` (`.devloop/lopend/`, `omgeving/`, `poortblokken.json`, logsubmappen), SKILL r.79-80; `jira-taakstroom` r.40 (featurebranch via `featurebranch`) en Loop 1 (ACT-02.66 `maak-plan`, ACT-02.67 `opruim`); agent `backlog-manager.md` r.26; `stack-dotnet` en `stack-nextjs` (omgevingsbestand met absoluut pad, `--env-file`); `allowlist-<project>.json` (`omgeving`, akkoord Carlo) |
| taak-merge | niets; `--remote-bron` en push bij `al_gemerged` zijn nieuw | `jira-taakstroom` en `dev-loop-orchestration` (ACT-30.7 en ACT-30.12 met `--remote-bron`); `references/review.md` stap 12 (push bij `al_gemerged`) |
| review-poll | `--key` en `--hoofdworktree` verplicht; zonder `--verzoek-id` invoerfout (de loop gaf hem al) | `references/review.md` stap 3 (AGT-08 op de achtergrond, niet AGT-33); `pr-lifecycle` SKILL r.30-31 en `references/review-poll-outcomes.md` (`too_big` volgens ASM-255, `--vastzittend`, `vrijgekomen`, `tijd_op_vastzittend`, `merkteken_fout`, `gestopt`); `verdict-normalization` r.24 (`too_big` volgens ASM-255) en r.26 (route van fouten op het review-poll-pad); `dev-loop-orchestration` SKILL r.16; agent `poll-subagent.md` vervalt (AGT-33); README r.22 (plaatsmodus) en r.71 (`too_big`) |
| gate-runner | `--key` verplicht bij `run`; `VUIL` als uitslag bij exit 1 | `references/build.md` stap 10, `references/test.md` stap 7 (ACT-32.8, met `git rev-parse <merge-sha>^2` door AGT-08 voor `--basis`), `references/ui-route.md` r.13 (backendtaak na GOV-48: gates in de taakworktree), `references/feature.md` r.3 (featurebranch alleen in de featureworktree uitgecheckt, niet meer in de hoofdworktree) en ACT-34.3 (volledige set), `references/local-files.md`, SKILL exit-tabel r.68 (exit 1 met `VUIL` is geen gatesronde); ACT-30.10 en ACT-37.11 met `git rev-parse` voor `--basis`; stack-skills (standaardset, al in CHG-216 §12) |
| alle vier | README's (status, CLI, uitvoer, exitcodes, tests) | `agents/devloop/README.md` r.19 (staging-pad naast het vaste installatiepad); `zet-werkmiddelen.py` en sha256 in het register; `HERSTEL-NA-REVIEW.md` na de review |

**Toestemmingen:** niets wijzigen. De bestaande regels in `instellingen-loop.json` (`Bash(python3 -I ~/.config/devloop/bin/<werkmiddel>.py:*)` voor alle vier) dekken ook de nieuwe opdrachten, voor AGT-08 en AGT-32.

## 7. Testgevallen (eerst schrijven)

**Nummering:** de bouwers nummeren in hun testbestanden soms anders dan hier (bijvoorbeeld RP-26, GR-38a-c, GR-39..41). Hun nummering geldt in de tests en de README's; deze tabel wordt niet opnieuw uitgelijnd. Inhoud en verwachte uitkomst per geval blijven bindend.

Bestaande tests blijven groen, met de aanroep aangevuld (`--key`, `--hoofdworktree`, logmap volgens G-11). Verhuizen naar `maak-taak`: de tests van `maak` voor `--van` (bestaat niet, `main`/`master`/default), `--env-van` (symlink, buiten de repo, niet genegeerd, `O_EXCL`, `.env` op het startpunt) en de branch- en defaultnaamcontroles. Vervallen: de tests voor de keuze `--epic`/`--pad` en de epicnaam (vervangen door WL-53) en die van `installeer-voorstel` (vervangen door WL-31..33), en die van de plaatsmodus van review-poll (vervangen door RP-01 en RP-02). De README noemt ze per naam.

### 7.1 worktree-lifecycle

| ID | Gegeven | Verwacht |
|---|---|---|
| WL-01 | `origin/main` bestaat, F niet; lokale `main` loopt één commit voor | exit 0, `gemaakt`; F = sha van `origin/main` (niet de lokale); geen worktree; HEAD van de hoofdworktree ongewijzigd; niets gepusht |
| WL-02 | F bestaat lokaal | exit 0, `al_aanwezig`; sha ongewijzigd |
| WL-03 | F = `main`, `master` of `--basis` | exit 1 GEWEIGERD |
| WL-04 | `refs/remotes/origin/<basis>` ontbreekt | exit 1 `basis_onbekend` |
| WL-05 | alleen `origin/F` bestaat | exit 1 `bestaat_op_origin`; geen lokale F |
| WL-06 | `maak-plan`, geen open planbranches | exit 0; `.worktrees/plan-S3` op `plan-S3` vanaf `origin/main`; geen `.env`, omgevingsbestand of registerregel |
| WL-07 | `origin/plan-S1` (voorouder van `origin/main`), `origin/plan-S2` en een nieuwere `origin/plan-S2b` | start = `plan-S2b`; `open_planbranches` = S2 en S2b |
| WL-08 | `origin/plan-S3` bestaat, lokaal niet | branch van `origin/plan-S3` |
| WL-09 | lokale `plan-S3` wijkt af van `origin/plan-S3` | exit 1 `lokaal_wijkt_af` met beide sha's |
| WL-10 | `.worktrees/plan-S2` bestaat, `maak-plan --slice S3` | exit 1 `andere_planwerkmap` |
| WL-11 | `maak-plan` twee keer | tweede: exit 0 `al_aanwezig` |
| WL-12 | `maak-taak` nieuw | `.worktrees/AB-10-AB-12` op nieuwe B vanaf F; blok 0; `id` `ab_10_ab_12`; `<H>/.devloop/omgeving/AB-10-AB-12.env` modus 0600 met regels `NAAM="waarde"`; in de worktree geen nieuw bestand |
| WL-13 | tweede taak | blok 1 |
| WL-14 | derde taak terwijl de test een poort van blok 2 bezet houdt | blok 3, `overgeslagen` = [2] |
| WL-15 | `maak-taak` opnieuw met dezelfde gegevens | exit 0 `al_aanwezig`; zelfde blok; één registerregel |
| WL-16 | `al_aanwezig` terwijl het omgevingsbestand ontbreekt | exit 0; omgevingsbestand opnieuw geschreven, zelfde inhoud |
| WL-17 | pad is een worktree op een andere branch | exit 1 `andere_branch` |
| WL-18 | B bestaat, niet uitgecheckt | exit 0; `branch_status: bestaand`; `start_sha` = B |
| WL-19 | B staat uitgecheckt in een andere worktree | exit 1 `uitgecheckt_elders`; register ongewijzigd |
| WL-20 | alle blokken bezet | exit 1 `geen_vrij_poortblok`; geen worktree, geen branch |
| WL-21 | variabele `LD_PRELOAD` | exit 1 `omgeving_ongeldig`; niets gemaakt |
| WL-22 | variabele `Ld_Preload` (andere hoofdletters) | exit 1 `omgeving_ongeldig` |
| WL-23 | variabele `ConnectionStrings__Default` met waarde `Host=localhost;Port={basis+3};Database=fv_{id}` | geaccepteerd; waarde ingevuld |
| WL-24 | waarde met `$(` | exit 1 `omgeving_ongeldig` |
| WL-25 | `{basis+10}` bij `stap` 10 | exit 1 `omgeving_ongeldig` |
| WL-26 | `basis + stap × aantal` > 65535 | exit 1 `omgeving_ongeldig` |
| WL-27 | `omgeving` ontbreekt | exit 1 `omgeving_ongeldig` |
| WL-28 | `aantal` 13 | exit 1 `te_weinig_poortblokken` |
| WL-29 | allowlist is een symlink naar buiten `devloop_map()` | exit 1 GEWEIGERD; niets gemaakt |
| WL-30 | allowlist heet naar een ander project | exit 1 GEWEIGERD |
| WL-31 | `installeer`, `package-lock.json` in de wortel en in `app/`, ook een in `node_modules/x/`; nep-`npm` op PATH logt argv, cwd en of het merkteken bestaat | twee keer `npm ci --ignore-scripts` met cwd wortel en `app/`; niet in `node_modules`; merkteken bestond tijdens de run, is daarna weg; exit 0 GROEN; logs in `L/1/` |
| WL-32 | `pnpm-lock.yaml` in `web/`, `yarn.lock` in `site/` (nep-`pnpm`, nep-`yarn`) | `pnpm install --frozen-lockfile --ignore-scripts` in `web/`, `yarn install --frozen-lockfile --ignore-scripts` in `site/` |
| WL-33 | `api/A/A.csproj` met `packages.lock.json` ernaast, `api/B/B.csproj` zonder (nep-`dotnet`) | `dotnet restore api/A/A.csproj --locked-mode` en `dotnet restore api/B/B.csproj` zonder `--locked-mode` |
| WL-34 | brief `stack: nextjs`, `pakketten:` met `  - zod@3.23.8`, `--pakket-doel app` (met `package-lock.json`) | na stap 1: `npm install --save-exact --ignore-scripts zod@3.23.8` in `app/` |
| WL-35 | brief `stack: dotnet`, `Serilog@4.0.0`, `--pakket-doel api/A/A.csproj` | `dotnet add api/A/A.csproj package Serilog --version 4.0.0` |
| WL-36 | niet-lege lijst zonder `--pakket-doel` | exit 2 FOUT; geen commando gedraaid |
| WL-37 | `--pakket-doel app` zonder lockfile in `app/` | exit 2 `doel_zonder_lockfile` met reden; geen commando gedraaid |
| WL-38 | pakket `zod@^3` | exit 2 FOUT; geen commando gedraaid, geen merkteken |
| WL-39 | pakket `zod@latest` | exit 2 FOUT |
| WL-40 | pakket `--foo@1.0.0` | exit 2 FOUT |
| WL-41 | `pakketten: [zod@3.23.8]` (inline lijst met inhoud) | exit 2 FOUT (formaat) |
| WL-42 | nep-`npm install` wijzigt `package.json` en `package-lock.json` en geeft exit 1 | exit 1 MISLUKT; beide bestanden byte-gelijk aan ervoor |
| WL-43 | idem, maar de lockfile bestond eerst niet | exit 1 MISLUKT; geen lockfile |
| WL-44 | brief buiten `.devloop` | exit 2 FOUT |
| WL-45 | brief is een symlink | exit 2 FOUT |
| WL-46 | brief groter dan 256 KB | exit 2 FOUT |
| WL-47 | nep-`npm ci` geeft exit 1 | exit 1 MISLUKT, rest in `overgeslagen` |
| WL-48 | nep-`npm ci` slaapt langer dan `--timeout 2` | exit 3 INFRASTRUCTUUR, procesgroep weg |
| WL-49 | `--pad` = hoofdworktree, buiten `.worktrees/`, of `plan-*` | exit 2 FOUT (één test per geval) |
| WL-50 | `--key AB-10` bij `.worktrees/AB-10-AB-12` | exit 2 `key_past_niet`; niets gedraaid |
| WL-51 | SIGTERM tijdens `installeer` | kindproces weg; merkteken weg; JSON INFRASTRUCTUUR; exit 3 |
| WL-52 | `GH_TOKEN` in de omgeving van de test | nep-`npm` ziet geen `GH_TOKEN`; wel `PATH`, `HOME`, `CI=1` |
| WL-53 | `--epic ab-1`, `--taak AB-1/../x` | exit 2 invoerfout |
| WL-54 | `installeer` twee keer met dezelfde L | logs in `L/1/` en `L/2/`; `L/1/` byte-gelijk na de tweede run |
| WL-55 | register is geen JSON / heeft `versie: 2` / is groter dan 64 KB / is een symlink | exit 2 FOUT; register en repo ongewijzigd (één test per geval) |
| WL-56 | een ander proces houdt de registerlock vast (test-constante 1 s) | exit 2 `register_bezet`; niets gewijzigd |
| WL-57 | `.devloop/omgeving` is een symlink | exit 2 FOUT; niets buiten `.devloop` geschreven; worktree en nieuwe branch weg |
| WL-58 | `.devloop` zelf is een symlink | exit 2 FOUT |
| WL-59 | riskante config (`filter.x.clean`) bij `maak-taak` | exit 1 GEWEIGERD met `sleutels`; het filter draaide niet |
| WL-60 | idem bij `maak-plan` | exit 1 GEWEIGERD |
| WL-61 | idem bij `verzet` | exit 1 GEWEIGERD |
| WL-62 | nep-`git` op PATH slaapt bij `for-each-ref`; time-out-constante 1 s | exit 2 `git_timeout` |
| WL-63 | `maak-integratie` op S | losgekoppeld op S; blok met soort `integratie`, key E |
| WL-64 | `maak-integratie` opnieuw op S | exit 0 `al_aanwezig` |
| WL-65 | `maak-integratie` opnieuw op andere sha | exit 1 `andere_sha` |
| WL-66 | `verzet` naar S2, schone worktree met genegeerde `node_modules/` | exit 0 `verzet`, `oud`/`nieuw`; HEAD = S2; `node_modules/` staat er nog |
| WL-67 | `verzet` naar de huidige sha | exit 0 `al_aanwezig` |
| WL-68 | `verzet` met een niet-genegeerd ongetrackt bestand | exit 1 `vuil`; HEAD ongewijzigd |
| WL-69 | `maak-feature` op F die nergens uitgecheckt is | worktree op F met blok |
| WL-70 | `maak-feature` terwijl F in de hoofdworktree uitgecheckt staat | exit 1 `uitgecheckt_elders` |
| WL-71 | `maak-feature` twee keer | tweede: exit 0 `al_aanwezig` |
| WL-72 | `opruim` met genegeerde `node_modules/` en `.env`, `--branch-verwijderen` (gemerged) | exit 0; map weg zonder `--force`; blok vrij; omgevingsbestand weg; branch weg |
| WL-73 | `opruim` met een niet-genegeerd bestand | exit 1 vuil; register ongewijzigd |
| WL-74 | `opruim` tweede keer | exit 0 `al_opgeruimd` |
| WL-75 | registerregel en omgevingsbestand van een worktree die niet meer bestaat | `opruim` exit 0 `al_opgeruimd`; regel en bestand weg |
| WL-76 | `opruim` van `plan-S3` met `.devloop/plan-S3/` (met een symlink erin naar een bestand buiten) | werkmap en `.devloop/plan-S3/` weg; het doel van de symlink bestaat nog |
| WL-77 | `.devloop/plan-S3` is een symlink | exit 1 GEWEIGERD; niets verwijderd |
| WL-78 | `controleer` met hoofd op basis, taak (vuil), integratie, feature en plan | juiste `soort`, `vuil`, `op_basis: true`, plan `overgeslagen`; `.devloop` byte-gelijk en zelfde mtimes |
| WL-79 | `controleer` met een worktree met riskante config | geen status voor die worktree, `risico` gevuld; exit 0 |
| WL-80 | `controleer` met een geregistreerde worktree waarvan de map weg is | `ontbreekt: true` |
| WL-81 | `-h`, `--help`, geen opdracht, onbekende optie | JSON, exit 2 (één test per geval) |
| WL-82 | gesimuleerde onverwachte fout | `interne_fout` met alleen het type, geen traceback; exit 2 |
| WL-83 | `--pakket-doel ../x` of een absoluut pad | exit 2 FOUT |
| WL-84 | 21 `.csproj`-bestanden in W | exit 2 FOUT; geen commando gedraaid |
| WL-85 | `installeer`, commando duurt 5 s, hartslag-constante 1 s (wrapper) | hartslag ververst |
| WL-86 | `installeer`, hartslag niet te schrijven, grens als test-constante | commando gestopt; INFRASTRUCTUUR; exit 3; merkteken weg |
| WL-87 | `opruim --branch-verwijderen` op `.worktrees/AB-10-feature` | exit 2 invoerfout; worktree en branch blijven |
| WL-88 | `opruim --branch-verwijderen` op `.worktrees/plan-S3` | exit 2 invoerfout; werkmap en branch blijven |
| WL-89 | `verzet` met een levend merkteken `AB-10-gates-<pid van de test>.json` (juiste `pid_start`) | exit 1 `loopt_nog`; HEAD ongewijzigd |
| WL-90 | `opruim` met een levend merkteken `AB-12-installatie-<pid>.json` | exit 1 `loopt_nog`; worktree, blok en omgevingsbestand blijven |
| WL-91 | `opruim` met een merkteken van die key waarvan de pid niet meer bestaat | opruimen gaat door |
| WL-92 | `opruim` met een onleesbaar merkteken van die key | exit 1 `loopt_nog` |
| WL-93 | `opruim` van een geregistreerde worktree waarvan de map is weggehaald, naast een tweede worktree zonder map | exit 0 `ontbrak_opgeruimd`; alleen de eigen ingang weg uit `git worktree list`, die van de tweede blijft; blok vrij; omgevingsbestand weg; een vergrendelde ingang geeft GEWEIGERD en blijft staan |
| WL-94 | `installeer --brief` met een brief zonder veld `pakketten` | geen pakketstap; uitslag volgens stap 1 en 2 (GROEN met nep-`npm`) |
| WL-95 | register verloren na `maak-taak` (blok 0 aan een andere naam gegeven), dan `maak-taak` opnieuw | `al_aanwezig` met blok 1; omgevingsbestand bevat de waarden van blok 1 |
| WL-96 | `installeer` met vier nep-commando's van 2,5 s, hartslag-interval 3 s (wrapper) | leeftijd van de hartslag bij elk commando nooit groter dan interval + wachtstap |
| WL-97 | `installeer --log-dir <H>/.devloop` | exit 2 FOUT |
| WL-98 | `installeer --log-dir <H>/.devloop/lopend` | exit 2 FOUT |
| WL-99 | `installeer --log-dir <H>/.devloop/omgeving/x` | exit 2 FOUT |
| WL-100 | `package-lock.json` en `yarn.lock` in dezelfde map | alleen `npm ci --ignore-scripts`; `notities` noemt `yarn.lock` als overgeslagen |
| WL-101 | het merkteken-blok tussen de markeringsregels in worktree-lifecycle, gate-runner en review-poll | tekstueel gelijk (test vergelijkt de drie blokken) |

### 7.2 taak-merge

| ID | Gegeven | Verwacht |
|---|---|---|
| TM-01 | `--remote-bron plan-S3`, `origin/plan-S3` bestaat, lokaal niet | exit 0 `gemerged`; tweede ouder = sha van `origin/plan-S3`; bericht `Merge origin/plan-S3 into F` |
| TM-02 | `--remote-bron` naar een ontbrekende remote-ref | exit 1 `onbekende_branch` |
| TM-03 | `--taak` en `--remote-bron` samen | exit 2 |
| TM-04 | geen van `--taak` en `--remote-bron` | exit 2 |
| TM-05 | `al_gemerged` met `--push`, remote loopt achter | exit 0; `push: ok`; remote-ref = lokale ref |
| TM-06 | `al_gemerged` met `--push`, remote loopt voor | exit 1 `push: mislukt`; lokale ref ongewijzigd |
| TM-07 | `al_gemerged` zonder `--push`, remote bestaat niet | exit 0 `push: niet_gevraagd` |
| TM-08 | bestaande aanroep `merge --repo --taak --feature --bericht --push` | gedrag gelijk aan v0 (regressie) |
| TM-09 | ACT-30.7 als keten: WL-01, dan TM-01 met `--push` | featurebranch op origin = merge-commit (basis-sha) |
| TM-10 | nep-`git` slaapt bij `merge-tree`; time-out-constante 1 s | exit 1 `git_timeout`; ref ongewijzigd |
| TM-11 | `-h` | JSON, exit 2 |
| TM-12 | gesimuleerde onverwachte fout | JSON `interne_fout`, exit 2 |
| TM-13 | nep-`git` slaapt bij `push`; time-out-constante 1 s | exit 1; `push: mislukt`, `push_fout: "time-out"`; `feature_nieuw` = de nieuwe lokale sha; geen git-kindproces meer |

### 7.3 review-poll

| ID | Gegeven | Verwacht |
|---|---|---|
| RP-01 | zonder `--verzoek-id` | exit 2 INVOERFOUT; nep-`gh` logt geen aanroep |
| RP-02 | scenario's `geen_eyes`, `eyes_weg`, fout-marker, `onvolledig`, `*_herhaald` | nep-`gh` logt nooit `pr comment` |
| RP-03 | `--key ab-1` | exit 2 INVOERFOUT |
| RP-04 | `--key PLAN-S3` | exit 2 INVOERFOUT |
| RP-05 | `--hoofdworktree` is een taakworktree | exit 2 INVOERFOUT |
| RP-06 | `.devloop` ontbreekt | exit 1 `merkteken_fout`; geen gh-aanroep |
| RP-07 | `.devloop` is een symlink | exit 1 `merkteken_fout` |
| RP-08 | gewone poll tot uitkomst | tijdens de poll `<H>/.devloop/lopend/AB-12-review-poll-<pid>.json`, geldig volgens `geldig_merkteken` van limiet-poort, `verzoek_id` "123"; na exit 0 weg |
| RP-09 | poll eindigt met een melding (exit 1) | merkteken weg |
| RP-10 | nep-klok, één slaap van 1000 s | hartslag minstens elke 120 s ververst |
| RP-11 | hartslag niet te schrijven, grens als test-constante | exit 1 `merkteken_fout` |
| RP-12 | verzoekregel met `parts=12`, geen uitkomst | `tijd_op` op 10 800 s na het eerste verzoek, niet later |
| RP-13 | `--vastzittend`, 👀 staat, uitkomst approved in ronde 3 | exit 0 `ontvangen`; slaap tussen rondes 1800 s |
| RP-14 | `--vastzittend`, eerste ronde zonder 👀 en zonder uitkomst | exit 1 `vrijgekomen` |
| RP-15 | `--vastzittend`, gh faalt 10 rondes, daarna uitkomst | exit 0 (geen `gh_fout`) |
| RP-16 | `--vastzittend`, eerste verzoek 5 uur oud, `--max 3600` | `tijd_op_vastzittend` 3600 s na de start van de run |
| RP-17 | idem, laatste ronde faalde | `laatste_gh_fout` gevuld |
| RP-18 | `--vastzittend` met `--na-nieuw-verzoek` | exit 2 |
| RP-19 | `--vastzittend` met `--eyes-grens` | exit 2 |
| RP-20 | `--vastzittend`, fout-marker | exit 1 `fout`; geen nieuw verzoek |
| RP-21 | `--vastzittend`, `too_big`-marker | exit 1 `too_big` |
| RP-22 | SIGTERM tijdens de slaap | exit 1 `gestopt`; merkteken weg |
| RP-23 | `-h` | JSON INVOERFOUT, exit 2 |
| RP-24 | nep-`gh` geeft meer dan 16 MB | telt als storing; na 5 keer `gh_fout` (zonder `--vastzittend`) |
| RP-25 | nep-`gh` waarvan elke aanroep 100 s duurt (nep-klok), drie aanroepen per ronde | vóór elke gh-aanroep een tik; leeftijd van de hartslag nooit groter dan 120 s plus één aanroep |

### 7.4 gate-runner

| ID | Gegeven | Verwacht |
|---|---|---|
| GR-01 | W = `<p>/asp/.worktrees/AB-1-AB-2`; allowlist `allowlist-asp.json` | geaccepteerd |
| GR-02 | idem met `allowlist-AB-1-AB-2.json` | exit 2 GEWEIGERD |
| GR-03 | W = hoofdworktree `<p>/asp` | `allowlist-asp.json` (zoals nu) |
| GR-04 | W in `.worktrees` van een ander project, `allowlist-asp.json` | exit 2 GEWEIGERD |
| GR-05 | `<p>/asp/.worktrees` is een symlink | exit 2 FOUT |
| GR-06 | W buiten de hoofdworktree en buiten `.worktrees` | exit 2 `onbekende_worktree` |
| GR-07 | W = `.worktrees/plan-S3` | exit 2 `onbekende_worktree` |
| GR-08 | W = map onder `.worktrees` die geen geregistreerde worktree is | exit 2 `onbekende_worktree` |
| GR-09 | `--eis-schoon`, niet-genegeerd ongetrackt bestand | exit 1 `VUIL`, `telt_als_herstelronde: false`; nep-commando niet gedraaid |
| GR-10 | `--eis-schoon`, alleen genegeerde bestanden | commando's draaien |
| GR-11 | `--eis-schoon` met `filter.x.clean` in de config van W | exit 2 `riskante_config`; filter niet gedraaid |
| GR-12 | twee runs met dezelfde `--log-dir` | logs in `1/` en `2/`; `1/` byte-gelijk na de tweede run |
| GR-13 | `--log-dir` buiten `<hoofd>/.devloop` | exit 2 |
| GR-14 | `run` zonder `--key` | exit 2 |
| GR-15 | `valideer` zonder `--key` | gewone validatie |
| GR-35 | `valideer` zonder `--log-dir`, en met een `--log-dir` die niet bestaat | gewone validatie; geen map gemaakt |
| GR-36 | `run --log-dir <H>/.devloop` | exit 2 FOUT |
| GR-37 | `run --log-dir <H>/.devloop/lopend` | exit 2 FOUT |
| GR-38 | `run --log-dir <H>/.devloop/omgeving` | exit 2 FOUT |
| GR-16 | `--key AB-1` bij `.worktrees/AB-1-AB-2` | exit 2 `key_past_niet` |
| GR-17 | `--key AB-1` bij `.worktrees/AB-1-integratie` | geaccepteerd |
| GR-18 | taakworktree; nep-commando controleert het merkteken | merkteken `AB-2-gates-<pid>.json` in `<hoofd>/.devloop/lopend/` (niet in de taakworktree), geldig volgens limiet-poort |
| GR-19 | run eindigt GROEN / ROOD / INFRA | merkteken weg (één test per uitslag) |
| GR-20 | commando duurt 5 s, hartslag-constante 1 s (wrapper) | hartslag ververst |
| GR-21 | omgevingsbestand met `FV_API_PORT="20001"`; `GH_TOKEN` gezet in de test | nep-commando ziet `FV_API_PORT=20001`, geen `GH_TOKEN` |
| GR-22 | omgevingsbestand ontbreekt | exit 3 `omgeving_ontbreekt`; niets gedraaid |
| GR-23 | omgevingsbestand met naam `PATH` | exit 2; niets gedraaid |
| GR-24 | omgevingsbestand met een regel zonder aanhalingstekens | exit 2 |
| GR-25 | omgevingsbestand is een symlink | exit 2 |
| GR-26 | `.env` in W met `FV_API_PORT=1` | commando ziet 20001 |
| GR-27 | SIGTERM tijdens het commando | kindprocesgroep weg; merkteken weg; exit 3 |
| GR-28 | hartslag niet te schrijven, grens als test-constante | commando gestopt; INFRASTRUCTUUR; exit 3 |
| GR-29 | alle tests met `-W error::ResourceWarning`; itemplan-tests | geen ResourceWarning |
| GR-30 | regressie CHG-216 (gate-runner ongewijzigd): `--gate build=dotnet build -warnaserror --gate format=dotnet format --verify-no-changes --gate suite=dotnet test` | `valideer` OK |
| GR-31 | geen `--gate` en geen brief | exit 2 FOUT "geen commando's" (CHG-216 §6.3 regel 5) |
| GR-32 | nep-`git` slaapt bij `worktree list`; time-out-constante 1 s | exit 3 `git_timeout` |
| GR-33 | `-h`, `--help`, onbekende optie | JSON, exit 2 (één test per geval) |
| GR-34 | gesimuleerde onverwachte fout | `interne_fout` zonder traceback, exit 2 |

## 8. Alleen in een echte sessie (proef)

| ID | Wat | Geslaagd als |
|---|---|---|
| P-01 | `installeer` op de pilot (7 `package-lock.json`) | elke map groen; Node haalt geen ontbrekend pakket uit `node_modules` van de hoofdworktree (CHG-214 §6 punt 1) |
| P-02 | `dotnet restore --locked-mode` per project en `dotnet add package` met een lockfile in locked mode | beide groen, of een duidelijke fout die de route MISLUKT volgt |
| P-03 | twee taakwerkmappen tegelijk met `--env-file .env --env-file <omgevingsbestand>` | geen poortconflict (OPEN-234 punt 10) |
| P-04 | een door Docker gepubliceerde poort | `maak-taak` slaat dat blok over |
| P-05 | review-poll op de achtergrond door AGT-08 | uitkomst komt aan (vraag 51); `limiet-poort stand` toont het merkteken met `verzoek_id`; ACT-25.9 start geen tweede poll |
| P-06 | `--vastzittend` tegen een echte lange Sentinel-job | `vrijgekomen` of een uitkomst, zonder nieuw verzoek |
| P-07 | TaskStop op een achtergrondopdracht (gate-runner, `installeer`, review-poll) | welk signaal komt aan; merkteken weg of binnen 2400 s dood; geen wees-kindproces |
| P-08 | gate-runner in een taakworktree met `--basis` uit `git merge-base` en `git rev-parse` vanuit de hoofdworktree; `dotnet test` per testproject (CHG-216) | groen of rood zoals verwacht; geen toestemmingsvraag |
| P-09 | `taak-merge --remote-bron` met de echte planbranchnaam en push naar GitHub | gepusht; de push-hook accepteert de naam |
| P-10 | toestemmingsregels | nul vragen voor AGT-08 (`installeer`, `controleer`, gate-runner, review-poll) en AGT-32 (overige opdrachten, `git fetch`) |
| P-11 | `opruim` met een grote `node_modules/` | verwijderd zonder `--force`; duur gemeten |
| P-12 | `limiet-poort stand` tijdens gates en installatie | beide merktekens zichtbaar en geteld als "bouwen of testen" |

## 9. Niet bouwen
- Geen `git fetch` in een werkmiddel (AGT-32 doet het; CHG-215 §13 punt 4).
- Geen snelle of volledige set in de gate-runner (CHG-216 §6.3 punt 4, §12 punt 3; A12).
- Geen controle in taak-merge op de uitslag van de vorige integratie (A6).
- Geen databasecommando's (vraag 1: ja).
- Geen wijziging aan limiet-poort of itemplan.

## 10. Vragen aan Carlo
1. **Het gaat om de testdatabase per werkmap.** Het goedgekeurde voorstel laat het werkmiddel de testdatabase beheren: maken bij het klaarmaken van een werkmap en wissen bij het opruimen. Mag het werkmiddel in plaats daarvan alleen een eigen databasenaam en eigen poorten doorgeven, zodat de testscripts van het project hun database zelf starten en wissen? Advies: ja; dan volgt via Socrates een wijzigingsverzoek op CHG-214. Bij nee komen er in het allowlistbestand twee door jou goedgekeurde commando's, "database maken" en "database wissen". Mislukt het maken, dan is de werkmap niet klaar: één nieuwe poging, de tweede keer wordt de taak geparkeerd. Mislukt het wissen, dan blijven werkmap en poorten bezet en komt er een melding in het overzicht.
2. **Het gaat om de poorten per werkmap.** Komen de poortreeks (begin, stap, aantal) en de namen van de variabelen die een werkmap krijgt in het allowlistbestand van het project, zodat jij reeks én namen goedkeurt zoals je dat al per commando doet? Advies: ja. Bij nee: een vaste reeks vanaf 20000 met stap 10 en vaste namen (`DEVLOOP_…`), en het project past zijn scripts daarop aan.

Vragen 1 en 2 samen zijn het akkoord op deze specificatie.

**Antwoorden Carlo (2026-12-18):** vraag 1 ja, vraag 2 ja (volgens advies). Socrates maakt het wijzigingsverzoek op CHG-214 voor vraag 1 (ASM-248, ACT-37.4, ACT-37.10, XP19, §6 punt 4).

## 11. Wat ADR-009 vastlegt (Atlas, bij de doorvoer)
1. Taakworktrees, integratieworktree (losgekoppeld), tijdelijke featureworktree en plan-werkmap; wijzigt ADR-008 besluit 3, 4.2 (vervalt), 4.3 (alleen het gevolg: uitgecheckt in de featureworktree is wachten, anders GOV-37), 4.4, 5, 9 en 10, en draait onder "Wat vervalt uit ADR-002" het punt over parallelle instanties terug (CHG-214 §6 punt 7).
2. Integratiegates na elke merge met de snelle set, de volledige set bij ACT-34.3, `--basis` per moment (CHG-216 §6.3); logmappen volgens werkregel 4 met een submap per run.
3. Eén schrijver (ASM-242): AGT-32 draait taak-merge en worktree-lifecycle, behalve `installeer` en `controleer` (AGT-08); het poortblokregister met lock.
4. Limiet-poort en lopend-merkteken: een lopende review-poll met dezelfde key blokkeert `opruim` en `verzet` (bij `--vastzittend` tot 12 uur); de drie schrijvers, de key per soort werkmap, hartslag 120 s, stoppen na 1800 s zonder verversing (A5), signaalafhandeling.
5. Hervatten (ACT-25.9) met idempotente opdrachten: `al_aanwezig`, `al_opgeruimd`, `al_gemerged` met push.
6. Poortblokken (minstens 14), `id` en het ene omgevingsbestand buiten de worktree (A1), met de antwoorden op vragen 1 en 2.
7. Planbranch en plan-werkmap (CHG-215 §5: plan-werkmap en weigerregels, planbranch, ACT-30.12, `origin` na een fetch, `PLAN-<slice>`, de vaste momenten van AGT-32 §9.5); featurebranch van `origin/<basis>` met `featurebranch`; taak-merge met `--remote-bron`.
8. Commits van Trace in de featureworktree (CHG-216 §10 en §12 punt 4, ASM-271).
9. Review-poll zonder plaatsmodus, met `--vastzittend` en een eigen eindtijd van 12 uur (A4).
10. Daarnaast, buiten ADR-009: ADR-007 aanpassen op ASM-255 (CHG-214 §6 punt 7), ADR-008 en ADR-010 aanvullen volgens CHG-215 §13 en CHG-216 §12 punt 4.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
|---|---|---|---|
| 0.1 | 2026-12-18 | Eerste versie | Atlas (AGT-03) |
| 0.4 | 2026-12-18 | Na herreview ronde 2: S2-variant van de bouwer aanvaard door Carlo (O2: alleen de eigen ingang onder `<gitdir>/worktrees/`, vergrendeld → geweigerd, geen `prune`, geen `ook_opgeruimd`); relatieve gitdir-paden (N2); `loopt_nog` ook bij een ontbrekende map (N5); gereserveerde logmappen vóór het aanmaken gecontroleerd (N1); procesgroep gedood bij een push-time-out (N4); eindmarkering van het G-8-blok; lopende review-poll blokkeert `opruim`/`verzet` (punt voor ADR-009 en `references/parallel.md`). Status blijft Goedgekeurd | Atlas (AGT-03) |
| 0.4 | 2026-12-18 | Akkoord Carlo op de drie wijzigingen na de review (O1 `loopt_nog`, S1 `pakketten` ontbreekt = `[]`, S2 `ontbrak_opgeruimd`); status Goedgekeurd; notitie over de nummering van de bouwers in §7 | Atlas (AGT-03) |
| 0.4 | 2026-12-18 | Na Sentinel-review (REVIEW-CHG-214-216-WERKMIDDELEN.md): `loopt_nog` bij `opruim` en `verzet` terug (O1 b); brief zonder `pakketten` = `[]` (S1); `ontbrak_opgeruimd` (S2); G-8 één blok met tik vóór elke wachtstap en gh-aanroep; `al_aanwezig` schrijft het omgevingsbestand opnieuw; logmap niet in `.devloop`, `lopend` of `omgeving`; overgeslagen lockfile gemeld; push-time-out met `feature_nieuw`; tests WL-89..101, TM-13, RP-25, GR-36..38. Ter goedkeuring | Atlas (AGT-03) |
| 0.3 | 2026-12-18 | Antwoorden Carlo (vragen 1 en 2: ja), status Goedgekeurd; §2.4a en de databasetests geschrapt. Nacontrole atlas-licht: `--pakket-doel` van de aanroeper (zoals 0.1), met de bron als doorvoerpunt; doel zonder lockfile is een invoerfout; hoogstens 20 projecten bij `dotnet restore`; `git rev-parse <merge-sha>^2` door AGT-08 bij ACT-32.8; weigering van `--branch-verwijderen` op een feature- of plan-werkmap terug; `--log-dir` optioneel bij `valideer`; doorvoerlijst aangevuld; tests WL-83..88 en GR-35 | Atlas (AGT-03) |
| 0.2 | 2026-12-18 | Controle atlas-licht verwerkt: tabel afwijkingen en extra's (§0); één omgevingsbestand; logmappen volgens werkregel 4 met submap per run; exitcode 4, `--integratiemap`, `featureworktree`, `loopt_nog`, registerwezen en `uitslag.json` geschrapt; pnpm en yarn blijven; controle op minstens 14 poortblokken; key per soort werkmap; git-time-out; lock met grens; installeer: doel uit de brief, formaat, terugdraaien, locked-mode per project; plan-concept opruimen; toestemmingen ongewijzigd; vraag 1 als afwijking met concrete nee-optie; vraag 3 geschrapt; tests per geval opgesplitst | Atlas (AGT-03) |
