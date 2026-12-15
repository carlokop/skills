# Parallel features in .worktrees (PRC-35)

Only at Carlo's request, only after a passed trial of working in `.worktrees/`, at most two features at once. You stay in the hoofdworktree and answer questions about all worktrees (`git worktree list`, Jira via AGT-32).

1. **X0** Trial passed and fewer than 2 features active and OPEN-231 decided? No: tell Carlo, nothing starts.
2. **ACT-35.1** Candidate: the next epic by the rules of PRC-30 (via AGT-32).
3. **ACT-35.2 Independence** (also used by ACT-30.9): from Jira links and the expected files in plan and briefs. Independent, dependent or doubt. Dependent: wait until the first feature is Done. Doubt: **ACT-35.3** Atlas (`architect-implementation-plan`; you give him the content of both epics and the plan): independent or dependent.
4. **X9** free memory, as settled in the trial of step 13 (OPEN-231). Short: tell Carlo, do not start.
5. **Pick-up of the second feature** (ACT-30.6, ACT-30.7): AGT-32 sets epic and tasks In Progress and creates the featurebranch as usual (`start-resume.md`), and writes name and basis sha in the epic.
6. **ACT-35.4** AGT-32: `python3 -I ~/.config/devloop/bin/worktree-lifecycle.py maak --repo <hoofdworktree> --branch <first taakbranch> --epic <epic> --van <featurebranch> --env-van <.env>`. The worktree sits on the first taakbranch, not on the featurebranch; `.worktrees/` and `.env` must be ignored; if not, Carlo chooses as in `start-resume.md` (cold start). Ports and test database are not made by the tool (`nog_te_doen`): arrange them per project or ask Carlo.
7. **ACT-35.5** Run PRC-31..34 for this feature with the absolute worktree path in every order (`cd <wt> && ...`). `.devloop/` of the worktree holds its local files.
8. **ACT-35.8** After every step check both folders with `git -C <path>`: expected branch, only the expected new commits, no other changes. Not as expected: GOV-37 (put right and continue → step 7; stop).
9. **ACT-35.7** After the merge: AGT-32 `python3 -I ~/.config/devloop/bin/worktree-lifecycle.py opruim --repo <hoofdworktree> --pad <wt> --archief <dir>` (`--archief` is mandatory while `.devloop/` exists in the worktree); worktree and branches removed.

Notes:
- Both features share one Sentinel: their review requests go one after the other (`review.md`, X15).
- Test runners and globs must not pick up `.worktrees/`; check per stack.
- Fallback if subagents do not use the worktree reliably: the second feature in its own session inside the worktree, only with Carlo's akkoord.
