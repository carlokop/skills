# Feature closing to Klaar voor merge (PRC-34)

Runs together with the overview (`overview.md`). `<FW>` = featureworktree `<H>/.worktrees/<E>-feature`; it exists only from ACT-34.10 to the end of ACT-34.3, and while it exists no task merge runs.

**XP18 Label `in-eindcontrole` on the epic?** No → step 1 and `overview.md`. Yes and a new head → finish the running step (an outcome for the old head does not count), then step 1. Yes, same head, no running agent or process of the epic key, no unprocessed outcome, GOV-49 not open and no `review-bezig` → resume at step 1 or at the step Jira and GitHub show. Otherwise nothing.

1. **ACT-34.1** AGT-32: `in-eindcontrole` on the epic; every task in the featurebranch (`git merge-base --is-ancestor`); export the epic description to `.devloop/<E>/<E>/item.md` and return the sha of the last comment with `vingerafdruk`, or `geen`.
2. **X8 DoD of the feature valid?** `geen` and no local copy (epic from before CHG-216) → step 3; Trace works as before, with `## AC-n` headings. Otherwise `itemplan.py vergelijk --controleer .devloop/<E>/<E>/item.md --commentaar <sha>`: match → step 3; anything else → epic parked "DoD van de feature ongeldig (X8)"; exit 2 → tell Carlo, the epic waits.
3. **ACT-34.10** AGT-32 `worktree-lifecycle.py maak-feature --repo <H> --epic <E> --branch <featurebranch> [--env-van <H>/.env]`; you `installeer`; AGT-32 `cd <FW> && git fetch origin && git merge --no-ff origin/<main>` (message `Merge origin/<main> in <featurebranch>` with trailers) and pushes; you `installeer` again. Conflict: AGT-32 aborts; **ACT-34.2** the builder (`in-bouw` on the epic, first free build place) redoes the merge in `<FW>`, resolves, commits; AGT-32 pushes; `installeer` again.
4. **ACT-34.3 Close the feature** (`in-test` on the epic):
   1. Trace, run 1 in `<FW>`, input the epic `item.md`: deel B per featurecriterion, featuretests (extend, new, or SKIP with a green test), run the parts without a browser, commit only test files; AGT-32 pushes.
   2. You run the volledige set (`build.md`, row ACT-34.3).
   3. The same Trace, resumed with SendMessage (a new Trace only for this run if it cannot be resumed): test fault or app fault; its own test fault it fixes once, then 4.2 again; per featurecriterion PASS, FAIL, SKIP or NIET GETEST with the gate-runner output (path and sha) as evidence; `conformity-check` Trace mode with the DoD of the feature; `design-drift`. Report `_feature/featuretest-r<n>.md` with headings `## <slice>-F<n>`; comment on the epic via AGT-32.
   Then AGT-32 `opruim --repo <H> --pad <FW>`, `in-test` off; ACT-37.3.
5. **X2 DoD reached?** every featurecriterion PASS or SKIP and the set GROEN → step 6. FAIL → ACT-34.4 `Bron: featuretest`. Set disruption (exit 3) or NIET GETEST by the environment: first time → 4.2 again; second time or exit 2 → epic parked. NIET GETEST for another reason counts as FAIL.
6. **ACT-34.5** Atlas (`conformity-check` Atlas mode): feature diff, Trace's design drift, plan sections from the base (`_feature/atlas-oordeel-r<n>.md`). aanvaardbaar → step 7; code terug → ACT-34.4 `Bron: atlas`; grote afwijking → epic parked.
7. **X7** An open antwoordtaak? Wait before step 9.
8. **ACT-34.6** AGT-32 pushes and opens the feature PR (not draft) with the Feature Brief (`status-report`).
9. **ACT-34.7** Security review via ACT-37.9 (`review.md`; label on the epic; `too_big` per ASM-255). A hersteltaak → "Herstel feature n" `Bron: securityreview`.
10. **ACT-34.11** AGT-32 reads the project CI; updates the Feature Brief with review and CI outcome. CI red → ACT-34.4 `Bron: ci`.
11. **ACT-34.8** Only when the overview is done (XO5) and no antwoordtaak is open: AGT-32 sets the tasks on Klaar voor merge, removes `in-eindcontrole`, posts the Klaar voor merge message; you show it. Then GOV-42: Carlo merges. Meanwhile PRC-30 picks up the next independent feature; on every run AGT-32 checks `gh pr view <n> --json state,mergeable,mergeStateStatus`.
    - `MERGED` → **ACT-34.9** AGT-32: tasks and epic Done; branches of stopped tasks pushed first; `opruim` of the remaining taakworktrees and the integratieworktree; task, feature and plan branches deleted.
    - not mergeable, or Carlo asks for changes → ACT-34.4 `Bron: conflict` or `Bron: carlo`.

**ACT-34.4** AGT-32 creates "Herstel feature n" under the epic, link `Herstel` to the epic, `herstel-voorrang`, own branch from the featurebranch, own PR to the featurebranch, first comment `Bron: <…>`; no second one for the same source while one is open. Then ACT-30.11 and the lanes. **X5:** featuretest, atlas, ci, conflict and carlo together 3 → epic parked. `integratiegates` and `voorgangerstest` count for the integration repair (3), `securityreview` separately (2). After the merge of a hersteltaak, XP18 restarts this process at step 1; ACT-34.3 runs the existing featuretests again (change them only if the hersteltaak changed the behaviour on purpose, with the reason).
