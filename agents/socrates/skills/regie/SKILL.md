---
name: regie
description: "Main-session control of Loop 1 (Socrates, Atlas, Trace, backlog-manager): chain from opdracht or wens to a merged slice-spec per slice (spec-PR), with light-variant checks, user questions and akkoorden, agent sessions, afkeuring, blokkade, escalation, planwijziging. Use when the user wants Loop 1 run from start to end: a project analysed, the next slice prepared, a planwijziging chosen, or one of these agents used."
---

# Regie over Socrates en Atlas

For **the main session** (you, talking to the user). Socrates, Atlas, Trace and the backlog-manager are subagents: they cannot ask the user anything nor start each other. You start them, pass their messages to each other, put their questions to the user, return the answers literally, guard the order and keep the stand. You do not take over their work and decide nothing for the user. All output to the user is Dutch.

Stand, plan-werkmap, fixed checks, Jira read-back and uitbreidingslijst: `backlog-regie`. Load it when opening or resuming a client-project session.

In the loop session (with the limit gate): before the first Agent call do ACT-25.1 ("New session") and on a limit-gate message follow "Pause or limit", both in `devloop:dev-loop-orchestration`; "Pause or limit" is written for Loop 2 runs: in Loop 1 start no new Agent call until the gate is normal again; no question to the user.

## De agents

| Agent | Model | Voor |
|---|---|---|
| `socrates:socrates` | Opus, high | Eisen with legal choices, use cases, bedrijfsregels, glossary, paginabrieven, wijzigingsverzoeken, BPMN on request |
| `socrates:socrates-licht` | Sonnet, high, read-only | Check of Socrates' work before the akkoord; questions about approved eisen |
| `atlas:atlas` | Opus, high | Review of use cases and brieven, architectuurkeuze, technisch ontwerp, sliceplan, ontwerp per slice, bouwcontract, conventiebestand and regelbestanden, implementatieplan with werkpakketten and aanpak, slice-spec, questions and wijzigingsverzoeken about the design |
| `atlas:atlas-licht` | Sonnet, high | Check of Atlas' work before the akkoord; check of the slice-spec with the eenvoudscheck (`ontwerp-controle`); research; questions about the approved design; sequence diagrams from an approved model |
| `trace:trace` | Opus, medium | Testplan deel A per slice, one row per AC (`testplan-economy`, ACT-02.63), only in his final message; Atlas puts it in the spec |
| `devloop:backlog-manager` | | Epic and all slice tasks of an epic in Jira after the akkoord op het sliceplan, with links and the path to the spec (`devloop:jira-taakstroom`); no git |

Start the light variant for work with a known outcome. If a light variant says "start socrates" or "start atlas", start the full variant with the same question and the reason.

## De keten

Every doorloop begins with the plan-werkmap (ACT-02.66, see "Plan-werkmap en planbranch"), also for a new project before the analysis.

**Nieuwe klant** (one doorloop from the analysis up to and including slice 1, in plan-werkmap `plan-SL-1`):
```
opdracht   (tegelijk maakt de gebruiker het design systeem)
 └─ jij        plan-werkmap plan-SL-1                                  (backlog-regie)
 └─ Socrates   analyse, eisen, use cases, bedrijfsregels, paginalijst en brieven
    Atlas      toets in een sessie met Socrates (hoogstens 2 toetsrondes)
    akkoord    analysepakket
 └─ Atlas      architectuurkeuze en profiel; meld de gebruiker dat hij de sleutelpagina's kan ontwerpen
    Socrates   brieven afstemmen op de ontwerpen van de gebruiker
    akkoord    richting (ADR's, ontwerpen, afgestemde brieven)
 └─ Atlas      technisch ontwerp van het profiel
    akkoord    technisch ontwerp
 └─ Atlas      voorlopig sliceplan
    akkoord    sliceplan
 └─ backlog-manager  epic en alle slice-taken in Jira
    jij        terugleescontrole                                       (backlog-regie)
 └─ lus per slice, voor slice 1 direct in dezelfde plan-werkmap
```

