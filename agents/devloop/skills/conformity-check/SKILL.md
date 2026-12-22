---
name: conformity-check
description: Use for Trace in the AC-verification of a slice (ACT-39.11) to check design faithfulness against the spec and the approved design, and for Atlas when asked to judge a design deviation or design question from a review against the design (ACT-39.18).
---

# Conformity with the design

**Language:** this skill is English. Everything for a human, Jira or GitHub is Dutch; terms from `TERMS.md` stay verbatim.

## Purpose
Establish whether what was built still follows what the human approved. This is not a code review (that is the cloud Sentinel). Every finding refers to a source (file and heading, or an AC-id); no source, no finding.

**Sources:** the slice spec `docs/slices/SL-n.md` and the design documents it names (class diagram, implementation plan, contract), always **read at the basis sha** of the slice (`git show <basis>:<path>`), never from the working tree.

## Trace mode (ACT-39.11, part of the AC-verification)
Trace only establishes "conform"; Trace never classifies a deviation.
1. **Input:** the spec and design sources at the basis sha, the diff of the slice branch against the basis, your own `design-drift` run (classes and modules outside test folders, packages in all manifests). Not the builder's reasoning.
2. **Check** the classes, methods and names of the design against the diff, the contract against the endpoints, and that no package or project outside the spec was added; a package or project you added yourself is always a deviation.
3. **Outcome** per AC of your group, with the other evidence (`testplan-economy`): a deviation or doubt makes that AC FAIL or ONZEKER (= FAIL), with source, file and what deviates; conform gives no extra line.

## Atlas mode (ACT-39.18)
1. **Input (only these):** the design questions from the reviews' "Open vragen" and the deviations from Trace, the spec and design sources at the basis sha. Missing: stop and ask the main session.
2. Per item: deviation from the design, error in the code, or gap in the design? Read only the code the item names.
3. **Outcome:**
   - **code terug:** the code must follow the approved design. You decide this yourself.
   - **wijzigingsverzoek:** change the design or accept the deviation. This is a product question for the owner (ROL-01) with your advice and the options.
4. Return it in your final message, in Dutch: per item the outcome, source and reason; a summary of at most three lines.

## Boundaries
- Atlas changes no file, writes no code and no ADR inside the run; no code review.
- Trace judges no deviation and writes no production code.
- Questions about the intent of a requirement go to Socrates via the main session.
- The human decides about the plan and the design, never Trace or Atlas.

## Validation
Every outcome cites a source; no code findings that did not come from Trace or the review; Trace output is conform or a deviation per AC; Atlas output is "code terug" or "wijzigingsverzoek".
