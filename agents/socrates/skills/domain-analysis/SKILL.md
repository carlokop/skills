---
name: domain-analysis
description: Record business rules, immutable rules and lifecycle of domain concepts in business language, as input for the architect's domain model. Concepts and glossary go via domain-modeling.
---

# Domeinanalyse: bedrijfsregels en levenscyclus

Output to the user is in Dutch. Paths below are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

## Goal
Record in business language what may, must and can happen in the domain: business rules, immutable rules and lifecycle. The domain model itself (concepts, relations, multiplicity, domain areas) is out of scope: the architect makes it with `uml-domain-modelling`. This skill supplies what is missing there: the rules and the lifecycle.

## Use what exists
- **Concepts, sharp terms, scenarios, glossary:** skill `domain-modeling`. Apply it; do not repeat its method. Update `GLOSSARY.md` directly.
- **Use cases:** skill `uml-use-cases`.
- **The model:** skill `uml-domain-modelling`.

## Precondition
Use cases exist (draft or approved). Without them there is not enough to base rules on.

## Steps
1. **Sharpen concepts** via `domain-modeling`: clashes with the glossary, overloaded words, edge cases that force boundaries.
2. **Bedrijfsregels** per concept or process: what applies on create, change, cancel, delete, retain and access. Give each rule an ID (`BR-001`) with source (FR- or UC-ID). Reference these IDs from the use cases instead of repeating the rules.
3. **Onveranderlijke regels** in business language ("een betaalde bestelling kan niet meer worden gewijzigd").
4. **Levenscyclus** per concept where relevant, as a table: van-status, naar-status, trigger, voorwaarde, wie mag het. Do not draw diagrams by hand.
5. **Randgevallen:** exceptions, rules sensitive to concurrent use, audit and retention duty.
6. **Compare** with existing documentation and code (as `domain-modeling` prescribes) and report contradictions.
7. **Open questions:** domain decisions not yet settled. Technical modelling questions go as a request to the architect (Atlas) in your final message; the caller passes them on.

## Output
`docs/architecture/business-rules.md` with:
- Bedrijfsregels (`BR-`) met bron
- Onveranderlijke regels
- Levenscyclus per begrip
- Randgevallen
- Open vragen en conflicten met bestaand gedrag

Link the file to the requirements document and let it go along with that document's approval. It is input for the domain model.

## Rules
- Separate confirmed rules from candidate interpretations.
- Choose no database technique, ORM, service boundaries or deployment.
- Make no domain model and change no approved model.
- Invent no behaviour to fill a gap: record the gap or ask.
