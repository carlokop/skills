# Test lane (PRC-37 with PRC-32)

Trace works after the build, in the taakworktree `<W>`, in one session for ACT-32.2 and ACT-32.4. Paths as in `build.md`.

1. **ACT-37.13 Choose.** XP6: a task in Tests without `in-test` or `wacht-op-voorganger`, by queue order, and fewer than M `in-test`? No → ACT-37.8. Yes → `limiet-poort stand`: normal, or soft with no other agent → step 2; soft with a running agent → wait for its end, then step 1; hard → ACT-25.10.
2. **ACT-32.1** (in M2, M3 or its own order): AGT-32 sets `in-test` and checks that `<W>` is on the taakbranch; no `git switch`. Dirty: work rule 10.
3. **ACT-32.2** Trace in the background (Jira key in the description): `task-brief-trace-r<n>.md` (deel A from Loop 1), `<W>`; deel B after reading code and tests; then tests, including one voorgangerstest per row `voorganger <item-ID>` (real code of the predecessor, no mock); commit the tests; `testrapport-r<n>.md`. A task without plan: Trace makes deel A from the criteria first, without reading the builder's code.
4. **XP11 Outcome:**
   - geslaagd → write `.devloop/<E>/<T>/test-r<n>.json` (`agent_id`, `uitkomst`, `head`), then resume the same Trace with SendMessage for step 6;
   - FAIL, or NIET GETEST not caused by the environment: fewer than 3 → ACT-37.6 (own order: In Progress, `herstel-voorrang`, `in-test` off, reason, round, start step bouwronde); 3 times → park;
   - NIET GETEST by the environment, or Trace stopped or crashed: fewer than 3 → `in-test` off, step 1; 3 times → park;
   - FAIL-VOORGANGER only → step 5;
   - twijfel (both follow the plan and it still fails, or unclear where) → `in-test` off, ACT-32.5 with the finding;
   - gemengd (FAIL and FAIL-VOORGANGER) → step 5 (1)-(3) now, and ACT-37.6 for the task's own fault; before its next test round it waits for the hersteltaak.
5. **Route FAIL-VOORGANGER.** Trace has committed the failing voorgangerstest. (1) AGT-32: `in-test` off, task stays in Tests with `wacht-op-voorganger`. (2) ACT-34.4: "Herstel feature n" with `Bron: voorgangerstest <item-ID>`, `herstel-voorrang`, criterion = test path, command and output; an open hersteltaak with that source: no second one, link to it. (3) Link "taak wordt geblokkeerd door hersteltaak"; ACT-30.11 accepts it. (4) After the hersteltaak is merged and the integration gates are green, ACT-33.13 removes `wacht-op-voorganger`. (5) **ACT-32.8:** AGT-32 merges the featurebranch into the taakbranch in `<W>` (`git merge --no-ff`, never update-ref); you run the gates (`build.md`, row ACT-32.8). Conflict → ACT-33.12; red → ACT-37.6; green → step 1 and ACT-32.2 again. (6) This round does not count for "tests 3"; the limit is that of the integration repair (3 hersteltaken), then the epic is parked.
6. **ACT-32.4** (same Trace, SendMessage; a new Trace only for this step if the agent is gone or the session is new): `conformity-check` Trace mode against the brief and the plan documents at the base sha. **XP12:** conform → M3 (`in-test` off, ACT-32.7 In Review, ACT-32.6 push and task PR, ACT-33.15 if chosen); afwijking or doubt → own order `in-test` off, then ACT-32.5.
7. **ACT-32.5** Atlas (`conformity-check` Atlas mode; Trace's findings, plan sections from the base; `atlas-oordeel-r<n>.md`; Dutch summary to Jira via AGT-32). **XP13:**
   - aanvaardbaar (only if no successor relies on the touched signature) → M3;
   - code terug → ACT-37.6;
   - grote afwijking, or an other epic uses the signature → park (plan change);
   - fout in de voorganger → step 5.
   For a failing test "aanvaardbaar" means code terug.

**Interruption between ACT-32.2 and ACT-32.4:** the task stays in Tests; ACT-25.9 removes `in-test`. When ACT-37.13 picks it again: a `test-r<n>.json` with the same head → step 2 and then straight to step 6 (SendMessage to that `agent_id`, else a new Trace); otherwise step 3 again. The interrupted round counts neither for "tests 3" nor for "Trace-uitval 3".
