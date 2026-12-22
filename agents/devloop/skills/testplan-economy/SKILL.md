---
name: testplan-economy
description: Turns acceptance criteria into a compact testplan table that extends existing tests first. Use for Trace in Loop 1 for the testplan rows of a slice spec (deel A), before the build for the red tests per AC (ACT-39.7), and after the build for the AC-verification per group (ACT-39.11).
---

# Testplan economy

**Language:** the table, the measure line and anything for a human are Dutch. Keep the column names, the actions UITBREIDEN, AANPASSEN, NIEUW and the outcomes PASS, FAIL, ONZEKER verbatim.

## Purpose
Cover every criterion (AC-id `AC-n.m`) with as few new tests as possible. The testplan is the only thing about tests that reviewers read.

## Deel A: plan rows (Loop 1, one run per slice, no code)
**Input:** the criteria and use cases of the slice, contract and class diagram. Write no files and no tests; the rows go into your final message and into the spec.
1. **Per criterion** one row: `AC-id | niveau | case-type`. Level: the lowest that proves it (unit, then integratie, then e2e for chain criteria). Case type: happy, grens, fout, only what the criterion or a risk names.

## Red tests before the build (ACT-39.7, in the run)
**Input:** the spec and the contract; no production code (it does not exist yet). The builder's reasoning does not exist either.
2. **Extend first.** For each AC: a case in the existing test file of that area (UITBREIDEN; AANPASSEN only when the behaviour changes on purpose, with the reason); NIEUW only if neither works. Target file and reason per row, one line.
3. **Every AC at least one failing test.** Run them and show they are red **for the right reason**: the behaviour or module that the contract fixes does not exist yet. A fault in the test itself (syntax, a path the contract does not name) is not red: repair it. A criterion that cannot be tested: stop and return the question.
4. Commit only test files as `test(SL-n): rode tests per AC` and report `red_sha`, the test files and per AC its test. No push. These files are fixed: the builder may not change them (extra tests only in new files).

## AC-verification after the build (ACT-39.11, per group)
One Trace agent per group of coherent criteria (per use case, or the same code or data), at most 3 at a time per machine over all slices. Input: the spec, the branch and the outcome of the gates (reused: run no project test script and no full suite yourself).
5. **Outcome per AC:** PASS, FAIL or ONZEKER (counts as FAIL), each with evidence: a test you read or a targeted test file you run, or code you read. Test the behaviour, not the builder's intent; also check design faithfulness (`conformity-check`). With UI: check the paginabrief and run the browser check when a browser is available, else ONZEKER with the reason.
6. Report only the ACs of your group; the workflow merges the groups into one list. Note duration and tokens per group (OPEN-245).

## Format
Table under `## Testplan` in your final message: `AC-id | niveau | case-type | actie | doelbestand | reden`. Below it the measure: UITBREIDEN : NIEUW : AANPASSEN and the expected net test lines. Report headings `## AC-n.m`.

## Limits
- Never change an existing test to make it green; AANPASSEN only with a reason from the criterion.
- Never below the criteria: every criterion has a test that can fail.
- Never "klaar" without output from a run (`verification-before-completion`).

## Validation
Every criterion has exactly one row; extending before new; the rows made before reading code; every AC red for the right reason before the build; every verification outcome with evidence.
