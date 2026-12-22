---
name: ontwerppagina
description: "Turns a design document into one short, self-contained HTML page for the user: managementsamenvatting, zoomable diagrams with 1–3 lines per part, keuzes with reasons, open vragen. Use for every design document the user sees: architecture, contentmodel, componentontwerp, domeinmodel, interactiediagrammen, klassendiagram, database and the readable version of the bouwcontract."
---

# Ontwerppagina

Page text and output to the user are Dutch.

## Rules
1. One page per document kind. Never a page per module, area or use case.
2. The page comes from the source file (model JSON or Markdown) via the skill's script. Never by hand. At the bottom: "Gegenereerd uit <bron>. Bij verschil geldt het bestand."
3. Self-contained: no external scripts, fonts or runtime. All diagrams are SVG in the page, light and dark.
4. Layout is computed at build time (see Opmaakprogramma). No grid in model order.
5. Delivery: the HTML file at the project's document location; give the path in your final message. The caller publishes it as a Claude artifact if the user wants or the project prescribes; store a URL the caller returns in the statusbestand. Then open questions about the choices in your final message (`vragen-en-akkoordrondes`).

## Opmaakprogramma
* Layout comes from a fixed program that knows groups and routes lines around boxes. It runs at build; the page contains only the drawing (positions and lines), no program.
* **Chosen: ELK** (Eclipse Layout Kernel, elkjs 0.9.3, algorithm *layered* with nested groups and orthogonal lines). Decision of Atlas. Reason: ELK handles boxes in boxes (module → Public/Internal), routes orthogonal lines around boxes and elements, lets lines between boxes pass via the edge and places line labels without overlap; one JavaScript file, runs in Node without external service. Graphviz could do it too, but needs `dot`, which is not available; Mermaid needs a browser and doesn't return positions.
* ELK and the font (Liberation Sans, metrically equal to Arial, SIL OFL) are in the skill (`uml-class-diagram/scripts/vendor/` and `fonts/`); nothing to install. The font is also in the page so computed text sizes are right everywhere.
* A box without lines between its own elements (usually Public and External) is distributed over rows by the script, with invisible helper lines for ELK: Internal on top across the width, Public and External below side by side, no empty areas.
* After ELK the script moves line labels and box titles that still touch something to a free spot. The full diagram lets lines to the same class share their last segment (ELK `mergeEdges`), without role names and multiplicity; those are on the plate per module and in the info panel.
* If a line segment runs close along another line's last segment and bends only just before its target, or lies in line with another line's segment (misleading), the script shifts that segment to the freest spot; a begin or end segment stays on the same side of its block. Only if checks 3–8 find nothing new for that line. Then, separately, the script shifts segments over or close along a block's edge the same way, keeping 8 px clear of other lines' labels; so the shifts above stay equal. If such a segment remains, it counts as a finding and the script tries other settings (below). Dotted lines get their dashes from the end, so a shared last segment stays dotted. If a plate still has a finding or misleading line after ELK, the script tries a few other ELK settings (incl. direction right) and takes the best without findings.
* The database part (ER model) is drawn by the same script: tables as blocks with their columns, FK lines from parent to child without arrowhead, with label and multiplicity.
* Sequence diagrams are drawn by the script itself (participants in columns, messages in rows); column width follows the labels.
* An area or module is a group: a box with one colour, the same colour in every diagram. Lines are orthogonal and route around boxes.
* The program delivers per built diagram the position of every element and the path of every line. The check below reads that.
* The script of `uml-class-diagram` (`${CLAUDE_SKILL_DIR}/../uml-class-diagram/scripts/build.mjs`) is the first implementation. The other design skills get the same script after the user's akkoord on the trial.

