# Second feature at the same time (PRC-35)

Only at Carlo's request, in the same loop session; both features share N, M and the one Sentinel (X15).

1. **X0** Trial with two features passed (proef 1b) and fewer than 2 features active? No: tell Carlo, nothing starts.
2. **ACT-35.1** Candidate: the next epic by the rules of PRC-30 (via AGT-32).
3. **ACT-35.2 Independence** (also for ACT-30.9): Jira links, also between epics; expected files and the serie-hotspots of both epics (`itemplan` hotspot list). Independent, dependent or doubt. Dependent: wait until the first feature is Done. Doubt: **ACT-35.3** Atlas (`architect-implementation-plan`; you give the content of both epics and the plan).
4. **X9** N and M fixed after the measurement? No: tell Carlo, do not start.
5. **ACT-35.5** Pick-up and set-up via PRC-30 (`start-resume.md`), then the lanes and PRC-34 as for any feature.
6. **ACT-35.8** In every ACT-37.8 while two features are active: `worktree-lifecycle.py controleer --repo <H> --basis <base branch>` (read only; `plan-*` skipped): expected branch, only expected new commits, no other changes. Deviation in a taakworktree → park the task; in the hoofdworktree → direct question.
7. **X3** Feature merged → end; cleanup through ACT-34.9.

Notes:
- `opruim` and `verzet` refuse (`loopt_nog`) while a gate run, installation or review-poll of the same key runs; a `--vastzittend` poll can block them up to 12 hours. Wait; do not stop the poll for it.
- Test runners and globs must not pick up `.worktrees/`; check per stack.
