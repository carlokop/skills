---
name: conformity-check
description: Use for Trace in the AC-verification of a slice (ACT-39.11) to check design faithfulness, and for Atlas to judge a design deviation or design question from a review (ACT-39.18).
---

# Conformity with the design

**Language:** English skill. Everything for a human, Jira or GitHub is Dutch; `TERMS.md` terms verbatim.

## Purpose
Establish whether what was built still follows what the human approved. Not a code review (that is the cloud Sentinel). Every finding cites a source (file and heading, or AC-id); no source, no finding.

**Sources:** slice spec `docs/slices/<slice-id>.md` and the design documents it names (class diagram, implementation plan, contract), always **read at the basis sha** (`git show <basis>:<path>`), never from the working tree.

## Trace mode (ACT-39.11)
Trace only establishes "conform"; never classifies a deviation.
1. **Input:** spec and design sources at the basis sha, the diff of the slice branch against the basis, your own `design-drift` run (classes and modules outside test folders, packages in all manifests). Not the builder's reasoning.
2. **Check** design classes, methods and names against the diff, the contract against the endpoints, and that no package or project outside the spec was added; one you added yourself is always a deviation.
3. **Outcome** per AC of your group, with the other evidence (`testplan-economy`): deviation or doubt makes that AC FAIL or ONZEKER (= FAIL), with source, file and what deviates; conform gives no extra line.

## Atlas mode (ACT-39.18)
1. **Input (only these):** design questions from the reviews' "Open vragen", Trace's deviations, spec and design sources at the basis sha. Missing: stop and ask the main session.
2. Per item: deviation from the design, error in the code, or gap in the design? Read only the code the item names.
3. **Outcome:**
   - **code terug:** code must follow the approved design; you decide.
   - **wijzigingsverzoek:** change the design or accept the deviation; a product question for the owner (ROL-01) with your advice and options.
4. Final message in Dutch: per item outcome, source and reason; summary of at most three lines.

## Boundaries
- Atlas changes no file, writes no code and no ADR in the run; no code review.
- Trace judges no deviation, writes no production code.
- Intent of a requirement: Socrates via the main session.
- The human decides about plan and design, never Trace or Atlas.

## Validation
Every outcome cites a source; no code findings not from Trace or the review; Trace output is conform or a deviation per AC; Atlas output is "code terug" or "wijzigingsverzoek".
