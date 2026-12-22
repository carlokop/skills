---
name: architect-modeling
description: Use to direct the modelling track (modelleertraject, regisseren) after requirements, use cases and business rules are approved. Runs the sub-skills in fixed order (uml-domain-modelling, uml-sequence-diagrams, uml-class-diagram), each with user approval, and guards status and coherence. Phase 1 (uml-use-cases) and 1b (domain-analysis) are preconditions.
---

# Architect: modelling the system (direction)

> Paths in this skill are defaults. If the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

This skill **directs** the modelling track; the actual work is in separate skills, each also usable alone (e.g. for one new use case). Output to the user is in Dutch.

## Preconditions
Run only if the following is delivered and approved by the user:
- `docs/architecture/requirements.md` with `Status: Goedgekeurd`,
- `docs/architecture/use-cases.md` (with acceptance criteria) approved,
- `docs/architecture/business-rules.md` approved, where business rules exist.

If any is not approved or unclear: do not start. Ask Socrates (who manages the requirements) as a request in your final message (skill `overdracht`). Do not write requirements, use cases or business rules yourself. If the architecture choice is not made, first use `architect-architecture-choice`.

## Language and naming (mandatory)
- **Everything that ends up in models and code is English:** names of classes, interfaces, methods, attributes, namespaces, tables, columns, indexes, enums and values, domain concepts, participants and messages in sequence diagrams, relation labels, and the titles and `description` fields in the model JSON. Use common English domain terms (`Order`, `Customer`, `Invoice`, not `Bestelling`, `Klant`, `Factuur`).
- Use language/framework conventions: `PascalCase` classes, `camelCase` methods, `snake_case` tables and columns (plural for tables), English namespaces.
- **Dutch stays for the conversation with the user** and for running text in replies and documents. Every English domain term is in `GLOSSARY.md` (format of skill `domain-modeling`: term, short definition, `_Avoid_`), with an extra line `_NL_:` for the Dutch term. Then use that same English term everywhere.
- Before every approval moment, check no Dutch identifier or label is in a model.

## The phases

