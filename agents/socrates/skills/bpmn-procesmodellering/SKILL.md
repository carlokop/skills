---
name: bpmn-procesmodellering
description: Model a business process in BPMN notation (activities, roles, decisions, approvals, loops) with a Mermaid diagram as interim result and a process description. Use for a process not yet recorded, a change to an approved process model, or a question how work flows through the organisation.
---

# Procesmodellering

Output to the user is in Dutch. Paths below are defaults; if the project prescribes other locations (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

## Goal
Model a business process: how work is started, executed, reviewed, handed over and finished, including cooperation between people and agents, approvals and loops. Result: a process description with a Mermaid interim diagram, linked to `register.yaml`. The final design as artifact is made by `bpmn-eindontwerp`. A model describes the process as it should run, even if current practice differs.

## Use what exists
- **Conventions, IDs, register:** skill `bpmn-conventies`. Read it first.
- **The process (PRC), roles and agents** come from `bpmn-organisatieanalyse`.
- **Asking questions:** skill `grilling`.
- **Next:** `bpmn-rollen-en-skillmodel` links activities to capabilities, skills and responsibilities.

## Precondition
The process is in the register as PRC. Approved model exists? Follow "Een goedgekeurd model wijzigen" in `bpmn-conventies`.

## BPMN notation
Use BPMN 2.0 concepts: pools for separate participants, lanes for roles and agents within a participant, tasks for activities, start and end events, gateways for decisions and branches, sequence flows within a pool, message flows between pools, data objects and data stores for relevant information, boundary events for interruptions and errors. Every element has a function in the process.

## Steps
1. **Delimit the process.** Take from the register: goal, trigger, start and end condition, owner, input, output, involved roles and systems, relation to other processes. Done when every field is filled or has an OPEN question.
2. **Describe the process in plain language**, briefly. Done when every step has a role.
3. **Record the activities.** Each activity gets an ACT-ID, a name with a concrete verb (e.g. "Requirements analyseren", "Architectuurontwerp opstellen", "Securityreview uitvoeren"), the responsible role or agent, the input, the result and the possible next step. Done when every activity has these five parts.
4. **Record the decisions.** Each decision has a clear question, outgoing routes with conditions (exclusive where applicable) and handling of negative or deviating outcomes. Done when every route ends at an activity or an end.
5. **Record exceptions and loops** within the process scope: rejected design, missing information, failed test, rejected review, unavailable agent, failed integration. Every loop-back points to an existing activity and has an exit. Done when no path can loop forever.
6. **Mark human control.** Every activity or gate requiring approval gets a GOV-ID and the authorised role. An agent gets no authority that has not been established.
7. **Draw the interim diagram in Mermaid** per the convention below. Done when every activity is in both the diagram and the register, and vice versa.
8. **Check the process logic:** every activity is reachable, every path reaches an end, parallel branches converge. A technically valid diagram can still show a wrong process: also check it against the description from step 2.
9. **Update register and overviews**, run `bpmn-modelcontrole` and submit per `bpmn-conventies`.

## Mermaid convention
`flowchart TB` with one `subgraph` per role or agent (lane). Every label contains the ID.

| BPMN element | Mermaid shape |
|---|---|
| start and end event | `([text])` |
| task | `[ACT-… text]` |
| gateway | `{text}` |
| human approval | `{{GOV-… text}}` |
| loop-back | `-. label .->` |

```mermaid
flowchart TB
  subgraph jij["Jij"]
    G1{{"GOV-01 Akkoord eisen"}}
  end
  subgraph soc["Socrates"]
    A1["ACT-01.1 Requirements analyseren"]
  end
  subgraph atlas["Atlas"]
    A2["ACT-01.2 Ontwerp opstellen"]
  end
  S(["Nieuw project"]) --> A1 --> G1
  G1 -- akkoord --> A2 --> E(["Ontwerp klaar"])
  G1 -. niet akkoord .-> A1
```

## A .bpmn file (on request)
Only make a `.bpmn` file if the user asks AND a BPMN 2.0 validator is available. No validator: report that BPMN validation is not possible. Store coordinates in BPMN Diagram Interchange. Validate: valid elements and references, valid flows, correct gateway use, reachability, logical start and end, consistency between XML, diagram and description. Record the validation result.

## Process description
One file per process: `organisatie/processen/PRC-xx-<slug>.md`.

```markdown
# PRC-01 – <naam>
Status: Concept | Ter goedkeuring | Goedgekeurd (<datum>, <wie>) · Versie: 0.1

## Doel en uitkomst
## Trigger, start- en eindconditie
## Eigenaar, rollen en systemen
## Input en output
## Relatie met andere processen
## Activiteiten
| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
## Uitzonderingen en loops
## Tussendiagram
(Mermaid)
## Aannames en open vragen
## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
```

## Rules
- Every element in the model serves the process, not the layout.
- Change an approved model via a proposal with the affected rows, and after approval in the same document (`documenten-bijwerken`). No copy.
