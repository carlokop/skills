# Cold start, pick up and set up a feature (PRC-30)

## Cold start (GOV-32)
1. ACT-25.1 first (`limit-resume.md`).
2. `git check-ignore -q .devloop/` and `.worktrees/`. Not ignored: get the proposal with `worktree-lifecycle.py ignore-voorstel --repo <hoofdworktree>` (via AGT-32) and let Carlo choose `.gitignore` (a commit) or `.git/info/exclude`. You change neither; nothing starts until both are ignored.
3. First cold start of a project: ask Carlo for the Sentinel app (default `ck-sentinel`); AGT-32 writes it as `app_slug` when he creates `.devloop/jira.json`.
4. Allowlist `~/.config/devloop/allowlist-<project>.json` (`<project>` = folder name of the hoofdworktree): without `omgeving` no taakworktree can be made; tell Carlo. You write an allowlist only after Carlo approved its literal commands.

## Pick up (ACT-30.1..30.9)
AGT-32 searches (`jira-taakstroom`):
1. ACT-30.1: active work on Carlo with `devloop`. Found: route (`SKILL.md`). The epic of a task comes from its Jira parent.
2. ACT-30.2/30.3: In Progress without assignee: assign, `devloop`, comment; route.
3. ACT-30.4: first epic in To Do whose predecessors are Done. None: "niets te doen" in the session, stop.
4. X6: a finished feature still waits on the overview (GOV-49 open): wait, start no new feature. Another feature on Klaar voor merge: ACT-30.9, independence as `parallel.md` step 3; dependent: wait. Otherwise pick up.
5. ACT-30.6: epic and tasks In Progress, on Carlo, `devloop`.
6. ACT-30.7: AGT-32 runs `git fetch origin`, `worktree-lifecycle featurebranch` (from `origin/<basis>`, no checkout), `taak-merge merge --remote-bron <planbranch> --push`; base sha = that merge commit, as Basis comment on the epic (marker line 1, `Basis: <sha>` line 2). Planbranch missing or merge conflict: epic parked (ACT-37.7, hard question; choices in `overview.md`).
7. X4: signal `laatste epic`? Then in parallel ACT-30.8: ask Loop 1 for the next slice (skills `regie`, `backlog-regie`).

Branch names follow the project's push-hook pattern; a name that does not fit: ask Carlo.

## Set up (ACT-30.10..30.13)
8. **ACT-30.10 Base check.** AGT-32 `maak-integratie` on the base sha; you run `installeer` and then the snelle set (`build.md` "Gate-runner calls") in the integratieworktree, both in the background, `--basis` = `git rev-parse <featurebranch>`. **X9:** green → ACT-30.11; red or exit 2 → epic parked "basis rood na installatie"; disruption → once more, the second time parked.
9. **ACT-30.11 Task graph.** AGT-32 exports `.devloop/<epic>/graaf.json`; you run `itemplan.py graaf --export .devloop/<epic>/graaf.json [--hotspotlijst .devloop/hotspots.json]`. AGT-32 sets or removes `wacht-op-voorganger` from `wacht_op`. No new dependency, except a herstel- or antwoordtaak to its source task while that is not merged, and a waiting task to the hersteltaak of its voorgangerstest. Also after ACT-38.5 and ACT-30.13. **X10:** `geldig` → X12; otherwise epic parked "graaf ongeldig (X10)".
10. **X12 Size.** `taken_met_plan` ≤ 10, or label `grootte-akkoord` on the epic → PRC-37 (ACT-37.3). Otherwise epic parked "feature te groot (X12)"; no task starts.
11. **ACT-30.12 Move the base** (after a plan change with new commits on the planbranch). Wait for the outcome of the last ACT-37.11 and until no featureworktree exists; task merges wait. AGT-32: `git fetch origin`, `taak-merge --remote-bron <planbranch> --push`, label `vrijgave-open`; conflict: AGT-32 `maak-feature`, Neo repeats the merge and resolves, AGT-32 pushes and runs `opruim`. Then ACT-37.11 (`review.md`) and **X11:** green → ACT-30.13; red or disruption → the route of XP16, `vrijgave-open` stays. New Basis comment (marker line 1, `Basis: <sha>` line 2) only after a successful push. Second failure (second conflict, Neo stopped, push failed twice): epic parked "basis verzetten twee keer mislukt". No task starts on the new base while it is not green, except the hersteltaak of the integration gates.
12. **ACT-30.13 Release after a plan change** (AGT-32, on the strength of GOV-18): new tasks In Progress with `devloop`; touched parked tasks free via ACT-38.5; `vrijgave-open` off. Then ACT-30.11.

Jira unreachable: wait, tell Carlo, try again; after 2 failed attempts a direct question (GOV-37: opnieuw or pauzeren).

## Loop 1 in the loop session
A Loop 1 step during the build (planning, plan change) runs in this session with key `PLAN-<slice>` in every agent description; at most 2 Loop 1 agents while building or testing, up to 5 during stilstand. Its questions come as messages; the planning of that slice waits. A slice plan awaiting Carlo's approval gets simplicity-guard first (ACT-21.2): only plan, requirements and complexity budget; its summary line goes verbatim into the approval.
