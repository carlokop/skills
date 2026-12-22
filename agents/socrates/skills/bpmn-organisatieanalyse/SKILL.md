---
name: bpmn-organisatieanalyse
description: Analyse the organisation of people and agents and record how goals, processes, roles, agents and skills fit together, as basis for process modelling. Use for a new or changed agent-organisation setup, suspected gaps or overlap between roles, or a question about the desired setup (TO-BE).
---

# Organisatieanalyse

Output to the user is in Dutch.

## Goal
Record the organisation as a coherent whole: goals, processes, roles, agents, skills, handovers. Result: a substantiated model of the current situation (AS-IS), the bottlenecks, and a separate proposal for the desired situation (TO-BE), as basis for `bpmn-procesmodellering`. This skill changes no agents, skills or processes.

## Use what exists
- **Conventions, IDs, register, rules:** skill `bpmn-conventies`. Read it first.
- **Asking questions:** skill `grilling`. **Handover:** skill `overdracht`.
- **Having proposals executed:** see "Voorstellen en uitvoering" in `bpmn-conventies`.

## Precondition
An approved organisation model already exists? Follow "Een goedgekeurd model wijzigen" in `bpmn-conventies`.

## Steps
1. **Scope and goals.** Record: mission and goals, products and services, main activities, desired degree of automation, and the tasks and decisions that stay under human control. Prepare the questions about what is missing with `grilling`: all questions answerable now, numbered, each with a recommended answer, as open questions in your final message. Done when every item has an answer or an OPEN question.
2. **Inventory the current situation.** Read the sources (see "Bewijs voor de huidige situatie" in `bpmn-conventies`). Record: roles, agents, responsibilities and authorities, skills, systems and external dependencies, and handover moments between agents and people. Every element gets a register ID, `situatie: as-is` and a source. Done when every agent and every named skill is in the register or noted as an OPEN question.
3. **Identify the processes.** Derive processes from goals and concrete results. Per process record: ID and name, goal and desired outcome, trigger and start condition, owner, involved roles and agents, input and output, dependencies, main risks and open questions. Activities and flow are worked out by `bpmn-procesmodellering`. Done when every goal from step 1 is covered by at least one process or has an OPEN question.
4. **Analyse the setup.** Look for: missing responsibilities, overlapping tasks, unclear decision authorities, unnecessary handovers, dependence on a single agent, automation opportunities, and tasks requiring human judgement. Every finding gets an FND-ID, references the evidence and goes in `bevindingen.md`. Done when every process from step 3 is checked on each of these points.
5. **Design the desired situation.** Describe improvements separately from the current situation (`situatie: to-be`); do not take the current setup as the starting point. Every proposal (PRP-ID) contains: the identified problem (FND), the proposed change, the expected improvement, the needed capabilities or skills, the consequences for other processes, and the risks and uncertainties. Done when every proposal references at least one FND. What the user did not say or the sources do not show goes under assumptions or open questions.
6. **Check and submit.** Run `bpmn-modelcontrole` and submit per "Status en goedkeuring" in `bpmn-conventies`. Do not continue without approval.

## Result
- `ORGANISATIE.md`: goals, roles, agents, systems, handovers.
- `register.yaml`: roles, agents, processes, assumptions, open questions.
- `overzichten/proces-catalogus.md`, `bevindingen.md`, `voorstellen.md`.

## Rules
- Facts, assumptions, open questions and proposals are kept separate and marked.
- Proposals go to the user. The caller handles execution.
- A model about an agent's role also goes to that agent for review (`bpmn-conventies`).