## Vaste opbouw
The page is short. Only these sections, in this order:
1. **Titel** and one sentence on what it is.
2. **Samenvatting** (managementsamenvatting): at most 10 lines. What the system is, the modules, the 3–5 most important choices.
3. **Diagrammen**: first the overview (everything on one plate), then per part (area, module or use case) a plate in the colour from the overview. Controls: zoom (−, +, passend, 100%), drag, click an element → its lines and neighbours light up, on the right an info panel with description and relations in sentences; switch "Alleen namen" for large plates.
4. **Per part 1–3 lines** of explanation at the plate.
5. **Keuzes**: table nr | keuze | waarom, each cell one line.
6. **Open vragen**: or "Geen".

No other sections: no leeswijzer, no table of contents as a section (a navigation bar is fine), no kind-specific sections, no history ("Wat … verandert", refinements, deviations, W-lists). Details for developers live in the notes next to the document (e.g. `design-notes.md`, `database-notes.md`) and stay there.

**Source.** The document has fixed headings: `## Samenvatting`, per part a `##` section with the plate and as first paragraph the 1–3 line explanation, `## Keuzes`, `## Open vragen`. The script puts only those on the page: of a section with a plate the heading, first paragraph and plates; Samenvatting, Keuzes and Open vragen entire. Anything else in the document doesn't reach the page.

## Per documentsoort
| Soort | Overzicht | Per onderdeel |
| --- | --- | --- |
| Architectuur | Contextdiagram | Containerdiagram |
| Contentmodel | Alle inhoudstypen | Per paginatype |
| Componentontwerp | Modules en routes | Per module |
| Domeinmodel | Alle begrippen per gebied | Per gebied |
| Interactiediagrammen | Lijst use cases met gebied | Per use case één diagram |
| Klassendiagram | Afhankelijkheden tussen modules + volledig diagram | Per module |
| Database | Alle tabellen per gebied | Per gebied |
| Bouwcontract | Per pagina: gegevens en acties | Per operatie: in, uit, wie, fouten |

## Names
Names in the model and code are English. On the page, a concept shows the Dutch name from GLOSSARY.md with the English name beside it.

## Controle vóór oplevering
The caller has your work checked before submission by the light variant (atlas-licht); the questions say only "volledig gecontroleerd" or what is missing. The script does the testable points automatically and stops on an error.

**Content**
1. Every model element is in a diagram, and the page sections' text is on the page; nothing on the page is missing from the source.
2. The page works offline: no reference to an external URL.
3. Every diagram is drawn (no empty or undrawn blocks).
4. Samenvatting, keuzes and open vragen equal the source. Samenvatting at most 10 lines, explanation per part at most 3, keuzes a table nr | keuze | waarom. The check report names the sections that don't reach the page.

**Drawing (testable, per diagram)**
5. Every element lies fully inside its area's or module's box.
6. No line runs through a box or element where it doesn't begin or end, or over or close along its edge.
7. No two labels overlap, and no label overlaps an element or line.
8. A line between two areas leaves and enters a box via that box's edge.
9. The check (atlas-licht) also views each diagram as an image (render the SVG to PNG and open it; `${CLAUDE_SKILL_DIR}/../uml-class-diagram/scripts/render-png.mjs`) and reports what the script doesn't see, such as unreadable labels or lines that look tangled. `render-png.mjs` needs the npm package `sharp` (via `SHARP_PATH` or `node_modules` in the working dir); it isn't part of the skill. If missing, don't install it yourself: skip the beeldcontrole (point 9) and report in your final message that it wasn't done.

A diagram that fails any of these points is not delivered.

## Only documents for the user

This overrides all earlier rules on akkoord, page or document for this part.

- Domeinmodel and interactiediagrammen (sequences) are internal: make **no** page for them and don't submit them as page or open questions to the user. The rows in the table "Per documentsoort" lapse for the user.
- Klassendiagram and database are **one document kind** ("Klassendiagram en database"): one page with the Vaste opbouw above; overview with dependencies between modules, the full diagram and all tables per area, per module the class plates with the tables beside them. Indexes, delete behaviour and migration are in the notes, not on the page.
- The keuzes on the page also include the choices from domeinmodel and sequences that Atlas filled in himself.
