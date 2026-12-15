---
name: simplicity-review
description: Checks a slice plan, extension or architecture choice for overengineering and scope before Carlo's approval of the plan. Use for simplicity-guard in plan mode (Loop 1, ACT-21.2).
---

# Simplicity review (plan mode)

**Status:** concept in staging.
**Language:** findings and the summary line go to Carlo in the approval of the plan (GOV-31): write them in Dutch. Keep the verdict labels SCHRAPPEN, VEREENVOUDIGEN, RECHTVAARDIGEN, OK verbatim.

## Purpose
Find overengineering early without damaging quality. No case, no finding: every finding names the concrete case (plan element, or file:line) and why it is not needed. The review is independent: the author explains nothing; you only get the documents.

Plan mode is the only mode. There is no testplan review and no per-task review.

## When and input
- When: a slice plan, an extension or an architecture choice, before GOV-31 (ACT-21.2).
- Input: the plan, the requirements, the "simplest alternative", the complexity budget.

## Questions
- Can every plan element be traced to a requirement or a risk?
- Ladder: does it already exist, can it be smaller, can it wait?
- Speculative generality; an irreversible choice made too early; slice quality; reuse.
- Complexity budget: new dependencies, services, tables, layers. Default zero.

## Verdict per finding
- **SCHRAPPEN:** does not belong; give the case.
- **VEREENVOUDIGEN:** can be done with less; say how in one sentence.
- **RECHTVAARDIGEN:** unclear why; the author must justify it.
- **OK:** only in the summary line, not per element.

End with one line: `eenvoudscheck: n schrappen, n vereenvoudigen, n te rechtvaardigen`. Also write `onderengineering: ja of nee` with the case: an acceptance criterion the plan leaves without a test, or a missing untouchable requirement. Underengineering is measured too.

## Untouchable (never remove)
Security, accessibility, backup and rollback, minimal observability, the Definition of Done, and tests for acceptance criteria. Never minimise below the number of tests the criteria require. The ladder applies to production code, not to tests the criteria require.

## Limits
Read only; change nothing. If you and the author disagree, neither decides: Carlo decides in the plan approval (GOV-31).

## Validation
Every finding has a case with a reference; no finding touches an untouchable requirement; the summary line is present; no testplan or task findings.