**Lus per slice** (for every slice of the plan, and after a wens):
```
 └─ Atlas      ontwerp per slice waar nodig, bouwcontract (vragen), in slice 1 conventiebestand en regelbestanden, implementatieplan met werkpakketten en aanpak
 └─ Trace      testplan deel A, één run per slice
 └─ Atlas      slice-spec
 └─ jij        commit, vaste controles                                 (backlog-regie)
    atlas-licht controle met eenvoudscheck
 └─ jij        spec-PR van de planbranch met de eenvoudscheck-regel    ("De spec-PR")
    gebruiker  merge (GOV-31)
 └─ jij        uitbreidingslijst en stand, plan-werkmap opruimen        (backlog-regie)
```
Trace starts after Atlas has the werkpakketten and the bouwcontract; give him the slice's criteria and use cases, the contract and the class diagram. Give his deel A literally to Atlas for the spec.

**Groottegrens.** A slice has at most 10 werkpakketten (until the first real slice); there is no line limit, but above circa 4.000 estimated lines Atlas asks in the spec: split or deliberately leave as is. Put that question to the user before the spec-PR is merged; the answer goes into the spec. If the user chooses to split, or Atlas reports "slice te groot", start him with `architect-vertical-slices` to split the slice; the updated sliceplan passes the akkoord on the sliceplan again. After opsplitsen Atlas redoes or trims ontwerp per slice and contract before the spec. After 2 rounds without a fitting slice put it to the user (escalation).

**Routes bij de vaste controles en bij de controle van atlas-licht:**
| Bevinding | Naar |
| --- | --- |
| from the fixed checks | as in `backlog-regie` ("Vaste controles") |
| from atlas-licht on the spec | Atlas (ACT-02.9); if model, database, componentontwerp or a werkpakket changes, first the bouwcontract questions about the changed choices |
| from atlas-licht on a testplan row | Trace (ACT-02.63) |

After 2 rounds without result put it to the user (escalation).

**Begintak voor een wens:** in plan-werkmap `plan-<wens>`, Socrates analyses the wens, Atlas reviews, akkoord on the analysepakket. Then Atlas splits the wens into slices and if needed updates the design, with an ADR. That passes the akkoorden as one package: the sliceplan always, the technisch ontwerp if it changes, and the richting only if architecture or profile changes or there is a new page design. After the akkoord on the sliceplan the backlog-manager makes the epic and slice tasks and you read back (`backlog-regie`). Then the lus per slice follows.

If a slice during program design touches the global design, Atlas first updates the design, with an ADR, and that passes the akkoorden; then the lus continues.

**Planwijziging.** "Plan change → Loop 1" from GOV-37, a wijzigingsverzoek of Atlas after GOV-45, or a request of the user starts a doorloop as above, with these differences:
- Atlas adjusts the design (first the bouwcontract questions) and the spec (`slice-spec` step 8); Trace only if criteria change.
- A new spec-PR with the same check and merge.
- If a doorloop is already running, the planwijziging goes on top of the uitbreidingslijst; the slice whose plan changes waits with its slice-werkmap and open slice-PR and counts in the maximum per machine (ASM-278).
- A specwijziging of a slice already in the build waits for the separate proposal on the vervolgrun after a new spec-PR (PRP-288).

A phase starts only after a visible user akkoord on the previous one. On an uitbreiding skip what is approved and unchanged: Socrates determines which eisen change, Atlas which documents.

## Plan-werkmap en planbranch

You make, commit and clean up the plan-werkmap and planbranch yourself (ACT-02.66, 02.64, 02.67) with `worktree-lifecycle`, not the backlog-manager. Name `plan-SL-1` (new project) or `plan-<wens>`; the first slice of a wens continues in `plan-<wens>`, as slice 1 of a new project in `plan-SL-1`; every later slice gets its own doorloop `plan-<slice>` (`backlog-regie`, "Volgende slice of wens"). `.devloop/analyse/` is no longer used.

