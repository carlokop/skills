---
name: bpmn-eindontwerp
description: Builds the eindontwerp of the organisation models as a standalone interactive HTML artifact (BPMN processes, loops, agents, skills with status) with short explanations. Use after the process and role/skill models are approved, to visualise the model, or to update the artifact after a model change.
---

# Eindontwerp als artifact

## Goal
The approved organisation model (processes, roles, agents, skills) with short explanations as one interactive artifact: a standalone HTML page where the user can walk through the organisation, see the loops, and see what exists and what is still to be made. The artifact shows the register and adds no data.

**Reader: a human who evaluates the model**, not an agent. Agents read the register and the process documents, never this page. The reader must see from the page alone who does what, in which order, where a human decides and what happens on rejection. Texts and output to the user are Dutch.

## Use what exists
- **Conventions, IDs, register:** skill `bpmn-conventies`.
- **Example:** file `voorbeeld-artifact.html` in this skill. Take structure, interaction and style; replace the data at the top of the script (`LANES`, `UC`). The example shows two software-organisation processes; that data is not part of your model.
- **Check:** skill `bpmn-modelcontrole`.

## Precondition
Process models and the role/skill model have `Status: Goedgekeurd` and `bpmn-modelcontrole` reports no blocking findings. Otherwise stop and say so in your final message.

## Steps
1. **Convert the register to page data (skills by name, every element with short name).** Lanes are roles and agents with their status (bestaat, nog te maken, mens). Per process a list of steps: activities and approvals with ID, lane, kind (start, taak, goedkeuring, einde), label, description, input, output, skills with status, consulted (geraadpleegd) and loops (button, target, explanation). Done when every ACT- and GOV-ID of the approved models appears exactly once.
2. **Build the page** from the example. Only these parts:
   - a swimlane per process in BPMN notation: lanes per role or agent, events, tasks, decisions as gateways, human approval clearly marked, loops as dotted lines;
   - step-by-step walk-through and playback, with visible loops on rejection or findings;
   - a panel per step: what (at most two short sentences), input, result, skills with status (by name), consultation;
   - names instead of codes: diagram and texts show the short name; the step's own code appears once, small, in the panel, so the reader can refer to it;
   - per process an overview of what still has to be made or changed (agents and skills with status);
   - status and version of every model, and a choice between current and desired situation if both exist.
3. **Technique.** One standalone HTML file without external dependencies, Dutch texts, light and dark, usable on a phone and by keyboard. No secrets or personal data.
4. **Check.** Open the page where the runner allows and check it loads without errors. Run `bpmn-modelcontrole` (checks for the eindontwerp). Done when every step, status and skill in the page matches the register.
5. **Deliver and submit.** Write the file at the eindontwerp location (see "Bestanden" in `bpmn-conventies`) and give the path in your final message. The caller publishes it as Claude artifact if the user wants or the project prescribes; keep a URL the caller returns in `ORGANISATIE.md`. Do not ask approval of the page if the content (register and models) is already approved: the page is a view, checked not submitted. If the page deviates from the content, that becomes an open question to the user in your final message (`bpmn-conventies`).
6. **After a register change** rebuild the page from the register; remove parts an older page still has outside the list in step 2. In messages refer only to the newest page. Do not read old pages.

## Rules
- The artifact shows what the register contains. A model change goes first via the register and `bpmn-conventies`.
- Write for the reader: plain Dutch, whole sentences, explain a technical term or leave it out. Rewrite register text instead of copying it; the meaning stays the same. No references to decisions, changes or findings (B-, CHG-, FND-, ASM-), file paths or instructions to agents.
- Not on the page: RACI, a list of approvals, gaps, open questions, dropped parts, a legend. They stay in the register and its documents; approvals show as steps in the diagram.
- Reuse the example for structure and style, not for its data.
