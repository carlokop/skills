# Voorstel CHG-226 – Bevindingen van de proef Loop 1 op asp-facturen (Jira FC)

Status: **Goedgekeurd (2026-12-23, Carlo)** · Versie: 1.0 · Datum: 2026-12-23 · Door: Socrates (AGT-02) · Besluit B-221: vraag 159-171 alle ja volgens het advies; vraag 170 is de go op `atlas.md` r.46; vraag 171 is het akkoord op de doorvoervolgorde (elke stap van §4 na een aparte go)

| | |
| --- | --- |
| Rust op | `docs/dev-loop/organisatie/register.yaml` 0.23, `voorstel-chg-225.md` v1.0 (B-219; §9 voor de vrije ID's). Skills en agentbestanden op commit ddb921d (gelezen 2026-12-23): `agents/devloop/skills/jira-taakstroom/SKILL.md`, `pr-lifecycle/SKILL.md`, `dev-loop-orchestration/SKILL.md`, `stack-dotnet/SKILL.md`, `stack-nextjs/SKILL.md`, `agents/devloop/agents/backlog-manager.md`, `agents/devloop/TERMS.md`, `agents/socrates/skills/backlog-regie/SKILL.md`, `regie/SKILL.md`, `agents/atlas/skills/architect-vertical-slices/SKILL.md`, `agents/atlas/agents/atlas.md`. Werkmiddelen: `docs/dev-loop/werkmiddelen-staging/slice-build/` (bron) en `~/.claude/workflows/slice-build.js` (geïnstalleerd; op de geciteerde regels gelijk), `~/.config/devloop/bin/gate-runner.py`, `worktree-lifecycle.py`, `review-poll.py`, `limiet-poort.py` (geïnstalleerd), `~/.config/devloop/allowlist-asp-facturen.json` en `allowlist-test-devloop.json`. asp-facturen (alleen gelezen, 2026-12-23, hoofdworktree): `package.json`, `.github/workflows/ci.yml`, `docs/architecture/sliceplan.md` v0.15, `docs/slices/`, `.devloop/stand-van-de-keten.md` (ook na de update om FC-35). **Alleen in berichten, niet in een bestand:** de uitslag van de proef (berichten van de hoofdsessie aan Carlo, 2026-12-23: feit 1, 2, 3, 4), de merge-gegevens van PR #100 (melding van de proefsessie, 2026-12-23), origin/master van asp-facturen (nacontrole atlas-licht, 2026-12-23, feit 18) en de opdracht met de zin "de sleutels in jira.json zijn de namen die Jira zelf geeft" (opdracht van de hoofdsessie, 2026-12-23) |
| Aanleiding | Opdracht van Carlo (2026-12-23, via de hoofdsessie): de bevindingen van de proef Loop 1 op asp-facturen verwerken; alleen een voorstel |
| Wijzigt | De bestanden van §3: vijf skills, `TERMS.md`, het beschermde `atlas.md` (alleen met go, [v170]), drie `plugin.json`, het werkmiddel slice-build en, na akkoord, de allowlist, het sliceplan en de projecttabel van asp-facturen. Na akkoord geboekt in register 0.24 en de logboeken; doorvoer per stap in `doorvoerlijst.md`, deel CHG-226 |
| Controle | v0.1: atlas-licht (ontwerp-controle, 2026-12-23): 8 moet, 9 kan; verwerkt in v0.2. v0.2: nacontrole atlas-licht: de acht punten goed verwerkt; nieuw 2 moet, 8 kan; verwerkt in v0.3. v0.3: beperkte nacontrole atlas-licht: 1 moet, 4 kan; verwerkt in v0.4. Akkoord Carlo op v0.4 (B-221, 2026-12-23), alle antwoorden volgens het advies: geen nacontrole nodig |

**Legenda.** **AGT-08** hoofdsessie · **AGT-32** backlog-manager · **AGT-35** workflow slice-build · **ROL-01** Carlo · **Inspect, Create, Read, Status, Done** = opdrachten in `jira-taakstroom` · **projecttabel** = `.devloop/jira.json`, per machine en developer, buiten git · **rol** = een vaste statusstap van de loop (To Do, In Progress, In Review, Klaar voor merge, Done) · **basisbranch** = de standaardbranch van origin (main of master); `basis` in slice-build is een sha · **slice-id** = het id uit het sliceplan en `args.slice` (F2, 1, 4a), zonder voorvoegsel · **titel van een slice-taak** = `SL-<slice-id> <titel>` (FC-6: `SL-F2 …`) · **specpad** = `docs/slices/<slice-id>.md` (`docs/slices/F2.md`) · **branch** = `slice/<slice-id>` (`slice/F2`) · **werkmap** = `.worktrees/<key>-feature` (§2 G) · `SL-n` in de huidige skills wordt per plek een van deze vormen (C.1) · **sleutel van de werkmiddelen** = de waarde van `--key` en `--epic` · **losse taak** = een Jira-issue onder een epic dat geen slice-taak is · **r.N** = regel in het huidige bestand · **[vN]** = vraag N in §8.

## 1. Feiten

| # | Feit | Bron |
| --- | --- | --- |
| 1 | `jira-taakstroom` noemt het koppeltype "wordt geblokkeerd door" (r.16, r.25, r.26, r.27). In FC heet het type **Blocks** (id 10000, inward "is blocked by", outward "blocks") | skill; proef (alleen bericht) |
| 2 | De projecttabel heeft als statussleutels de Engelse rolnamen met een los id (r.51). FC heeft Nog doen 10203, In uitvoering 10204, Wordt beoordeeld 10206, Klaar voor merge 10207, Gereed 10205. De projecttabel van FC heeft nu Nederlandse sleutels met losse id's | skill r.51; proef (alleen bericht); stand r.8 |
| 3 | De backlog-manager overschreef de projecttabel met zijn eigen sleutels; de hoofdsessie zette de Nederlandse sleutels terug. Niets in de skill verbiedt sleutels te wijzigen; r.33 ("read, compare, write only the difference") gaat over Jira | proef (alleen bericht); skill r.33; `backlog-manager.md` r.28 |
| 4 | De statustest op FC-6 (zes wissels) slaagde via `to.id`. De proefsessie: "De Engelse namen in zijn tabel en orders blijven een risico bij elke volgende order, want hij moet ze zelf naar de Nederlandse sleutels vertalen" | proef (alleen bericht) |
| 5 | Inspect meldt "a missing status of the five" (r.25), backlog-regie vraagt de gebruiker dan "In Review" toe te voegen (r.68). Status r.29 vult een leeg id via "the status with that name" (de rolnaam). In FC heten vier van de vijf statussen anders dan de rol: beide regels vinden ze niet. r.53 koppelt To Do aan de status van een nieuw issue | skill r.25, r.29, r.53; `backlog-regie` r.68 |
| 6 | Slice-build gebruikt letterlijk `origin/main`: preflight (r.6, r.55, r.59), basis bijwerken (r.249-253), slice-PR "tegen main" (r.257) en de grootte (r.259). asp-facturen heeft `master` (stand: "basis `master`"): de preflight stopt dan met GEBLOKKEERD | `slice-build.js`; asp-facturen stand r.55 |
| 7 | `pr-lifecycle` r.8 zegt "main" = de basisbranch, maar r.29, r.38 en r.41 gebruiken `<main>` en `origin/main`, en r.3, r.16, r.21, r.59 noemen "main" in gewone tekst. `dev-loop-orchestration` r.30 eist "spec on `origin/main`"; r.35, r.52, r.53, r.58, r.73 noemen main; r.29 (ACT-39.1) is de stap met de fetch, r.34 (XS4, ACT-39.2) stelt de opdracht aan Atlas samen. `atlas.md` r.46 (beschermd): "lees spec en plan van origin/main (`git show`)" bij ACT-39.2. `regie` r.91, r.97 en `backlog-regie` r.47, r.92, r.93 gebruiken `origin/<basis>` zonder te zeggen hoe `<basis>` wordt bepaald; `regie` r.97, r.117 ("to main"), r.123 ("with main") en `backlog-regie` r.37 zeggen main | skills; `atlas.md` |
| 8 | `worktree-lifecycle` bepaalt de standaardbranch zelf: `refs/remotes/origin/HEAD`, anders een lokale `main` of `master`, anders weigeren (r.136-145). `maak-feature` heeft geen `--default` en gebruikt dit (r.773); alleen `maak-taak` (niet in de slice-loop) kent `--default` | `worktree-lifecycle.py` |
| 9 | De preflight van slice-build kiest de gates zelf: "lint, typecheck, test, build; **alleen scripts uit package.json op de basis**", plus "secrets=gitleaks …" "als gitleaks bestaat" (r.58), en geeft ze terug in het veld `gates` van het schema PRE (r.34). Hij leest de allowlist niet. Een secrets-gate wordt vervangen door de vaste constante `SECRET_GATE` = `secret_scan=gitleaks git --redact --no-banner .` (r.84-85); het commentaar op r.134 zegt ten onrechte dat die van de allowlist komt. Neo en de fixronde draaien "de snelle gates" zonder bron (r.111, r.173); het veld `gates_snel` in het schema BOUW (r.38) is een uitkomst van Neo en heet hetzelfde als de allowlist-sleutel | `slice-build.js` |
| 10 | De stack-skills (`stack-dotnet` r.29, `stack-nextjs` r.27) en CHG-216 regel 4 noemen `gates_snel` / `gates_volledig` in de allowlist. Volgens atlas-licht noemt CHG-219 ze niet; het mechanisme "AGT-08 geeft ze als `--gate` mee" hoorde bij het vervallen PRC-30; slice-build heeft geen argument voor gates. De regel bestaat dus alleen nog in tekst | stack-skills; `voorstel-chg-216.md` r.135-136; toets atlas-licht |
| 11 | gate-runner: npm en pnpm alleen als `npm test` of `npm run <script>` met het script uit de `package.json` in de root van de basis (controleert het zelf, `controleer_npm`); `dotnet` alleen met build, test of format en een `.sln`/`.slnx`/`.csproj`-pad; al het andere alleen via `exact`. Een commando buiten de allowlist: GEWEIGERD; geen gates: FOUT `geen_commandos` | `gate-runner.py` r.204-273, r.577-578 |
| 12 | asp-facturen heeft een `package.json` in de root. `test`, `lint`, `typecheck` en `build` draaien het prototype (`node`, `react`, `marketing`, `shared`); `app:typecheck`, `app:lint`, `app:test`, `app:build` (en `app:e2e`, `app:coverage`) draaien `app/` via `npm --prefix app`. `ci.yml` r.1-2: CI voor `api/` (.NET) en `app/` (Next.js); het prototype "wordt niet meer gecontroleerd". `api/Fv.slnx` en `app/package.json` bestaan | asp-facturen |
| 13 | `allowlist-asp-facturen.json` heeft alleen `exact` met `dotnet build api -warnaserror`, `dotnet test api`, `dotnet format api --verify-no-changes`; geen `gates_snel`, geen `secret_scan`, geen gitleaks. gitleaks staat op de machine (`~/.local/bin/gitleaks`) | allowlist; machine |
| 14 | **Gevolg voor asp-facturen (afgeleid uit de code, niet gedraaid):** de preflight kiest waarschijnlijk de root-scripts `test`, `lint`, `typecheck`, `build`; gate-runner accepteert die, maar ze controleren het prototype, niet `api/` en `app/` (verkeerde gates). Omdat gitleaks bestaat, voegt de preflight een secrets-gate toe; die wordt `SECRET_GATE`, staat niet in `exact` van asp-facturen, en gate-runner weigert hem ("programma niet op de allowlist"). De gate-proef geeft dan INFRA en de run stopt met GEBLOKKEERD vóór de bouw | afgeleid uit feit 9, 11-13 |
| 15 | Het sliceplan heeft per slice een kolom "epic"; Atlas vult hem en hij hoort bij het akkoord op het sliceplan | `architect-vertical-slices` r.21, r.28, r.31, r.41 |
| 16 | Het sliceplan van asp-facturen (v0.15, §2) heeft geen kolom epic. De proefsessie koos vijf epics (Fundament, Kern, Functies, Beheerportaal, Livegang); FC heeft 5 epics en 29 slice-taken | sliceplan; stand r.8; proef (alleen bericht) |
| 17 | `jira-taakstroom` kent alleen epics en slice-taken (r.15-19); Read geeft "all its slice tasks" zonder regel voor andere issues (r.27). FC-35 "CI bij PR's naar master" stond onder FC-1 en blokkeerde FC-6, "buiten het slice-model, op besluit van de gebruiker". FC-35 staat nu op Gereed (10205); FC-6 (F2) is niet meer geblokkeerd | skill; stand r.8 (na de update van 2026-12-23) |
| 18 | PR #100 (FC-35) is gemerged (merge 28dd07c4, commit 095b04ba). De `ci.yml` op de lokale master start de snelle CI bij elke niet-draft PR naar master (`opened`, `synchronize`, `reopened`, `ready_for_review`; r.4-6, r.19-26, r.55-59). atlas-licht zag origin/master (lokale volgref): `git log origin/master -2` = 28dd07c4 en 095b04ba; `ci.yml` daar is gelijk aan master (`pull_request` met `opened`, geen filter op branches, de approval-gate laat elke niet-draft PR door); `docs/slices/F2.md`, `api/Fv.slnx` en `app/package.json` staan erop. **Nog niet in GitHub gezien:** dat deze CI bij een echte slice-PR start en groen wordt; dat blijkt pas bij de eerste bouwrun. Slice-build wacht vóór de reviews op groene CI, behalve met `zonder_ci` (r.262, r.286) | stand r.8; `ci.yml`; nacontrole atlas-licht (origin/master); `slice-build.js` |
| 19 | De slice-id's van asp-facturen zijn F1, F2, 1, 2, …, 4a, 4b. De spec heet `docs/slices/F2.md`; de slice-taak heet `SL-F2 …` (FC-6). De eerste bouwrun is F2 | sliceplan §2; asp-facturen `docs/slices/`; stand r.8, r.16 |
| 20 | Slice-build geeft `${slice}` als sleutel aan gate-runner (`--key`, r.87) en review-poll (`--key`, r.210); dat was ook de enige controle op de vorm van `slice`. `pr-lifecycle` r.30-31 geeft `SL-n` als `--epic` en `--key` aan worktree-lifecycle, met de werkmap `.worktrees/SL-n-feature` (ook README r.11). Alle vier de werkmiddelen eisen een Jira-sleutel: volledige match op `[A-Z][A-Z0-9]+-[0-9]+` en hoogstens 32 tekens (gate-runner r.42 en r.592, worktree-lifecycle r.51 en `eis_jira` r.104-107, review-poll r.38, limiet-poort r.46). `F2`, `SL-F2` en `SL-4a` voldoen niet; `SL-1` en `FC-6` wel. Een bouwrun op F2 start dus niet, ook niet na de punten C en D | werkmiddelen; `pr-lifecycle` |

## 2. Voorstel

### A. Koppeltype Blocks (bevinding 1) [v159]
1. **Inspect** zoekt het koppeltype met de naam **Blocks** en legt naam en id vast in deel 1 van de projecttabel (`"koppeltype": {"naam": "Blocks", "id": "<id>"}`). Niet precies één treffer: stoppen en melden.
2. **Richting:** de voorganger *blocks* de opvolger; bij de opvolger staat "is blocked by" de voorganger.
3. **Create** legt de koppeling met de naam uit deel 1 (de tool neemt waarschijnlijk een naam, geen id; zoals ASM-320); het id dient alleen voor de controle bij het teruglezen. **Read** geeft per slice-taak de voorgangers via die koppeling, met hun status.
4. **Bestand:** `jira-taakstroom` r.16, r.25, r.26, r.27, en de projecttabel (r.48-53).
5. **Bij nee:** "wordt geblokkeerd door" blijft; de backlog-manager moet bij elke Create zelf uitzoeken welk type dat is.

### B. Statussen: vaste rol, naam van Jira, zoeken op id (bevinding 2) [v160, v161]
1. **Projecttabel, deel 2:** per rol de naam **zoals Jira hem toont** (nooit vertaald) en het id:
   ```json
   "status": {"To Do": {"naam": "Nog doen", "id": "10203"}, "In Progress": {"naam": "In uitvoering", "id": "10204"},
              "In Review": {"naam": "Wordt beoordeeld", "id": "10206"}, "Klaar voor merge": {"naam": "Klaar voor merge", "id": "10207"},
              "Done": {"naam": "Gereed", "id": "10205"}}
   ```
   De sleutel is de rol uit de skill (zo noemen de opdrachten van de hoofdsessie hem); de naam is die van Jira. Zoeken, filteren (Read) en wisselen (Status, Done) gaan altijd op id, de overgang via `to.id`. Dit wijkt af van de opdracht "de sleutels zijn de namen die Jira geeft": met Jira-namen als sleutel moet de backlog-manager bij elke opdracht een rol naar een naam vertalen (feit 4). De keuze staat in [v160].
2. **Rol koppelen (Inspect en Create):**
   - **To Do** blijft automatisch: de status van een net gemaakt issue (r.53), met naam en id uit dat issue.
   - Een andere rol koppelt de backlog-manager alleen zelf als een status precies de rolnaam heeft. Hij vult dan naam en id.
   - Geeft de opdracht per rol een id, dan neemt hij de naam van die status uit Jira (de statussen van het project, of de doelstatus van een overgang) en vult beide.
   - Een rol die zo niet te koppelen is, heet voortaan **"niet koppelbaar"** (was "missing status", r.25-26; `backlog-regie` r.68). Hij meldt hem met de statussen van het project (naam, id). De hoofdsessie legt de koppeling met een voorstel één keer per project aan de gebruiker voor ("welke status is In Review?") en geeft het antwoord als opdracht terug. Pas als geen status past, vraagt ze de gebruiker er een aan de workflow toe te voegen. Zo vraagt ze bij FC niet om "In Review" terwijl "Wordt beoordeeld" bestaat.
   - Voor FC is de koppeling bekend uit de proef: de hoofdsessie geeft de id's mee, zonder vraag.
3. **Status r.29, drie gevallen:** id bekend: overgang met `to.id`. Id leeg, naam bekend (het antwoord van de gebruiker noemde een status die nog niet via een overgang te zien was): de overgang waarvan de doelstatus precies die naam heeft, en het id invullen. Naam en id leeg: stoppen en melden. Dit vervangt "the status with that name" (rolnaam) uit CHG-225 (B-219, PRP-293).
4. **De projecttabel schrijven:** alleen ontbrekende waarden aanvullen; nooit een sleutel of naam hernoemen, vertalen of weghalen. Klopt een bestaande waarde niet met Jira: stoppen en melden. **Overgang voor een bestaand bestand in de oude vorm** (zoals FC, feit 2): de hoofdsessie zet het opzij als `.devloop/jira.json.oud` (blijft buiten git, want `.devloop/` is genegeerd) en laat Inspect een nieuw bestand schrijven, met de id's per rol uit het oude bestand in de opdracht. Het oude bestand gaat weg na een geslaagde eerste Status (§4 stap 10). Geen uitzondering op punt 4 voor de backlog-manager.
5. **Korte regel:** `<status>` in de markerregel is de naam uit deel 2.
6. **Bestand:** `jira-taakstroom` r.17, r.25, r.26, r.29, r.33, r.34, r.46-53; `backlog-regie` r.68. `backlog-manager.md` (beschermd) blijft ongewijzigd: r.28 staat al alleen `jira.json` toe.
7. **Bij nee:** zie [v160] en [v161].

### C. Basisbranch uit de repo (bevinding 3) [v162, v170]
1. **Eén term en één regel:** **basisbranch** (ook de term van `slice-spec`). Bepalen: `git symbolic-ref --short refs/remotes/origin/HEAD` zonder `origin/`; niet gezet: `git ls-remote --symref origin HEAD` (de regel `ref: refs/heads/<naam>`); beide leeg: stoppen en de gebruiker vragen. Zelfde volgorde als `worktree-lifecycle` (feit 8), met de vraag aan de remote in plaats van een gok op een lokale branch.
   - **Namen bij een slice** (vast in `pr-lifecycle` r.8 en `jira-taakstroom` r.16): de slice-id is die uit `args.slice`, zonder voorvoegsel (F2, 4a); de titel van de slice-taak is `SL-<slice-id> <titel>`; het specpad is `docs/slices/<slice-id>.md`; de branch is `slice/<slice-id>`; de werkmap is `.worktrees/<key>-feature` met `<key>` de Jira-sleutel van de slice-taak (§2 G). Het voorvoegsel `SL-` staat dus alleen in de titel in Jira. Voor F2: titel `SL-F2 …`, spec `docs/slices/F2.md`, branch `slice/F2`, werkmap `.worktrees/FC-6-feature`.
   - **devloop, `jira-taakstroom`:** r.16 "title `SL-n <titel>`; link to `docs/slices/SL-n.md`" wordt "title `SL-<slice-id> <titel>`; link to `docs/slices/<slice-id>.md`"; zo ook r.26 (zoeken op titel en het pad bij Create) en r.38 (link in de korte regel).
   - **devloop, overige plekken met `SL-n`:** `conformity-check` r.13 (specpad `docs/slices/<slice-id>.md`), `testplan-economy` r.21 (`test(<slice-id>)`, zoals slice-build het al doet), `status-report` r.24 (`SL-<slice-id> <titel>`). `pr-lifecycle` r.31 ook `--log-dir <H>/.devloop/<slice-id>-installatie`.
   - **devloop, `pr-lifecycle`:** r.8 definitie (basisbranch zoals hierboven; de namen bij een slice zoals hierboven). "main" wordt "basisbranch" of `origin/<basisbranch>` in r.3, r.16, r.21, r.29 (`--basis <basisbranch>`), r.35, r.38, r.41, r.59. `slice/SL-n` wordt `slice/<slice-id>` in r.8, r.21, r.24, r.29, r.35, r.53; `.worktrees/SL-n-feature`, `--epic SL-n` en `--key SL-n` worden `.worktrees/<key>-feature`, `--epic <key>` en `--key <key>` in r.8, r.30, r.31, r.48, r.53 (§2 G).
   - **devloop, `dev-loop-orchestration`:** r.29 (ACT-39.1): na de fetch de basisbranch bepalen volgens `pr-lifecycle` r.8; r.30 "spec on `origin/<basisbranch>`"; r.34 (XS4, ACT-39.2): de opdracht aan Atlas noemt de basisbranch; r.35: `slice/<slice-id>` en `.worktrees/<key>-feature`, en "main" wordt "basisbranch"; r.52, r.53, r.58, r.73: "main" wordt "basisbranch"; r.37: de args krijgen `basisbranch`.
   - **socrates:** `regie` r.91 (zelfde regel; vastleggen in de stand, sectie Doorloop); `<basis>` wordt `<basisbranch>` in `regie` r.91, r.97 en `backlog-regie` r.47, r.92, r.93; "main" wordt `origin/<basisbranch>` of de basisbranch in `regie` r.97, r.117, r.123 en `backlog-regie` r.37; `backlog-regie` r.28: de stand noemt de basisbranch.
   - **atlas (beschermd, [v170]):** `atlas.md` r.46 "origin/main" wordt "`origin/<basisbranch>` uit de opdracht van de hoofdsessie" (die opdracht noemt hem, `dev-loop-orchestration` r.34). Bij nee blijft `atlas.md` staan en faalt `git show origin/main:…` bij ACT-39.2 in een repo met master; de test in §5 punt 2 sluit `atlas.md` dan uit.
   - **worktree-lifecycle:** geen wijziging. `maak-feature` heeft geen `--default` en vindt master zelf (feit 8); `--default` bestaat alleen bij `maak-taak`, dat de slice-loop niet gebruikt.
2. **Slice-build:** nieuw verplicht argument `basisbranch`. Ontbreekt het, of past het niet op het patroon van `worktree-lifecycle` (`[A-Za-z0-9][A-Za-z0-9._/-]*`, hoogstens 100 tekens, geen `..`, niet eindigend op `/`, `.lock` of `.`): GEBLOKKEERD, stap preflight. Het patroon is nodig omdat de waarde uit `ls-remote` komt en in shellcommando's van de prompts staat. Geen standaardwaarde: `main` als standaard brengt de fout terug. Alle `origin/main` en "tegen main" worden `origin/${basisbranch}` en "tegen ${basisbranch}" (r.4, r.6, r.25, r.55, r.59, r.249-259). README r.5, r.9, r.13, r.19. Droogtest: `basisbranch` in de vaste args, een test voor "ontbreekt" en een voor een ongeldige waarde (bijv. `main;rm`).
3. **Slice-id controleren:** `slice` verliest met §2 G zijn enige vormcontrole (feit 20). Slice-build controleert `slice` daarom met het SLICE-patroon van `worktree-lifecycle` (`[A-Za-z0-9][A-Za-z0-9._-]{0,39}`, geen `..`); anders GEBLOKKEERD, stap preflight. Droogtest: `F2` en `4a` gaan door, `../x` en `a b` blokkeren.
4. `TERMS.md` (devloop): één rij **basisbranch** (de standaardbranch van origin; `basis` in slice-build is de sha).
5. **Bij nee op [v162]:** Carlo hernoemt `master` in asp-facturen (en in elke volgende repo met `master`) naar `main`; de skills en slice-build blijven.

### D. Gates uit de allowlist (bevinding 4) [v163, v164, v165]
**Wat het blokkeert** (feit 9-14, afgeleid uit de code, niet gedraaid): de preflight kiest zelf "alleen scripts uit package.json op de basis" en leest de allowlist niet. In asp-facturen zijn dat de root-scripts van het prototype: verkeerde gates. De stop komt waarschijnlijk van gitleaks: de vaste secrets-gate staat niet in `exact` van asp-facturen, gate-runner weigert hem, de gate-proef geeft INFRA en de run stopt (GEBLOKKEERD).
1. **Gates als argument** [v163]: de hoofdsessie leest de allowlist van het project en geeft twee lijsten mee aan slice-build: `args.gates` = `gates_volledig`, anders `gates_snel`, plus `secret_scan=<waarde van secret_scan>` als die sleutel bestaat; `args.gates_snel` = `gates_snel`, anders `args.gates` zonder de secrets-gate. Heeft de allowlist geen `gates_snel` en geen `gates_volledig`: geen run; de hoofdsessie legt de standaardset van de stack-skill als letterlijke regels aan de gebruiker voor en schrijft ze na zijn akkoord in de allowlist (CHG-216 regel 4). Zo staat elke gate letterlijk in de allowlist zoals Carlo hem goedkeurde.
   - **Slice-build:** preflight r.58: geen eigen keuze en geen eigen controle van de scripts meer (gate-runner controleert npm-scripts al tegen de basis, `controleer_npm`); alleen: `args.gates` ontbreekt of is leeg: GEBLOKKEERD, stap preflight. r.34: het veld `gates` vervalt uit het schema PRE. r.85 en r.87: de gates uit `args.gates`. r.111 en r.173: Neo en de fixronde draaien de gates uit `args.gates_snel`, met naam. r.38: het uitkomstveld `gates_snel` in BOUW heet voortaan `gates_uitslag` (geen botsing met de allowlist-sleutel); de nepuitkomsten in `test-slice-build.mjs` (r.13, r.16, r.50, r.166, r.169, r.188, r.191) mee. `dev-loop-orchestration` r.37: args `gates` en `gates_snel`. README r.9, r.57-58. Droogtest: de gates uit de args komen letterlijk in de gate-runner-opdracht; lege `gates`: GEBLOKKEERD.
   - **Alternatief (bij nee):** de Haiku-preflight leest de allowlist zelf. Minder werk aan de hoofdsessie, maar de keuze is weer een interpretatie door een model, en niet getest is of de padregels van de preflight `~/.config/devloop/` mogen lezen.
2. **Secrets-gate uit de allowlist** [v165]: de constante `SECRET_GATE` (r.84-85) en het commentaar r.134 vervallen; de secrets-gate komt uit `secret_scan` van de allowlist (punt 1). Geen `secret_scan`: geen secrets-gate, en de hoofdsessie meldt dat vóór de run. Bij nee blijft de constante; dan moet elke allowlist precies `gitleaks git --redact --no-banner .` in `exact` hebben.
3. **allowlist-asp-facturen.json** (configuratie, geen skill) [v164]; de hoofdsessie schrijft het pas na het akkoord van Carlo op deze letterlijke regels:
   ```json
   "gates_snel": ["build=dotnet build api -warnaserror", "format=dotnet format api --verify-no-changes", "suite=dotnet test api",
                  "app-typecheck=npm run app:typecheck", "app-lint=npm run app:lint", "app-test=npm run app:test", "app-build=npm run app:build"],
   "secret_scan": "gitleaks git --redact --no-banner .",
   ```
   en in `exact` erbij: `"gitleaks git --redact --no-banner ."` (gelijk aan `SECRET_GATE`; `exact` vergelijkt letterlijk).
   - `app/` hoort erbij: `ci.yml` noemt `api/` en `app/` als de nieuwe codebase, en F2 bouwt de pagina Inloggen en de schil in `app/`. gate-runner staat de root-scripts `app:*` toe als gewone `npm run` (feit 11, 12).
   - Niet erin: `app:e2e` (vraagt de containers van F2; de CI draait E2E bij het review-verzoek) en de root-scripts `test`, `lint`, `typecheck`, `build` (prototype). De CI doet meer (dekking, pakketaudit, contract, licenties); deze lijst is de kern van de snelle CI.
   - `dotnet test api` is één suite voor de hele solution; CHG-216 r.135 zegt "per testproject". Het is de bestaande `exact`-regel van Carlo; per testproject splitsen kan later.
4. **Bij nee op [v164]:** de allowlist van asp-facturen heeft geen gates; met punt 1 start de bouw dan niet tot Carlo een lijst goedkeurt.

**OPEN-271 deels beantwoord:** er is een `package.json` in de root (feit 12). Nog open: de letterlijke melding van de proefsessie bij deze blokkade.

### E. Epics in het sliceplan, door Atlas (bevinding 5) [v167, v168]
1. **Plek en wie:** de indeling staat in de kolom "epic" van het sliceplan; Atlas stelt hem voor en de gebruiker keurt hem goed met het sliceplan. Dat is al de regel (feit 15); er komt geen nieuwe plek.
2. **`backlog-regie` r.64-68** ("Na het akkoord op het sliceplan: Jira"): vóór Create controleert de hoofdsessie dat elke slice een epic heeft in het sliceplan. Ontbreekt de kolom of een epic: Atlas vult hem aan als wijziging van het goedgekeurde sliceplan (route planwijziging in `regie`, één vraag aan de gebruiker); Create wacht daarop. De hoofdsessie kiest nooit zelf epics.
3. **asp-facturen:** Atlas legt de bestaande indeling (de vijf epics in FC) als voorstel vast in het sliceplan, via de route planwijziging, en mag daarvan afwijken; Carlo keurt het met één vraag goed [v168].
4. **Bij nee op [v167]:** de hoofdsessie kiest de epics bij Create en legt ze los aan de gebruiker voor; het sliceplan noemt ze niet. **Bij nee op [v168]:** het sliceplan noemt geen epics; wijkt Atlas later af, dan verplaatst Carlo slice-taken in Jira zelf (de loop heeft daar geen opdracht voor).

### F. Losse taak naast de slice-taken (bevinding 6) [v169]
**Opties:**
- **A (advies): losse taak buiten de loop.** Een issue onder een epic waarvan de titel niet met `SL-` begint, is een losse taak. Dat past bij de namen in C.1: elke slice-taak heet `SL-<slice-id> …` (ook `SL-F2`, `SL-4a`), dus de regel kijkt alleen naar het voorvoegsel `SL-`, niet naar een getal. De loop maakt, verplaatst en wijzigt hem nooit; hij telt niet als slice-taak (ook niet in de melding "alle slice-taken van een epic opgepakt"); Read van een epic noemt hem apart met status en toegewezene. Blokkeert een losse taak een slice-taak (zoals FC-35 FC-6 blokkeerde), dan geldt XS1 ook voor hem: de slice start pas als de losse taak de rol Done heeft. Een mens maakt en doet hem buiten slice-build. Dit past bij het besluit in de stand ("buiten het slice-model, op besluit van de gebruiker"). Bestand: `jira-taakstroom` (Structuur: één rij; Read r.27: losse taken en losse voorgangers apart; Create: "never a losse taak"), `dev-loop-orchestration` r.30 (XS1: een losse voorganger moet Done zijn), `TERMS.md` één rij **losse taak**.
- **B: een eigen slice.** Een volgend los item gaat door Loop 1 en slice-build. Slice-build blokkeert zonder AC-id's, dus zo'n item krijgt eerst een eis met acceptatiecriterium. Zwaar voor bijvoorbeeld een CI-bestand.
- **C: niet in Jira.** Een los item gaat op de uitbreidingslijst; Carlo doet het met de hand, zonder koppeling met een slice-taak.

**FC-35 (mededeling, geen vraag meer):** FC-35 is gemerged en Gereed; FC-6 is vrij (feit 17, 18). Voor F2 is `zonder_ci` niet meer nodig. Of de nieuwe CI bij een echte slice-PR start en groen wordt, blijkt pas bij de eerste bouwrun (§4 stap 10).

**Bij nee op [v169]:** Carlo kiest B of C voor volgende losse items.

### G. Sleutel van de werkmiddelen bij een slice-id zonder getal (feit 19, 20) [v166]
De werkmiddelen eisen een Jira-sleutel; F2 (of `SL-F2`) is dat niet. Zonder oplossing start geen bouwrun op F2, 4a of 4b.
- **A (advies): de Jira-sleutel van de slice-taak** (FC-6 voor F2) als sleutel van de werkmiddelen: `--epic` en `--key` van worktree-lifecycle (`.worktrees/FC-6-feature`), `--key` van gate-runner en review-poll. Slice-id, specpad (`docs/slices/F2.md`) en branch (`slice/F2`) blijven. De hoofdsessie haalt de sleutel uit Read (die geeft hem al). Slice-build krijgt een verplicht argument `key`, gecontroleerd zoals de werkmiddelen het doen: volledige match op `[A-Z][A-Z0-9]+-[0-9]+` en hoogstens 32 tekens (GEBLOKKEERD in de preflight bij een fout, in plaats van een fout van een werkmiddel later in de run), en gebruikt het op r.87 en r.210. Bestanden: `slice-build.js`, README r.11 (de werkmap wordt `.worktrees/<key>-feature`), droogtest (geldig `FC-6`; ongeldig `F2`, `SL-F2` en een sleutel van 33 tekens die wel op het patroon past: 31 hoofdletters, `-` en `1`); `pr-lifecycle` r.8, r.30, r.31, r.48, r.53; `dev-loop-orchestration` r.35, r.37. Geen wijziging aan de werkmiddelen zelf.
- **B: het patroon in de vier werkmiddelen verruimen** tot een slice-id. Raakt gate-runner, worktree-lifecycle, review-poll en limiet-poort, elk met tests en review.
- **Bij nee:** Carlo kiest B, of hernoemt in het sliceplan de slices zonder getal (F1, F2, 4a, 4b).

### H. Wat bewust niet verandert
- De korte regel die de backlog-manager bij elke statuswissel zet (geen fout); de naam "Wordt beoordeeld" (Jira-vertaling); OPEN-255 (v1-endpoint).
- `backlog-manager.md` (beschermd), `worktree-lifecycle`, `gate-runner`, `review-poll`, `limiet-poort`.
- `TERMS.md` r.45 (noemt nog Tests; FND-331, B-218 vraag 145).
- `architect-vertical-slices` en de andere Atlas-skills: de regel voor epics staat er al.
- Het specpad `docs/slices/F2.md` van asp-facturen (de skill zegt `SL-n.md`; het project gaat voor, en slice-build leest `docs/slices/${slice}.md`).

## 3. Geraakte rijen (pas na akkoord)

| Plek | Wat | Vraag |
| --- | --- | --- |
| `agents/devloop/skills/jira-taakstroom/SKILL.md` r.15-19 | Structuur: Blocks met richting (A.2); rij losse taak met voorvoegsel `SL-` (F.A); r.16 titel `SL-<slice-id> <titel>` en link `docs/slices/<slice-id>.md` (C.1) | [v159], [v162], [v166], [v169] |
| idem r.25, r.26, r.38 | Inspect en Create: Blocks (A.1, A.3); rol koppelen, "niet koppelbaar" (B.2); Create maakt nooit een losse taak; r.26 en r.38 titel en specpad als r.16 (C.1) | [v159], [v160], [v161], [v169] |
| idem r.27 | Read: voorgangers via Blocks; losse taken en losse voorgangers apart | [v159], [v169] |
| idem r.29, r.33, r.34, r.53 | Status: drie gevallen (B.3); tabel alleen aanvullen (B.4); `<status>` = naam (B.5); To Do met naam en id (B.2) | [v160], [v161] |
| idem r.46-53 | projecttabel: `koppeltype`; `status` per rol met `naam` en `id` | [v159], [v160] |
| `agents/devloop/skills/pr-lifecycle/SKILL.md` r.3, r.8, r.16, r.21, r.29, r.35, r.38, r.41, r.59 | basisbranch; definitie van `SL-n` en `<key>` in r.8 (C.1) | [v162] |
| idem r.8, r.21, r.24, r.29, r.30, r.31, r.35, r.48, r.53 | branch `slice/<slice-id>`; werkmap `.worktrees/<key>-feature`, `--epic`/`--key <key>`; log-dir `<slice-id>-installatie` (C.1, G.A) | [v162], [v166] |
| `agents/devloop/skills/conformity-check/SKILL.md` r.13, `testplan-economy/SKILL.md` r.21, `status-report/SKILL.md` r.24 | `SL-n` wordt specpad, commitnaam of titel met de slice-id (C.1) | [v166] |
| `agents/devloop/skills/dev-loop-orchestration/SKILL.md` r.29, r.30, r.34, r.35, r.37, r.52, r.53, r.58, r.73 | basisbranch bepalen (r.29) en aan Atlas meegeven (r.34); args `basisbranch`, `key`, `gates`, `gates_snel`; XS1 met losse voorganger (C.1, D.1, F.A, G.A) | [v162], [v163], [v166], [v169] |
| `agents/devloop/TERMS.md` | rijen basisbranch en losse taak | [v162], [v169] |
| `agents/socrates/skills/regie/SKILL.md` r.91, r.97, r.117, r.123 | basisbranch bepalen en vastleggen; `<basisbranch>` in plaats van `<basis>` en main (C.1) | [v162] |
| `agents/socrates/skills/backlog-regie/SKILL.md` r.28, r.37, r.47, r.92, r.93 | stand noemt de basisbranch; `<basisbranch>` (C.1) | [v162] |
| idem r.64-68 | epic per slice vóór Create (E.2); "niet koppelbaar" met vraag aan de gebruiker (B.2) | [v161], [v167] |
| `agents/atlas/agents/atlas.md` r.46 (beschermd) | `origin/<basisbranch>` uit de opdracht (C.1) | [v170] |
| `agents/devloop/.claude-plugin/plugin.json`, `agents/socrates/.claude-plugin/plugin.json`, `agents/atlas/.claude-plugin/plugin.json` | devloop 0.6.1 → 0.6.2, socrates 0.4.1 → 0.4.2, atlas 0.4.0 → 0.4.1 (alleen met [v170]). Eén verhoging per commit (B-217 vraag 127); patchversies zoals bij CHG-225 (devloop 0.6.1, socrates 0.4.1). neo, trace en sentinel ongewijzigd | [v170], [v171] |
| `docs/dev-loop/werkmiddelen-staging/slice-build/slice-build.js` r.4, r.6, r.25, r.34, r.38, r.55, r.58, r.59, r.84-85, r.87, r.111, r.134, r.173, r.210, r.249-259 | basisbranch met patroon (C.2); `slice` met patroon (C.3); gates en secrets-gate uit de args, `gates` uit PRE weg, `gates_uitslag` (D.1, D.2); `key` met patroon (G.A) | [v162], [v163], [v165], [v166] |
| idem `README.md` r.5, r.9, r.11, r.13, r.19, r.57-58; `test-slice-build.mjs` (vaste args r.12; nepuitkomsten r.13, r.16, r.50, r.166, r.169, r.188, r.191; nieuwe tests); daarna `~/.claude/workflows/slice-build.js` | idem; het voorbeeld `slice:"SL-1"` (slice-build.js r.4, README r.9, droogtest r.12) wordt een slice-id (`"F2"` of `"1"`), met `key` erbij | idem |
| `~/.config/devloop/allowlist-asp-facturen.json` | `gates_snel`, `secret_scan`, gitleaks in `exact` (D.3) | [v164] |
| asp-facturen `.devloop/jira.json` | opzij als `jira.json.oud`; nieuw via Inspect (B.4) | [v160], [v171] |
| Sliceplan van asp-facturen | kolom epic (E.3), via de route planwijziging | [v168] |
| Dev-loop register 0.23 → 0.24 | meta; B-221; skillrijen `jira-taakstroom`, `pr-lifecycle`, `dev-loop-orchestration`, `regie`, `backlog-regie`; AGT-03 (bij [v170]); werkmiddel slice-build; ASM-324, ASM-325, ASM-326; OPEN-271; korte namen | — |
| `bevindingen.md`, `voorstellen.md`, `open-vragen.md`, `wijzigingen.md`, `doorvoerlijst.md` | FND-341..347, PRP-297..303, H159-H171, regel CHG-226, deel CHG-226 | — |
| Model 1.0 (`organisatie/`) | meenemen in de nog open kleine wijziging CHG-088 (CHG-225 stap 4): ASM-126 met status per rol (naam en id) en het koppeltype Blocks; G-02.15 epic per slice uit het sliceplan | [v171] |

## 4. Doorvoer, in volgorde (elke stap na een go van Carlo)

| Stap | Wat | Wie |
| --- | --- | --- |
| 1 | Register 0.24 en logboeken; één commit | Socrates; commit aanroeper |
| 2 | Commit devloop (0.6.2): `jira-taakstroom`, `pr-lifecycle`, `dev-loop-orchestration`, `conformity-check`, `testplan-economy`, `status-report`, `TERMS.md`, `plugin.json` | aanroeper; controle socrates-licht |
| 3 | Commit socrates (0.4.2): `regie`, `backlog-regie`, `plugin.json` | Socrates; commit aanroeper; controle socrates-licht |
| 4 | Commit atlas (0.4.1): `atlas.md` r.46, `plugin.json` (alleen met go [v170]) | aanroeper |
| 5 | Slice-build in staging: script, README, droogtest groen; commit | aanroeper |
| 6 | Plugins bijwerken in de installatie; slice-build naar `~/.claude/workflows/` | Carlo |
| 7 | Allowlist van asp-facturen aanvullen ([v164]) | hoofdsessie, met Carlo |
| 8 | FC: `jira.json` opzij als `jira.json.oud`; Inspect met de id's per rol uit het oude bestand; teruglezen | hoofdsessie, backlog-manager |
| 9 | Sliceplan van asp-facturen: epics via de route planwijziging ([v168]); model 1.0 CHG-088 met de punten uit §3 | Atlas, akkoord Carlo; Socrates |
| 10 | Eerste bouwrun op F2 (slice F2, key FC-6, basisbranch master), met CI (FC-35 is gemerged); daarna `jira.json.oud` weg | hoofdsessie, met Carlo |

## 5. Test en terugdraaien
1. YAML-frontmatter van elk gewijzigd `SKILL.md` en agentbestand, `json.load` op elk `plugin.json`, op de allowlist en op de projecttabel.
2. `grep -rn "wordt geblokkeerd door" agents/` en `grep -rn "origin/main" agents/ docs/dev-loop/werkmiddelen-staging/slice-build/`: geen treffer (bij nee op [v170]: behalve `agents/atlas/agents/atlas.md`). En `grep -nwP "main(?! session| worktree)" agents/devloop/skills/pr-lifecycle/SKILL.md agents/devloop/skills/dev-loop-orchestration/SKILL.md`: geen treffer. En `grep -nP "<basis>|main(?! session| worktree)" agents/socrates/skills/regie/SKILL.md agents/socrates/skills/backlog-regie/SKILL.md`: geen treffer (nu: `regie` r.91, r.97, r.117, r.123; `backlog-regie` r.37, r.47, r.92, r.93). En `grep -rn "SL-n" agents/devloop/skills/`: geen treffer.
3. `node test-slice-build.mjs` groen, met de nieuwe tests: `basisbranch`, `slice` en `key` ontbreken of zijn ongeldig, `gates` leeg, en de gates uit de args letterlijk in de gate-runner-opdracht.
4. `python3 -I ~/.config/devloop/bin/gate-runner.py valideer --worktree <asp-facturen> --basis <sha> --allowlist ~/.config/devloop/allowlist-asp-facturen.json` met de zeven gates uit `gates_snel` en de secrets-gate: uitslag OK.
5. Stap 8: de nieuwe projecttabel van FC heeft `koppeltype` en vijf rollen met naam en id; de id's zijn gelijk aan die in `jira.json.oud`.
6. **Geslaagd:** de eerste bouwrun op F2 komt voorbij preflight en gate-proef, en de CI start bij het openen van de slice-PR. **Bij falen:** `git revert` van stap 5, 4, 3 en 2 (in die volgorde); de oude slice-build terugzetten uit git; `jira.json.oud` terugzetten.

## 6. Risico's

| Risico | Gevolg | Maatregel |
| --- | --- | --- |
| Jira toont statusnamen in de taal van het account (ASM-324) | een tweede developer ziet andere namen bij dezelfde id's | de projecttabel is per developer; zoeken gaat op id |
| De gebruiker beantwoordt de rolkoppeling niet | Status kan die wissel niet doen | de doorloop wacht; de melding bij openen noemt het |
| `origin/HEAD` niet gezet en geen netwerk (ASM-325) | basisbranch onbekend | stoppen en de gebruiker vragen |
| De app-gates falen in een verse werkmap (bijv. geen `node_modules` in `app/`) | gate-proef rood | vermoedelijk gedekt: `installeer` loopt de mappen door op lockfiles en `.csproj` (`worktree-lifecycle.py` r.1206-1233), dus `app/package-lock.json` wordt waarschijnlijk meegenomen; niet gedraaid. Een rode gate-proef stopt vóór de dure stappen |
| De nieuwe CI van FC-35 start of slaagt niet bij een echte slice-PR (nog niet in GitHub gezien) | slice-build stopt in stap ci | blijkt bij stap 10; dan eerst `ci.yml` herstellen, of met Carlo kiezen voor `zonder_ci` |
| Slice-build wordt gewijzigd zonder echte run | een promptfout blijkt pas in de eerste run | droogtest en stap 10 als proef |

## 7. Aannames, open vragen, bevindingen, voorstellen

| ID | Soort | Tekst | Stand |
| --- | --- | --- | --- |
| ASM-324 | aanname | Jira geeft statusnamen in de taal van het account ("Wordt beoordeeld" is de vertaling van "In Review"); dezelfde status kan per developer anders heten. Niet nagegaan | te bevestigen bij een tweede developer |
| ASM-325 | aanname | In een clone is `refs/remotes/origin/HEAD` gezet; anders geeft `git ls-remote --symref origin HEAD` de basisbranch. Een momentopname per lokale clone | te bevestigen bij stap 10 |
| ASM-326 | aanname | `gates_snel` / `gates_volledig` in de allowlist is na CHG-219 nog de bedoelde plek voor de gates | beantwoord door atlas-licht (2026-12-23): CHG-219 noemt ze niet; het mechanisme hoorde bij het vervallen PRC-30; slice-build heeft geen argument voor gates. De regel komt terug via [v163] |
| OPEN-271 | open | Wat de proefsessie bij "alleen scripts uit package.json" letterlijk meldde, en of asp-facturen een `package.json` heeft | deels beantwoord: `package.json` in de root (feit 12). Open: de letterlijke melding (hoofdsessie) |
| FND-341 | bevinding | Koppeltype heet in de skill "wordt geblokkeerd door", in Jira Blocks | feit 1 |
| FND-342 | bevinding | Statussleutels: rolnamen en Jira-namen door elkaar; de backlog-manager overschreef de projecttabel; koppelen en een leeg id vullen op rolnaam faalt in een Nederlands project | feit 2-5 |
| FND-343 | bevinding | Slice-build, devloop-skills, `atlas.md` en de Loop 1-skills gebruiken letterlijk `main` | feit 6-8 |
| FND-344 | bevinding | De preflight van slice-build negeert de allowlist: in asp-facturen kiest hij de prototype-scripts (verkeerde gates), en de vaste gitleaks-gate staat niet in `exact`, zodat de gate-proef stopt (afgeleid, niet gedraaid) | feit 9-14 |
| FND-345 | bevinding | Sliceplan van asp-facturen zonder epics; de hoofdsessie koos ze | feit 15, 16 |
| FND-346 | bevinding | Geen regel voor een los werkitem naast de slice-taken (FC-35, inmiddels Gereed) | feit 17, 18 |
| FND-347 | bevinding | Slice-id's zonder getal (F2, 4a) passen niet op het sleutelpatroon van de werkmiddelen: een bouwrun op F2 start niet | feit 19, 20 |
| PRP-297 | voorstel | Koppeltype Blocks met naam en id in deel 1 (§2 A) | aangenomen (B-221 vraag 159) |
| PRP-298 | voorstel | Status per rol met Jira-naam en id; zoeken op id; "niet koppelbaar" met vraag; tabel alleen aanvullen; oude tabel opzij (§2 B) | aangenomen (B-221 vraag 160, 161) |
| PRP-299 | voorstel | Basisbranch uit `origin/HEAD`, anders `ls-remote`, anders vragen; mee in de opdracht aan Atlas; args `basisbranch` en `slice` met patroon in slice-build; `atlas.md` (§2 C) | aangenomen (B-221 vraag 162, 170) |
| PRP-300 | voorstel | Gates en secrets-gate uit de allowlist als argument; allowlist van asp-facturen met .NET- en app-gates (§2 D) | aangenomen (B-221 vraag 163, 164, 165) |
| PRP-301 | voorstel | Epic per slice in het sliceplan controleren vóór Create; epics van asp-facturen via planwijziging (§2 E) | aangenomen (B-221 vraag 167, 168) |
| PRP-302 | voorstel | Losse taak buiten de loop, ook als voorganger (§2 F) | aangenomen (B-221 vraag 169) |
| PRP-303 | voorstel | Jira-sleutel van de slice-taak als sleutel van de werkmiddelen; arg `key` met patroon en lengte (§2 G) | aangenomen (B-221 vraag 166) |

## 8. Vragen aan Carlo
Samen het akkoord op dit voorstel; vraag 170 is de go op één beschermd agentbestand. 13 vragen. Verdeling: ronde 1: 159, 160, 161, 162; ronde 2: 163, 164, 165, 166; ronde 3: 167, 168, 169, 170; ronde 4: 171.

**Beantwoord 2026-12-23 (B-221), via de vragendialoog, letterlijk:**

| Vraag | Antwoord |
| --- | --- |
| 159 | Ja (Recommended) |
| 160 | Ja (Recommended) |
| 161 | Ja (Recommended) |
| 162 | Ja (Recommended) |
| 163 | Ja (Recommended) |
| 164 | Ja (Recommended) |
| 165 | Ja (Recommended) |
| 166 | Ja (Recommended) |
| 167 | Ja (Recommended) |
| 168 | Ja (Recommended) |
| 169 | Ja (Recommended) |
| 170 | Ja, go (Recommended) |
| 171 | Ja (Recommended) |

Alle antwoorden volgens het advies; geen nacontrole nodig. Register, logboeken, skills, agents, plugins en werkmiddelen veranderen pas per stap van §4, elk na een aparte go van Carlo.

**Mededeling (geen vraag):** FC-35 is gemerged en Gereed, dus F2 is in Jira vrij en de eerste bouwrun hoeft niet zonder CI-controle. Of de nieuwe CI bij een echte slice-PR goed start, zie je pas bij die eerste bouwrun.

159. Het gaat om de koppeling tussen slice-taken in Jira: de skill gebruikt voortaan het Jira-type Blocks (de voorganger blokkeert de opvolger), legt naam en nummer per project vast en stopt als het project dat type niet heeft. Advies: ja; zo heet het type echt (FC: nummer 10000). Bij nee blijft "wordt geblokkeerd door" staan en zoekt de backlog-manager elke keer zelf welk type bedoeld is.
160. Het gaat om de statussen in het Jira-bestand op je machine: per vaste stap van de loop (To Do, In Progress, In Review, Klaar voor merge, Done) staan de naam zoals Jira hem toont (bij FC Nog doen, In uitvoering, Wordt beoordeeld, Klaar voor merge, Gereed) en het nummer; de backlog-manager zoekt en wisselt alleen op nummer, vertaalt nooit en hernoemt of wist geen bestaande regel. Advies: ja; dan hoeft hij nooit te vertalen en overschrijft hij je bestand niet meer. Bij nee worden de Jira-namen zelf de sleutels (zoals jouw herstel bij FC) en moet hij bij elke opdracht uitzoeken welke status bij welke stap hoort; dat risico meldde de proef.
161. Het gaat om een project waarin de statussen anders heten dan de stappen van de loop: de backlog-manager koppelt alleen de beginstatus en een status met precies dezelfde naam zelf; voor de rest vraagt de hoofdsessie het jou één keer per project, met een voorstel, en pas als niets past vraagt ze je een status toe te voegen (bij FC is alles al bekend uit de proef). Advies: ja; raden kan de verkeerde status kiezen. Bij nee koppelt de backlog-manager zelf op de Jira-vertaling, met kans op een fout die pas bij de eerste bouwrun blijkt.
162. Het gaat om main of master: de loop leest de hoofdbranch voortaan uit de repo zelf (de standaardbranch op GitHub) en geeft die naam aan het bouwscript en aan Atlas, en het bouwscript controleert hem, in plaats van overal "main". Advies: ja; asp-facturen heeft master en het bouwscript stopt nu bij de eerste controle. Bij nee hernoem je master naar main in asp-facturen en in elke volgende repo met master.
163. Het gaat om de controles (build, tests, format) in het bouwscript: de hoofdsessie leest ze uit het toestemmingsbestand van het project op je machine en geeft ze letterlijk mee, en zonder lijst daar start er geen bouw tot jij een lijst goedkeurt. Advies: ja; dan draait precies wat jij goedkeurde, en voor asp-facturen kiest het script nu de controles van het oude prototype. Bij nee leest de eerste controlestap van het bouwscript (een klein model) het bestand zelf, met kans op een verkeerde keuze; of hij dat bestand mag lezen is niet getest.
164. Het gaat om het toestemmingsbestand van asp-facturen: er komt een vaste lijst in met de .NET-controles op api (build, format, tests), de vier controles van app (typecheck, lint, tests, build via de root-scripts app:…) en de geheimenscan met gitleaks; de letterlijke regels staan in het voorstel, §2 D.3. Advies: ja; dat is de kern van de snelle CI voor de nieuwe code. Bij nee start de bouw van asp-facturen niet tot je een andere lijst goedkeurt.
165. Het gaat om de geheimenscan in het bouwscript: die komt voortaan uit hetzelfde toestemmingsbestand in plaats van een vaste regel in het script. Advies: ja; één plek voor alle controles. Bij nee blijft de vaste regel, en moet elk toestemmingsbestand precies die regel bevatten, anders stopt de bouw.
166. Het gaat om F2 en de andere slices zonder getal (4a, 4b): de werkmiddelen eisen een Jira-sleutel, dus het bouwscript en de werkmap gebruiken voortaan de sleutel van de slice-taak (FC-6 voor F2), terwijl spec en branch F2 blijven heten. Advies: ja; zonder dit start de bouw van F2 niet, en de werkmiddelen hoeven niet te veranderen. Bij nee worden vier werkmiddelen aangepast (met tests en review), of hernoem je de slices zonder getal in het sliceplan.
167. Het gaat om de indeling in epics: die staat in het sliceplan, Atlas stelt hem voor en jij keurt hem goed met het sliceplan; de hoofdsessie kiest nooit zelf epics en laat Atlas ze aanvullen als ze ontbreken. Advies: ja; dat is al de regel voor nieuwe sliceplannen. Bij nee kiest de hoofdsessie de epics bij het aanmaken in Jira en vraagt ze jou los.
168. Het gaat om de epics van asp-facturen: Atlas legt de vijf epics die nu in Jira staan (Fundament, Kern, Functies, Beheerportaal, Livegang) als voorstel vast in het sliceplan, mag daarvan afwijken, en jij keurt het met één vraag goed. Advies: ja. Bij nee noemt het sliceplan geen epics; wijkt Atlas later af, dan verplaats je slice-taken in Jira zelf.
169. Het gaat om losse werkitems naast de slice-taken, zoals FC-35 was: ze mogen onder een epic in Jira staan, de loop maakt en wijzigt ze niet en telt ze niet als slice-taak, maar blokkeert er een een slice, dan start die slice pas als het werkitem in Jira gereed is; jij of een developer doet ze buiten de loop. Advies: ja; dat is hoe je FC-35 al deed. Bij nee kies je voor volgende items: een eigen slice (met een eis en spec, zwaarder), of je uitbreidingslijst buiten Jira.
170. Het gaat om het beschermde bestand van Atlas: daar staat "lees de spec van origin/main", en dat wordt de hoofdbranch uit de opdracht van de hoofdsessie (atlas 0.4.1). Advies: ja; anders faalt die stap in een repo met master. Bij nee blijft het bestand staan en kan Atlas in asp-facturen bij de start van een bouwrun de spec niet lezen.
171. Het gaat om de doorvoer: per plugin één vastlegging (devloop 0.6.2, socrates 0.4.2, atlas 0.4.1), het bouwscript apart met zijn droogtest en daarna door jou geïnstalleerd, dan het oude Jira-bestand van FC opzij en één controle die het opnieuw schrijft met de nummers uit de proef; model 1.0 neemt dit mee in de nog open kleine wijziging over Jira-typen en statussen. Advies: ja. Bij nee zeg je welke volgorde.

## 9. Gereserveerde ID's
CHG-226; B-221 (besluit op vraag 159-171); ASM-324..326; OPEN-271; FND-341..347; PRP-297..303; vragen 159-171. Daarna vrij: B-222, ASM-327, OPEN-272, FND-348, PRP-304, vraag 172. Model 1.0: geen nieuwe CHG (CHG-088 is nog open).

## 10. Niet gecontroleerd
- De letterlijke melding van de proefsessie bij "alleen scripts uit package.json" (OPEN-271). Feit 14 is afgeleid uit de code, niet gedraaid.
- Of de Jira-API statusnamen per account vertaalt (ASM-324).
- Of `origin/HEAD` in de clone van asp-facturen gezet is (ASM-325).
- Of de padregels van de preflight `~/.config/devloop/` mogen lezen (alleen relevant bij nee op [v163]).
- Of de nieuwe CI bij een echte slice-PR start en groen wordt (blijkt bij §4 stap 10). origin/master is door atlas-licht gezien via de lokale volgref, niet in GitHub zelf.
- Of `installeer` in een slice-werkmap ook `app/` installeert: vermoedelijk gedekt (lockfiles, `worktree-lifecycle.py` r.1206-1233), niet gedraaid.
- Of een wijziging van slice-build een review door Sentinel vraagt, zoals eerder bij gate-runner.
- `bpmn-modelcontrole` is niet gedraaid.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-23 | Opgesteld na de opdracht van Carlo (zes bevindingen van de proef Loop 1 op asp-facturen) | Socrates (AGT-02) |
| 0.2 | 2026-12-23 | Controle atlas-licht verwerkt (8 moet, 9 kan). Moet: feit 12-14, §2 D en FND-344 herschreven (root-`package.json`, verkeerde gates, stop door gitleaks; OPEN-271 deels beantwoord); D.3 met app-gates en de letterlijke gitleaks-regel; D.1 en D.2 met alle plekken in slice-build (r.38, r.84-85, r.111, r.134, r.173) en de keuze voor de secrets-gate (vraag 165 nieuw); vraag 163 met de keuze tussen hoofdsessie en preflight, ASM-326 beantwoord; B.4 met de overgang van het oude bestand (opzij zetten, Inspect opnieuw); `atlas.md` r.46 in C.1 met go-vraag en atlas 0.4.1; patroon voor `basisbranch` in slice-build met test; losse taak met voorvoegsel `SL-`, feit 19-20, FND-347, PRP-303, §2 G en vraag 166 voor de sleutel van de werkmiddelen. Kan: B.2 en B.3 (To Do automatisch, naam uit Jira bij een id uit de opdracht, "niet koppelbaar"); herleidbaarheid in "Rust op"; één term basisbranch, `regie` r.117 en r.123, `--default` gemotiveerd; ASM-325 als momentopname; feit 18 en de vraag over CI bij het openen van de PR; E.3 "mag afwijken"; A.3 naam voor de tool, id voor de controle; precedent CHG-225 bij de versies; D.3 `dotnet test api` als bestaande regel van Carlo. Vragen 159-172 in vier rondes | Socrates (AGT-02) |
| 0.3 | 2026-12-23 | Nacontrole atlas-licht verwerkt (2 moet, 8 kan). N1: feit 17 en 18 bijgewerkt (PR #100 gemerged, FC-35 Gereed, FC-6 vrij, `ci.yml` met CI bij opened op de lokale master; wat nog niet in GitHub is gezien gemarkeerd); vraag over FC-35 en `zonder_ci` vervallen en omgezet in een mededeling in §2 F en §8; risicorij, §4 stap 10, §5.6 en §10 bijgewerkt; vragen hernummerd naar 159-171 (13 vragen; rondes 4, 4, 4, 1): de go op `atlas.md` is nu vraag 170, de doorvoer vraag 171. N2: `dev-loop-orchestration` r.29 (basisbranch bepalen) en r.34 (opdracht aan Atlas noemt hem) in C.1 en §3. K1: slice-build r.34 (`gates` uit PRE), README r.11 en de nepuitkomsten in de droogtest in §3. K2: `slice` met het SLICE-patroon gecontroleerd, met test (C.3). K3: sleutelpatroon met volledige match en hoogstens 32 tekens (G.A). K4: `SL-n` = slice-id uit `args.slice` in `pr-lifecycle` r.8. K5: "main" in gewone tekst (`pr-lifecycle` r.3, r.16, r.21, r.59; `dev-loop-orchestration` r.52, r.53, r.73) wordt basisbranch; grep in §5.2 uitgebreid. K6: vraag 164 "de kern van de snelle CI". K7: geen eigen controle van npm-scripts in de preflight. K8: risico app-gates "vermoedelijk gedekt, niet gedraaid" | Socrates (AGT-02) |
| 0.4 | 2026-12-23 | Beperkte nacontrole atlas-licht verwerkt (1 moet, 4 kan). Moet: namen bij een slice vastgelegd in de legenda en C.1 (titel `SL-<slice-id>`, specpad `docs/slices/<slice-id>.md`, branch `slice/<slice-id>`, werkmap `.worktrees/<key>-feature`); `jira-taakstroom` r.16, r.26, r.38, `pr-lifecycle` r.8, r.21, r.24, r.29-31, r.35, r.48, r.53 en `dev-loop-orchestration` r.35 in C.1 en §3; daarbij ook `conformity-check` r.13, `testplan-economy` r.21 en `status-report` r.24 (zelfde `SL-n`) in C.1, §3 en §4 stap 2; losse-taakregel in §2 F consistent gemaakt. Kan: feit 18, "Rust op" en §10 (origin/master gezien door atlas-licht); testsleutel van 33 tekens op het patroon (G.A); grep in §5.2 op `<basis>` en main in `regie` en `backlog-regie`, en op `SL-n` in de devloop-skills; voorbeeld `slice:"SL-1"` wordt een slice-id (§3). Geen nieuwe keuze; vragen ongewijzigd | Socrates (AGT-02) |
| 1.0 | 2026-12-23 | Goedgekeurd door Carlo (B-221): vraag 159-171 alle ja volgens het advies, letterlijk vastgelegd in §8; vraag 170 is de go op `atlas.md` r.46, vraag 171 het akkoord op de doorvoervolgorde. Geen nacontrole nodig. PRP-297..303 aangenomen (§7). Register, logboeken, skills, agents, plugins en werkmiddelen nog niet gewijzigd: elke stap van §4 na een aparte go | Socrates (AGT-02) |
