---
name: bpmn-modelcontrole
description: Checks organisation models for completeness, consistency and traceability before submission and after every change. Use for a Concept model, a changed approved model, an unchecked eindontwerp artifact, or a request to check the models.
---

# Model check

Determine whether organisation models are complete, consistent and traceable, before submission for approval and after changes. You assess the models; you do not change them. Output to the user is Dutch.

Conventions, ID scheme, register, statuses: skill `bpmn-conventies`. Example of a checklist check: skill `requirements-validation`.

## Steps
1. **Scope:** which models are new or changed, and which linked models are affected (via the register).
2. **Run the checks below.** Result per check: `voldoet`, `voldoet niet` (with evidence: file and ID) or `niet te beoordelen` (with reason).
3. **Write the result** to `controle/<datum>-<scope>.md`: a table with check, result and evidence; the findings (FND-ID, `blokkerend` or `waarschuwing`); and the verdict `kan worden ingediend` (no blocking findings) or `terug naar de maker`.
4. **Report the verdict** to the maker in your final message, blocking findings first.

Done when every check has a result and every `voldoet niet` has a finding.

## Checks

**Structuur en ID's**
- IDs are unique, follow the scheme and are not reused.
- Every reference points to an existing element.
- Every process model has a status and a version.

**Procesmodel**
- Goal, trigger, start and end condition are described.
- Every important activity has a responsible role, input, output and follow-up.
- Every decision has all outgoing routes and handling of negative outcomes.
- Errors, rejections and recovery routes within scope are modelled and every loop-back has an exit.
- Every human approval is marked with a GOV-ID.

**Koppelingen**
- Every activity has a capability and a skill, or an OPEN question.
- Every skill has a status with source.
- Every skill reference points to an existing skill name, every name is unique; a changed name is in `vorige_namen` with a CHG-ID.
- Every code the user reads has a short name; the documents have a legend (the eindontwerp has none).
- Every activity has an executor and one responsible party. Final responsibility does not automatically lie with an AI agent.
- Where independent check is mandatory, the checker is not the executor.

**Consistentie**
- Every activity is in the diagram, the description and the register.
- The overviews match the register.
- A `.bpmn` file has a validation result. No validator: outcome `niet te beoordelen`.

**Eindontwerp (artifact)**
- Every ACT-ID and GOV-ID of the approved models is exactly one step in the artifact.
- Status, version and skill status in the artifact match the register.
- The artifact contains no data that is not in the register, and only the parts listed in `bpmn-eindontwerp` step 2.
- A human can follow it without the register: plain Dutch, names instead of codes, no references to decisions or changes, no instructions to agents. Rewritten text means the same as the register.
- The artifact loads without errors. Cannot open it: `niet te beoordelen`.

**Kwaliteit**
- Facts, assumptions, open questions and proposals are separated and marked.
- Current and desired situation are separated.
- The change history is updated.
- An approved model changed only after approval of a proposal, and only in the rows of that proposal. No copy beside it.

**Verwijzingen naar buiten**
- Named agents and skills exist per the source (instructions and skill list). Operation and actual linking are `niet te beoordelen` until the user confirms.

## Rules
- A technically valid model is not automatically correct in content. State in the verdict what you could not test.
- Report only what you can show with a file and an ID.
