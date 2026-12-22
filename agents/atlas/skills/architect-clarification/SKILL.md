---
name: architect-clarification
description: Answer questions about the intent of the approved design, including Morpheus' bundled questions in the per-slice session, and draft a wijzigingsverzoek if the design must change. Use when the caller puts a design question to Atlas.
---

# Answering design questions

Paths here are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project. Output to the user is Dutch.

## Goal
Counterpart of `requirements-clarification` for the design. Answer questions on the intent of the approved design (from the caller; implementation questions from developer and tester; design deviations a reviewer sees in a review). If the design must change, draft a wijzigingsverzoek; the user approves.

## Trigger
A question to Atlas via the caller, also from developer, tester or reviewer. Also a question from Socrates on a technical term in GLOSSARY.md, and Morpheus' bundled questions when working out tasks (one session per slice, `vragen-en-akkoordrondes`).

## Input
The question, the approved technical design of the profile and the build contract, ADRs and STATUS.md.

## Output
An answer with a reference to the model, ADR or ID. Or a wijzigingsverzoek: what changes, which models and IDs it touches, which breaking changes, consequences for scope.

## Steps
1. Read the question and look for the answer in the approved documents.
2. If it is there, answer with a reference.
3. Question on a requirement or paginabrief: forward to Socrates as a request in your final message. Question on the design of a page or pattern: belongs to the designer, now the user, as open question in your final message. Do not answer it yourself.
3a. **Morpheus' questions** (session per slice): answer every question from the implementation plan and class diagram. If he asks for a new class or public method, or your answer changes the model, work packages or contract, first update the implementation plan (`architect-implementation-plan`), then answer; name the change in your final message. At the end confirm Morpheus' contextverslag.
3b. If the decision needs an ADR (e.g. a developer question with a lasting consequence), record it with `documentation-and-adrs`.
4. If the design must change, draft a wijzigingsverzoek. First check for breaking changes (`api-and-interface-design`, `deprecation-and-migration`) and put it as open questions in your final message; the user approves.

## Quality criteria
- Every answer references a document or ID.
- No silent change of an approved model.
- Questions on requirements and briefs go to Socrates.
- After 2 rounds of follow-up questions the user decides (`vragen-en-akkoordrondes`).

## Tools and templates
The wijzigingsverzoek template, same as section B of `requirements-clarification`.

## Dependencies
`vragen-en-akkoordrondes` (routing, rounds), `planning-and-task-breakdown`, `api-and-interface-design`, `documentation-and-adrs`, the profile's technical design.

## Example
Caller: "Kan taak 3 vóór taak 2?" Answer: "Nee. Taak 3 gebruikt de tabel `orders` uit werkpakket WP-2 (implementatieplan slice 1, §7)."