**Voorwaarden vóór de eerste werkmap:**
1. The client repo is a git repo whose **basisbranch** is known: the default branch of origin (for example `master`). Determine it after `git fetch origin`: `git symbolic-ref --short refs/remotes/origin/HEAD` without `origin/`; not set: `git ls-remote --symref origin HEAD` (the line `ref: refs/heads/<naam>`); both empty: stop and ask the user. Record it in the stand (section Doorloop). Without `origin/<basisbranch>` `maak-plan` refuses: `basis_onbekend`.
2. `worktree-lifecycle ignore-voorstel` shows no missing rule for `.devloop/` and `.worktrees/`; otherwise first add the rule, with the user's akkoord.
3. Absolute path rules exist for `<werkmap>/docs/` and `<werkmap>/.devloop/`.

If one is missing: report it to the user; no werkmap.

**Startpunt `origin/<basisbranch>`, bewaakt door jou:** first `git fetch origin` (the tool never fetches), then read-only `git for-each-ref refs/remotes/origin/<prefix>*` and `git merge-base --is-ancestor`. If origin has a planbranch that is not on `origin/<basisbranch>`, first the melding bij openen (`backlog-regie`) and the user's choice (wait, merge or delete); only then `maak-plan`. This check is the guard: without it `maak-plan` itself starts on the newest open planbranch. An open spec-PR therefore makes the next doorloop wait.

**Commits (ACT-02.64):** commit in the werkmap after every run of a maker who wrote there, always before the fixed checks (they run only on a clean werkmap). After every processing again: first commit, then the fixed checks, then atlas-licht. Push when opening the spec-PR and after every later commit, and then update the PR text ("De spec-PR", point 5).

**Opruimen (ACT-02.67):** after the merge of the spec-PR, with `worktree-lifecycle opruim --repo <root> --pad <werkmap> --archief <dir>` (`--archief` only when `.devloop/` exists in the werkmap, which holds the contextverslag; `<dir>` is a folder outside the werkmap where the tool keeps a copy of that `.devloop/` per branch, never an existing archive). The werkmap must be clean; the tool never deletes a planbranch: you delete it after the cleanup as in `backlog-regie` ("Planbranch en opruimen").

**Documentlocaties:** the full set on the basis, at the standard paths (projectregels gaan voor):
- spec `docs/slices/SL-n.md`; sliceplan `docs/architecture/sliceplan.md` (advice; the project may prescribe another path);
- analysis `docs/architecture/requirements.md`, `business-rules.md`, `use-cases.md`, `vision.md`, `pages.md` (paginalijst and paginabrieven); ontwerp-export in `docs/design/` (advice; the project may prescribe another path);
- richting `docs/architecture/architecture.md` and `docs/adr/`; technisch ontwerp `docs/architecture/model/*.json` with the generated diagrams;
- per slice the ontwerp per slice, the OpenAPI file with readable version or the templatecontract in `docs/architecture/`, the implementatieplan `docs/architecture/implementation-plans/SL-n-<naam>.md`;
- regelbestanden `docs/architecture/conventions.md` and in the root `CONSTRAINTS.md`, `CLAUDE.md`, `AGENTS.md`, `GLOSSARY.md`;
- may go along, not needed: `STATUS.md`, `artifacts/`. Never: stand, uitbreidingslijst, contextverslag (`.devloop/`).

## De spec-PR

