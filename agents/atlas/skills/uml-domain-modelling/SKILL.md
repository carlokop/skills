---
name: uml-domain-modelling
description: Make a domain model from approved use cases and business rules (concepts, relations, multiplicity, domain areas) without technical detail, using domain-modeling discipline and GLOSSARY.md. Delivers .md with Mermaid plus interactive artifact; asks approval.
---

# UML domain model

Paths are defaults; if the project prescribes others (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

Makes the **domain model**. Phase 2 of `architect-modeling`; also usable alone. Output to the user is Dutch.

Precondition: approved use cases (`docs/architecture/use-cases.md`) and business rules (`docs/architecture/business-rules.md`). If not, first use `uml-use-cases` and `domain-analysis`.

## Language and naming (mandatory)
- **Everything that ends up in models and code is English:** names of classes, interfaces, methods, attributes, namespaces, tables, columns, indexes, enums and values, domain concepts, participants and messages in sequence diagrams, relation labels, and titles and `description` fields in the model JSON. Use common English domain terms (`Order`, `Customer`, `Invoice`, not `Bestelling`, `Klant`, `Factuur`).
- Use language/framework conventions: `PascalCase` classes, `camelCase` methods, `snake_case` tables and columns (plural for tables), English namespaces.
- **Dutch stays for the conversation with the user** and running text in replies and documents. Every English domain term is in `GLOSSARY.md` (format of skill `domain-modeling`: term, short definition, `_Avoid_`), plus a line `_NL_:` with the Dutch term. Then use the same English term everywhere.
- Before running the script and before each approval moment, check no Dutch identifier or label is in a model.

## Work per `domain-modeling`
Skill `domain-modeling` (Matt Pocock) is the discipline for domain language. Apply it actively:
- **Challenge against the glossary.** If a user term clashes with `GLOSSARY.md`, say so at once ("De glossary definieert 'cancellation' als X, maar je bedoelt Y. Welke is het?").
- **Sharpen vague language.** For overloaded words ("account", "klant", "order") propose one canonical term and put the others under `_Avoid_`.
- **Test with concrete scenarios.** Invent edge cases that force the boundaries between concepts (partial cancellation, two payments on one order, a customer without account).
- **Compare with the code.** If the user describes how something works, check whether existing code confirms it and name contradictions.
- **Update `GLOSSARY.md` immediately** once a term is settled, not afterwards. Only terms specific to this domain; no implementation details and no general programming concepts. If a `GLOSSARY-MAP.md` exists there are several contexts; choose or ask which fits. Several contexts are often the boundaries between the model's `namespace`s.
- **ADRs sparingly.** Make an ADR (`docs/adr/`) only if the decision is hard to reverse, surprising without context and a real trade-off.

## Shared working rules

### One source, two views
Each diagram is a **model JSON** (source of truth), converted by the bundled script into a `.md` with Mermaid and an interactive HTML file, so the two are **always exactly equal**. Read `references/model-json.md` for the schema. Run:

```sh
node ${CLAUDE_SKILL_DIR}/scripts/build.mjs docs/architecture/model/domain-model.json \
  --md   docs/architecture/domain-model.md \
  --html docs/architecture/artifacts/domain-model.html
```

`${CLAUDE_SKILL_DIR}` is this skill's folder (Claude Code fills it in). The script checks the model (unknown classes, missing relation descriptions) and stops with an error on failure; fix it in the JSON. Never edit generated files by hand. Nothing to install; only Node.

### The design page
Make the page with `ontwerppagina`, kind "Domeinmodel". One page for the whole document. Write the HTML file at the project's document location and give the paths (also of the `.md` files) in your final message; the caller publishes the page as Claude artifact if the user wants or the project prescribes. Store a URL the caller returns in `STATUS.md`. Put the choices as open questions in your final message (`vragen-en-akkoordrondes`).

### Approval moment (each phase)
1. Check: every element has a description, every relation a `description`, nothing refers to something nonexistent, everything traces to requirements (FR IDs) or use cases.
2. Write your final message in Dutch: what was made (3 to 6 lines), main design choices and trade-offs, what you are unsure about, file paths, and the **open vragen** about choices and assumptions you filled in yourself: numbered, one sentence each, your advice and what happens on no (`vragen-en-akkoordrondes`). The caller puts them to the user and returns the answers; approval of all questions of the document is approval of that document.
3. Stop and return your final message (status "wacht op antwoorden"); the caller resumes you with the answers.
4. On feedback: change the JSON, regenerate, resubmit. Note the change in `docs/architecture/STATUS.md`.
5. On approval (caller reports it, with date): set the phase in `STATUS.md` to "Goedgekeurd (datum)" and go to the next phase.

Keep `docs/architecture/STATUS.md` as overview: per phase status, approval date, file links, open points. Start each session by reading it.

### Grill sessions
Where a phase is unclear, prepare a grill session as question round: all questions answerable now, numbered, each with your recommended answer, in your final message. Then stop; the caller puts them and resumes you with the answers. After each round mirror what changed; stop rounds when the design no longer changes. Use skill `grilling` if available. Ask nothing you can get from requirements, code or earlier answers.

## Steps

Rules:
- Start from the nouns in the use cases and business rules. Each domain concept gets one name in the user's language (use it consistently; record it in `GLOSSARY.md`).
- Include only concepts occurring in use cases or business rules. No "BaseModel", "Manager" or technical classes.
- Per concept: only meaningful attributes (no `id`, `created_at`), no methods or at most top-level domain operations.
- Relations with **multiplicity** and a verb or role name (`Customer 1 — * Order : places`). Use composition for "does not exist without" (Order – OrderLine), aggregation sparingly, inheritance only if it really means "is a".
- Group in `namespace`s = **domain areas** (e.g. `Ordering`, `Payments`, `CustomerManagement`). Later the basis for modules/namespaces.
- Recognise value objects (`Money`, `Address`, `Period`) separately with `stereotype: "value-object"`.
- Ask: where is variation expected? Note it in the concept's `description` (e.g. "betaalmethodes komen er waarschijnlijk bij"). Used in `uml-class-diagram`.

Output:
- `docs/architecture/model/domain-model.json` (source)
- `docs/architecture/domain-model.md` and `docs/architecture/artifacts/domain-model.html` (generated), `kind: "class"`.
- Per concept a short `description` with the meaning; per relation a `description`.
- Put the trace table (use case → used domain concepts) in your own rules document in `docs/architecture/` (see "Oplevering" below). You only read Socrates' use-case document.

Grill session on doubt about concepts or relations ("Is a Customer the same as a User?", "Can one order have several payments?"). Run it as `domain-modeling` session (see above).

Approval moment.

## No own stop, approval via the package

This overrides the own approval moment above.

- **No own stop at the first design of a new project.** Continue to the next document of the package. Approval is the akkoord op het technisch ontwerp van het profiel: one set of open questions per choice (`vragen-en-akkoordrondes`). If the user rejects a document, revise only that document and resubmit; later documents affected are updated along and come again in the same package.
- **For an extension, approval follows as open questions per choice**, together with the design decision: the approval of the domain model.
- **Only for profile P3** (`architectuurprofielen`).
- Only P3; for P1 GLOSSARY.md suffices.
- Quality criteria unchanged.

## Internal, no approval, no page

This overrides all earlier rules on approval, page or document for this part.

- The domain model and `GLOSSARY.md` are internal. No design page, no open questions for approval, no user approval and no text version as separate document. The approval moment and "The design page" above lapse.
- Delivery (Oplevering): the model file (`docs/architecture/model/domain-model.json`) and a rules document in `docs/architecture/` with life cycles, invariants and trace to use cases and business rules. You may generate the `.md` with Mermaid for own use.
- Choices you filled in yourself that are not in requirements or business rules go as open question with advice at the document class diagram and database.
- The glossary has no own approval. Applies to the first design and to an extension; for an extension there is no separate approval of the domain model anymore.
