---
name: architect-cms-configuratie
description: "Write the technical design for profile P1 (CMS): content model with fields per template and block, templates, plugins, integrations and platform configuration. Use after the akkoord op de richting with profile P1 and per slice on an extension."
---

# Content model and platform configuration (P1)

Output to the user is Dutch.

## Goal
Technical design for profile P1: the content model with fields per template and block (content types, fields, taxonomies, roles), templates and blocks per paginatype, plugins, integrations and platform configuration. On an extension the same for the slice. The per-slice **template contract** is not made here: `architect-api-contracts` does that, based on this content model. Update the content model per slice if an extension requires.

## Trigger
Profile P1 approved at the akkoord op de richting. Also after afkeuring of the content model at the akkoord op het technisch ontwerp: revise and put again. On an extension: the design per slice for P1.

## Input
The profile ADR (platform, theme, plugins, hosting), paginabrieven, designs and pattern library.

## Output
One document for the akkoord op het technisch ontwerp: content model, templates and blocks per paginatype, plugins and integrations; optionally a sequence diagram, only for an integration. The content model names per template and block the fields with their source.

## Steps
1. Read the profile ADR, briefs, designs and pattern library.
2. Determine the content types per paginatype. Take fields from the briefs, with source.
3. Record taxonomies and roles: who manages which content.
4. Per paginatype record a template with its blocks, following design and pattern.
5. Record plugins and integrations. Make a sequence diagram (`uml-sequence-diagrams`) only for an integration, inside this document.
6. Check the document against the quality criteria.
7. Put the document's choices as open questions in your final message, one per choice (`vragen-en-akkoordrondes`). An akkoord on all questions is the akkoord op het technisch ontwerp. On afkeuring revise and put again.

## The page for the user
Make the page with `ontwerppagina`, kind contentmodel. One page for the whole document. Write the HTML file and give the path in your final message; the caller publishes it as a Claude artifact if the user wants or the project prescribes. Store a URL the caller returns in the status file. Put the choices as open questions in your final message (`vragen-en-akkoordrondes`).

## Quality criteria
- Every paginatype has a template.
- Every field from the briefs is in the content model; no field from mock data.
- Every brief has a place in the design and the document fits the profile table (criterion for the akkoord op het technisch ontwerp).

## Tools and templates
Template for the content model (table content type × field × source) and for templates and blocks.

## Dependencies
`architectuurprofielen`, `architect-architecture-choice` (profile ADR). `architect-api-contracts` depends on this skill for P1, not the other way round.

## Example
Bakery on a CMS (P1): content type *Product* with naam, prijs, foto, allergenen (bron: brief *Productpagina*, BR-03); taxonomy *Categorie*; template *Productpagina* with blocks *Kop*, *Productinformatie*, *Allergenen*; a contact-form plugin. `architect-api-contracts` derives slice 1's template contract from this.
