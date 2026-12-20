---
name: risk-triggers
description: Decides whether a task, diff or question hits a risk trigger and what follows. Use for Morpheus in the item or taakbrief and when judging the risk of a question, for Atlas for technical risk, and in the main session before applying a recommended choice.
---

# Risk triggers

**Language:** output that reaches Carlo or Jira is Dutch.

## Purpose
A clear yes or no with a reason per task, diff or question. A missed trigger costs more than an extra check; doubt means yes.

## Triggers
1. Auth or payments.
2. Database migrations.
3. Secrets or configuration.
4. New dependency (outside the complexity budget unless approved).
5. Public API or contract change.
6. Infra or CI.

## Consequence
- A trigger makes the task a risk task: after a passed code review its task-PR also gets a security review from the cloud Sentinel (ACT-33.14). Rework uses a heavier model, within the model limit.
- **A contract change or a new dependency is always a plan change for Carlo (GOV-38); in Loop 2 the task is parked.** A new public endpoint that implements an approved contract is trigger 5 (security review) but no plan change.
- Only Carlo accepts an open security risk (GOV-47).
- For a question (ACT-27.8): a risky or irreversible choice is a hard question: the task is parked, no choice is applied.

## Not in this list
Tenant isolation, RLS, detailed authorisation, schema change and performance work are no separate trigger. They are reasons to choose Neo-diep (see `task-brief`). Tenant isolation and RLS are deliberately no trigger: such a task gets no separate security review on its task-PR; the list is not extended. Extending it is Carlo's decision.

## Who uses it
- **Morpheus:** triggers in the item or taakbrief (`risico_triggers`), with reason; and the risk of a question (ACT-27.8).
- **Atlas:** only technical risk (architecture, contract, migration, dependency).
- **main session:** before applying a recommended choice; and when a diff hits a trigger the taakbrief did not name: tell Carlo, do not decide yourself.

## Output
`trigger: ja of nee` · numbers · reason in one sentence with a reference · consequence.

## Validation
All six triggers are checked and the output shows it, also for "nee".
