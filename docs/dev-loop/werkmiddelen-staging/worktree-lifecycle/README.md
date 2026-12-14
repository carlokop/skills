# worktree-lifecycle (B8)

**Status: CONCEPT, niet geactiveerd, niet geinstalleerd.** Bron: 02-agents.md par. 3.1 (opruimen en archiveren, `.devloop/` buiten versiebeheer), 04 par. 5, register `werkmiddelen`.

Python 3, alleen standaardbibliotheek, `python3 -I worktree-lifecycle.py <opdracht> ...`. Git via subprocess, altijd met `--no-optional-locks -c core.fsmonitor=false -c core.hooksPath=/dev/null` (ook `worktree add` draait dus geen `post-checkout`-hook van de bouwer). `maak` en `opruim` weigeren (exit 1, `sleutels`) bij riskante repo-config (`filter.*`, `core.fsmonitor`, `core.sshCommand`, `credential.*`, `protocol.*`, `include.path`, `remote.*.url` met `::`, ...), omdat een filter bij een checkout of `git status` code laat draaien en de `-c`-overschrijvingen dat niet dekken. Geen netwerk. **Het script installeert nooit iets en schrijft nooit `.gitignore` of `info/exclude`.**

**Uitvoer:** JSON op stdout. **Exitcode:** 0 = OK, 1 = geweigerd, 2 = invoerfout.

| Opdracht | Invoer | Uitvoer en gedrag |
|---|---|---|
| `maak --repo M --branch B --pad W [--default main]` | hoofdcheckout, nieuwe featurebranch, pad | `git worktree add -b B W <default>`; vertrekt dus vanaf de default branch. De aanroeper bepaalt de branchnaam en `--default`; een project kan eisen stellen aan de naam (pilot asp-facturen, 1.14: basis `--default slice_1`, naam `task/<cijfers>-<slug>` volgens de push-hook van het project, besloten: `task/1001-api-solution-modules` voor F1-001). Geeft `basis` (sha) terug voor `state.json`. Weigert: bestaand pad, bestaande branch, branch = default, ongeldige naam. Default branch: `origin/HEAD`, anders `main`, anders `master` |
| `ignore-voorstel --repo M` | hoofdcheckout | `al_genegeerd` (via `git check-ignore`) of twee voorstellen: regel `.devloop/` in `.gitignore` (een commit, keuze van Carlo of aanroeper) of in `info/exclude` (geen commit). `toegepast: false`: het script past niets toe |
| `opruim --repo M --pad W [--archief DIR] [--branch-verwijderen]` | worktree | Weigert als `git status --porcelain --ignored -uall` iets toont behalve `.devloop/` (nooit dirty). Kopieert met `--archief` de map `.devloop/` naar `DIR/<branch met _ voor tekens>/` (weigert als die al bestaat: geen overschrijven). **`--archief` is verplicht zodra `.devloop/` in de worktree bestaat** (`git worktree remove` wist `.devloop/` en dus de rapporten mee); zonder `.devloop/` is het niet nodig. Is `.devloop` zelf een symlink, of valt het (via realpath) buiten de worktree, dan wordt er niets gearchiveerd en niets verwijderd (GEWEIGERD). Symlinks binnen `.devloop/` blijven symlinks in het archief (de inhoud van het doel wordt niet gekopieerd; de link zelf kan later wel gevaarlijk zijn). Het archief wordt weer verwijderd als `git worktree remove` weigert. Dan `git worktree remove` **zonder** `--force`. `--branch-verwijderen` gebruikt `git branch -d` (alleen als gemerged; anders blijft de branch en staat de reden in de uitvoer) |
| `installeer-voorstel --pad W` | worktree | Alleen een **lijst commando's** (`uitgevoerd: false`): `npm ci --ignore-scripts` bij `package-lock.json`, `pnpm install --frozen-lockfile --ignore-scripts`, `yarn install --frozen-lockfile --ignore-scripts`, `dotnet restore --locked-mode` bij `packages.lock.json`. Zonder lockfile geen voorstel (niet vastgezet). `dotnet restore` kent geen `--ignore-scripts`: MSBuild-targets kunnen code draaien (staat in `notities`). Uitvoeren doet de hoofdsessie na toestemming (keuze C5) |

Niet gebouwd (staat in register wel bij dit werkmiddel): poort, testdatabase en `.env` per feature.

**Aanname uit 02 par. 3.1, nu getest:** een genegeerde `.devloop/` (via `info/exclude`) blokkeert `git worktree remove` niet (test `test_opruim_schoon_met_archief_en_genegeerde_devloop`, git op deze machine). Voor `.gitignore` is dat niet apart getest (zelfde mechanisme).

**Plek van de worktrees (V22/A4, 1.7):** het script bindt aan geen plek (`--pad`). Aanbevolen plek: `<repo>-worktrees/<feature>/` naast de repo-map, buiten de repo-map en buiten `.claude/` (voorbeeld, pilot asp-facturen: `/home/carlo/Development/docker/asp-facturen-worktrees/<feature>/`, door Carlo bevestigd). Niet met een worktree op die plek getest in Claude Code.

**Testen:** `cd worktree-lifecycle && python3 -I test_worktree_lifecycle.py`.

**Niet bewezen:** werking met `EnterWorktree`/subagents in de worktree; een remote met `origin/HEAD`; submodules; worktree op een ander bestandssysteem.

## Herstel na Sentinel-review

Zie `../HERSTEL-NA-REVIEW.md` (per bevinding: opgelost, deels of niet; test; wat niet gedekt blijft). Kern voor dit werkmiddel staat hierboven in de beschrijving.
