# Resume, pause and the usage limit (PRC-25)

## New session (ACT-25.1)
Only in a new session; compaction is no resume.
1. `python3 -I ~/.config/devloop/bin/limiet-poort.py sessie`. `bezet`: another loop session lives; tell Carlo and stop. FOUT: tell Carlo, stop.
2. Hoofdworktree on the base branch and clean; otherwise tell Carlo (direct).
3. `worktree-lifecycle.py controleer --repo <hoofdworktree> --basis <base branch>`; `plan-*` is skipped. A task with worktree data in Jira but no folder → ACT-37.4 again; a folder without a running task → tell Carlo, delete nothing.
4. Clean up an interrupted git operation in the hoofdworktree: a leftover `index.lock` only when no git process runs; abort an unfinished merge.
5. Restore the VR and BES counters: highest number in Jira (via AGT-32) and `.devloop/besluiten.md`, plus 1.
6. VR with status `aangenomen` are no open questions; send open GOV-48 messages again.
7. ACT-30.5 (`SKILL.md`).

## Same session
After `autoContinueAtUsageLimit` (recognise it as a resume) or the scheduled task of ACT-25.10: straight to ACT-30.5.

## Labels after an interruption (ACT-25.9)
First step of every ACT-30.5; ACT-37.8 runs it again before it declares stilstand.
1. Process waiting notifications and outcomes of agents and background commands first.
2. `limiet-poort.py stand`. Per task and epic AGT-32 removes `in-bouw` and `in-test` only for a key without a running agent or process and without an unprocessed outcome; such a task In Progress gets `herstel-voorrang`, and the interrupted round does not count. `in-eindcontrole` off only when, in addition, GOV-49 is not open (`overview.md`) and there is no `review-bezig` on the epic or feature PR.
3. Unknown key, unreadable `stand` or doubt: remove nothing, tell Carlo.
4. `gepauzeerd` off when the poort is not hard.
5. Local featurebranch ahead of origin: AGT-32 `git push -u origin <featurebranch>`.
6. An agent without SubagentStop is the last running item: schedule one CronCreate check at "last activity + limit" (none while one is scheduled).

A Loop 1 key `PLAN-<slice>` has no labels.

## Limiet-poort codes
Every Agent, SendMessage and Workflow call passes the hook. Read the code at the start of the refusal reason:
| Code | Action |
|---|---|
| `LIMIET-HARD` (with `resets_at`) | ACT-25.10 |
| `LIMIET-ZACHT` | the step waits for the end of a non-exempt agent, then returns via ACT-37.3, ACT-37.13 or the waiting step; no stilstand |
| `SESSIELOCK` | tell Carlo and stop |
| no code (hook error or time-out) | as soft: one retry after a minute; the second time tell Carlo and declare stilstand |

Ask `stand` before ACT-37.3 and ACT-37.13 to avoid refusals. AGT-32 is exempt and does not count in soft; in hard it may only finish a running list and record the pause.

## Pause for the limit (ACT-25.10)
1. Start no agent and place no review request; running agents finish their work.
2. AGT-32: label `gepauzeerd` and comment "gepauzeerd tot <T>" on every active epic.
3. Message to Carlo in the session.
4. **XH1** weekly limit with reset more than 24 h away? Yes: tell Carlo and pause (ACT-25.7). No: one CronCreate (local time) at `resets_at` + 1 min with "hervat de loop als `gepauzeerd` er nog staat"; then go idle.
Idempotent: message and scheduled task once while `gepauzeerd` stands.

## Pause and stop by Carlo (ACT-25.7, ACT-25.8)
- Pause: finish the current step, AGT-32 records the state, stop.
- Emergency stop: TaskStop on the agents and background commands you started, AGT-32 records the state.
- A closed session: Carlo resumes it himself.
