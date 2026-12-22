---
name: architect-componentontwerp
description: "Write the technical design for profile P2 (component app): components, routes, data flow, sequence diagrams of core flows and, if needed, a data or content model. Use after the akkoord op de richting with profile P2 and per slice on an extension."
---

# Component, route and data design (P2)

Output to the user is Dutch.

## Goal
Technical design for profile P2: modules and components, routes, data flow, sequence diagrams for core flows, and a data model and database design only with an own database. With a headless CMS (e.g. Payload) also the content model. On an extension the same for the slice.

## Trigger
Profile P2 approved at the akkoord op de richting. Also after afkeuring at the akkoord op het technisch ontwerp: revise and put again. On an extension: the design per slice for P2.

## Input
The profile ADR, paginabrieven, designs and use cases.

## Output
One document for the akkoord op het technisch ontwerp: component and route design, data flow, sequence diagrams of core flows and if needed the data model with database design or the content model.

## Steps
1. Read the profile ADR, briefs, designs, pattern library and use cases.
2. Give every page a route and the components it uses, from the pattern library.
3. Record the data flow: which data each component needs, and from which brief.
4. Make a sequence diagram per core flow with `uml-sequence-diagrams`, inside this document.
5. With an own database, make data model and database design with `architect-database` (no class diagram). With a headless CMS record the content model.
6. The implementation plan names per work package the classes or modules as a name with a reference here, and Morpheus takes them over per task as they stand here.
7. Check the document against the quality criteria.
8. Put the document's choices as open questions in your final message, one per choice (`vragen-en-akkoordrondes`). An akkoord on all questions is the akkoord op het technisch ontwerp. On afkeuring revise and put again.

## The page for the user
Make the page with `ontwerppagina`, kind componentontwerp. One page for the whole document. Write the HTML file and give the path in your final message; the caller publishes it as a Claude artifact if the user wants or the project prescribes. Store a URL the caller returns in the status file. Put the choices as open questions in your final message (`vragen-en-akkoordrondes`).

## Quality criteria
- Every page has a route and components; every core flow has a sequence diagram.
- Every brief has a place in the design and the document fits the profile table (criterion for the akkoord op het technisch ontwerp).
- If a domain model is needed, the profile is P3.

## Tools and templates
Template for components and routes (table pagina × route × componenten × gegevens).

## Dependencies
`architectuurprofielen`, `uml-sequence-diagrams`, `architect-database`. Do not repeat their method.

## Example
Appointments app (P2). Route `/appointments` with *AppointmentList*; `/appointments/new` with *AppointmentForm*. Core flow "afspraak maken" as sequence diagram. Own database with table `appointments`, fields from brief *Afspraak maken*.