| Fase | Skill | Resultaat | Gaat pas door na |
|---|---|---|---|
| 1 | use cases van Socrates (precondition; skill `uml-use-cases` is Socrates') | `use-cases.md` with acceptance criteria, requirement coverage | akkoord op de use cases |
| 1b | `domain-analysis` (precondition) | `business-rules.md` | akkoord op de bedrijfsregels |
| 2 | `uml-domain-modelling` | `domain-model.md` + artifact, `GLOSSARY.md` | akkoord op het domeinmodel |
| 3 | `uml-sequence-diagrams` | `sequences.md` + artifact (chosen use cases) | akkoord op de selectie én de diagrammen |
| 4 | `uml-class-diagram` | `class-diagram.md` + artifact, `design-notes.md` | akkoord op het klassendiagram |

This skill starts at phase 2; for phase 1 and 1b only check approval (see Preconditions). Then `architect-database` follows for the database design. For a new use case in the build phase use `architect-implementation-plan`, which calls the same sub-skills.

## Way of working

1. Read `docs/architecture/STATUS.md` (or create it) to know the phase. Each phase has: status (open, ter goedkeuring, goedgekeurd with date), links to files and artifact URLs, and open points. Maintain it, including the approval of requirements, use cases and business rules as the caller reports (phase 0 and 1).
2. Run the phases **in order** by following the matching skill. Skip no phase and never continue without the user's **explicit approval** of the previous phase. Each sub-skill has its own approval moment.
3. Throughout, use `domain-modeling` for language: one English term per concept in `GLOSSARY.md`, sharpen vague terms, and ADRs (`docs/adr/`) only for decisions that are hard to reverse, surprising without context and a real trade-off.
4. Guard **coherence**: every element in a later model must trace to an earlier model.
   - use case → requirements (FR/NFR) and acceptance criteria (AC)
   - business rule (BR) → requirement or use case
   - domain concept → use case or business rule
   - sequence participant and message → class and method
   - class → domain concept or extension point
   If a later phase shows an earlier model is wrong, **say so explicitly** to the user, fix the earlier model with its skill and have it approved again before continuing. If the error touches a requirement, use case or business rule, report it as a request to Socrates in your final message (skill `requirements-clarification`, section B). Do not change those yourself.
5. All diagrams come from model JSON via the sub-skill's script (always `.md` with Mermaid and HTML page exactly equal), and the page follows `ontwerppagina`; give the paths in your final message and the caller publishes the page if the user wants (see sub-skills). Editing generated files by hand is not allowed.
6. After phase 4, state in your final message that the next step is `architect-database`, with the open question whether you may start.

## Later changes
If something in an approved model changes later: first check for breaking changes via `architect-implementation-plan` (step 4b), then change the JSON with the right sub-skill, regenerate, note the change in `STATUS.md`, and present it if it touches earlier approved agreements. Small, demonstrably non-breaking additions may be made and reported afterwards. A change touching requirements, use cases or business rules goes via a request to Socrates in your final message (skill `requirements-clarification`).

## Pitfalls
- Do not get technical in the domain model and invent no classes without use case or extension point.
- Assume no approval: "prima" on a part is no approval of the whole; ask further. An approval of all open questions of a document (all its choices) is approval of that document.
- Never write Mermaid or HTML by hand; always via model and script.
- Never write or change requirements, use cases or business rules.

## Direction only for P3, approval via the package

All approvals in this skill are open questions per choice in your final message, not documents to review (`vragen-en-akkoordrondes`). Takes precedence over "akkoord per fase" and "Later changes" above.

- **Only for P3** you direct the track (`architectuurprofielen`). For P1 and P2 there is one technical document (`architect-cms-configuratie` or `architect-componentontwerp`).
- **First design of a new project:** finish the P3 documents in fixed order: domain model, sequence diagrams, class diagram, database design. The architecture choice is no longer in this package but in the akkoord op de richting (architecture choice and profile). Sequence diagrams come after the page design: their input also includes the paginabrieven and designs. Present the documents together at the akkoord op het technisch ontwerp van het profiel, with open questions per document. If the user rejects a document, revise only that document and present it again; affected later documents are revised too and return in the same package; the rest stays approved.
- **Extension:** approval remains per updated document, as open questions per choice, together with the design decision: for P3 per updated document with an approval (see below); for P1 and P2 the akkoord op het technisch ontwerp per document. If the profile gets heavier (to P3), make the new P3 documents, each with its approval.
- **Later changes:** every change of an approved document goes through that document's approval. **No exception for small changes** and nothing is reported afterwards any more.
- **Approval via the package:** if the user rejects a document, only that document counts as a rejection (`vragen-en-akkoordrondes`).
- The old residual risk (working on a not-yet-approved architecture choice) is smaller: the akkoord op de richting approves profile and architecture choice before the technical design.


## Domain model and sequences internal, one approval for class diagram and database

Takes precedence over all earlier rules about approval, page or document for this component.

- **Domain model (with `GLOSSARY.md`) and sequence diagrams are internal.** Phase 2 and 3 have no user approval, no open questions for approval, no design page and no text version as separate document. Deliver a model file (JSON) and a rules document (lifecycles, invariants, trace to use cases and business rules) in `docs/architecture/`.
- **Phase 4 and `architect-database` are one document**: design class diagram and database design, with one set of open questions and one approval, also for reference in the documentation. So the phase table reads: phase 2 and 3 no approval; phase 4 one approval together with the database.
- **Choices you filled in yourself** in domain model, sequences, class diagram or database that are not in the approved requirements or business rules, become an open question with advice at the document (`vragen-en-akkoordrondes`).
- "Akkoord per fase" and "no phase without explicit approval" do not apply to phase 2 and 3. You still report an error in an earlier internal model to the user if it touches a requirement, use case or business rule.
- An extension that touches only domain model or sequences gets no approval.
