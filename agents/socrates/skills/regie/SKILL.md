---
name: regie
description: "Main-session control of Loop 1 (Socrates, Atlas, Morpheus, Trace, backlog-manager): chain from opdracht or wens to an approved per-slice backlog in Jira, with light-variant checks, user questions and akkoorden, agent sessions, afkeuring, blokkade, escalation, planwijziging. Use when the user wants a project analysed, a new wens worked out, the next slice prepared, a planwijziging chosen, or one of these agents used."
---

# Regie over Socrates en Atlas

For **the main session** (you, talking to the user). Socrates, Atlas, Morpheus, Trace and the backlog-manager are subagents: they cannot ask the user anything nor start each other. You start them, pass their messages to each other, put their questions to the user, return the answers literally, guard the order and keep the stand. You do not take over their work and decide nothing for the user. All output to the user is Dutch.

Backlog and stand: `backlog-regie`. Load it when opening or resuming a client-project session.

In the loop session (with the limit gate): before the first Agent call start with ACT-25.1 and on a limit-gate message follow the code table, both from `devloop:dev-loop-orchestration` (`references/limit-resume.md`). So on `LIMIET-HARD` the pause with planned resume (ACT-25.10), no question to the user.

## De agents

| Agent | Model | Voor |
|---|---|---|
| `socrates:socrates` | Opus, high | Eisen with legal choices, use cases, bedrijfsregels, glossary, paginabrieven, wijzigingsverzoeken, BPMN on request |
| `socrates:socrates-licht` | Sonnet, high, read-only | Check of Socrates' work before the akkoord; questions about approved eisen |
| `atlas:atlas` | Opus, high | Review of use cases and brieven, architectuurkeuze, technisch ontwerp, sliceplan, ontwerp per slice, bouwcontract, conventiebestand and regelbestanden, implementatieplan with werkpakketten, review of Morpheus' concepts, questions and wijzigingsverzoeken about the design |
| `atlas:atlas-licht` | Sonnet, high | Check of Atlas' work before the akkoord; research; questions about the approved design; sequence diagrams from an approved model |
| `devloop:morpheus` | Sonnet, high | Work out tasks per werkpakket (ACT-02.62), item concepts, epic item and graph file (ACT-02.11), process Atlas' remarks (ACT-03.7) |
| `trace:trace` | Opus, medium | Testplan deel A per slice (ACT-02.63), only in his final message, no files |
| `devloop:backlog-manager` | | Make and clean up plan-werkmap, record planbranch, items in Jira, export for the checks (ACT-02.66, 02.64, 02.60, 02.61, 02.67); orders per `devloop:jira-taakstroom` |

Start the light variant for work with a known outcome. If a light variant says "start socrates" or "start atlas", start the full variant with the same question and the reason.

## De keten

**Nieuwe klant** (ends at the design and sliceplan):
```
opdracht   (tegelijk maakt de gebruiker het design systeem)
 └─ Socrates   analyse, eisen, use cases, bedrijfsregels, paginalijst en brieven
    Atlas      toets in een sessie met Socrates (hoogstens 2 toetsrondes)
    akkoord    analysepakket
 └─ Atlas      architectuurkeuze en profiel; meld de gebruiker dat hij de sleutelpagina's kan ontwerpen
    Socrates   brieven afstemmen op de ontwerpen van de gebruiker
    akkoord    richting (ADR's, ontwerpen, afgestemde brieven)
 └─ Atlas      technisch ontwerp van het profiel
    akkoord    technisch ontwerp
 └─ Atlas      voorlopig sliceplan
    akkoord    sliceplan → daarna de lus per slice, voor slice 1 direct
```

**Lus per slice** (for every slice of the plan, and after a wens). Every doorloop begins with the plan-werkmap (`backlog-regie`, "Volgende slice of wens"):
```
 └─ Atlas      ontwerp per slice waar nodig, bouwcontract, in slice 1 conventiebestand en regelbestanden, implementatieplan met werkpakketten
    akkoord    bouwcontract (ontwerp per slice en plan gaan alleen mee bij een voorwaarde)
 └─ jij        vaste controles, Jira-project                           (backlog-regie)
 └─ Morpheus   taken uitwerken per werkpakket, sessie met Atlas
    Trace      testplan deel A, één run per slice
    Morpheus   itemconcepten, epic-item, graafbestand (deel A letterlijk)
 └─ jij        backlog gereed                                          (backlog-regie)
    Atlas      toets van de concepten; Morpheus verwerkt
    akkoord    backlog
 └─ backlog-manager  planbranch vastleggen, items in Jira
    jij        terugleescontrole en vingerafdruk                       (backlog-regie)
    backlog-manager  plan-werkmap opruimen
 └─ jij        uitbreidingslijst en stand bijwerken                    (backlog-regie)
```
Morpheus starts per werkpakket. Trace starts only when all tasks are worked out; give him the slice's use cases, §8 of the plan, and per task "Afhankelijk van" with the contract and class diagram (for a predecessor in another slice also those of that slice). Give his deel A literally to Morpheus for the concepts.

