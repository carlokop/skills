---
name: uml-sequence-diagrams
description: "Work out the key use cases as sequence diagrams: first select relevant use cases with the user, draw main scenario and alternatives with responsibilities per layer. Delivers .md with Mermaid plus clickable interactive artifact; asks approval."
---

# UML sequence diagrams

Paths are defaults; if the project prescribes others (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

Works out the relevant use cases as **sequence diagrams**. Phase 3 of `architect-modeling`; also usable alone for one new use case (see `architect-implementation-plan`). Output to the user is Dutch.

Precondition: approved use cases and the domain model. The domain model is internal with no own approval; use the one from the same package. If missing, first use `uml-domain-modelling` (use cases: `uml-use-cases`).

## Language and naming (mandatory)
- **Everything that ends up in models and code is English:** names of classes, interfaces, methods, attributes, namespaces, tables, columns, indexes, enums and values, domain concepts, participants and messages in sequence diagrams, relation labels, and titles and `description` fields in the model JSON. Use common English domain terms (`Order`, `Customer`, `Invoice`, not `Bestelling`, `Klant`, `Factuur`).
- Use language/framework conventions: `PascalCase` classes, `camelCase` methods, `snake_case` tables and columns (plural for tables), English namespaces.
- **Dutch stays for the conversation with the user** and running text in replies and documents. Every English domain term is in `GLOSSARY.md` (format of skill `domain-modeling`: term, short definition, `_Avoid_`), plus a line `_NL_:` with the Dutch term. Then use the same English term everywhere.
- Before running the script and before each approval moment, check no Dutch identifier or label is in a model.

## Shared working rules

### One source, two views
Each diagram is a **model JSON** (source of truth), converted by the bundled script into a `.md` with Mermaid and an interactive HTML file, so the two are **always exactly equal**. Read `references/model-json.md` for the schema. Run:

```sh
node ${CLAUDE_SKILL_DIR}/scripts/build.mjs docs/architecture/model/sequences.json \
  --md   docs/architecture/sequences.md \
  --html docs/architecture/artifacts/sequences.html
```

`${CLAUDE_SKILL_DIR}` is this skill's folder (Claude Code fills it in). The script checks the model (unknown classes, missing relation descriptions) and stops with an error on failure; fix it in the JSON. Never edit generated files by hand. Nothing to install; only Node.

### The design page
Make the page with `ontwerppagina`, kind "Interactiediagrammen". One page for the whole document. Write the HTML file at the project's document location and give the paths (also of the `.md` files) in your final message; the caller publishes the page as Claude artifact if the user wants or the project prescribes. Store a URL the caller returns in `STATUS.md`. Put the choices as open questions in your final message (`vragen-en-akkoordrondes`).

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

1. **First select which use cases to work out**, and put the selection as open question in your final message to the user before drawing (with advice and consequence on no; no document); then stop and wait until the caller resumes you. Choose by:
   - architectural importance (touches many layers or external systems),
   - risk or uncertainty (new, complex, time-critical, safety),
   - business priority (Must),
   - representativeness (one per "kind" of interaction: CRUD, payment, import, asynchronous processing, reporting).
   Simple CRUD use cases resembling an earlier one need not all be done; refer to the pattern. Present the selection as table (use case · reden · type) and ask approval or adjustment. This is a mini approval moment.
2. Per chosen use case work out the main scenario and the main alternatives (`alt`/`opt`/`loop` fragments), plus error handling where it has design impact.
3. **Participants**: actor → UI/controller → service(s) → domain objects/repository → external systems. In this phase use working names that become the class names in `uml-class-diagram`, and watch the **GRASP distribution** (see `uml-class-diagram`): thin controllers, logic in services/domain objects, no chains of "God" calls.
4. Add a `detail` to important messages (why, which rule, which data). That is what the user sees on click in the artifact.
5. Check: does every domain concept in the scenario come from the domain model? Does anything new surface (concept, attribute, relation)? Then adjust the domain model, **report that explicitly** to the user and regenerate it.
6. Output: one model JSON per group of related use cases or one file with all `sequences`, `kind: "sequence"`:
   - `docs/architecture/model/sequences.json`
   - `docs/architecture/sequences.md` (Mermaid per use case, plus explanation table)
   - `docs/architecture/artifacts/sequences.html` (choose between use cases, click a message for explanation)
7. Grill session on unclear order, synchronous/asynchronous, transactions or error handling.
8. Approval moment.

Keep the GRASP principles in the division of responsibilities (Controller, Information Expert, Low Coupling, High Cohesion); explained in `uml-class-diagram`.

## No own stop, approval via the package

This overrides the own approval moment above.

- **No own stop at the first design of a new project.** Continue to the next document of the package. Approval is the akkoord op het technisch ontwerp van het profiel: one set of open questions per choice (`vragen-en-akkoordrondes`). If the user rejects a document, revise only that document and resubmit; later documents affected are updated along and come again in the same package.
- **For an extension, approval follows as open questions per choice**, together with the design decision: the approval of the sequence diagrams.
- **Only for profile P3** (`architectuurprofielen`).
- Make sequence diagrams only for P3, after the page design, with the page briefs and designs as extra input (what the user does on the page). For P2 make the sequence diagrams of the core flows inside the document of `architect-componentontwerp`; there this skill has no own approval moment: approval is the akkoord op het technisch ontwerp van het profiel. For P1 optional for an integration, inside `architect-cms-configuratie`.
- Quality criteria unchanged.

## Internal, all core use cases, no approval

This overrides all earlier rules on approval, page or document for this part.

- The sequence diagrams are internal. No design page, no open questions for approval, no user approval and no text version as separate document. The approval moment, "The design page" and the selection question to the user (step 1) lapse.
- Work out **all core use cases**; for simple CRUD resembling an earlier one a reference to the pattern suffices. You decide the selection yourself.
- Delivery (Oplevering): `docs/architecture/model/sequences.json` and a rules document in `docs/architecture/` with trace to use cases and business rules.
- For P2 too the core-flow sequences are internal. For an extension there is no separate approval of the sequence diagrams anymore.
- Choices you filled in yourself that are not in requirements or business rules come as open question with advice at the document class diagram and database.
