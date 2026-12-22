---
name: architect-conventions
description: "Write one short conventions file (conventiebestand) per project: code conventions, project structure, test strategy and UI conventions, referencing the definition of done in CONSTRAINTS.md. Use at slice 1 after the build contract and before the implementation plan, and on a wish or slice with a new NFR or agreement."
---

# Conventions file per project

Paths here are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project. Output to the user is Dutch.

## Goal
One short conventions file per project: code conventions, project structure, test strategy and the **UI conventions**. It is the source for those agreements; the definition of done for a task is in `CONSTRAINTS.md` and the file references it. The design system and pattern library are binding; a new component without approved design is a question, not your own choice.

## Trigger
Slice 1 at the first design of a new project: after slice 1's build contract, before the implementation plan. Update: when updating the global design or the design per slice, if a wish or slice brings a new NFR or agreement.

## Input
The approved technical design of the profile (class diagram exists only for P3), approved architecture choice, approved NFRs, design system and pattern library. On update also the existing conventions file.

## Output
The conventions file in the project repo (the user creates it), under `docs/architecture/`.

## Steps
1. Take the agreements from the ADRs and technical design.
2. Include the UI conventions: reference the design system and pattern library and write the rule for a new component.
   Include the browser policy, verbatim: "Browserbeleid: volgt de NFR browserondersteuning. Gebruik alleen webfuncties die ‘Baseline Widely available’ zijn, of die oudere browsers zonder schade negeren en geen polyfill of fallbackcode vragen. Geen polyfill, fallbackbibliotheek of CDN-import zonder opname in het bouwcontract (vraag aan Atlas). De build-target volgt dit beleid (dus niet `esnext`)."
3. Add what developers need; for P1 also theme, plugins, updates and deploy (`architectuurprofielen`).
4. For the definition of done reference `CONSTRAINTS.md`.
5. Keep it short.
6. Give the path in your final message. Next, write `CONSTRAINTS.md`, `CLAUDE.md` and `AGENTS.md` with `regelbestanden-en-kwaliteitslat`. Done when the file meets the quality criteria and the path is in your final message.

## Quality criteria
- Fits on one page.
- Every agreement can be checked by the reviewer.
- No repetition of ADRs, design system, `CONSTRAINTS.md` or `AGENTS.md`, only references.

## Check
Atlas-licht checks the file lightly before the akkoord op het bouwcontract (`ontwerp-controle`): does it fit the ADRs and design system, and is every agreement in one place? The file has no akkoord of its own. The reviewer can check in code that only library components are used; whether it looks right the user judges at the afname.

## Dependencies
`architect-architecture-choice`; the profile's technical design (P3 `uml-class-diagram`). Then `regelbestanden-en-kwaliteitslat`.

## Example
"Tests: elke AC heeft minstens één test met het AC-ID in de naam." And: "UI: gebruik alleen componenten uit de patroonbibliotheek. Een nieuwe component? Stel een vraag aan de ontwerper."
