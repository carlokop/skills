# Build lane (PRC-37 with PRC-31)

Paths: `<H>` = hoofdworktree, `<E>` = epic key, `<T>` = task key, `<W>` = `<H>/.worktrees/<E>-<T>`. Files and rounds: `local-files.md`. Parking (ACT-37.7) and questions: `escalation.md`.

1. **ACT-37.3 Choose.** XP3: a free task (In Progress, none of `wacht-op-voorganger`, `geparkeerd`, `geblokkeerd`, `wacht-op-akkoord`, `in-bouw`; epic without `gepauzeerd` or `vrijgave-open`, except the hersteltaak of the integration gates) by queue order, and fewer than N `in-bouw`? No → ACT-37.8 (`review.md`). Yes → XP20 with `limiet-poort stand`: normal, or soft with no other agent running → step 2; soft with a running agent → wait for its end, then step 1; hard → ACT-25.10.
2. **ACT-37.4 Taakworktree (M1).** AGT-32: `worktree-lifecycle.py maak-taak --repo <H> --epic <E> --taak <T> --branch <taakbranch> --van <featurebranch> [--env-van <H>/.env]` (an existing branch is checked out: hersteltaak, restart), `in-bouw`, branch and `start_sha` in Jira, item export. `geen_vrij_poortblok`: no place, XP3 no. Then you run `installeer` (below) in the background. Never while `stand` shows an agent or process of `<T>`.
3. **XP19 Ready?** (worktree, poortblok, omgevingsbestand, installation GROEN). First failure → step 2 again; second → park "werkmap maken twee keer mislukt".
4. **XP4 Start step.** bouwronde → step 5; resume with a decision → step 9; mergeconflict → ACT-33.12 (the builder merges the featurebranch in `<W>` with `git merge`, never update-ref; then `installeer` again, then step 11); installation again → step 8; design delivered → ACT-36.8, not approved at GOV-48 → ACT-36.4 (`ui-route.md`).
5. **XP23 / ACT-37.17 Brief from the item.** `itemplan.py brief --item <H>/.devloop/<E>/<T>/item.md --titel "<Jira title>" --commentaar <sha|geen> --ronde <n> --voor bouwer --uit <H>/.devloop/<E>/<T>/task-brief-r<n>.md [--variant <v> --variant-reden "<r>"] [--carry-over <file>] [--bevindingen <H>/.devloop/<E>/<T>/bevindingen-r<n>.md]`, and the same with `--voor trace --uit …/task-brief-trace-r<n>.md`. `--bevindingen` from round 2 on: you write it from the failing gates, tests, Atlas verdict or review. Round 3 and the extra round after a parked P0/P1: `--variant neo-diep`.
   - `gemaakt` → step 7.
   - `geen_plan` → step 6.
   - any other outcome → park "vingerafdruk klopt niet (XP23)" with `verschil` (hard question; choices in `overview.md`).
