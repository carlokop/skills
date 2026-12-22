# Tekstvoorstel voor `AGENTS.md` van asp-facturen (V14, V18, V15, V22)

**Status:** voorstel, versie 1.17 (aangevuld met wijziging 5 t/m 7 uit het V21-onderzoek en de besluiten A7 t/m A10), 2026-12-10. **Niet doorgevoerd.** Dit bestand is een document in deze map; `AGENTS.md` en alles anders in `/home/carlo/Development/docker/asp-facturen` is niet aangeraakt (alleen gelezen: `AGENTS.md` voor de bestaande opbouw; `docs/archive/` is niet gelezen). Carlo voert de tekst zelf door (besluit V14). Tot dat gebeurd is gaat de projectregel voor: Carlo verhuist de taakbestanden zelf (besluit bij A2).

**Waar het vandaan komt:** V14 (de beperking "alleen documenten" mag weg), V18 (de hoofdsessie verplaatst taakbestanden), V15 (pakketten) en V22/A4 (plek van de worktrees); [09 §10](09-pilot-en-bediening.md#10-pilot-asp-facturen) en [09 §3](09-pilot-en-bediening.md#3-wat-nodig-is-voordat-de-pilot-kan-starten). De regelnummers hieronder verwijzen naar `AGENTS.md` zoals het op 2026-12-10 was.

## Wijziging 1: "Lopende opdracht" (r.23 tot 25) vervangen (V14)

**Nu:**
> De lopende opdracht levert alleen documenten op, geen productiecode. De goedkeuringsmomenten uit de opdracht gelden: na elk moment stoppen en wachten op expliciete goedkeuring.

**Voorstel:**
> Het voorwerk (analyse en ontwerp) leverde alleen documenten op. Sinds slice 1 mag er productiecode worden gebouwd, volgens "Voor de bouw" hieronder en alleen voor taken uit `docs/backlog/todo/` die de keten goedgekeurd heeft (`docs/stand-van-de-keten.md`). De goedkeuringsmomenten uit de opdracht blijven gelden: na elk moment stoppen en wachten op expliciete goedkeuring.

*Toelichting:* de tweede zin van het origineel blijft; alleen de beperking tot documenten gaat weg. Het blijft aan Carlo of "sinds slice 1" de juiste afbakening is.

## Wijziging 2: werkregel over het verplaatsen van taken (r.58) (V18)

**Nu:**
> Een taak verhuist van `docs/backlog/todo/` naar `in-progress/` en `done/` alleen door de gebruiker of zijn bouwsessie.

**Voorstel:**
> Een taak verhuist van `docs/backlog/todo/` naar `in-progress/` en `done/` alleen door de gebruiker, zijn bouwsessie of de bouwer van de dev-loop (Neo of zijn varianten, met `git mv` als onderdeel van de commit van de taak). De hoofdsessie van de dev-loop verplaatst zelf niets. De bouwer verplaatst een taak naar `in-progress` pas in de eerste commit van de taak, nadat de gebruiker de acceptatiecriteria en de pakketlijst van die taak heeft goedgekeurd, en naar `done` pas in de afrondende commit, nadat de gebruiker de taak heeft goedgekeurd en vóór de PR op ready gaat.

*Toelichting:* dit is het besluit bij V18 (besluit 32) en A13 (besloten door Carlo, 2026-12-10) in de taal van het project: de verplaatsing reist mee in de PR en de hoofdcheckout blijft schoon. De allowlist van het project staat `git mv docs/backlog/*` al toe; of onze padhook het voor Neo in de worktree doorlaat is nog niet live getest (BOUWPLAN B3b en B10). Zonder deze aanpassing blijft de projectregel gelden en verhuist Carlo.

## Wijziging 3: pakketten (r.37, laatste zin) (V15)

**Nu:**
> Nieuwe pakketten voegt de gebruiker toe tijdens de bouw (`.claude/settings.json` weigert `dotnet add package` en dergelijke aan agents; regel 4 geldt voor analyse en ontwerp).

**Voorstel:**
> Nieuwe pakketten voegt de gebruiker toe tijdens de bouw, of ze staan op de lijst die de gebruiker bij de taakbrief heeft goedgekeurd. In dat tweede geval zet de bouwer precies die pakketten met die versies als `PackageReference` in het projectbestand (niet met `dotnet add package`; `.claude/settings.json` weigert dat aan agents) en installeert de hoofdsessie ze met toestemming van de gebruiker: de eerste herstelactie maakt de NuGet-lockfile, daarna wordt met `--locked-mode` hersteld. Een pakket buiten de goedgekeurde lijst is een planwijziging voor de gebruiker. Regel 4 geldt voor analyse en ontwerp.

*Toelichting:* dit legt vast wat A1 beslist (de hoofdsessie levert de lijst, de planner neemt over, Neo maakt de projecten, de hoofdsessie draait de eerste restore). Of `.claude/settings.json` een `Write` van een bouwer op een `.csproj` toestaat, is niet gecontroleerd.

## Wijziging 4: werkplek van de loop (r.19) (A4)

**Nu:**
> Werk alleen in de eigen worktree (WT1). Andere worktrees niet lezen en niet wijzigen; dat geldt expliciet voor `WT2` en `WT3` (`/home/carlo/Development/docker/asp-facturen/WT2` en `/WT3`). `.claude/settings.json` weigert dat ook.

**Voorstel (aanvulling, de bestaande zin blijft):**
> De bouwagents van de dev-loop werken in een eigen worktree per feature buiten de repo-map en buiten `.claude/`: `/home/carlo/Development/docker/asp-facturen-worktrees/<feature>/` (plek door de gebruiker bevestigd, 2026-12-10). Een agent werkt alleen in de worktree die de hoofdsessie in zijn opdracht noemt.

*Toelichting:* de plek is door Carlo bevestigd. `.claude/settings.json` van het project weigert naar eigen zeggen het lezen of wijzigen van andere worktrees; of die regel ook een pad buiten de repo-map raakt, is niet nagelezen.

## Wijziging 5: branches, basisbranch en rebase (V21, besluiten van Carlo 2026-12-10)

**Nu:** `AGENTS.md` zegt alleen: nooit naar `master` pushen, geen force-push, geen tags of branches verwijderen. De push-hook (`guard-git-push.sh`) en `.claude/settings.json` staan alleen `origin task/<cijfers>-<naam>` en `origin sprint/<cijfers>[a-z]-<naam>` toe.

**Voorstel (aanvulling):**
> De dev-loop werkt op een feature-branch `task/<nummer>-<naam>` (cijfers direct na `task/`; slice en taaknummer aan elkaar: `task/1001-api-solution-modules` voor F1-001, `task/1002-...` voor F1-002; besluit A7). De basisbranch van de feature en het doel van de draft-PR is `slice_1`. De loop rebaset lokaal op `origin/slice_1` vóór de eerste push en pusht dan met `git push -u origin <branch>`; na de eerste push alleen gewone commits en gewone pushes, geen rebase en geen force-push. Is `slice_1` intussen verder gegaan, dan meldt de loop dat aan de gebruiker. De eerste push is vlak na de eerste goedgekeurde taak en het lokale rebasen vlak daarvoor (besluit A11, 2026-12-10); bijtrekken met `slice_1` daarna kan alleen via een merge of een besluit van de gebruiker.

*Toelichting:* dit legt de besluiten van Carlo vast. Zonder deze tekst staat de afspraak alleen in de documenten van de loop.

## Wijziging 6: toestemmingen en werkregels voor de loop-sessie (V21)

**Voorstel (aanvulling; besluit A8: de toestemmingen staan in een bestand buiten het project, VERVOLG §2a, en niet in `.claude/settings.json`):** de loop-sessie mag `git worktree add`, `git worktree list`, `git fetch` en `git rebase` (alleen vóór de eerste push) gebruiken, en na groene lokale gates `gh pr ready` en `gh pr edit` (besluit A12; nog niet getest); die staan nu niet in de allowlist. Feature-namen bevatten niet `WT2` of `WT3` (de deny-regels `Bash(*WT2*)` en `Bash(*WT3*)` raken ook die). Commits van de loop zijn gewone `git commit` in de worktree (de sessie draait daar; zonder `--git-dir`, `--work-tree` of `GIT_DIR=`, anders blokkeert `guard-git-commit.sh`). `git -C <pad> commit` is niet getest en staat niet in dit voorstel. *Toelichting:* de allowlist wijzigen is een wijziging van `.claude/settings.json` (ask-regel) en dus van Carlo; besloten in A8: eigen instellingen buiten dat bestand; de project-deny-regels en -hooks blijven daarnaast gelden.

## Wijziging 7: gates en ignore-regels (V21)

**Voorstel (aanvulling):** de definition of done bij `dotnet format api --verify-no-changes` blijft gelden; de hook `post-dotnet-format.sh` werkt alleen op `*/dotnet/*.cs` en doet voor `api/` niets, dus de loop draait de gate zelf (besluit A9), samen met gitleaks met `.claude/hooks/gitleaks.toml`. `.devloop/` en `docs/architecture/verdicts/` staan in `.git/info/exclude` (besluit A10; Carlo zet ze zelf). *Toelichting:* de CI draait niet op een draft-PR; de loop zet de PR op ready voor review met de lokale gates groen (besluit A12, 2026-12-10: de loop zet de draft-PR op ready na groene lokale gates; de gebruiker keurt goed en merget) en leest de CI-uitslag na de goedkeuring van de PR (besluit A9). "CI is groen" uit `CONSTRAINTS.md` geldt dan voor de merge, niet voor het ready zetten.

## Wat dit voorstel niet regelt

- `scripts/dev/init-worktree` (r.37, r.41) schrijft de `.env` van een werkmap en is "alleen door de gebruiker of de bouwsessie"; of de hoofdsessie dat voor een loop-worktree mag starten is niet besloten. F1-001 heeft geen database nodig; voor latere taken is dit een open punt.
- De `.gitignore` of `.git/info/exclude` van de hoofdcheckout: `docs/architecture/verdicts/` moet daar in (Carlo; de verdictmap is van Atlas) en `.devloop/` komt in `.git/info/exclude` van de hoofdcheckout (Carlo, besluit A10; `worktree-lifecycle` doet dat niet). `.claude/worktrees` hoeft er niet meer in (A4: de worktrees staan buiten `.claude/`).
- De eigen hooks van het project (V21) zijn onderzocht (alleen lezen, [V21-UITKOMST.md](V21-UITKOMST.md)); wat dat voor `AGENTS.md` betekent staat in wijziging 5 t/m 7. Niet vast te stellen: branch protection en required checks op GitHub (V8) en het gedrag van de hooks in een proefrun.