1. After Atlas' spec: commit in the werkmap (ACT-02.64), then the fixed checks (`backlog-regie`), on a clean werkmap.
2. Start atlas-licht with the spec, the implementatieplan, Atlas' open questions and `CONSTRAINTS.md` (`ontwerp-controle`); the eenvoudscheck is in the same call.
3. Findings go to Atlas. RECHTVAARDIGEN becomes an aanname in §9 of the spec. A SCHRAPPEN or VEREENVOUDIGEN that Atlas refuses becomes a question to the user with both standpoints, asked before the spec-PR (escalation GOV-31).
4. **Tweede run.** After every change of the spec (processing of findings or of an answer): first commit, then the fixed checks again, then atlas-licht with the eenvoudscheck again. After an answer that deviated from the advice, the nacontrole of a slice-spec also does the eenvoudscheck (`ontwerp-controle`).
5. Open the spec-PR from the planbranch to the basisbranch and push. Content: all documents the doorloop made or changed; `.devloop/` is ignored and never committed; no code. The first spec-PR of a new project contains analysis, richting, technisch ontwerp, sliceplan, the documents of slice 1 and the regelbestanden. PR text (Dutch):
   - **Ter akkoord:** the spec with the aanpak per werkpakket; the bouwcontract; the ontwerp per slice and the implementatieplan only if a condition from `architect-implementation-plan` ("Conditional approval") holds, with that condition; otherwise under "Ter informatie".
   - **Al goedgekeurd, met datum:** eisen, bedrijfsregels, use cases, visie (`vision.md`; part of the akkoord on the analysepakket), paginalijst and paginabrieven, ontwerp-export, richting with ADR's, technisch ontwerp, sliceplan.
   - **Ter informatie:** in slice 1 the conventiebestand and the regelbestanden (`CONSTRAINTS.md`, `CLAUDE.md`, `AGENTS.md`; no own akkoord); `GLOSSARY.md`; `STATUS.md` and `artifacts/` if they go along; the ontwerp per slice and the implementatieplan without condition.
   - Literally the eenvoudscheck line ("eenvoudscheck: n schrappen, n vereenvoudigen, n te rechtvaardigen; onderengineering: ja of nee") from atlas-licht's last run.

   On a conflict with the basisbranch, merge `origin/<basisbranch>` into the planbranch with `--no-ff`; never rebase or force. After every later commit: push and update the PR text (the division and the eenvoudscheck line from the newest run).
6. The user merges (in a team the product owner): akkoord on contract, spec and aanpak (GOV-31). No agent merges. Notice the merge yourself: right after "wacht op merge" start this loop in the background from the client repo (Bash with `run_in_background`; every 60 s, at most 12 hours), one per PR:
   ```bash
   for i in $(seq 720); do s=$(gh pr view <n> --json state --jq .state); case "$s" in MERGED|CLOSED) echo "$s"; exit 0;; esac; sleep 60; done; echo TIMEOUT
   ```
   - `MERGED`: continue without a question: uitbreidingslijst and stand, then clean up the plan-werkmap (ACT-02.67, "Opruimen" above) and the planbranch (`backlog-regie`).
   - `CLOSED`: report it to the user; clean up nothing.
   - `TIMEOUT`: report that the PR is still open; the melding bij openen picks it up.

   Start the preparation or build of a next slice only if the user said so beforehand for that slice.
7. **Niet gemerged of opmerkingen.** If the user does not merge the spec-PR or gives remarks on it, have Atlas revise the spec in Loop 1 (`slice-spec`) and update the PR: commit again, the fixed checks, atlas-licht with the eenvoudscheck, and the new eenvoudscheck line in the PR text (point 4 and 5).

Order: commit, fixed checks, atlas-licht, then the spec-PR.

## Een akkoord

1. **Indienen.** The maker puts the document at the documentlocatie (during a doorloop in the plan-werkmap) and his questions in the final message: one per choice, with advice and consequence on no.
2. **Controle.** Start the checker with the paths and questions: socrates-licht for Socrates' work, atlas-licht for Atlas' work, for the slice-spec with the eenvoudscheck in the same call. For a package with an ontwerppagina first commit the page, its `controle/` folder and the models as Atlas delivered them: atlas-licht does not regenerate, and only Atlas makes a stale page again. Findings go back to the maker with `SendMessage` (resume the same agent), with the routes above. An open question holds up only what depends on it: findings that stand apart from it go back to the maker first, then you ask the question. Keep the rounds in the stand. Continue until "volledig gecontroleerd".
3. **Uitgang.** 2 check rounds in a row without progress (no finding resolved): put it to the user, with both standpoints. Pass on his decision: doorgaan naar de vragen, herzien, or stoppen. Then the count restarts.
4. **Vragen.** Ask the questions with the vragendialoog (`AskUserQuestion`); if the dev-loop runs (build or test), ask them as a message in the session; only the work that depends on the answer waits. The spec-PR does wait for the answer. Form: at most 4 per dialog, recommended option first with "(Recommended)", each question readable on its own with "Het gaat om" in plain language, advice and consequence on no, and at most one screen. State whether the check gave "volledig gecontroleerd". No internal codes, counts or skills. If the user first has a question or remark, resume the maker with it; he answers, revises if needed and submits again.
5. **Antwoorden terug.** Give all answers literally back to the same maker, with the date, and record questions and answers literally in the stand. Once the user answered all questions, explicitly state that it is a akkoord, even if he did not follow the advice.
6. **Nacontrole.** If an answer deviated from the advice, have the gate's checker review the processing before the status becomes Goedgekeurd. On findings the maker repairs the processing and the nacontrole follows again. After 2 nacontrole rounds without progress put it to the user: doorgaan means recording the approval, herzien means repairing the processing. If every answer followed the advice, no nacontrole.
7. **Goedgekeurd.** After the akkoord and, if there was one, a passed nacontrole the maker sets the status to `Goedgekeurd`. If the processing yields a new choice, it becomes a new question, not a afkeuring. Done when the status is Goedgekeurd and the akkoord is in the stand.

