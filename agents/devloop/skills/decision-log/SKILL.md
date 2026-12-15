---
name: decision-log
description: Records an answer from Carlo or an assumption in docs/besluiten.md. Use in the main session after every answer, escalation decision or marked assumption, and before asking a new question.
---

# Decision log

**Status:** concept in staging.
**Language:** the log is for Carlo: write entries in Dutch, with the template below verbatim.

## Purpose
One human-readable, versioned file `docs/besluiten.md` with everything decided or assumed. Only the main session writes to it; agents read it when their task needs it.

## Before a question
Search the log for the subject. Decision found: use it, ask nothing. Assumption found: name it instead of asking again.

## Entry per decision
```
### BES-<nr>  <korte titel>  (<datum>)
Vraag: Het gaat om …
Antwoord: <letterlijk, of "aanname: …">
Door: <gebruiker | aanname (standaardantwoord)>
Gevolg: <taak, document of plan dat ervan afhangt>
Bron: <inbox-item, rapport of bestand>
Status: besloten | aanname (open) | open (wacht) | vervallen
```
- An assumption exists only for a technical, reversible choice with a default answer. A product choice without an answer is not an assumption but `Status: open (wacht)`.
- An assumption gets `Status: aanname (open)` and becomes `besloten` once Carlo answers.
- An answer that differs from the assumption and affects a task: report the task to the main session, which replans the step.
- Carlo's approval of criteria and packages (Ready gate) is recorded here as "AC en pakketten goedgekeurd <datum>", next to the Jira comment on the task.

## Place and commit
`docs/besluiten.md` lives in the client repo. The main session writes it in the hoofdworktree and does not commit it. Where the log lives when it differs per branch is still open (question to Carlo).

## Limits
- Never change an earlier decision; add a new one that replaces it (`Status: vervallen` on the old one).
- The log decides nothing and changes no plan or design; a design decision also belongs in an ADR with Atlas.
- No secrets, no personal data.

## Validation
Every decision has a source; no question asked twice; every assumption is marked.
