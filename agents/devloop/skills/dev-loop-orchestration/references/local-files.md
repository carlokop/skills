# Local files, rounds and commit trailers

## Place
`.devloop/` in the hoofdworktree (in a PRC-35 worktree: `.devloop/` of that worktree), outside git: before the first run check it is ignored (`worktree-lifecycle ignore-voorstel`). Per task `.devloop/<epic>/<taak>/`, per feature `.devloop/<epic>/_feature/`. Files are Dutch, never overwritten; a new round gets a new file. `.devloop/jira.json` holds the Jira table and `app_slug` of the project (AGT-32 creates it the first time); `.devloop/besluiten.md` is the local decision log (`decision-log`).

## Round
Two counters. The **round number** `r<n>` of a task starts at 1 and goes up with every build attempt (tests failed, gates red, Atlas "code terug", also after a GOV-37 decision); it is never reused, so files and trailers are never overwritten. The **limit counter** (3 test rounds, 3 times red gates, 2 herstelrondes) starts again after a GOV-37 decision. A hersteltaak has its own rounds. AGT-32 counts both from Jira (step comments, `Herstel` links, `Bron:` comment); you ask him.

## Names
| File | Writer | Content |
|---|---|---|
| `plan-uittreksel.md` | you | plan sections and rule files from the basis, basis sha on top |
| `jira-taak-r<n>.md` | you, from AGT-32 | task, subtasks, comments as AGT-32 returned them |
| `task-brief-r<n>.md` | you, verbatim from task-planner | taakbrief of that round |
| `gates-r<n>-<k>/` | `gate-runner` | logs and JSON result, per attempt; `gates-merge-<sha7>/` for a merge; never reuse a folder |
| `testrapport-r<n>.md` | Trace | test plan, then per criterion PASS/FAIL/SKIP/NIET GETEST with evidence |
| `conformiteit-r<n>.md` | Trace | conform or afwijking per werkpakket |
| `atlas-oordeel-r<n>.md` | Atlas | aanvaardbaar, code terug or planafwijking per item |
| `ui-gates-r<n>/` | you (ACT-36.5) | a11y, viewports, console, budget, screenshots per viewport |
| `ontwerpreview-r<n>.md` | Trace | design review PASS/FAIL |
| `_feature/featuretest-r<n>.md`, `_feature/conformiteit-r<n>.md`, `_feature/atlas-oordeel-r<n>.md` | Trace, Trace, Atlas | the same for the feature |

## Schema (every report)
Header block: `taak` (or epic), `stap` (ACT id), `ronde`, `head` (sha), `uitkomst`, `datum`; for conformity reports the required fields are those under "Report header" in `conformity-check`. A report with a missing required header field is ONVOLLEDIG: ask the writer once more, then GOV-37 (a). Then one section per item with a stable heading (`## AC-1`, `## WP-2`, `## Item 3`), each with its evidence: command and result, test name, file and line, or plan section. The Feature Brief and Jira comments refer to `<file>#<heading>`.

## Commits
Messages are Dutch. Trailers on every commit of the loop:
```
Jira: <Jira key>
Stap: <ACT id>
Ronde: <n>
```
Merge commits: `Merge <taakbranch> in <featurebranch>` (AGT-32, task merge), `Merge <featurebranch> in <taakbranch>` and `Merge origin/<main> in <featurebranch>` (the builder, on a conflict; otherwise AGT-32). A step whose trailers already appear in `git log --grep` is not repeated.
