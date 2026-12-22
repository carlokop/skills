---
name: regelbestanden-en-kwaliteitslat
description: Creates or updates the client project's CONSTRAINTS.md (kwaliteitslat and definition of done), CLAUDE.md and AGENTS.md. Use in slice 1 right after the conventiebestand (`architect-conventions`), and for a wens or slice with a new NFR or agreement.
---

# Regelbestanden en kwaliteitslat

Output to the user is Dutch.

> The paths in this skill are the default. If the project prescribes other places (CLAUDE.md, AGENTS.md, docs/README.md), follow the project.

## Goal
Give the project's build sessions their rules: `CONSTRAINTS.md` with the kwaliteitslat and definition of done, a short `CLAUDE.md`, and `AGENTS.md` with the build work rules. Every agreement lives in one place:

| Bestand | Bevat |
| --- | --- |
| conventiebestand (`docs/architecture/`, `architect-conventions`) | de afspraak: codestijl, structuur, teststrategie, UI |
| `CONSTRAINTS.md` (root) | de kwaliteitslat en de definition of done per werkpakket |
| `AGENTS.md` (root) | hoe een bouwsessie werkt, met verwijzingen naar de andere bestanden |
| `CLAUDE.md` (root) | de commands, de indeling van `docs/`, en verwijzingen met een vast leesmoment |

## Trigger
- Slice 1 at a new project's first design: right after `architect-conventions`, before the implementatieplan.
- Update: when updating the global design or design per slice, if a wens or slice brings a new NFR or agreement.

## Input
Approved NFRs, the conventiebestand, the technical design and the architecture choice with ADRs (the commands come from there), and the existing `CLAUDE.md`, `AGENTS.md` and `CONSTRAINTS.md` if present.

## Output
The three files in the client repo's root, and their paths in your final message.

## Steps
1. **Read the existing files.** If a file already exists (e.g. from the user), add to it and replace nothing. To change an existing rule, or if an existing rule conflicts with an approved NFR, make it an open question to the user in your final message (`vragen-en-akkoordrondes`) so the bar doesn't silently drop.
2. **`CONSTRAINTS.md`** with `constraint-driven-development`, no interview. Every limit comes from an approved NFR (name the ID); without NFR the skill's floor applies (measure and hold). A missing number that matters becomes an open question with advice. Include the definition of done per werkpakket.
3. **`AGENTS.md`** with build work rules not tied to one tool:
   - Only the user or the dev-loop's backlog-manager changes a task's status in Jira after To Do (In Progress, In Review, Klaar voor merge, Done).
   - An implementation question or a design question goes to Atlas.
   - A question about an eis or paginabrief goes to Socrates.
   - A new component without approved design is a question to the designer (now the user).
   - A design deviation a reviewer sees goes to Atlas.
   - The commands in `CLAUDE.md` are provisional; the first build session may correct them, with a notice to Atlas.

   Refer to the conventiebestand and `CONSTRAINTS.md` instead of repeating their content.
4. **`CLAUDE.md`**, short, with `context-engineering`:
   - the commands (build, test, start), marked provisional: derived from the chosen technique; the first build session may correct them, with a notice to Atlas;
   - the layout of `docs/`: user documentation in `docs/user/`, the rest technical;
   - under a heading "Voor de bouw" these three sentences, literally, with the conventiebestand's real path:
     - "Lees `AGENTS.md` bij de start van elk werkpakket."
     - "Lees `<pad van het conventiebestand>` voordat je code schrijft."
     - "Lees `CONSTRAINTS.md` voordat je een werkpakket afrondt."

   Use no imports (`@pad`): `CLAUDE.md` only refers. If the user already has an import, leave it.
5. **Check** the three files against the quality criteria. Done when every criterion holds and the paths and any open questions are in your final message.

## Quality criteria
- Every agreement is in one place, per the table at Goal.
- `CLAUDE.md` has no new import, and every file it refers to has the fixed reading moment from step 4.
- `CLAUDE.md` doesn't contradict the voorwerk (analysis and design): it is also loaded in the hoofdsessie and probably at Socrates and Atlas. Document locations and the layout of `docs/` match the project's.
- Every number in `CONSTRAINTS.md` traces to an NFR or the skill's floor.
- An existing rule is added to, not replaced; a wanted change, a missing number or a conflict with an NFR is an open question in your final message.

## Check
No own akkoord. Atlas-licht checks the files lightly before the akkoord on the bouwcontract (`ontwerp-controle`, row "`CONSTRAINTS.md`, `CLAUDE.md`, `AGENTS.md`").

## Dependencies
First `architect-conventions`, then this skill. `vragen-en-akkoordrondes` (open questions to the user), `kort`, `constraint-driven-development` and `context-engineering` (see "Regels bij algemene skills" in your instructions).

## Example
NFR-07 says "pagina's laden binnen 2 seconden op 4G". `CONSTRAINTS.md`: "LCP ≤ 2,0 s op het profiel Slow 4G (NFR-07)". No NFR for test coverage, so the floor: "dekking meten en niet laten dalen". `CLAUDE.md` names `npm test` as provisional command, `docs/user/` for user documentation, and under "Voor de bouw" the three reading moments, with `docs/architecture/conventions.md` as path.
