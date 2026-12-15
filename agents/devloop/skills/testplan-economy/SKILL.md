---
name: testplan-economy
description: Turns the acceptance criteria of a taakbrief into a compact testplan table that extends existing tests first. Use for Trace when testing a task after the build (ACT-32.2), before writing tests.
---

# Testplan economy

**Status:** concept in staging.
**Language:** the table, the measure line and anything that goes to Jira or Carlo are Dutch. Keep the column names and the actions UITBREIDEN, AANPASSEN, NIEUW, SKIP verbatim.

## Purpose
Cover every criterion with as few new tests as possible. The testplan is the only thing about tests that reviewers read.

## When
After the build: the task is in status Tests and you are on its taakbranch (ACT-32.2). Order: first the plan from the criteria, without reading the builder's code; then read code and tests; then write, run and commit the tests.

## Input
`task-brief.md` (criteria AC-n, expected files, stack) and the **existing tests** in the repo, including the builder's tests on the taakbranch. No reasoning from the builder. Write the plan rows from the criteria; do not read production code to write the plan. Reading test code is allowed and needed to see what is covered.

## Steps
1. One row per criterion. No criterion without a row.
2. **Needed?** Is the criterion already covered by an existing test? Then SKIP, only with a reference to that test, and only if it exists and is green (run it).
3. **Extend first.** If an existing test can take the criterion, choose UITBREIDEN (or AANPASSEN if the behaviour changes on purpose, with the reason). NIEUW only if neither works.
4. **Level:** the lowest level that proves the criterion: unit, then integration, then e2e. E2e only when the criterion is about the chain.
5. **Case type:** happy, grens, fout; only the boundary and error cases the criterion or a risk names.
6. Target file and reason per row, one line.

## Format
Table under `## Testplan` in your final message (and in the local report if the caller names one, outside git):
`AC-id | niveau | case-type | actie | doelbestand | reden`.
Below the table the measure: count UITBREIDEN : NIEUW : AANPASSEN and the expected net test lines.

## Limits
- Never change an existing test to make it green; AANPASSEN only with a reason from the criterion.
- Never minimise below the criteria: every criterion has at least one test that can fail.
- A criterion that cannot be tested: stop and return the question to the caller.

## Validation
Every criterion has a row; extending comes before new; no test that cannot fail; no production code read to write the plan; every SKIP points to an existing green test; plan made after the build, not before.
