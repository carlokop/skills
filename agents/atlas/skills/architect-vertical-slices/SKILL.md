---
name: architect-vertical-slices
description: Splits an approved technical design (new client) or chosen extension into vertical slices (epic per slice, order, dependencies, size limit) and submits it as open questions for the akkoord op het sliceplan. Use when the caller asks for the slice split (after technical-design akkoord, for an extension to decide what to build now, or when a slice is too big).
---

# Splitting into vertical slices

All output to the user is Dutch.

## Goal
Split an approved technical design (new project) or chosen extension into vertical slices; each works end to end. You decide the technical order. Result: the (provisional) sliceplan, a document with its own user akkoord; no tasks or issues.

## Trigger
Caller's order: slice split after akkoord on the profile's technical design; for an extension, what to build now; or a too-big slice (route "slice te groot" in `architect-implementation-plan`).

## Input
- New project: technical design, requirements, paginalijst ("nu" pages), visie.
- Extension: the extension, requirements, approved paginabrieven and designs, visie, technical design. Also read existing slices.

## Output
A slice file at the project's document location; give the path in your final message. Per slice: epic, pages, UC and AC IDs, technical order, dependencies, the fixed column "hangt af van slice" (slice IDs or "geen"), and what the slice demonstrably makes work. In Loop 1 you write only in the plan-werkmap (absolute path from the order), the contextverslag in `<werkmap>/.devloop/`; in the hoofdworktree you write nothing. Slice 1's content and the slice order are part of the sliceplan akkoord, not of the bouwcontract.

## Steps
1. Read use cases, ACs, paginalijst or briefs, visie, design.
2. Find the smallest end-to-end piece: slice 1 (new project: pick from the "nu" pages).
3. Spread the remaining ACs over slices; each AC in exactly one slice. Name the pages per slice.
4. Per slice set technical order and dependencies, fill "hangt af van slice". Keep each slice within the size limit by rough estimate: at most 10 werkpakketten. The limit stays until the first real slice with slice-build shows how long a run takes. No line limit; an estimated size is at most a note. Above circa 4.000 estimated lines name a possible cut in that note; the question to the user follows at the spec (`slice-spec`, step 5).
5. Give each slice exactly one epic in column "epic": a coherent piece of functionality that becomes a Jira epic. An epic may have several slices. An epic that is part of a larger epic is its own epic, naming the epic it belongs to (a Jira link); no epic in an epic. The column is "epic", not "feature" (in the skills that means the feature-PR).
6. Check against the quality criteria below.
7. For an extension, decide next whether it affects the global design or needs a heavier profile; if so, update the global design first and those documents go to the akkoorden with the sliceplan. Done when you state that decision in your final message.
8. Submit the sliceplan (`vragen-en-akkoordrondes`): path in final message plus open questions on your own choices, at least slice 1's content, the slice order and the epics. When splitting a too-big slice, the question submits the split. "Toch bouwen" no longer exists: a slice over 10 werkpakketten is not built. Akkoord on all questions is the akkoord op het sliceplan. If the user rejects, revise and resubmit. Done when the questions are in your final message and the status is "wacht op antwoorden".
9. If the split changes later (e.g. a wens or slice touching the global design), the updated sliceplan goes through this akkoord again. After akkoord, per slice follow: design per slice where needed (`architect-implementation-plan`), bouwcontract (`architect-api-contracts`), spec (`slice-spec`). Done when the updated sliceplan with its questions is submitted, or you state in your final message that the split doesn't change.

## Grill-moment
No fixed session; akkoord runs via the open questions of step 8. A question you can't decide yourself: prepare it as grill-sessie (`vragen-en-akkoordrondes`): numbered, each with a recommended answer, in your final message.

## Quality criteria
- Every AC of the core or extension is in exactly one slice.
- Slice 1 is testable end to end.
- No slice depends on a later slice; every slice has column "hangt af van slice".
- Every slice has exactly one epic; a deel-epic is its own epic linked to its parent epic, no epic in an epic.
- Every slice stays within at most 10 werkpakketten by rough estimate.
- The order of the user's wensen stays.
- Slice order fits the user's priority (criterion for the akkoord op het sliceplan).

## Template
Table: slice × epic × pagina × UC/AC × afhankelijkheid × hangt af van slice.

## Dependencies
Approved technical design of the profile (P3: `architect-modeling`); `vragen-en-akkoordrondes` (akkoord op het sliceplan); then `architect-api-contracts`, `architect-implementation-plan` (werkpakketten per slice) and `slice-spec`.

## Example
Webshop, "nu" pages *Productoverzicht*, *Productdetail*, *Winkelwagen*. Slice 1 (epic *Bestellen*): *Productoverzicht* and *Winkelwagen* with main path of UC-01 and UC-02, one payment method, no discounts. Slice 2 (epic *Bestellen*): alternative paths and discounts (AC-03.4); hangt af van slice 1.

## Residual risk
The caller has atlas-licht check your work before akkoord; beyond that the split of later slices has no independent checker.
