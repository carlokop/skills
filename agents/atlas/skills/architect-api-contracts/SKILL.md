---
name: architect-api-contracts
description: Per slice, write the build contract (OpenAPI file plus readable version for P2/P3, or template-contract table for P1; bouwcontract, templatecontract) and put its choices to the user as open questions. Use after the slice division or per slice on an extension.
---

# Build contract per slice (OpenAPI)

Paths here are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project. Project rules on how a contract is approved (e.g. always on an Artifact page) override this skill. All output to the user is in Dutch.

## Goal
Write the build contract per slice (built on by the frontend) and put its choices to the user as short open questions in your final message (contract and readable version are reference). The contract follows the design: never derive the UI from the contract.
- P2/P3: API contracts as an **OpenAPI file** plus a **readable version** generated from it.
- P1: a **template contract** as a **table** (template × field × source) from the content model of `architect-cms-configuratie`. OpenAPI plus readable version only where a real API exists (own endpoints, integrations, headless CMS whose API the frontend calls).

## Trigger
A slice division (`planning-and-task-breakdown`), or on an extension the design per slice.

## Input
The slice; approved paginabrieven and designs (binding); the vision; the profile's technical design (P3 class diagram + database design, P2 component/route/data design, P1 content model); existing APIs; from `architecture.md` the OpenAPI version and tool. **Not** the mock data.

## Output
- The slice's **OpenAPI file** in the project repo, in `docs/architecture/`. Per operation: route, request, response, status codes, error format, authorization, reference to UC and AC. Per field the **source** (brief, UC/AC or BR) in the file as `x-bron`.
- The **readable version**, generated from that file, as a file at the project's document location; give the path in your final message. At the top the **revisie**: the content hash of the OpenAPI file (`git hash-object <pad>`), to compare with `git rev-parse <ref>:<pad>`; it stays equal after a squash. Explanation in Dutch, field and route names in English. Per page: data shown or sent, actions, error messages, source per field. Below, per operation a table: what it does, in, out, who.
- P1: the template contract as a table, in a file at the same place.
- Status `Ter goedkeuring`.

## Steps
1. Per page and AC of the slice, determine which data and actions the frontend needs. Take them from the brief, not from the design or mock data.
2. Per operation in the OpenAPI file: route, request, response, status codes, errors, authorization, in the version from `architecture.md`. P1: per template the fields in the table; do not rebuild the content model.
3. Fill the source of every field (`x-bron`; P1 the source column). "Mock" is not allowed. Example data in the file is not binding.
4. Check the contract fits the technical design and for breaking changes (`api-and-interface-design`, `deprecation-and-migration`).
5. **Make and check the readable version** (only where there is an OpenAPI file):
   - Put the file in `docs/architecture/`.
   - Check it is valid for the chosen OpenAPI version.
   - Generate the readable version with the tool from `architecture.md`; do not write it yourself. The tool runs without adding anything to the project (e.g. `npx` or a container); if it must enter the project, a developer does that.
   - **Controle 1 (you, before the akkoord):** the readable version states at the top exactly the content hash of the OpenAPI file (`git hash-object <pad>`).
   - Write it at the document location and give the path in your final message.
6. If something in a brief cannot be built, put a question in your final message (brief: a request to Socrates, prepared as grill session with `vragen-en-akkoordrondes`; design: an open question to the designer, now the user) or file a wijzigingsverzoek the user approves. Never change the brief or design from the contract.
7. Put the contract's choices to the user as open questions in your final message (no akkoord on the readable version as a rendering of the contract), for the akkoord op het bouwcontract per slice, after the implementation plan: P2/P3 with the paths of the readable version and OpenAPI file; P1 the table, and where a real API exists also the readable version. An akkoord on all questions is the akkoord on the contract. Content and order of slices have their own akkoord op het sliceplan (`architect-vertical-slices`) and are not part of this. If a condition in your instructions applies (user also approves plan and design per slice), design and plan are included. On afkeuring revise the contract and put it again.
   - If the OpenAPI file changes, regenerate the readable version (new revisie; answers to the earlier questions lapse; put again).
   - **If controle 2 fails** (whoever builds the slice compares before building the content hash in the readable version with the OpenAPI file (`git rev-parse <ref>:<pad>`) and reports a difference via the caller): generate a new readable version from the current file, even if you revert the change. The slice goes through the akkoord op het bouwcontract again. If it fails a second time for the same slice, the user decides.

## The page for the user
Make the page with `ontwerppagina`, kind bouwcontract. One page for the whole document. Write the HTML file and give the path in your final message; the caller publishes it as a Claude artifact if the user wants or the project prescribes. Store a URL the caller returns in the status file. Put the choices as open questions in your final message (`vragen-en-akkoordrondes`).

## Quality criteria
- Every field and operation traces to an approved paginabrief, UC/AC or BR, not to mock data (criterion for the akkoord op het bouwcontract).
- Contract fits the technical design; P1: every field comes from the content model.
- One error format; names in English, explanation in Dutch.
- No breaking change without akkoord and migration path (`deprecation-and-migration`).
- Where OpenAPI: file valid, readable version generated from exactly that revisie (not written separately), source per field in the file.
- Data shape follows the contract; content and function of the page follow brief and design.

## Dependencies
Per profile (slices: `planning-and-task-breakdown`): P1 `architect-cms-configuratie` (content model; that skill first); P2 `architect-componentontwerp`; P3 `uml-class-diagram`. Contract design rules: `api-and-interface-design`. Also `vragen-en-akkoordrondes` and `architect-architecture-choice` (OpenAPI version and tool).

## Example
P3, slice *Winkelwagen*, AC-02.1: `POST /carts/{cartId}/items` with `productId`, `quantity`, each `x-bron: AC-02.1`; `201` with the cart, `409` in the standard error format when out of stock (`x-bron: BR-02`). Readable version, content hash at the top: page *Productdetail* shows `name`, `price`, `stock` (source: brief); action *In winkelwagen* calls that route; error message *Niet op voorraad* (BR-02). P1: template *Productpagina* with `name`, `price`, `allergens`; a classic theme without own API gets no OpenAPI file.

## Risk and residual risk
Readability of the readable version depends on the tool; visible at the first slice (question to Atlas or wijzigingsverzoek). Atlas checks validity and revisie; the main session checks the revisie before the spec-PR (vaste controles), the builder before building. The caller has your work checked before submission by atlas-licht (`ontwerp-controle`): every field and operation traceable, contract fits the design. On the questions only 'volledig gecontroleerd' or what is missing. Whether the API choices are the best only the user judges; known residual risk.

## Design rules
This skill covers only the **form of the build contract**: OpenAPI file as source, readable version, source per field (`x-bron`: brief, UC/AC, BR), the P1 template contract and putting it forward for the akkoord. The **design rules** are in `api-and-interface-design`: contract first, one error format, validation at the boundary, add over change, pagination. Apply them, do not repeat them.