**Groottegrens.** A slice has at most 10 tasks with plan; about 4000 changed lines including plan documents is a guideline for Atlas. If Atlas reports "slice te groot", start him with `architect-vertical-slices` to split the slice; the updated sliceplan passes the akkoord on the sliceplan again, with the choice **toch bouwen** next to opsplitsen. On toch bouwen the sliceplan stays as it was, you record the grootte-akkoord in the stand and Atlas continues with the slice as is. After opsplitsen Atlas redoes or trims ontwerp per slice and contract before the akkoord on the bouwcontract. After 2 rounds without a fitting slice put it to the user (escalation). If Morpheus reports more than 10 tasks without grootte-akkoord, he makes no items: back to Atlas.

**Routes bij "backlog gereed" en bij de toets van Atlas** (G-02.17):
| Bevinding | Naar |
| --- | --- |
| velden, concept of graaf; ontbrekend of verkeerd featurecriterium | Morpheus, items (ACT-02.11) |
| taakplan of hotspots | Morpheus, only the affected tasks (ACT-02.62) |
| item boven de tekengrens van Jira | Morpheus (ACT-02.62): references to the model instead of copied text; still too big: Atlas (split task) |
| testplan: ontbrekende of dubbele rij voor een afhankelijkheid, ontbrekende rij of bron | Trace (ACT-02.63) |
| contract, model, nieuwe klasse of methode, een AC zonder taak dat een taak nodig heeft, een scenario zonder markering, te groot | Atlas, implementatieplan (ACT-02.9); if model, database, componentontwerp or a werkpakket changes, first the bouwcontract questions about the changed choices |
| meer dan 10 taken met plan zonder grootte-akkoord | Atlas (ACT-02.9), with route "slice te groot"; or **toch bouwen**: after the grootte-akkoord continue as with "gereed" |

After 2 rounds without result put it to the user (escalation). At the akkoord on the backlog also ask about the pakketten, the derived criteria and a model above the limit (from `itemplan`), about the DoD of the feature, and the GOV-18 comment names a grootte-akkoord. If the user rejects the backlog, the same routes apply.

**Begintak voor een wens:** Socrates analyses the wens, Atlas reviews, akkoord on the analysepakket. Then Atlas splits the wens into slices and if needed updates the design, with an ADR. That passes the akkoorden as one package: the sliceplan always, the technisch ontwerp if it changes, and the richting only if architecture or profile changes or there is a new page design. Then the lus per slice follows.

If a slice during program design touches the global design, Atlas first updates the design, with an ADR, and that passes the akkoorden; then the lus continues.

**Planwijziging.** If the user in the loop's question overview chooses "planwijziging via Loop 1" for a parked task or epic, a doorloop starts as above, with these differences. If a doorloop is already running, the planwijziging goes on top of the uitbreidingslijst and starts right after.
- The plan-werkmap starts from the epic's planbranch; the backlog-manager first exports the epic's existing items from Jira to `.devloop/plan-<slice>/` as the concept's starting point.
- Atlas only if model, contract or werkpakketten change, with the bouwcontract questions first; Morpheus only for the affected tasks; Trace only if criteria change.
- Backlog gereed over the whole epic, review by Atlas, akkoord only for the affected items.
- Only tasks in To Do, parked or stopped change, plus new tasks; an affected item already merged becomes a new task "wijziging van <key>".
- Then in Loop 2 (`devloop:dev-loop-orchestration`): new commits on the planbranch → move the featurebranch base, otherwise release directly; a grootte-akkoord stays valid.

A phase starts only after a visible user akkoord on the previous one. On an uitbreiding skip what is approved and unchanged: Socrates determines which eisen change, Atlas which documents.

## Een akkoord

