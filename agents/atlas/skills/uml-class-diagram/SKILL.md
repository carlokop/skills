---
name: uml-class-diagram
description: Make the UML design class diagram from the domain model and sequence diagrams (all relevant classes per namespace, GRASP, patterns, extensibility via interfaces, thin controllers). Delivers .md with Mermaid plus one design page (ontwerppagina, ELK layout); asks approval.
---

# UML design class diagram

Paths are defaults; if the project prescribes others (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

Makes the **design class diagram**. Phase 4 of `architect-modeling`; also usable alone to update classes (see `architect-implementation-plan`). Output to the user is Dutch.

Precondition: domain model and sequence diagrams (internal, no own approval; used from the same package). If missing, first use `uml-domain-modelling` and `uml-sequence-diagrams`.

## Language and naming (mandatory)
- **Everything that ends up in models and code is English:** names of classes, interfaces, methods, attributes, namespaces, tables, columns, indexes, enums and values, domain concepts, participants and messages in sequence diagrams, relation labels, and titles and `description` fields in the model JSON. Use common English domain terms (`Order`, `Customer`, `Invoice`, not `Bestelling`, `Klant`, `Factuur`).
- Use language/framework conventions: `PascalCase` classes, `camelCase` methods, `snake_case` tables and columns (plural for tables), English namespaces.
- **Dutch stays for the conversation with the user** and running text in replies and documents. Every English domain term is in `GLOSSARY.md` (format of skill `domain-modeling`: term, short definition, `_Avoid_`), plus a line `_NL_:` with the Dutch term. Then use the same English term everywhere.
- Before running the script and before each approval moment, check no Dutch identifier or label is in a model.

## Shared working rules

### One source, two views
Each diagram is a **model JSON** (source of truth). The bundled script makes a `.md` with Mermaid and the design page from it. Read `references/model-json.md` for the schema. Never edit generated files by hand; change the JSON and rerun. Nothing to install: only Node. ELK and the font are in `scripts/vendor/` and `scripts/fonts/`.

```sh
# Mermaid view of one model
node ${CLAUDE_SKILL_DIR}/scripts/build.mjs docs/architecture/model/class-diagram.json --md docs/architecture/class-diagram.md

# The design page of the whole document (Markdown with <!-- gen:naam --> per plate)
node ${CLAUDE_SKILL_DIR}/scripts/build.mjs page docs/architecture/dcd.md --out klassendiagram.html \
  --overview dcd-modules --check-dir controle/

# Class diagram and database as one page (ontwerppagina)
node ${CLAUDE_SKILL_DIR}/scripts/build.mjs page docs/architecture/dcd.md --out klassendiagram-en-database.html \
  --overview dcd-modules --database docs/architecture/model/database.json --check-dir controle/

# Or: the design page of one model (each namespace a part)
node ${CLAUDE_SKILL_DIR}/scripts/build.mjs docs/architecture/model/class-diagram.json --html klassendiagram.html --check-dir controle/
```

`${CLAUDE_SKILL_DIR}` is this skill's folder (Claude Code fills it in). Dutch names come from `GLOSSARY.md` (`--glossary`, else searched in the document's folder or above): a class with a term shows it under the English name, on every plate and in the info panel. `--database` puts the ER model (`kind: "er"`, `architect-database`) on the same page: the overview shows all tables per area, and per area a plate at the module with the same name (or the name in parentheses, e.g. `Infra (BuildingBlocks)`); an area without module gets its own section. The script checks the model (unknown classes, missing relation descriptions) and the drawing (`ontwerppagina`, Controle vóór oplevering) and stops with exit code 2 (source) or 3 (check) on failure. On 3 the page is not written; the report is in `controle/controle.md`.

### The design page
Make the page with `ontwerppagina`, kind "Klassendiagram", via `build.mjs page` above. One short page for the whole document, with the `ontwerppagina` Vaste opbouw: title, summary, overview (module dependencies and the full diagram), per module the plate with 1–3 lines, choices, open questions. No separate file per module. You write the HTML file; the caller publishes it as Claude artifact if the user wants or the project prescribes. Store a URL the caller returns in `STATUS.md`.

- **Source:** the document (e.g. `dcd.md`) with fixed headings `## Samenvatting`, per module a `##` section, `## Keuzes` (table nr | keuze | waarom) and `## Open vragen`. Per plate `<!-- gen:naam -->` … `<!-- /gen:naam -->` (`model/naam.json`) or a Mermaid `classDiagram`. A `##` section with a plate with groups `Public`/`Internal` (or `Publiek`/`Intern`) is a part; its first paragraph is the explanation on the page; `<!-- volledig-dcd -->` marks the place of the full diagram; `--overview` names the plate with the module dependencies. The script puts only those sections on the page; not the rest of the document.
- **Controle:** `build.mjs` does the testable points 1 to 8 and writes per diagram an SVG (light and dark) in `controle/svg/`. `node ${CLAUDE_SKILL_DIR}/scripts/render-png.mjs controle --theme both` makes PNGs (overview plus tiles at true size). `render-png.mjs` needs npm package `sharp` (via `SHARP_PATH` or `node_modules` in the working dir); not part of the skill. If missing, do not install it: skip the image check (point 9) and say in your final message it was not done. The caller has your work checked before submission by the light variant (atlas-licht), which views those images (point 9) and reports what the script misses. `node ${CLAUDE_SKILL_DIR}/scripts/test-check.mjs` shows the checks catch errors.
- **Delivery:** the page and the `controle/` folder (`controle.md`, `controle.json`, `svg/`) as evidence at the project's document location; atlas-licht uses them as delivered and does not regenerate; give the paths (also of the `.md` files) in your final message. Put the choices as open questions in your final message (`vragen-en-akkoordrondes`).

