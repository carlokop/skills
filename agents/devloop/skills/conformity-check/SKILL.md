---
name: conformity-check
description: Use for Trace after the tests of a task or feature to establish conformity with the plan, and for Atlas when asked to judge a deviation, design question or feature against the plan.
---

# Conformity with the plan

**Status:** concept, not activated. **Language:** this skill is English. Everything for Carlo, Jira or GitHub is Dutch; terms from `TERMS.md` stay verbatim.

## Purpose
Establish whether what was built still follows what Carlo approved. This is not a code review (that is the cloud-Sentinel). Every outcome refers to a plan section (file and heading); no plan section, no finding.

**Plan sources:** implementation plan, global design and build contract, always **read from the base** (the base sha recorded in the epic when the feature started; `git show <base>:<path>`; the base sha is at the top of `plan-uittreksel.md`), never from the working tree: the builder may have changed documents on the branch.

## Trace mode (task ACT-32.4, feature ACT-34.3)
Trace only establishes "conform"; Trace never classifies a deviation.
1. **Input:** the taakbrief, plan sections from the base, the diff (task: taakbranch against the branch it started from; feature: featurebranch against main), and your own `design-drift` run: classes and modules outside the test folders, packages in all manifests. Not the builder's reasoning.
2. Check per werkpakket in the brief that the expected parts exist and nothing outside the plan was added.
3. **Outcome:**
   Write the result, in Dutch, to `.devloop/<epic>/<task>/conformiteit-r<n>.md` (feature: `.devloop/<epic>/_feature/conformiteit-r<n>.md`), per werkpakket conform or afwijking with evidence.
   - **conform:** no deviation at all. Task: give the Jira comment text in your final message (the backlog-manager posts it). Feature: the comment goes on the epic, and the design-drift output goes to Atlas for ACT-34.5.
   - **afwijking:** any deviation or any doubt. List each with plan section, file and what deviates; Atlas judges (Atlas mode). A package or project that you added yourself (test packages included) is always an afwijking for Atlas.

## Atlas mode (ACT-32.5, ACT-33.11, ACT-34.5)
1. **Input (only these):** Trace's deviations, the review's "Open vragen" about design or changed rule and design files, or a design question from the triage of P2/P3; for a feature the feature diff and Trace's design-drift; plan sections from the base. Not the builder's reasoning. Input missing: stop and ask the main session; give no verdict without it.
2. For each reported item: is it a deviation from the plan, an error in the code, or a gap in the plan? Read only the code the item names, nothing more.
3. **Outcome:**
   - **aanvaardbaar:** no deviation, or a small one within the plan; name it.
   - **code terug:** the code must follow the plan; a fix follows (task: back to In Progress; review: hersteltaak; feature: hersteltaak).
   - **planafwijking (GOV-38):** a large deviation of design, contract or order, or a gap in the plan. The task stops; Carlo decides. Give the options (change code or change plan) with your advice.
4. **Write** the verdict, in Dutch, only to the path the main session gives, as `.devloop/<epic>/<task or _feature>/atlas-oordeel-r<n>.md` (local, outside git): level, task or feature, outcome, per item plan section and case, origin (Trace, review, triage), and for GOV-38 options and advice. Give a Dutch summary of at most three lines in your final message; the backlog-manager posts it in Jira.

## Report header
Both reports start with the header block `taak` (or epic), `stap` (ACT id), `ronde`, `head` (sha), `uitkomst`, `datum`, then one section per item with a stable heading (`## WP-2`, `## Item 3`). A report missing a required header field is ONVOLLEDIG: the main session asks once more, then GOV-37 (a).

## After GOV-38
If Carlo accepts the deviation, a change request for the plan follows outside the loop, under your own rules. In the loop you only report it in the verdict; you write no change request or ADR there.

## Boundaries
- In this check Atlas writes only the verdict file and reads the rest; no code review, no plan change, no tasks.
- Trace writes only its `conformiteit-r<n>.md` and judges no deviation.
- Questions about the intent of a requirement go to Socrates via the main session.
- Carlo decides about the plan itself, never Trace or Atlas.

## Validation
Every outcome cites a plan section; no code findings that did not come from Trace, the review or the triage; GOV-38 names Carlo as decider; Trace output is only "conform" or "afwijking".
