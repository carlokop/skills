---
name: bpmn-conventies
description: "Shared conventions for organisation models: ID scheme, register, statuses, approval, change management, division of work with the caller. Use before writing or changing any organisation model and from every bpmn skill."
---

# Conventies voor organisatiemodellen

> Paths here are the default. If the project prescribes other places (CLAUDE.md, AGENTS.md, docs/README.md), follow the project. Output to the user is Dutch.

Shared reference for `bpmn-organisatieanalyse`, `bpmn-procesmodellering`, `bpmn-rollen-en-skillmodel`, `bpmn-modelcontrole`, `bpmn-eindontwerp`. What holds for all five is here, and only here.

## Order
1. `bpmn-organisatieanalyse`
2. `bpmn-procesmodellering`
3. `bpmn-rollen-en-skillmodel`
4. `bpmn-eindontwerp`

Every step ends with `bpmn-modelcontrole` and then user approval. The next step starts only after that approval.

## Notation and output
- Processes get BPMN notation: lanes per role or agent, events, tasks, decisions as gateways, sequence flows.
- Intermediate results are Mermaid diagrams in the process descriptions.
- The eindontwerp is an interactive artifact (`bpmn-eindontwerp`).
- A `.bpmn` file only on user request and only if a BPMN 2.0 validator is available.

## Terms
Do not mix them up.
- **Rol:** organisational responsibility.
- **Agent:** concrete AI executor.
- **Capability:** ability to deliver a type of result.
- **Skill:** reusable instructions, knowledge and methods for a specific task.
- **Activiteit:** concrete activity within a business process.
- **Deliverable:** result of an activity.

## Bestanden
Models live in `organisatie/`, in the repo or where the user points. If the location is not fixed, put it as an open question in your final message before writing.

```
organisatie/
  register.yaml                 bron van waarheid
  ORGANISATIE.md                organisatieoverzicht
  bevindingen.md                knelpunten en hiaten (FND-)
  voorstellen.md                gewenste inrichting (PRP-)
  wijzigingen.md                wijzigingshistorie (CHG-)
  processen/PRC-01-<slug>.md    procesbeschrijving met Mermaid-tussendiagram
  overzichten/                  afgeleid uit register.yaml
    proces-catalogus.md
    capabilities-en-skills.md
    agent-skillmatrix.md
    activiteit-skillmatrix.md
    verantwoordelijkheden.md    RACI, goedkeuringen, conflicten
  controle/                     resultaten van bpmn-modelcontrole
  eindontwerp/organisatiemodel.html   het artifact
```

## Source of truth
`register.yaml` holds all elements and links. Overviews, diagrams and the artifact are views of it: change the register first, then update the views.

```yaml
processen:
  - {id: PRC-01, naam: "Nieuwe klant, software", doel: "...", eigenaar: ROL-01, status: Concept, versie: "0.1"}
activiteiten:
  - id: ACT-01.1
    proces: PRC-01
    naam: "Requirements analyseren"
    input: "..."
    output: "..."
    uitvoerder: AGT-03          # R
    verantwoordelijke: ROL-01   # A: één rol
    beslisser: ROL-01
    controleur: AGT-05
    geraadpleegd: [ROL-02]      # C
    geinformeerd: [AGT-02]      # I
    capabilities: [CAP-01]
    skills: [requirements-analysis]   # skills bij naam, geen nummer
    situatie: as-is             # as-is | to-be
rollen:
  - {id: ROL-01, naam: "Product owner", verantwoordelijkheid: "...", mens: true}
agents:
  - {id: AGT-03, naam: Socrates, rol: ROL-02, bron: "AGENTS.md", situatie: as-is}
capabilities:
  - {id: CAP-01, naam: "Requirementsanalyse", omschrijving: "..."}
skills:
  - naam: requirements-analysis   # unieke sleutel
    vorige_namen: []
    status: bestaat             # bestaat | uitbreiden | koppelen | nieuw | onbekend
    doel: "..."
    capability: CAP-01
    input: "..."
    output: "..."
    gebruikers: [AGT-03]
    afhankelijkheden: []
    validatie: "..."
    bron: "skilllijst bedrijf"
goedkeuringen:
  - id: GOV-01
    bevoegd: ROL-01
    informatie: "..."
    criteria: "..."
    bij_goedkeuring: "..."
    bij_afwijzing: "..."
    escalatie: "..."
aannames: [{id: ASM-01, tekst: "..."}]
open_vragen: [{id: OPEN-01, tekst: "...", wie: ROL-01}]
```

Skill status:
- `bestaat`: the skill covers the capability and is linked to the agent.
- `uitbreiden`: the skill exists but covers the capability insufficiently.
- `koppelen`: the skill exists but is not linked to the agent.
- `nieuw`: the skill is missing.
- `onbekend`: operation or quality not established.

