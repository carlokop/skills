# Build per task (PRC-31)

Per task, in Jira order (a dependent task after its predecessor). Files and rounds: `local-files.md`.

1. **ACT-31.1** Next task: In Progress without `geblokkeerd`. None left: ACT-31.8, tell Trace the tasks are ready (PRC-32, `test.md`). Run `memory-check` first; short: wait; still short after 1 hour: GOV-37. Tool missing: tell Carlo and ask whether to continue.
2. **ACT-31.2** AGT-32 creates the taakbranch, or checks it out if it exists, in the hoofdworktree; name in Jira. Start point: the featurebranch, or the branch of the predecessor ("wordt geblokkeerd door"). A hersteltaak before the merge of its task: the branch of the original task. Checkout fails on Carlo's uncommitted changes: stop and tell him.
3. **ACT-31.3** Write `plan-uittreksel.md` once per task, unchanged from the basis with the basis sha on top: plan sections, requirements, `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, the conventions file, the NFR and ADR texts the task refers to. If the task needs a new package, add the package list with versions from plan or conventions (you own this list; versions you look up are marked as proposal). Get the Jira task, its subtasks (checklist only) and comments via AGT-32 (`jira-taak-r<n>.md`) and pass them to task-planner with the round. Store the brief verbatim as `task-brief-r<n>.md`.
4. **Check the brief fields** before use; a value outside the list goes back to the planner:
   - `skills_required`: only from the allowlist in `task-brief`; `impeccable` if and only if `ui_impact` is minor or major.
   - `controlecommando`: only `package.json` scripts, the standard .NET commands, or (other stack) commands named in the project's `AGENTS.md` or `CLAUDE.md`, all read from the basis.
   - `risico_triggers` within the six of `risk-triggers`; `developer_variant` one of the three; `stack` `dotnet`, `nextjs` or `overig` (`overig`: no stack skill exists, tell Carlo; commands from `AGENTS.md`/`CLAUDE.md`).
   - `pakketten`: equal to or part of the list Carlo approved.
   - `developer_variant` for round 3 and for an extra round after GOV-37 (b): `neo-diep` (within the model limit). If the planner chose otherwise, send it back.
5. **X2 DoR** = the validation of `task-brief`: numbered testable criteria, expected files, `stack`, `ui_impact`, `skills_required`, carry-over, no unanswered blocking question, fits one session. `omvang` above about 400 lines is only a signal (the review then runs in parts). Not ready: ACT-31.4, question via PRC-27 (`escalation.md`); AGT-32 sets `geblokkeerd` and removes it after the answer; then step 3. Does not fit one session: back to Loop 1 (Atlas).
6. **Ready gate.** While `goedkeuring_gebruiker` is `open` (criteria the planner derived or proposed, or a package list), the build does not start: ask Carlo (ACT-31.4). After his akkoord only you record "AC en pakketten goedgekeurd <datum>": AGT-32 puts it as a comment on the task, and you log it with `decision-log`. The stored brief stays verbatim.
7. **X8** `ui_impact` minor or major: PRC-36 (`ui-route.md`); afterwards straight to step 11. Not for a backend task marked "na akkoord frontend": it is built here (step 8), then, after step 10 and before step 11, gets UI gates and design review (`ui-route.md`, last part).
8. **ACT-31.5** Builder from `developer_variant`, standard order (`SKILL.md`). Commits on the taakbranch, no push.
9. **X9 Stopped?** First the reason:
   - schema, contract or package outside the plan: GOV-38 (accept or code back: step 8; plan change or stop: see `escalation.md`).
   - another stop, crash, time-out, memory or token shortage is a disruption, not a round: ACT-31.10, replan with the next variant. Neo-licht → Neo (example or check command does not fit). Neo → Neo-diep (two fix attempts failed, unclear cause, auth/authorisation, RLS/tenant isolation, a migration with data, measured performance work, or round 3): directly, within the model limit; GOV-46 only for a model above that limit. Neo-diep stops: GOV-37 with summary. 3 replans: GOV-37.
10. **ACT-31.6** `memory-check`, then `gate-runner run --worktree <path> --brief task-brief-r<n>.md --basis <basis sha> --log-dir .devloop/<epic>/<taak>/gates-r<n>`. Secret scan (`gitleaks`) and coverage, when gate-runner does not cover them: run them yourself and add the result; if one cannot run, write "niet gemeten". Result INFRA: disruption (step 9). Red: back to step 3 (new taakbrief, next round number; the old `gates-r<n>` stays); red 3 times: GOV-37.
11. **ACT-31.7** Green: AGT-32 sets Tests with the comment from the builder's final message (branch, commit, samenvatting) and the gate result. Next task: step 1.

GOV-37 here: extra round (back to step 8, counter restarts) or stop/plan change (`escalation.md`).
