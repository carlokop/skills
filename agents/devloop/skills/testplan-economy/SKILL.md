---
name: testplan-economy
description: Turns acceptance criteria into a compact testplan table that extends existing tests first. Use for Trace in Loop 1 for deel A of a slice (ACT-02.63), and after the build for deel B and the tests of a task (ACT-32.2) or of the feature (ACT-34.3).
---

# Testplan economy

**Language:** the table, the measure line and anything for Jira or Carlo are Dutch. Keep the column names, the actions UITBREIDEN, AANPASSEN, NIEUW, SKIP and the outcomes PASS, FAIL, FAIL-VOORGANGER, SKIP, NIET GETEST verbatim.

## Purpose
Cover every criterion with as few new tests as possible. The testplan is the only thing about tests that reviewers read.

## Deel A: plan rows (Loop 1, ACT-02.63; one run per slice, no code)
**Input:** the items' criteria and "Afhankelijk van" lines, the use cases of the slice, §8 of the plan, contract and class diagram (also of another slice a predecessor is in). Write no files and no tests; the rows go into your final message.
1. **Per criterion** one row: `AC-id | niveau | case-type`. Level: the lowest that proves it (unit, then integratie, then e2e for chain criteria). Case type: happy, grens, fout, only what the criterion or a risk names.
2. **Per line "Afhankelijk van: <item-ID>"** (not `geen`) exactly one row with AC-id `voorganger <item-ID>`: a content dependency → niveau integratie, a case type and one line of scenario in which the task uses the real code of the predecessor (derived from the reason and the signature; a frontend task on its backend task: a contract test without browser); a dependency on shared files or the order of PRC-36 → niveau `n.v.t.` with the reason in the column `case-type` (without a reason `itemplan` rejects the row). "Mag parallel met" gets no row.
3. **Feature criteria:** one row per AC of the slice's use cases that is no task criterion, and per §8 scenario marked `feature`; source the AC-ID or `<UC-NN> §8 S<n>`. Morpheus places them in the epic item.

## Deel B: actions (after the build)
**Task (ACT-32.2):** in the taakworktree, input `task-brief-trace-r<n>.md` (deel A included) and the existing tests, including the builder's. A task without deel A: make the rows from the criteria first, before reading code or tests. No reasoning from the builder.
4. **Needed?** Already covered by an existing test? SKIP, only with a reference to that test, only if it exists and is green (run it); for a voorgangersrij only a test that uses the real code of the predecessor without mock.
5. **Extend first.** UITBREIDEN (or AANPASSEN when the behaviour changes on purpose, with the reason); NIEUW only if neither works.
6. Target file and reason per row, one line. Then write, run and commit the tests.
7. **Outcome per row:** PASS; FAIL (fault in the task); FAIL-VOORGANGER only when the predecessor strictly deviates from its own AC, contract or class diagram: commit the failing voorgangerstest; NIET GETEST by the environment (say so; it is a disruption, not a fail) or for another reason (counts as FAIL). Both follow the plan and it still fails, or unclear where: report "twijfel". FAIL and FAIL-VOORGANGER in one round: report "gemengd". A predecessor in another epic counts only if its code is in the base of the featurebranch.

**Feature (ACT-34.3):** in the featureworktree, input the epic item. Per featurecriterion deel B, featuretests, run the parts without browser, commit only test files. After the main session's full gate run: test fault or app fault; fix your own test fault once; then per featurecriterion PASS, FAIL, SKIP or NIET GETEST with the gate-runner output (path and sha) as evidence.

## Format
Table under `## Testplan` in your final message and in the report: `AC-id | niveau | case-type | actie | doelbestand | reden`. Below it the measure: UITBREIDEN : NIEUW : AANPASSEN and the expected net test lines. Report headings `## AC-n`, `## voorganger <item-ID>`, `## <slice>-F<n>`.

## Limits
- Never change an existing test to make it green; AANPASSEN only with a reason from the criterion.
- Never below the criteria: every criterion has a test that can fail.
- No mock of a predecessor in a voorgangerstest.
- A criterion that cannot be tested: stop and return the question.

## Validation
Every criterion and every dependency has exactly one row; extending before new; deel A made before reading code or tests; every SKIP points to an existing green test; no mock in a voorgangerstest.
