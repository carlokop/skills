---
name: decision-log
description: Records a human's answer, an applied choice or a decision in .devloop/besluiten.md. Use in the main session after every answer to a question bundle (GOV-45), every escalation outcome (GOV-37) and Atlas' verdict at ACT-39.2 and ACT-39.18, and before asking a new question.
---

# Decision log

**Language:** the log is for a human: entries in Dutch, template verbatim.

## Purpose
Everything decided or assumed, in the local file `.devloop/besluiten.md` in the hoofdworktree (outside git). No Jira comment, no VR (B-210 vraag 10). Only the main session writes entries and assigns the BES number (highest + 1, restored from the file at ACT-25.1). Agents get the relevant entries in their order; answers go into `args.vervolg.antwoorden`.

## Before a question
Search the file for the subject. Decision found: use it, ask nothing. Assumption found: name it, don't ask again. Same question already open: no new one.

## Entry per decision
```
### BES-<nr>  <korte titel>  (<datum>)
Vraag: Het gaat om …
Antwoord: <letterlijk, of "aanname: …">
Akkoord: <ja | nee>
Bestand: <volledig pad vanaf de repo-root; geen bij een productvraag>
Wijziging: <precieze wijziging, bij een pakket met naam en versie; bij een productvraag de keuze in één hele zin>
Door: <gebruiker | aanname (standaardantwoord)>
Gevolg: <slice, document of plan dat ervan afhangt>
Bron: <rapport, bestand of PR>
Status: besloten | aanname (open) | open (wacht) | vervallen
```
- An assumption only for a question that is technical, reversible and not blocking (ACT-27.5), never a product choice or P0/P1; it gets `aanname (open)`, becoming `besloten` once the human answers.
- `open (wacht)`: no answer; the slice waits.
- `Akkoord`, `Bestand` and `Wijziging` go unchanged into `args.vervolg.antwoorden` (`dev-loop-orchestration`, Vervolgrun; ja = `true`, nee = `false`); leave them out when the answer does not go to a run.
- A change to an existing test or check, or a package outside the spec: one entry per file and kind of change, also for a refusal. It holds for nothing else; never an assumption. A package refused and later approved in another version: set the refusal to `vervallen`.

## Limits
- Never change an earlier decision; add a new one that replaces it (`Status: vervallen` on the old).
- The log decides nothing and changes no plan or design; a decision that outlives the slice (design, convention) also goes to Atlas for an ADR or the conventions file.
- No secrets, no personal data. Never in a file under git.

## Validation
Every decision has a source; no question asked twice; every assumption marked.
