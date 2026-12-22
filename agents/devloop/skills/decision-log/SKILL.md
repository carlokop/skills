---
name: decision-log
description: Records an answer from a human, an applied choice or a decision in .devloop/besluiten.md. Use in the main session after every answer to a question bundle (GOV-45), every escalation outcome (GOV-37), and before asking a new question.
---

# Decision log

**Language:** the log is for a human: write entries in Dutch, with the template below verbatim.

## Purpose
Everything decided or assumed, in one place: the local file `.devloop/besluiten.md` in the hoofdworktree (outside git). There is no Jira comment and no VR (B-210 vraag 10). Only the main session writes entries and assigns the BES number (highest + 1, restored from the file at ACT-25.1). Agents get the relevant entries in their order, and the answers go into `args.vervolg.antwoorden`.

## Before a question
Search `.devloop/besluiten.md` for the subject. Decision found: use it, ask nothing. Assumption found: name it instead of asking again. The same question already open: ask no new one.

## Entry per decision
```
### BES-<nr>  <korte titel>  (<datum>)
Vraag: Het gaat om …
Antwoord: <letterlijk, of "aanname: …">
Door: <gebruiker | aanname (standaardantwoord)>
Gevolg: <slice, document of plan dat ervan afhangt>
Bron: <rapport, bestand of PR>
Status: besloten | aanname (open) | open (wacht) | vervallen
```
- An assumption exists only for a question that is technical, reversible and not blocking (ACT-27.5), never for a product choice or P0/P1; it gets `aanname (open)` and becomes `besloten` once the human answers.
- `open (wacht)`: a question without answer; the slice waits.

## Limits
- Never change an earlier decision; add a new one that replaces it (`Status: vervallen` on the old one).
- The log decides nothing and changes no plan or design; a decision that outlives the slice (design, convention) also goes to Atlas for an ADR or the conventions file.
- No secrets, no personal data. Never in a file under git.

## Validation
Every decision has a source; no question asked twice; every assumption is marked.
