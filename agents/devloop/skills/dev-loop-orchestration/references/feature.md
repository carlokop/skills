# Feature integration to Klaar voor merge (PRC-34)

Starts when all tasks of the feature (hersteltaken excluded) have `review-geslaagd`. On resume, start at the step after the last one recorded in Jira.

1. **ACT-34.1** AGT-32 checks that all tasks are in the featurebranch.
2. **ACT-34.10** AGT-32 checks out the featurebranch, runs `git merge --no-ff main` (message `Merge main in <featurebranch>`) and pushes. Conflict: ACT-34.2, Neo resolves, then this step again.
3. **ACT-34.3** `memory-check`, then Trace: featuretest on the featurebranch (checked out only here) against the criteria of all tasks, with evidence (`_feature/featuretest-r<n>.md`); `design-drift` for Atlas; comment on the epic via AGT-32. Failed: step 9.
4. **ACT-34.5** Atlas (`conformity-check`, Atlas mode, feature input): feature diff, Trace's design drift, plan sections from the basis (`_feature/atlas-oordeel-r<n>.md`). aanvaardbaar → step 5; code terug → step 9; planafwijking → GOV-38 (accept → step 5; code back → step 9; plan change or stop → `escalation.md`). After an accepted deviation, Atlas writes a change request for the plan outside the loop.
5. **ACT-34.6** AGT-32 pushes and opens the feature-PR to main, not as draft, with the Feature Brief (`status-report`; every claim points to a Jira comment, review or `local-files.md` report heading).
6. **ACT-34.7** You run PRC-33 with type `security` (`review.md`; the label goes on the epic). Passed or skipped (GOV-37 d) → step 7; a repair → "Herstel feature n" (`review.md` step 8), then step 1 again. More than 4000 changed lines: GOV-37 (d). Skipped: before step 8 AGT-32 updates the Feature Brief in the PR and the message to Carlo so they say "securityreview overgeslagen (besluit Carlo)" instead of "geslaagd".
7. **ACT-34.11** AGT-32 reads the project CI on the feature-PR. Red → step 9.
8. **ACT-34.8** Green: AGT-32 sets the tasks on Klaar voor merge and notifies Carlo with the PR link (`notify`, Dutch). Then GOV-42: Carlo reviews and merges. Meanwhile PRC-30 picks up the next independent feature (`start-resume.md`); on every PRC-30 run AGT-32 checks the PR: `gh pr view <n> --json state,mergeable`.
   - `state: MERGED`: **ACT-34.9** AGT-32 sets tasks and epic Done, removes the branches, cleans a worktree (`parallel.md`); then PRC-30.
   - Not mergeable (conflict with main), or Carlo asks for changes: step 9. A hersteltaak stays within the feature's scope; new work is a wish for Loop 1.
9. **ACT-34.4** AGT-32 creates "Herstel feature n" under the epic, linked `Herstel` to the epic, own branch from the featurebranch, own PR to the featurebranch; source in the description (featuretest, Atlas, CI, conflict with main, Carlo, review). X5: fewer than 3 failures from featuretest, Atlas, CI or Carlo → PRC-31..33 for the hersteltaak, then step 1; 3 → GOV-37 (extra round: counter restarts; stop: plan via Loop 1). Hersteltaken from the feature-PR review count as its herstelrondes (max 2, `review.md`).
