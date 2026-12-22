---
name: bpmn-rollen-en-skillmodel
description: Link the activities of approved process models to capabilities, skills, agents and responsibilities (RACI, approvals, independent review) and show what is missing. Use after a process model is approved, for a question which agent or skill is needed, or for suspected overlap or missing responsibility.
---

# Rollen- en skillmodel

Output to the user is in Dutch.

## Goal
Per activity record which capabilities are needed, which skills cover them, which agent executes, who is responsible, who decides, who reviews and where the user must approve. Then show what is missing. This skill creates no skills and changes no agent configuration.

## Use what exists
- **Conventions, IDs, register, skill status, rules:** skill `bpmn-conventies`. Read it first.
- **Activities:** from the approved process models (`bpmn-procesmodellering`).
- **Asking questions:** skill `grilling`.
- **Formal proposal:** the caller, see "Voorstellen en uitvoering" in `bpmn-conventies`.
- **Next:** `bpmn-eindontwerp` makes the artifact.

## Precondition
The process models whose activities you use have `Status: Goedgekeurd`. If not, do not continue and say so in your final message.

## Steps
1. **Fetch the activities** from the approved process models. Done when every ACT-ID from those models is in your list.
2. **Determine the capabilities** per activity (e.g. requirementsanalyse, procesmodellering, architectuurontwerp, codegeneratie, testanalyse, securityreview). Done when every activity has at least one CAP.
3. **Link skills.** Per capability find which existing skills support it. Check configuration or documentation; assume nothing about presence or behaviour. Give each skill a status (`bestaat`, `uitbreiden`, `koppelen`, `nieuw`, `onbekend`) with source and note skills that can be combined. Per skill record: ID, name, goal, capability, supported activities, input, output, users, dependencies and validation criteria. Done when every capability has a status with source per skill.
4. **Link agents and responsibilities.** Per activity record: executor (R), accountable (A), decider, reviewer, consulted (C), informed (I) and the escalation conditions. Executor, accountable and reviewer need not be the same party. Do not automatically assign final responsibility to an AI agent: record human responsibility and authorities explicitly. Done when every activity has an R and one A. RACI is an analysis model alongside the process model, not a replacement.
5. **Work out the approval moments.** For every GOV from the process models: who is authorised, what information is needed, which criteria apply, what happens on approval, what on rejection and how escalation runs. Done when every GOV has these six parts.
6. **Check independence.** Does the executor also review their own work? Then propose another suitable reviewer and record which findings lead to repair, escalation or human judgement. Done when every activity with mandatory review has a reviewer who is not the executor.
7. **Find gaps.** Check every activity for: no suitable executor, agent without delimited responsibility, missing skill, skill used by multiple agents, unnecessary overlap, dependence on one agent, insufficient verification options, conflicting responsibilities. Every finding gets an FND-ID in `bevindingen.md`. Done when every activity is checked on each of these points.
8. **Describe what a new or changed skill must be able to do:** capability, supported activities, input, output and validation criteria. Do not write the skill's content. The caller makes the formal proposal. Proposals get a PRP-ID.
9. **Update register and overviews:** `capabilities-en-skills.md`, `agent-skillmatrix.md` (beschikbaar, vereist, optioneel, ontbrekend, nog te valideren), `activiteit-skillmatrix.md` and `verantwoordelijkheden.md` (RACI, beslissingsbevoegdheden, goedkeuringen, conflicten). Run `bpmn-modelcontrole` and submit per `bpmn-conventies`.

## Result
`register.yaml` (capabilities, skills, links, approvals), the four overviews, new findings and proposals.

## Rules
- Keep the concepts role, agent, capability, skill, activity and deliverable separate.
- Change no authorities or approval rules without approval of the authorised owner.
- Proposals go to the user. The caller handles execution.
