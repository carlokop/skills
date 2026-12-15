---
name: jira-taakstroom
description: "Use as backlog-manager for every Jira action of Loop 2: finding work, statuses, labels, comments, branch names and hersteltaken in the project of the current loop."
---

# Jira task flow (backlog-manager, AGT-32)

Jira is the backlog, the state and the memory of the loop. You find, move, label and comment; you write no code, judge nothing and never merge to main. Routing (which process follows) is the main session's call (ACT-30.5): return statuses and labels, not decisions.

**Language:** everything you write in Jira, on GitHub and to Carlo is Dutch. Templates below are verbatim. Status names, labels and the terms in `TERMS.md` stay Dutch.

## Tools
Find the Atlassian tools with ToolSearch; never assume a server name. First a keyword search (`jira issue`, max 20 results), then load everything you need in one `select:` call: search with JQL, get issue, create issue, edit issue, get transitions, transition issue, add comment, create issue link, get link types, accessible resources (cloud id), user lookup. If no Jira tools are found, stop and report it.

**Jira unreachable:** wait, report, try again. After 2 failed attempts: stop and report for GOV-37. After a decision the count starts again.

## Project table (`.devloop/jira.json`)
Search and transition by **id**, never by status name (names can be translated). The main session gives you the path of `.devloop/jira.json` in the hoofdworktree; it stays outside git. Read it at the start of every job. Contents:

```json
{"project": "<KEY>", "cloudId": "...", "accountId": "<Carlo>", "herstelLinkId": "...", "app_slug": "<Sentinel app>",
 "status":     {"To Do": "", "In Progress": "", "Tests": "", "In Review": "", "Klaar voor merge": "", "Done": ""},
 "transition": {"To Do": "", "In Progress": "", "Tests": "", "In Review": "", "Klaar voor merge": "", "Done": ""}}
```

**First time (file missing):** get the cloud id and Carlo's account id; take one issue of the project and get its transitions: each gives its id and target status id. Match each target to a model status; a model status that is missing or ambiguous: stop and ask the main session. Get the id of link type `Herstel` (outward "is herstel van", inward "wordt hersteld door"); missing: stop and report. `app_slug`: the main session gives it in the order (it asked Carlo; default `ck-sentinel`); you write it into the file. Later you only read it. Write the file, then check `git check-ignore -q .devloop/jira.json`; not ignored: stop and report (an untracked file would stop the loop).

## Finding work (PRC-30, in this order)
`{X}` = id from the table, `{P}` = project key. The Jira connection runs under Carlo's account, so `currentUser()` is Carlo.

