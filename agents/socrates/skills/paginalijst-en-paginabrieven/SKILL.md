---
name: paginalijst-en-paginabrieven
description: Make the paginalijst with "nu" and "later", set the ontwerpniveau per page and write a paginabrief per "nu" page; after the design, align the briefs. Use after the use cases and when aligning with the design.
---

# Paginalijst en paginabrieven

Output to the user is in Dutch. Paths below are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

## Goal
Record what is on each page and why. Socrates makes the paginalijst with "nu" and "later", sets the ontwerpniveau per page and writes a **paginabrief** for every "nu" page. After the design he aligns the briefs. The brief is binding for the bouwcontract; the design is binding for the look.

## Trigger
- New project: after the use cases → paginalijst and briefs; again after a remark from Atlas or a rejection at the akkoord op het analysepakket. Architecture choice and designs ready → align; also after rejection at the akkoord op de richting.
- Extension: after the extension's use cases, or if the briefs are still missing → paginalijst and briefs; again after a remark from Atlas or a rejection at the akkoord op de use cases en brieven van de uitbreiding. After the design → align; also after rejection at the akkoord op het paginaontwerp.

## Input
The vision, the use cases, the kern (draft), the design system and pattern library if they exist, and the profile table (`architectuurprofielen`). When aligning: the designs (the export supplied by the designer (now the user): the fixed version) and the briefs.

## Output
The document `pages.md`:
- the **paginalijst**: per page name, goal, paginatype (contentpagina, overzicht, detail, formulier, landingspagina), UC and AC IDs, "nu" or "later" with reason, and ontwerpniveau ("brief" or "ontwerp", with the criterion);
- at the top a short **advieslijst**: which pages belong in slice 1 and which paginatypen to design first;
- a **paginabrief** per "nu" page: paginatype, doel, gegevens (which fields, from which UC or BR), acties, toestanden (leeg, fout, bezig), UC and AC IDs;
- when aligning: updated briefs with a **list of differences** from the design. For an extension: the updated paginalijst with per affected page ontwerpniveau and brief, or "geen pagina geraakt".

## Method
1. Read the vision, the use cases and the kern; read design system and pattern library if they exist.
2. Name the pages with goal, paginatype and UC and AC IDs.
3. Choose per page "nu" or "later" with reason: "nu" if the page covers a core requirement or slice 1 needs it; "later" if it covers no core requirement or waits on another page. Together the "nu" pages cover the kern.
4. Set the ontwerpniveau. "Ontwerp" if at least one rule is true: (1) first page of a paginatype; (2) a component not in the design system or pattern library; (3) brand-defining (home, landingspagina, campagne); (4) conversion-sensitive (aanmelden, bestellen, offerte, betalen). Otherwise "brief". Name the rule. You propose, Atlas checks, the user decides.
5. Write a brief for every "nu" page. A "later" page gets no brief yet (that happens at a later extension).
6. Put the advieslijst at the top.
7. Have list and briefs checked by Atlas: put a request to Atlas in your final message and stop (status "wacht op antwoorden"; `vragen-en-akkoordrondes`). The caller starts Atlas and returns his remarks. Without remarks, a new project continues with the kern and the akkoord op het analysepakket, an extension with the akkoord op de use cases en brieven, with open questions per choice for the user.
8. **Align:** compare the design with the brief. If the design adds or drops a data item or action, update the brief and put the difference in the list. Mock data is never a source. A question about the design goes to the designer (now the user), as an open question in your final message. Then follows the akkoord op de richting (new project) or op het paginaontwerp (extension).
9. For an extension: first determine whether it affects pages. If not, write "geen pagina geraakt".

## Quality criteria
- Every "nu" page has a brief with gegevens, acties and UC/AC.
- The ontwerpniveau names the criterion.
- Every data item in a brief comes from a UC/AC or BR, not from mock data.
- The "nu" pages cover the kern (akkoord op het analysepakket).
- After aligning, brief and design say the same about data and actions (akkoord op de richting or op het paginaontwerp); the differences are in the open questions.

## Tools and templates
Template for `pages.md` (paginalijst as table, brief as fixed block), as a file at the document location; the questions in your final message (`vragen-en-akkoordrondes`).

## Dependencies
`requirements-analysis` (vision), `uml-use-cases`, `architectuurprofielen`, `architect-use-case-review`, `vragen-en-akkoordrondes`.

## Example
Webshop. *Productdetail*: type detail, UC-01 and UC-02, "nu", ontwerpniveau "ontwerp" (rule 1). Brief: gegevens naam, prijs, voorraad (BR-02), foto's; actie "in winkelwagen" (AC-02.1); toestanden "niet op voorraad" and "laden". *Over ons*: contentpagina, "later", no brief yet. If alignment shows the design also displays the levertijd, Socrates adds "levertijd" to the brief and to the list of differences.