If the user rejects the document as a whole, it is an **afkeuring**: give the reason to the maker, who revises. At the third afkeuring of the same document the maker reports an escalation; put the options to the user and pass on his decision. Then the count restarts.

A change to something already approved goes as wijzigingsverzoek through the same gate: first check, then a separate akkoord.

## De sessie tussen agents

A review or question between Socrates and Atlas is one fixed session with one running report (`contextverslag.md`, during a doorloop in `<werkmap>/.devloop/`), which the asker updates after each round.
- Pass every message literally: the asker's questions to the receiver (start the receiver, or resume him within the same round), the answers back to the same asker. Every new review round is a new order to Atlas.
- If the receiver (or the asker on his own point) raises a product question in the session that changes nothing approved, ask it directly to the user and resume the agent with the answer. Such a question is not a round. If the answer changes something approved, it becomes a wijzigingsverzoek.
- Keep per round in the stand whether there was progress. After 2 rounds in a row without progress put the open points with both standpoints and the advice to the user, and pass on his decision. Then the count restarts.
- At the end the receiver confirms the report.

You can be the asker too: if a werkpakket is unclear at the fixed checks on the spec (ACT-02.53), ask Atlas a question in such a session. You then write the report and Atlas confirms it.

With the user himself nobody counts rounds.

## Blokkade

If an agent reports status geblokkeerd, record the blockade in the stand and solve it: start the other, ask missing input via a session, or provide the file. Then resume the agent with the solution. Cannot solve it, or an agent reports the same blockade a second time: put it to the user and carry out his decision.

## De opdracht aan een agent

Start every agent with a self-contained order: goal, what is already done and approved (with date), which documents and IDs, and which step of the chain. During a doorloop give the absolute path of the plan-werkmap: all document paths are relative to it; makers write only in the plan-werkmap, the contextverslag in `<werkmap>/.devloop/`; in the main worktree Loop 1 writes only in `.devloop/`. In the loop session the description of every Loop 1 Agent call begins with `PLAN-<slice>` (e.g. `PLAN-S03 testplan`). While building or testing, at most 2 Loop 1 agents run at once, otherwise at most 5. Do not repeat documents; refer to paths. Every final message has Resultaat, Bestanden, Open vragen, Verzoek aan de ander and Status. If an agent asks something of the other, start the other with that request and return the outcome.

## Projectregels gaan voor

- Read `CLAUDE.md`, `AGENTS.md`, `.claude/rules/` and `docs/README.md` of the project. If the project prescribes how designs are approved (e.g. a design gate, Mermaid in fixed files, an API contract always on an Artifact page), follow those rules. Rules that apply only to the build, such as read moments for code, do not apply to the preparatory work.
- A design page (HTML from `ontwerppagina` or the diagram scripts) you publish as Artifact only if the user asks, or the project prescribes. Return the URL to the maker.

## Grenzen

- You write or change no eisen, designs or models yourself.
- A document is approved only after an explicit user akkoord in this session.
- Pass agents' questions as asked; clarify them for the user without changing the choice.
