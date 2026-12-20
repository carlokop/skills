# Local files, rounds and commit trailers

## Place
`.devloop/` only in the hoofdworktree, outside git (check it is ignored before the first run). Files are Dutch and never overwritten; a new round gets a new file. Agents get absolute paths.

| Path | Writer | Content |
|---|---|---|
| `.devloop/jira.json` | AGT-32 (first time) | Jira table and `app_slug` of the project |
| `.devloop/besluiten.md` | you | local decision log (`decision-log`) |
| `.devloop/hotspots.json` | Carlo (optional) | extra serie-hotspots `{"serie": [...]}` for `itemplan --hotspotlijst` |
| `.devloop/lopend/` | `gate-runner`, `installeer`, `review-poll` | lopend-merkteken per key; never edit |
| `.devloop/omgeving/<worktree>.env` | `worktree-lifecycle` | omgevingsbestand of a worktree; pass only the path, never read it |
| `.devloop/poortblokken.json` | `worktree-lifecycle` | poortblok register; never edit |
| `.devloop/limiet-poort/` | `limiet-poort` | session lock, agent counter; never edit |
| `.devloop/plan-<slice>/` | Morpheus | item and epic concepts of Loop 1 (removed by ACT-02.67) |
| `.devloop/<epic>/graaf.json` | AGT-32 | export for ACT-02.61 and ACT-30.11 |
| `.devloop/<epic>/goedgekeurd/<item-ID>.md` | `itemplan` | local copy of the approved item text |
| `.devloop/<epic>/<epic>/item.md` | AGT-32 | export of the epic item (ACT-34.1) |
| `.devloop/<epic>/_integratie/<sha>/` | `gate-runner`, `installeer` | integration gates per featurebranch sha |
| `.devloop/<epic>/_feature/` | Trace, Atlas, `gate-runner` | `featuretest-r<n>.md`, `conformiteit-r<n>.md`, `atlas-oordeel-r<n>.md`, `gates-r<n>/` |

Per task `.devloop/<epic>/<taak>/`:
| File | Writer | Content |
|---|---|---|
| `item.md` | AGT-32 (M1) | item description from Jira; a new export replaces it |
| `task-brief-r<n>.md` | `itemplan brief --voor bouwer`, or Morpheus (task without plan) | taakbrief of that round |
| `task-brief-trace-r<n>.md` | `itemplan brief --voor trace` | the same with Testplan deel A |
| `plan-uittreksel.md`, `jira-taak-r<n>.md` | you | only for a task without plan |
| `bevindingen-r<n>.md` | you | findings of the previous round, from round 2 |
| `installatie/` | `installeer` | logs per run |
| `gates-r<n>/`, `gates-merge-<sha7>/` | `gate-runner` | logs and JSON per run (numbered subfolders) |
| `testrapport-r<n>.md` | Trace | testplan, per criterion and per `voorganger <item-ID>` PASS/FAIL/FAIL-VOORGANGER/SKIP/NIET GETEST with evidence |
| `test-r<n>.json` | you | `agent_id`, `uitkomst`, `head` after XP11 geslaagd |
| `conformiteit-r<n>.md` | Trace | conform or afwijking |
| `atlas-oordeel-r<n>.md` | Atlas | verdict per item |
| `ui-gates-r<n>/`, `ontwerpreview-r<n>.md` | you, Trace | UI check and design review |

## Round
The **round number** `r<n>` of a task starts at 1 and rises with every build attempt (tests failed, gates red, code terug, also after a decision); it is never reused. The **limit counter** restarts after Carlo's decision in the overview. An interrupted round does not count. AGT-32 counts from Jira; you ask him.

## Report schema
Header: `taak` (or epic), `stap` (ACT id), `ronde`, `head` (sha), `uitkomst`, `datum`. A missing header field: ask the writer once more, then the report counts as a failed run. Then one section per item with a stable heading (`## AC-1`, `## voorganger S03-001`, `## S03-F1`, `## WP-2`), each with evidence. The Feature Brief and Jira comments refer to `<file>#<heading>`.

## Commits
Dutch messages, with trailers on every loop commit:
```
Jira: <Jira key>
Stap: <ACT id>
Ronde: <n>
```
Merge messages: `Merge <taakbranch> in <featurebranch>` (`taak-merge`), `Merge <featurebranch> in <taakbranch>` (ACT-33.12, ACT-32.8), `Merge origin/<main> in <featurebranch>` (ACT-34.10, ACT-34.2). A step whose trailers already appear in `git log <branch> --grep` is not repeated.