A skill is referenced by name, not number. `naam` is the unique key; two skills with the same name: the new one gets another name. A skill that does not exist yet has a working name. A rename is a change with a CHG-ID: the register replaces the name everywhere and keeps the old one in `vorige_namen`.

## IDs
Use stable IDs and always reference with them, since names change. Skills are the exception (by name). Never reuse an ID. Prefixes do not clash with `FR-`, `NFR-`, `UC-`, `BR-`, `AC-` of software work.

| Prefix | Element |
|---|---|
| `PRC-01` | proces |
| `ACT-01.1` | activiteit (proces.volgnummer) |
| `ROL-01` | rol |
| `AGT-01` | agent |
| `CAP-01` | capability |
| `GOV-01` | goedkeuringsmoment |
| `ASM-01` | aanname |
| `OPEN-01` | open vraag |
| `FND-001` | bevinding |
| `PRP-001` | voorstel |
| `CHG-001` | wijziging |

## Korte namen
Every element has, besides its code, a short name of 2 to 6 words, e.g. GOV-06 (akkoord bouwcontract per slice).

- What the user reads shows the short name at the code: first time per paragraph, list item or table row. A legend at the top explains the prefixes; the eindontwerp has no legend and shows names instead of codes (`bpmn-eindontwerp`).
- Overviews get a column Naam. In the register the name is in `korte_namen`.
- A rename is a change with a CHG-ID.
- "Always reference with IDs" stays. Agent-to-agent communication may use the code only.
- Skills have no separate short name: their name is the name.

## Who writes what
| Element | Writes |
|---|---|
| Rollen, agents, processen (PRC), aannames, open vragen, bevindingen, voorstellen gewenste inrichting | `bpmn-organisatieanalyse` |
| Activiteiten, beslissingen, diagrammen, procesbeschrijvingen | `bpmn-procesmodellering` |
| Capabilities, skills, koppelingen, RACI, goedkeuringen, hiaten | `bpmn-rollen-en-skillmodel` |
| Controleresultaten | `bpmn-modelcontrole` |
| Het artifact | `bpmn-eindontwerp` |

The skill that changes the register also updates the overviews and `wijzigingen.md`. `bpmn-modelcontrole` checks they match.

## Kinds of statements
Every statement in a model is a `feit` (with source), an `aanname` (ASM), an `open vraag` (OPEN) or a `voorstel` (PRP). Every element is `as-is` or `to-be`. Proposals stand apart from the current situation.

## Bewijs voor de huidige situatie
Sources: agent instructions (such as `AGENTS.md` or the agent definitions on the platform the agents run on), the company skill list, the skills themselves and approved documents. They prove what is recorded, not which skills are technically linked to an agent or how well a skill works. Set that to `onbekend` with an OPEN question until the user confirms.

## Status en goedkeuring
Model status: `Concept`, `Ter goedkeuring` or `Goedgekeurd (<datum>, <wie>)`, with a version number. Only the user approves. Set `Goedgekeurd` only when the caller reports the user agreed.

Submitting:
1. Write the model in the models folder (see Bestanden) and give the path in your final message.
2. Run `bpmn-modelcontrole`, then put short questions about the choices and assumptions you filled in yourself as open questions in your final message, per `vragen-en-akkoordrondes`: numbered, one sentence each, your advice and what happens on no. The caller puts them to the user and returns the answers. Agreement on all questions of a model is approval of that model. No approval of views (page, overviews, diagram) of already approved content; those you do check, and a deviation becomes a question.
3. Stop and return your final message with status "wacht op antwoorden"; the caller resumes you.
4. After feedback: adjust the concept in the same document (`documenten-bijwerken`), raise the version, put one line in `wijzigingen.md` and submit again.

## Een goedgekeurd model wijzigen
Never overwrite an approved model silently.
1. Identify the existing model and its version.
2. Describe the change (CHG-ID).
3. Determine which linked models are affected, via the register.
4. Check the consequences for agents and skills.
5. Put only the affected rows in a proposal (`documenten-bijwerken`). The approved model does not change until the proposal is approved. Make no copy of the model.
6. Run `bpmn-modelcontrole` and submit.
7. After approval: replace the rows in the register and process description, rebuild the overviews and artifact from the register, and put one line in `wijzigingen.md`.
8. Run `bpmn-modelcontrole` again.

## Voorstellen en uitvoering
- The organisation skills deliver the analysis: what a skill must be able to do per activity (capability, input, output, validation criteria).
- The caller makes the formal proposal for new or changed agents, instructions and skills. Approval always runs via open questions in the final message, one question per choice.
- The user decides. Nobody changes agents, skills, processes or authorities without the user's approval.
- A model that says something about an agent's role also goes as a request in your final message to that agent, to check factual correctness; the caller starts that agent and returns the outcome. For Socrates' own role, Atlas or the caller does that check.
