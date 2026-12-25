---
name: testplan-economy
description: Turns acceptance criteria into a compact testplan table that extends existing tests first. Use for Trace in Loop 1 for the testplan rows of a slice spec (deel A), before the build for red tests per AC (ACT-39.7), and after the build for the AC-verification per group (ACT-39.11).
---

# Testplan economy

**Language:** the table, measure line and anything for a human are Dutch. Column names, actions UITBREIDEN, AANPASSEN, NIEUW and outcomes PASS, FAIL, ONZEKER verbatim.

## Purpose
Cover every criterion (AC-id `AC-n.m`) with as few new tests as possible. The testplan is the only thing about tests that reviewers read.

## Deel A: plan rows (Loop 1, one run per slice, no code)
**Input:** criteria and use cases of the slice, contract and class diagram. Write no files and no tests; rows go into your final message and the spec.
1. **Per criterion** one row: `AC-id | niveau | case-type`. Level: the lowest that proves it (unit, then integratie, then e2e for chain criteria). Case type: happy, grens, fout, only what the criterion or a risk names.

## Red tests before the build (ACT-39.7, in the run)
**Input:** spec and contract; of the implementatieplan (path in §1 of the spec) only "Gedeelde testdata" in §8; no production code, no builder reasoning (neither exists yet).
2. **Extend first.** Per AC: a case in the existing test file of that area (UITBREIDEN; AANPASSEN only when behaviour changes on purpose, with reason); NIEUW only if neither works. Target file and reason per row, one line.
   - **Shared test data:** set it up so that each werkpakket adds a **new** file in the folder the plan names, which the fixture reads whole; no fixed file has to grow. Where separation between organisations applies, a fixed test guards that every table has rows for two organisations; it reads the tables from the schema, so it names no table that does not exist yet. Every table counts except the names Atlas lists in §8; a table without an organisation column that is not on that list is red.
3. **Every AC at least one failing test.** Run them and show they are red **for the right reason**: the behaviour or module the contract fixes does not exist yet. A fault in the test itself (syntax, a path the contract does not name) is not red: repair it. A criterion that cannot be tested: stop and return the question.
4. Commit only test files as `test(<slice-id>): rode tests per AC`; report `red_sha`, the test files and per AC its test and `groen_na`: the id of the last werkpakket, in build order, that contributes to this AC according to the column WP of the spec (none named: empty, never a guess). Paths from the repo root, without `./`. The guarding test gets its own row in `per_ac` with ac `bewaking` and `groen_na` = the werkpakket after which it can be green (already green: empty); that test and the fixture are always in the list of test files, also when you did not change them this slice. No push. These files are fixed: the builder may not change them (extra tests only in new files).

## AC-verification after the build (ACT-39.11, per group)
One Trace agent per group of coherent criteria (per use case, or the same code or data), at most 3 at a time per machine over all slices. Input: spec, branch and the gates' outcome (reused: run no project test script and no full suite).
5. **Outcome per AC:** PASS, FAIL or ONZEKER (counts as FAIL), each with evidence: a test you read or a targeted test file you run, or code you read. Test the behaviour, not the builder's intent; also check design faithfulness (`conformity-check`). With UI: check the paginabrief and run the browser check when a browser is available, else ONZEKER with the reason.
6. Report only your group's ACs; the workflow merges the groups.

## Format
Table under `## Testplan` in your final message: `AC-id | niveau | case-type | actie | doelbestand | reden`. Below it the measure: UITBREIDEN : NIEUW : AANPASSEN and the expected net test lines. Report headings `## AC-n.m`.

## Limits
- Never change an existing test to make it green; AANPASSEN only with a reason from the criterion.
- Never below the criteria: every criterion has a test that can fail.
- Never "klaar" without output from a run (`verification-before-completion`).

## Validation
Every criterion exactly one row; extending before new; rows made before reading code; every AC red for the right reason before the build; every verification outcome with evidence.
