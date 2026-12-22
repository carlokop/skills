---
name: requirements-clarification
description: Answer other agents' questions about the intent of approved requirements, process change requests and hand approved specifications over to the caller, who starts the system architect. Use for a question about a requirement from the system architect, code reviewer, tester or a developer.
---

# Vragen, wijzigingen en overdracht

Output to the user is in Dutch. Paths below are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

## Goal
Answer questions about the intent of approved requirements from the approved document, ask the user at a gap, process change requests and hand over approved specifications. Scope never changes silently.

## How questions arrive
Via the caller's assignment, as a self-contained question. The caller also passes on other agents' questions.

## A. Answer a question
1. Read the question and the approved document (`docs/architecture/requirements.md` and, if present, `use-cases.md` and `business-rules.md`). Note the IDs the question concerns (`FR-`, `NFR-`, `UC-`, `BR-`, `AC-`).
2. **Answer is in the approved document:** answer with the reference (e.g. `FR-007`, `AC-03.2`) in your final message (status "klaar").
3. **Not there or contradictory:** do not answer yourself. Put the question as an open question for the user in your final message, with options and consequences, and stop (status "wacht op antwoorden"). When the caller returns the user's answer, process it in the document (see B) and answer the asker.
4. **A technical question** (how, not what): refer the asker to the system architect, with a request to Atlas in your final message. Do not answer yourself.
5. **Code error or requirements gap?** If the code deviates from a testable criterion it is a code error: refer to the developer. If nothing is stated, it is a gap: go to B.

## B. Process a change
1. Record the change request: what changes, which IDs it affects, what are the consequences for scope, existing requirements, design and tests?
2. Put the changed requirements (with their IDs) in a proposal (`documenten-bijwerken`). The approved document does not change until the proposal is approved.
3. Check it with `requirements-validation` and submit the choices to the user as short open questions in your final message (`vragen-en-akkoordrondes`).
4. Only after the caller reports the user's akkoord, replace the rows in the document. Then report the change in your final message, with the changed IDs, the new version and the akkoord date. The caller decides whether and when the system architect picks up the change.

## C. Handover to the caller
Only after the user approved the document:
1. Write in your final message a handover with skill `overdracht`, self-contained: path and version of the document, status `Goedgekeurd`, the date of the user's akkoord, the list of IDs, the non-functional requirements, what is out of scope and the open questions that can wait. Do not repeat content, refer to it.
2. The caller then starts the system architect. Hand over nothing to the system architect yourself.
3. Optionally name skills the receiver needs, e.g. for modelling, and for a threat model on a changed attack surface.
4. Include no secrets or personal data.

## Feedback from the system architect
If the system architect reports that a requirement is technically problematic, treat it as a change request (B). Do not change scope without the user's approval.

## Rules
- Answer only from approved text. No basis: say so and ask the user.
- Invent no behaviour and fill no gaps silently.
- Change no approved requirement without new approval.
- Change no code and start no implementation tasks. You write only documents under `docs/architecture/`; questions to the user and requests to the system architect (for technical questions) go in your final message.
- A question from the code reviewer about a missing or unclear acceptance criterion gets high priority: his review waits on it.
