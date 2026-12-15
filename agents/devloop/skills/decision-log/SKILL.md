---
name: decision-log
description: Records an answer from Carlo or an assumption as a Jira comment on the epic and in .devloop/besluiten.md. Use in the main session after every answer, escalation decision or marked assumption, and before asking a new question.
---

# Decision log

**Status:** concept in staging.
**Language:** the log is for Carlo: write entries in Dutch, with the template below verbatim.

## Purpose
Everything decided or assumed, in two places: a Jira comment on the epic (the durable record; Jira is the loop's memory) and the local file `.devloop/besluiten.md` in the hoofdworktree (outside git, for quick search). Only the main session writes entries; AGT-32 posts the Jira comment. Agents get the relevant entries in their order.

## Before a question
Search `.devloop/besluiten.md` for the subject; missing or incomplete (new machine, other worktree): ask AGT-32 for the `BES-` comments of the epic. Also check the open VR on the epic (via AGT-32). Decision found: use it, ask nothing. Assumption found: name it instead of asking again. The same question already open: ask no new one.

## Entry per decision
```
### BES-<nr>  <korte titel>  (<datum>)
Vraag: Het gaat om …
Antwoord op: VR-<nr> op <epic>[, …]
Antwoord: <letterlijk, of "aanname: …">
Door: <gebruiker | aanname (standaardantwoord)>
Gevolg: <taak, document of plan dat ervan afhangt>
Bron: <VR-<nr> op <epic>, rapport of bestand>
Status: besloten | aanname (open) | open (wacht) | vervallen
```
- `Antwoord op` only for an answer to a question, and only with `besloten`, `aanname (open)` or `vervallen`, never with `open (wacht)`. An unanswered question with a VR gets no BES. `open (wacht)` only for a question without a VR (ASM-236), only in `.devloop/besluiten.md`.
- An assumption exists only for a technical, reversible choice with a default answer. A product choice without an answer is not an assumption but `Status: open (wacht)`.
- An assumption gets `Status: aanname (open)` and becomes `besloten` once Carlo answers.
- An answer that differs from the assumption and affects a task: report the task to the main session, which replans the step.
- Carlo's approval of criteria and packages (Ready gate) is recorded here as "AC en pakketten goedgekeurd <datum>", next to the Jira comment on the task.

## Place
Jira comment on the epic, starting with `BES-<nr>`, plus `.devloop/besluiten.md`. Never in a file under git: the hoofdworktree switches between taakbranches, and an uncommitted log would end up in a commit of Neo or Trace. A decision that outlives the feature (design, convention) also goes to Atlas for an ADR or the conventions file.

## Limits
- Never change an earlier decision; add a new one that replaces it (`Status: vervallen` on the old one).
- The log decides nothing and changes no plan or design; a design decision also belongs in an ADR with Atlas.
- No secrets, no personal data.

## Validation
Every decision has a source; no question asked twice; every assumption is marked.