1. **Indienen.** The maker puts the document at the documentlocatie (during a doorloop in the plan-werkmap) and his questions in the final message: one per choice, with advice and consequence on no.
2. **Controle.** Start the checker with the paths and questions: socrates-licht for Socrates' work, atlas-licht for Atlas' work, Atlas himself for Morpheus' concepts (against model, class diagram, contract and werkpakketten). Findings go back to the maker with `SendMessage` (resume the same agent); for the concepts Morpheus processes Atlas' remarks, with the routes above. Keep the rounds in the stand. Continue until "volledig gecontroleerd" (Atlas: "geen opmerkingen").
3. **Uitgang.** 2 check rounds in a row without progress (no finding resolved): put it to the user, with both standpoints. Pass on his decision: doorgaan naar de vragen, herzien, or stoppen. Then the count restarts. For the concepts Atlas has the last word on technical points; after 2 review rounds, or a conflict about something non-technical, the user decides.
4. **Vragen.** Ask the questions with the vragendialoog (`AskUserQuestion`); if the dev-loop runs (build or test), ask them as a message in the session and let that slice's planning wait for the answer. Form: at most 4 per dialog, recommended option first with "(Recommended)", each question readable on its own with "Het gaat om" in plain language, advice and consequence on no, and at most one screen. State whether the check gave "volledig gecontroleerd". No internal codes, counts or skills. If the user first has a question or remark, resume the maker with it; he answers, revises if needed and submits again.
5. **Antwoorden terug.** Give all answers literally back to the same maker, with the date, and record questions and answers literally in the stand. Once the user answered all questions, explicitly state that it is a akkoord, even if he did not follow the advice.
6. **Nacontrole.** If an answer deviated from the advice, have the gate's checker review the processing before the status becomes Goedgekeurd. On findings the maker repairs the processing and the nacontrole follows again. After 2 nacontrole rounds without progress put it to the user: doorgaan means recording the approval, herzien means repairing the processing. If every answer followed the advice, no nacontrole.
7. **Goedgekeurd.** After the akkoord and, if there was one, a passed nacontrole the maker sets the status to `Goedgekeurd`. If the processing yields a new choice, it becomes a new question, not a afkeuring. Done when the status is Goedgekeurd and the akkoord is in the stand.

If the user rejects the document as a whole, it is an **afkeuring**: give the reason to the maker, who revises. At the third afkeuring of the same document the maker reports an escalation; put the options to the user and pass on his decision. Then the count restarts.

A change to something already approved goes as wijzigingsverzoek through the same gate: first check, then a separate akkoord.

## De sessie tussen agents

A review or question between Socrates and Atlas, or between Morpheus and Atlas, is one fixed session with one running report (`contextverslag.md`), which the asker updates after each round.
- Pass every message literally: the asker's questions to the receiver (start the receiver, or resume him within the same round), the answers back to the same asker. Every new review round is a new order to Atlas.
- If the receiver (or the asker on his own point) raises a product question in the session that changes nothing approved, ask it directly to the user and resume the agent with the answer. Such a question is not a round. If the answer changes something approved, it becomes a wijzigingsverzoek.
- Keep per round in the stand whether there was progress. After 2 rounds in a row without progress put the open points with both standpoints and the advice to the user, and pass on his decision. Then the count restarts.
- At the end the receiver confirms the report.

**Morpheus en Atlas:** one session per slice. You bundle Morpheus' questions (also from several runs per werkpakket) into one request to Atlas; Atlas answers with `architect-clarification`. Morpheus writes the report in the plan-werkmap and Atlas confirms it. If an answer changes the model, it goes via the routes above to Atlas (implementatieplan).

You can be the asker too: if a werkpakket is unclear at the check of the concepts (backlog gereed, terugleescontrole), ask Atlas a question in such a session. You then write the report and Atlas confirms it.

With the user himself nobody counts rounds.

## Blokkade

If an agent reports status geblokkeerd, record the blockade in the stand and solve it: start the other, ask missing input via a session, or provide the file. Then resume the agent with the solution. Cannot solve it, or an agent reports the same blockade a second time: put it to the user and carry out his decision.

## De opdracht aan een agent

Start every agent with a self-contained order: goal, what is already done and approved (with date), which documents and IDs, and which step of the chain. During a doorloop give the absolute path of the plan-werkmap: all document paths are relative to it, and in the main worktree Loop 1 writes only in `.devloop/` (Morpheus in `.devloop/plan-<slice>/`). In the loop session the description of every Loop 1 Agent call begins with `PLAN-<slice>` (e.g. `PLAN-S03 testplan`). While building or testing, at most 2 Loop 1 agents run at once, otherwise at most 5. Do not repeat documents; refer to paths. Every final message has Resultaat, Bestanden, Open vragen, Verzoek aan de ander and Status. If an agent asks something of the other, start the other with that request and return the outcome.

## Projectregels gaan voor

- Read `CLAUDE.md`, `AGENTS.md`, `.claude/rules/` and `docs/README.md` of the project. If the project prescribes how designs are approved (e.g. a design gate, Mermaid in fixed files, an API contract always on an Artifact page), follow those rules. Rules that apply only to the build, such as read moments for code, do not apply to the preparatory work.
- A design page (HTML from `ontwerppagina` or the diagram scripts) you publish as Artifact only if the user asks, or the project prescribes. Return the URL to the maker.

## Grenzen

- You write or change no eisen, designs or models yourself.
- A document is approved only after an explicit user akkoord in this session.
- Pass agents' questions as asked; clarify them for the user without changing the choice.