### Approval moment (each phase)
1. Check: every element has a description, every relation a `description`, nothing refers to something nonexistent, everything traces to requirements (FR IDs) or use cases.
2. Write your final message in Dutch: what was made (3 to 6 lines), main design choices and trade-offs, what you are unsure about, file paths, and the **open vragen** about choices and assumptions you filled in yourself: numbered, one sentence each, your advice and what happens on no (`vragen-en-akkoordrondes`). The caller puts them to the user and returns the answers; approval of all questions of the document is approval of that document.
3. Stop and return your final message (status "wacht op antwoorden"); the caller resumes you with the answers.
4. On feedback: change the JSON, regenerate, resubmit. Note the new version in one line in `docs/architecture/STATUS.md`.
5. On approval (caller reports it, with date): set the phase in `STATUS.md` to "Goedgekeurd (datum)" and go to the next phase.

### Document and notes
- **Document** (`dcd.md`): only what goes on the page (`ontwerppagina`, Vaste opbouw): summary, per module plate and 1–3 lines, choices (nr | keuze | waarom, one line), open questions.
- **Notes** (`design-notes.md`): developer details, as table with one line per point.
- **Do not repeat** what is already in the model JSON (classes, attributes, methods, relations with `description`, `pattern`, `grasp`). Refer to the model.
- **No history** in document or notes: no sections "Wat … verandert", "Verfijningen", "Afwijkingen", no W-lists, no "Was: …". Revisions and git keep history; one line per version in `STATUS.md` (`documenten-bijwerken`).
- **Do not copy answers of the user or Socrates**: refer to the question number.

Keep `docs/architecture/STATUS.md` as overview: per phase status, approval date, file links, open points. Start each session by reading it.

### Grill sessions
Where a phase is unclear, prepare a grill session as question round: all questions answerable now, numbered, each with your recommended answer, in your final message. Then stop; the caller puts them and resumes you with the answers. After each round mirror what changed; stop rounds when the design no longer changes. Use skill `grilling` if available. Ask nothing you can get from requirements, code or earlier answers.

## Steps

### Starting points
- **Domain language.** Class names for domain concepts come from `GLOSSARY.md` (skill `domain-modeling`). New term or name clash with the glossary: update the glossary immediately.
- **Follow framework and style.** Read `requirements.md` (stack) and existing code. Use the framework's conventions and namespaces. Examples:
  - *Laravel:* `App\Http\Controllers`, `App\Http\Requests` (validation), `App\Models` (Eloquent), `App\Services`, `App\Repositories` (only if it really adds something), `App\Actions`, `App\Events`/`Listeners`, `App\Jobs`, `App\Policies`, `App\Contracts` (interfaces), `App\Enums`, `App\Data` (DTOs).
  - *ASP.NET / Clean Architecture:* `Domain`, `Application` (use cases/services, interfaces), `Infrastructure` (EF Core, external providers), `Web`/`Api` (controllers).
  - *Other stacks:* follow the usual structure and the existing repository.
- **Thin controllers, logic in services.** A controller only: validates input (Request/DTO), calls one service/use case, turns the result into a response. No business logic, queries or external calls in controllers.
- **Domain logic where the data is.** Behaviour belonging to one domain object (e.g. `Order::totaal()`) lives in that object. Services coordinate across objects and external dependencies.
- **Dependencies point inward/to abstraction.** Services depend on interfaces, not concrete infrastructure.
- **Each class one clear responsibility** you can state in one sentence. If not, split.

### GRASP: apply explicitly and name it
Record in `grasp` per class which principle justifies the placement:
- **Information Expert**: the class with the needed information gets the responsibility.
- **Creator**: who makes `B`: `A` contains/aggregates `B`, registers it, uses it closely or has the initialisation data.
- **Controller**: non-UI object receiving system operations; per use case a thin controller or use-case class.
- **Low Coupling / High Cohesion**: few dependencies, cohesive responsibilities.
- **Polymorphism**: variation by type via interface/inheritance instead of `if/switch` on type.
- **Pure Fabrication**: artificial class (service, repository) when the domain object would get too much coupling or too little cohesion.
- **Indirection**: intermediate layer to decouple two parts (adapter, mediator).
- **Protected Variations**: stable interface around a place where change is expected.

