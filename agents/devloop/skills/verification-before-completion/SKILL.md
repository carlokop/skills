---
name: verification-before-completion
description: Forbids "klaar", "geslaagd" or "werkt" without output from a check that ran, and records evidence per criterion. Use for Neo, Neo-licht and Neo-diep before delivery and for Trace in the test report.
---

# Verification before "done"

**Language:** reports, final messages and Jira text are Dutch.

## Purpose
Every claim about work has evidence from a check that ran in this session. What did not run, you report as not run.

## Rule
Before you report that something is done, passed, fixed or checked:
1. Run the check: the task's tests, then the project's build, lint and type check (existing scripts or commands, never `--no-verify`).
2. Read the output, not your expectation. One failed or skipped check is not "done".
3. Record: command, result (passed and failed counts, exit code) and the commit you ran on.
4. A check that could not run (no browser, environment problem, missing script): say so, with reason and consequence. "Niet getest" is an allowed result and not a pass.

## Per role
- **Developer:** in your final message, per command the result, with branch and commit; no "tests pass" unless you ran them after the last change. Changing an existing test to make it green is not verification.
- **Trace:** in the local report `.devloop/<epic>/<taak>/testrapport-r<n>.md` (outside git; header block and one section per criterion and per `voorganger <item-ID>`): per row PASS, FAIL, FAIL-VOORGANGER, SKIP (only with a reference to an existing, green test) or NIET GETEST, with evidence (test name, command and output, or the manual steps) and the commit. The verdict on top follows from the rows: one row not tested or failed is no PASS.
- **Exception, feature closing (ACT-34.3):** the main session runs the full set with the gate-runner; its output (log path and sha) counts as evidence for Trace, without running the set again.

## Limits
Run no checks with credentials or against staging or production. If a check is destructive or expensive (full e2e), run the targeted tests first and report that the rest runs in CI.

## Validation
Every claim in the report has a reference; no claim about a commit that is not the latest; NIET GETEST is explicit where something did not run, and counts as failed.
