---
name: architectuurprofielen
description: "Shared reference for the three architecture profiles (P1 CMS, P2 component-app, P3 maatwerk): choice questions, products, skills per profile, growth signals. Use for project type in the visie, the architecture choice, the growth check on an extension, and the gate on required documents."
---

# Architectuurprofielen

A **reference**, not a procedure. Other skills point here and don't repeat the table. The producttabel (per product verplicht, optioneel or n.v.t.) is not in this skill: if the project has one, it is the source of truth and wins on a conflict. If missing, tell the caller. Output to the user is Dutch.

## Goal
One place for the three profiles: P1 configuratie/CMS, P2 component-app, P3 maatwerk met domeinmodel, with choice criteria, products per profile (verplicht, optioneel or n.v.t.), skills per profile, growth signals.

## Who uses it when
- Socrates: project type in the visie.
- Atlas: profile choice at the architecture choice; growth check at every extension.
- Caller: reference only, to know which documents are required; the akkoord on the profile's technical design checks against the producttabel.

## Input and output
Input: project type, requirements, paginalijst. Output: a profile choice with reasons (for the profile-ADR) and a list of the profile's required products, for the gate.

## Content
1. **The choice in two questions.** Does a standard platform meet the requirements through configuration, theme and plugins? Yes → P1. If not: is there business logic with own rules and states? Yes → P3, no → P2. A CMS configured in code with a component frontend (e.g. Payload) is P2. Choose on criteria, not technology.
2. **Project type signals:** kind and number of pages, business logic, own data, integrations, who manages content, expected growth.
3. **Products per profile:** the producttabel (above), also at a new project's first design. P1 and P2 have one technical document in the akkoord on the profile's technical design, P3 four.
4. **Skills per profile:**
   - P1: `architect-cms-configuratie` (the contentmodel; `architect-api-contracts` makes the templatecontract per slice).
   - P2: `architect-componentontwerp`, with `uml-sequence-diagrams` and, with an own database, `architect-database`.
   - P3: `architect-modeling` with `uml-domain-modelling`, `uml-sequence-diagrams`, `uml-class-diagram` and `architect-database`.
   - Every profile: `architect-architecture-choice`, `architect-vertical-slices`, `architect-api-contracts`, `architect-conventions`, `architect-implementation-plan`.
5. **Growth signals:** (1) business rules with states the platform doesn't cover; (2) own data with relations outside the contentmodel; (3) more custom code than configuration; (4) integrations with transactions. The profile only changes to heavier (P1 → P2 → P3), via an extension: a new profile-ADR replacing the old, user akkoord, and the new profile's documents with their own akkoord. If the use cases are light, Socrates brings them to full form.
6. **Existing rules per profile:** database design (`architect-database`) fully for P3, for P2 only with an own database, not for P1; design the core fully upfront for P3; the user approves API contracts (P1: the templatecontract); Socrates makes the use cases and Atlas checks them, light form for P1.

## Quality criteria
Each profile names per product verplicht, optioneel or n.v.t.; growth signals are testable; the table equals the project's producttabel.

## Dependencies
None. Used by `requirements-analysis`, `architect-architecture-choice`, `architect-cms-configuratie`, `architect-componentontwerp`, `paginalijst-en-paginabrieven` and the caller.

## Example
A bakery site with 12 content pages in 3 paginatypen, content managed by the client, no own rules: question 1 yes, so P1. A webshop with own discount rules and an order lifecycle: question 1 no, question 2 yes, so P3.

## Size
Keep small: only the table, questions and signals. Procedures live in the per-profile skills.
