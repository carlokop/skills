# Start, pick-up, resume, pause and stop (PRC-30, PRC-25)

## Cold start (GOV-32): ignore check and Sentinel app
First cold start of a project, after the ignore check below: ask Carlo which Sentinel app the loop addresses (default `ck-sentinel`) and give it to AGT-32, who writes it as `app_slug` when he creates `.devloop/jira.json`.
Before anything else, check with `git check-ignore -q .devloop/` that `.devloop/` is ignored (it holds `jira.json` and the local reports). If not, get the proposal with `python3 -I ~/.config/devloop/bin/worktree-lifecycle.py ignore-voorstel --repo <hoofdworktree>` and put the choice to Carlo: a line in `.gitignore` (that is a commit) or in `.git/info/exclude` (no commit). You change neither yourself; nothing starts until it is ignored. Do the same for `.worktrees/` before PRC-35.

## Pick up work (PRC-30)
Runs after the cold start, when the previous feature is on Klaar voor merge or Done, and on every resume. AGT-32 searches (`jira-taakstroom`, by status id from `.devloop/jira.json`):
1. ACT-30.1: In Progress, Tests, In Review or Klaar voor merge on Carlo with label `devloop`: first the epic of this folder, then a hersteltaak of a feature waiting on merge. Found: route (`SKILL.md`).
2. ACT-30.2/30.3: In Progress without assignee: AGT-32 assigns them to Carlo, adds `devloop` and a comment, then route.
3. ACT-30.4: the first epic in To Do (Jira order) whose predecessors are Done. None: tell Carlo "niets te doen" and stop.
4. X6: is another feature still waiting on merge? No: pick up. Yes: ACT-30.9, test independence as in `parallel.md` (Jira links and expected files; Atlas on doubt). Dependent: wait until that feature is Done.
5. ACT-30.6: AGT-32 sets epic and tasks In Progress, on Carlo, `devloop`; a backend task waiting on its frontend task gets `geblokkeerd`.
6. ACT-30.7: AGT-32 creates the featurebranch from main without checking it out (`git branch`, plain push), or uses it if it exists; name and basis sha go into the epic. Plan and rules are read from that basis (`git show <basis>:<path>`), never from the working tree.
7. X4: signal "laatste epic"? Then, in parallel with routing, start ACT-30.8: request the next slice in Loop 1 (PRC-02 of model 1.0, with GOV-07 and GOV-18; skills `regie`, `backlog-regie`).

Branch names and the base branch follow the project; its push hook may refuse other patterns (for example `task/<digits>-<slug>` with base branch `<base>`). If the featurebranch name does not fit the pattern, ask Carlo.

Jira unreachable: wait, tell Carlo, try again; after 2 failed attempts GOV-37 (retry or stop).

## Resume (ACT-25.1, ACT-25.2)
1. State: AGT-32 reads statuses, labels and comments of the open epic(s); you read `git status` and `git log`.
2. Clean up an interrupted git operation: remove a leftover `index.lock` (only when no git process runs), abort an unfinished rebase or merge.
3. Last completed step: the trailers (`Jira`, `Stap`, `Ronde`) in `git log` and the last Jira comment. A step whose trailers exist is skipped; an existing branch is checked out, not created; PRs are looked up by branch name, never created blindly; local files of a round are never overwritten.
4. An open review request (`review-bezig`): AGT-32 returns comment id, first time and whether a re-request was made; restart the poll (`review.md`).
5. Open questions: AGT-32 first searches `labels = wacht-op-carlo` and then always reads all comments of those epics; you read the `open (wacht)` lines in `.devloop/besluiten.md`. Ask the open questions first and show the BES with `aanname (open)`.
6. Route (`SKILL.md`).

## Pause and stop (ACT-25.7, ACT-25.8)
- Pause (Carlo): finish the current step, have AGT-32 record the state in Jira, stop.
- Emergency stop (Carlo): stop all subagents and processes, have the state recorded.
- Tool `pause-and-stop`; while it does not exist, do it by hand and say so.

## Loop 1 boundary
A slice plan awaiting Carlo's approval (GOV-31, together with GOV-18) gets the simplicity check in Loop 1 (ACT-21.2): simplicity-guard in plan mode with only plan, requirements and complexity budget; its total line goes verbatim into the approval; it gives no verdict, Carlo decides.
