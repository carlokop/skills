---
name: conformity-check
description: Use for Trace after the tests of a task or feature to establish conformity with the taakbrief and the plan, and for Atlas when asked to judge a deviation, design question, failing voorgangerstest or feature against the plan.
---

# Conformity with the plan

**Language:** this skill is English. Everything for Carlo, Jira or GitHub is Dutch; terms from `TERMS.md` stay verbatim.

## Purpose
Establish whether what was built still follows what Carlo approved. This is not a code review (that is the cloud Sentinel). Every outcome refers to a plan source (file and heading, or a brief field); no source, no finding.

**Plan sources:** the taakbrief (made from the item with a valid vingerafdruk) and the plan documents (class diagram, implementation plan, contract), always **read at the base sha** (`git show <base>:<path>`; the base sha is line 2 (`Basis: <sha>`) of the last Basis comment on the epic), never from the working tree.

## Trace mode (task ACT-32.4, feature ACT-34.3)
Trace only establishes "conform"; Trace never classifies a deviation.
1. **Input:** the taakbrief, plan sections at the base sha, the diff (task: taakbranch against its start sha; feature: featurebranch against main), your own `design-drift` run (classes and modules outside test folders, packages in all manifests). Not the builder's reasoning.
2. **Task:** check the classes and methods of the brief against the diff; touched files against `verwachte_bestanden`; a touched hotspot outside `hotspots` is a deviation; the extra DoD points (a DoD point that is a gate is the gate-runner's). A changed signature with `gebruikt_door`: name those successors.
3. **Feature:** check every featurecriterion of the DoD of the feature against its featuretests, and that no voorgangerstest mocks its predecessor.
4. **Outcome**, in Dutch, in `.devloop/<epic>/<taak>/conformiteit-r<n>.md` (feature: `_feature/conformiteit-r<n>.md`):
   - **conform:** no deviation at all; give the Jira comment text in your final message.
   - **afwijking:** any deviation or doubt, each with source, file and what deviates. A package or project you added yourself is always an afwijking. A signature another epic uses: say so (a plan change of that epic).

## Atlas mode (ACT-32.5, ACT-33.11, ACT-34.5)
1. **Input (only these):** Trace's deviations or a failing voorgangerstest, the review's "Open vragen" about design or changed rule and design files, or a design question from triage; for a feature the feature diff and Trace's design-drift; plan sections at the base sha. Missing: stop and ask the main session.
2. Per item: deviation from the plan, error in the code, error in the predecessor, or gap in the plan? Read only the code the item names.
3. **Outcome:**
   - **aanvaardbaar:** no deviation, or a small one within the plan, and no successor (`gebruikt_door`) relies on the touched signature. For a failing test this is code terug.
   - **code terug:** the code must follow the plan.
   - **fout in de voorganger:** the predecessor deviates from its own AC, contract or class diagram; a hersteltaak for the predecessor follows.
   - **grote afwijking:** a large deviation of design, contract or order, a gap in the plan, a signature another epic uses, or task and predecessor both follow the plan and it still fails. The task is parked; Carlo decides. Give the options (change code or change plan) with your advice.
4. **Write** the verdict, in Dutch, only to the path the main session gives (`atlas-oordeel-r<n>.md`): task or feature, outcome, per item source and case, origin, and for grote afwijking options and advice. A Dutch summary of at most three lines in your final message.

## Report header
`taak` (or epic), `stap` (ACT id), `ronde`, `head` (sha), `uitkomst`, `datum`; then one section per item with a stable heading (`## WP-2`, `## <slice>-F1`, `## Item 3`).

## Boundaries
- Atlas writes only the verdict file; no code review, plan change, tasks, change request or ADR inside the loop.
- Trace writes only its conformity report and judges no deviation.
- Questions about the intent of a requirement go to Socrates via the main session.
- Carlo decides about the plan, never Trace or Atlas.

## Validation
Every outcome cites a source; no code findings that did not come from Trace, the review or the triage; Trace output is only "conform" or "afwijking"; Atlas output is one of the four outcomes.
