---
name: risk-triggers
description: Decides whether a task, diff or question hits a risk trigger and what follows. Use for Atlas on technical risk, and in the main session for the risk of a question (ACT-27.5) and before applying a recommended choice.
---

# Risk triggers

**Language:** output reaching Carlo or Jira is Dutch.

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
- A trigger makes a risk task: after a passed code review its task-PR also gets a security review from the cloud Sentinel (ACT-33.14). In the slice loop every fix round runs on Neo-diep; the model limit is in register GOV-46.
- **A contract change or new dependency is always a plan change for Carlo (GOV-38); in Loop 2 the task is parked.** A new public endpoint implementing an approved contract is trigger 5 (security review), no plan change.
- Only Carlo accepts an open security risk (GOV-47).
- For a question (ACT-27.5, gateway XV2): a risky or irreversible choice is a hard question: task parked, no choice applied.

## Not in this list
Tenant isolation, RLS, detailed authorisation, a migration with existing data and performance work with real measurements are no separate trigger. They make a work package `oordeel` (built by Neo-diep), with the other points of the criterion in `architect-implementation-plan`. Tenant isolation and RLS are deliberately no trigger: such a task gets no separate security review on its task-PR; the list is not extended. Extending it is Carlo's decision.

## Who uses it
- **Atlas:** only technical risk (architecture, contract, migration, dependency).
- **main session:** before applying a recommended choice; and when a diff hits a trigger the taakbrief did not name: tell Carlo, do not decide.

## Output
`trigger: ja of nee` · numbers · reason in one sentence with a reference · consequence.

## Validation
All six triggers checked and shown, also for "nee".