6. **ACT-31.3 Task without plan** (herstel-, antwoordtaak, old item). AGT-32 returns task, subtasks (checklist) and comments (`jira-taak-r<n>.md`); you write `plan-uittreksel.md` once per task from the base sha (`git show <base>:<path>`): plan sections, requirements, `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, conventions file, NFR and ADR texts, and the package list with versions if a package is needed (versions you look up are marked as proposal). Morpheus writes the brief (`task-brief`); store it verbatim as `task-brief-r<n>.md`. Check the fields: `skills_required` within the allowlist of `task-brief`; `impeccable` if and only if `ui_impact` is minor or major; `controlecommando` with `gate-runner.py valideer` (same arguments as step 11); a command the project names but outside the built-in list: ask Carlo for the allowlist (ACT-31.4), you write it only after his approval of the literal commands; `risico_triggers` within the six; `developer_variant` one of three; `pakketten` within the approved list. A wrong value goes back to Morpheus. `goedkeuring_gebruiker: open` → ACT-31.4: question via PRC-27 (`escalation.md`); after Carlo's approval AGT-32 comments "AC en pakketten goedgekeurd <datum>" and you log it (`decision-log`).
7. **XP5 Buildable?** yes → step 9; `pakketten` not empty → step 8, then XP5; frontend task → `ui-route.md`; open point → PRC-27; design missing → park; does not fit one session → ACT-37.12 (`geblokkeerd` "terug naar Atlas", `in-bouw` off; Loop 1 splits it).
8. **ACT-31.11 Packages.** `installeer` with `--brief <task-brief-r<n>.md> --pakket-doel <D>`. `D` = the stack manifest in `verwachte_bestanden`: nextjs the folder of the one `package.json`, dotnet the one `.csproj`. Not exactly one: question via PRC-27, no guess. MISLUKT → park "installatie mislukt" (the tool already restored manifest and lockfile).
9. **ACT-31.5 Build.** Builder from `developer_variant`; order per `SKILL.md`; commit per TDD step in `<W>`, manifest and lockfile of step 8 included.
10. **XP7 Builder stopped?** no → step 11; question → PRC-27 (recommended choice → step 9 with that choice; hard → park); schema, contract or package outside the plan → park; another stop, crash, time-out or memory shortage → **ACT-31.10** replan: Neo-licht → Neo (example or check command does not fit) → Neo-diep after two failed fix attempts, an unclear cause, auth/RLS/migration/performance measurement, or round 3: within the limit; GOV-46 only for a model above it. **XP8:** 3 replans, Neo-diep stopped, or a model above the limit → park; otherwise step 5 with the new variant.
11. **ACT-31.6 Gates.** Run in the background, see below. **XP9:**
    - `GROEN`, backend task marked "na akkoord frontend" → `ui-route.md` last part;
    - `GROEN` → M2 (ACT-31.7 Tests, ACT-37.5 `in-bouw` off), then ACT-37.3 and ACT-37.13;
    - `VUIL` (exit 1) → back to the builder (step 9), no round;
    - `ROOD`, fewer than 3 → step 5 with round n+1;
    - `ROOD` 3 times, exit 2 (`GEWEIGERD`, `AFWIJKING`, `FOUT`), or a FAIL on `secret-scan` → park;
    - exit 3 `INFRASTRUCTUUR` (also `omgeving_ontbreekt`), a log with "Killed", "heap out of memory", "SIGKILL" or "testhost … crashed", or exit 1 without JSON → disruption, step 10 (ACT-31.10).

## Tool calls
All as `python3 -I ~/.config/devloop/bin/<tool>.py …`, in the background, log folders under `<H>/.devloop/`.
- **installeer:** `worktree-lifecycle.py installeer --repo <H> --pad <worktree> --key <K> --log-dir <H>/.devloop/<E>/<T>/installatie/ [--brief … --pakket-doel …]`. Key: task worktree `<T>`; integratie- or featureworktree `<E>` with log dir `<H>/.devloop/<E>/_integratie/installatie/` or `<H>/.devloop/<E>/_feature/installatie/`. Exit 0 GROEN, 1 MISLUKT, 2 FOUT, 3 INFRASTRUCTUUR. Again after `verzet`, ACT-33.12, ACT-34.10 and ACT-34.2.
- **gate-runner:** `gate-runner.py run --worktree <worktree> --key <K> --basis <sha> --log-dir <dir> [--brief <brief>] [--gate <label>=<cmd>]… [--allowlist ~/.config/devloop/allowlist-<project>.json] [--gate secret-scan=<secret_scan>] [--eis-schoon]`. Read the JSON field `uitslag`, not only the exit code.

| Moment | Worktree, key | `--basis` | Commands | `--log-dir` |
|---|---|---|---|---|
| ACT-31.6 | `<W>`, `<T>`, `--eis-schoon` | `git merge-base <taakbranch> <featurebranch>` | `--brief` | `<E>/<T>/gates-r<n>/` |
| ACT-32.8 | `<W>`, `<T>`, `--eis-schoon` | `git rev-parse <merge-sha>^2` | `--brief` | `<E>/<T>/gates-merge-<sha7>/` |
| ACT-30.10, ACT-37.11 | integratieworktree, `<E>` | `git rev-parse <featurebranch>` | snelle set | `<E>/_integratie/<sha>/` |
| ACT-34.3 | featureworktree, `<E>` | featurebranch head before Trace's commits | volledige set | `<E>/_feature/gates-r<n>/` |

Run `git merge-base` and `git rev-parse` yourself in the hoofdworktree. **Sets:** `gates_snel` and `gates_volledig` from the allowlist as `--gate` lines; `gates_volledig` missing = the snelle set; `gates_snel` or the allowlist missing = the standard set of the stack skill. No allowlist, or none with `secret_scan`: tell Carlo "secret-scan niet gemeten" in the session and the Jira comment.
- The tool writes each run into a new numbered subfolder; give the same folder again after a disruption.