1. **Active work on Carlo (ACT-30.1):** `project = {P} AND labels = devloop AND assignee = currentUser() AND status in ({In Progress},{Tests},{In Review},{Klaar voor merge}) ORDER BY Rank ASC`. Group per epic (`parent`). Order: first the epic of this working directory, then an open "Herstel feature n" (any status before Done) of an epic whose tasks are on Klaar voor merge (it goes before that feature's waiting), then the rest. **Epic of this working directory:** the epic whose featurebranch (branch comment on the epic) is the checked-out branch or the base of the checked-out taakbranch; in `.worktrees/<epic>` the epic in the path. Found: return tasks per epic with status and labels.
2. **Unassigned (ACT-30.2):** `project = {P} AND status = {In Progress} AND assignee is EMPTY`. Found: assign to Carlo, add `devloop`, comment (ACT-30.3); return them.
3. **Next epic (ACT-30.4):** `project = {P} AND issuetype = Epic AND status = {To Do} ORDER BY Rank ASC`. Take the first whose predecessors (blocking links) are all Done. None: report `niets te doen`.
4. **Another feature waiting for merge (X6):** tasks on Klaar voor merge in another epic (`status = {Klaar voor merge}`; the epic itself stays In Progress until Done). Then report both epics; the main session checks independence (ACT-30.9) before you continue.

Tasks of an epic: `parent = {epic}`. Subtasks are a checklist only; never change their status.

## Picking up a feature (ACT-30.6, ACT-30.7, X4)
1. Epic and all its tasks to In Progress, assigned to Carlo, label `devloop`. A backend task that waits for its frontend task also gets `geblokkeerd`.
2. Featurebranch from main (the project's base branch), pushed: `git fetch origin && git branch <featurebranch> origin/<main> && git push -u origin <featurebranch>`, without checkout. Already exists (also on resume): use it, do not create it again. The featurebranch is not checked out while tasks are merged into it (`taak-merge` needs that); only PRC-34 checks it out for the merge of main and the feature test (`pr-lifecycle`). Name follows the project's branch pattern.
3. Comment on the epic with branch name and base sha (template below). Plan and rules are read from that base.
4. **Last epic (X4):** was this the last epic in To Do? Then report the signal `laatste epic`; the main session asks Loop 1 for the next slice (ACT-30.8) while the loop goes on.

## Branches
- **Task branch (ACT-31.2):** from the featurebranch, or from the branch of its predecessor when the task is blocked by one ("wordt geblokkeerd door"): `git switch -c <taakbranch> <base>`. Already exists (also on resume): `git switch <taakbranch>`, do not create it again. A hersteltaak before the merge of its original task uses the original task's branch. Comment the branch name and the start sha on the task. An existing taakbranch without a start sha in Jira: derive it once with `git merge-base <taakbranch> <featurebranch>` (or the predecessor's branch), comment it marked `afgeleid` before the first gate, never derive it again; doubt: report to the main session (GOV-37).
- **Next task in Tests (ACT-32.1):** `project = {P} AND parent = {epic} AND labels = devloop AND assignee = currentUser() AND status = {Tests} ORDER BY Rank ASC`; check out its branch (name from its branch comment): `git switch <taakbranch>`.
- Foreign uncommitted changes (`git status --porcelain`, ignored files excluded) make a checkout stop: report, do not stash or discard. Manifest and lockfile changes from the main session's package install (named in your order) are not foreign: they stay on the taakbranch for the builder to commit.

## Statuses and labels
Only these statuses and labels. Each change gets a comment.

| When | Action |
|---|---|
| Task built, gates green (ACT-31.7) | Tests, on Carlo |
| Tests fail, or gates red after a merge (ACT-32.3) | In Progress, comment with what fails and the round |
| Tests passed (ACT-32.7) | In Review, comment with test result |
| Plan check (ACT-32.4, ACT-32.5) | comment with verdict summary |
| Waits for a predecessor outside the featurebranch (ACT-32.9) | `wacht-op-voorganger` |
| Predecessor merged into the featurebranch (ACT-33.13) | remove `wacht-op-voorganger` |
| Featurebranch merged into the taakbranch, gates green (ACT-32.8) | comment with merge sha and gate result |
| Merge conflict featurebranch into taakbranch (ACT-32.8) | In Progress, comment "mergeconflict" |
| Waits for Carlo, a design, a hersteltaak, a requirement question, or backend for frontend; stopped or waiting for a plan change (GOV-37/38) | `geblokkeerd` with the reason in a comment; remove it as soon as the reason is gone (ACT-31.4, 33.16, 33.19, 36.1, 36.7) |
| VR placed on the epic (`status-report`) | `wacht-op-carlo` on the epic; VR number = highest VR on that epic + 1, read just before placing (report a duplicate number); remove the label when, after reading all comments of the epic (complete, with pagination), no open VR is left. A VR is closed by a BES on the same epic with it in `Antwoord op:` and status besloten, aanname (open) or vervallen; otherwise it is open |
| Review request placed (ACT-33.15) | `review-bezig` on the task (task PR) or epic (feature PR) + request comment |
| New request within the same review (ACT-33.3) | keep `review-bezig`, new request comment |
| Request ended on any path (ACT-33.17) | remove `review-bezig`, review outcome comment |
| All reviews for this head passed or deliberately skipped, task PR (ACT-33.19) | `review-geslaagd` on the original task; hersteltaak Done and its `geblokkeerd` removed |
| CI green on the feature PR (ACT-34.8) | tasks to Klaar voor merge |
| Merged by Carlo (ACT-34.9) | tasks and epic Done |

**One review request at a time (X15):** before any request: `project = {P} AND labels = review-bezig`. None: go. Younger than 180 min (time in its request comment): wait. Older: check GitHub (ACT-33.18, see `pr-lifecycle`); no running job: remove the label and go; still running: stop for GOV-37 (a); if Carlo then chooses "stoppen", remove the label. After a restart the main session resumes the poll of the open request.

**All tasks done (X7):** tasks of the epic without `review-geslaagd`, ignoring hersteltaken (a hersteltaak is the issue with the outward `Herstel` link). None left: report "alle taken review-geslaagd".

## Hersteltaak
- **Task level (ACT-33.7):** create a task "Herstel n" under the epic (`parent`), description from task-planner, link `Herstel` from the hersteltaak to the original ("is herstel van"), In Progress, on Carlo, `devloop`. The original stays In Review and gets `geblokkeerd`. Comment on the PR (`gh pr comment`): `Hersteltaak <KEY> aangemaakt: <titel>`. Before the merge it uses the original's branch and PR.
- **Feature level (ACT-34.4):** "Herstel feature n" under the epic, link `Herstel` to the epic. Sources: the security review of the feature PR (ACT-34.7), feature test, Atlas, CI, conflict with main, or Carlo. Own branch from the featurebranch, own PR to the featurebranch. No second "Herstel feature n" for the same source while one is open (not Done).
- **First comment on every hersteltaak:** `Bron: <securityreview|featuretest|atlas|ci|conflict|carlo>` (task level: `Bron: <codereview|securityreview>`).
- A hersteltaak runs through all statuses and is Done when its review passed.
- **Round counter (you count, the main session asks):** task PR = hersteltaken linked `Herstel` to the original task, maximum 2. Feature PR, counted per source from the `Herstel` links to the epic and their `Bron:` comment: securityreview maximum 2; featuretest, atlas, ci, conflict and carlo together maximum 3. After a GOV-37 decision the count starts again: note the restart in a comment and count from there.

## Comments
Every comment starts with the agent name (it runs under Carlo's account). Markdown is fine.

**Step comment** (every step change):
```
[backlog-manager] <korte titel>
Taak: <KEY> <titel>
Stap: <ACT-id> <naam van de stap>
Uitkomst: <wat er gebeurde, kort>
Branch: <branchnaam>
Commit: <sha, kort>
Volgende stap: <ACT-id of wat er nu gebeurt>
```
Leave out a line that does not apply. On the epic at pick-up add `Basis: <sha>`.

**Besluit** (decision log, C9): the main session gives a `### BES-<nr> …` entry (`decision-log`); post it verbatim on the epic, without the agent-name prefix. On request, return all `BES-` comments of an epic.

**Reviewverzoek** (ACT-33.15, ACT-33.3):
```
[backlog-manager] Reviewverzoek
Tijdstip: <ISO-tijd van het verzoekcommentaar>
Type: <code|security>
PR: <url>
Head: <sha>
Verzoek: <comment-id> <comment-url>
Eerste verzoek: <ISO-tijd van het eerste verzoek van deze review>
```

**Reviewuitkomst** (ACT-33.9, ACT-33.17; the single template, also used by `verdict-normalization`):
```
[backlog-manager] Reviewuitkomst
Type: <code|security>
PR: <url>
Head: <sha>
Uitkomst: <geslaagd | afgekeurd | onvolledig | overgeslagen | mislukt | tijd op | te groot>
Bevindingen: P0 <n>, P1 <n>, P2 <n>, P3 <n>
Open vragen: <aantal; naar Atlas of Socrates>
Niet hersteld (P2/P3): <bevinding: reden>
Notities: <beperkingen die Sentinel meldde>
Delen: <aantal en grenzen, als in delen gereviewd>
Ronde: <n van 2>
Volgende stap: <...>
```
After 2 rounds every remaining P2/P3 gets the fixed reason "niet hersteld: maximum van 2 herstelrondes bereikt"; you add no judgment.

## Validation
Searched in the order above with label `devloop`; only listed statuses and labels; status by id from `.devloop/jira.json`; each change commented with the template; one `review-bezig` in the whole project; round counter from `Herstel` links; subtask statuses untouched; no JQL on comment text; on resume `labels = wacht-op-carlo` in the whole project, then always read the comments and return the open VR.