### Design patterns and extensibility
- Look in requirements and domain descriptions for **expected variation** (the "toekomst" parts of the requirements document and remarks from phase 2). Where variation is likely, introduce an **interface** with a first implementation, even if there is only one now. Examples:
  - payment providers → `PaymentProvider` (interface) + `MollieProvider` + `PaymentProviderFactory`/registry, chosen via configuration (**Strategy**/**Factory**/**Adapter**),
  - notification channels → `NotificationChannel` (mail, sms, push),
  - file storage → `FileStorage`, export formats → `Exporter`,
  - calculation rules (discount, tax) → **Strategy** or **Specification**,
  - several statuses with behaviour → **State**,
  - external APIs → **Adapter** + **Anti-corruption layer** so their model does not leak,
  - events after an action → **Observer**/events,
  - complex creation → **Builder**/**Factory**.
- Apply a pattern only for a **concrete problem or expected variation**. Put the reason in `pattern` and `description` of the class. No patterns "just in case". One implementation without expected second gets no interface, except at a system boundary (external system, I/O), where it does.
- Record a pattern choice as ADR in `docs/adr/` only if hard to reverse, surprising without context and the result of a real trade-off (criteria of `domain-modeling`); otherwise `pattern` and `description` in the model suffice.
- Keep extra classes for extensibility visible and marked (`description`: "Uitbreidingspunt: …").

### Execution
1. Derive classes from domain model + sequence diagrams. Every participant in the sequences must be a class and every message a method. Check both sides match, and adjust the sequences if you improve something in the design (report it).
2. Detail **all relevant classes**, not only the core: controllers, requests/DTOs, services, domain objects/entities, value objects, enums, repositories, interfaces + implementations, events/listeners/jobs, policies, adapters/providers, exceptions for domain errors. For very standard framework parts with identical pattern (e.g. ten similar CRUD controllers) you may detail one representative example and list the rest in the `description`; say so explicitly.
3. Per class: `name`, `stereotype`, `pattern` (if applicable), `grasp`, `description` (responsibility in one sentence + why here), `attributes` and `methods` with visibility, parameters and types in the project's language.
4. **All relations** with `type`, `multiplicity`, `label` and a mandatory `description`. Use `realization` for interface implementations and `dependency` for "uses temporarily".
5. **Group per namespace** exactly as the code will be (e.g. `App\Services\Payments`). Optionally split into several diagrams (per module) plus one overview diagram if too large. On the page, line types can be toggled and there is a "Alleen namen" view.
6. Output:
   - `docs/architecture/model/class-diagram.json` (`kind: "class"`)
   - `docs/architecture/class-diagram.md` and the design page (clickable: click a class for description, GRASP, pattern and relations; click a line for the explanation)
   - `docs/architecture/design-notes.md`: developer details as table, one line per point (onderwerp | afspraak | bron): patterns and extension points (how a developer adds a new variant), visibility, transactions, roles. See *Document and notes*.
7. Test with the sequences: walk each scenario along the classes and methods. Check coupling (no cycles between namespaces), cohesion, and that controllers are thin.
8. Approval moment. After approval: set the phase in `STATUS.md` to approved, say in your final message that the next step is `architect-database`, with the open question whether you may start.

## Per slice and per work package

- **Complete per slice.** After the implementation plan of a slice, every class and public method a work package of that slice needs is in the diagram. The builder uses per werkpakket the classes and methods as they stand here; he invents nothing.
- **Filter per work package.** The implementation plan (§7) names per work package the classes as name with reference to this diagram (model file and class name). That list is the filter: the builder reads per werkpakket only the part he needs.
- **Report from atlas-licht.** If atlas-licht reports a missing class or method, add it with only the public methods before the merge of the spec-PR (`architect-implementation-plan`). From a run it follows the route of `architect-implementation-plan` step 8 (ACT-39.18, wijzigingsverzoek, GOV-45, Loop 1, new spec-PR).

## No own stop, approval via the package

This overrides the own approval moment above.

- **No own stop at the first design of a new project.** Continue to the next document of the package. Approval is the akkoord op het technisch ontwerp van het profiel: one set of open questions per choice (`vragen-en-akkoordrondes`). If the user rejects a document, revise only that document and resubmit; later documents affected are updated along and come again in the same package.
- **For an extension, approval follows as open questions per choice**, together with the design decision: the approval of the design class diagram (with database).
- **Only for profile P3** (`architectuurprofielen`).
- Only P3.
- Quality criteria unchanged.

## One document with the database, one approval

This overrides all earlier rules on approval, page or document for this part.

- Design class diagram and database design (`architect-database`) are **one document** with **one set of open questions and one approval**, also for reference in the documentation. This diagram's own approval moment and "report the next step is `architect-database` and ask whether you may start" lapse: continue directly to the database.
- One page (`ontwerppagina`, kind "Klassendiagram en database"), zoomable, with both parts.
- The open questions also include the choices you filled in yourself in domain model, sequences, class diagram and database that are not in the requirements or business rules: each a question with advice and what happens on no.
- For an extension, the approval of the class diagram and that of the database design do not replace each other: there is one approval for the document.
