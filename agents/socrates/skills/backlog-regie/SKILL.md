---
name: backlog-regie
description: "Main-session work around a client project's Loop 1: the stand, the plan-werkmap and planbranch, the Jira project with epic and slice tasks (read back once), fixed checks on the slice-spec before the spec-PR, uitbreidingslijst, opening notice. Use when opening or resuming a client-project session, after the akkoord op het sliceplan, before a spec-PR, on a request for the next slice or wens, and when all slice tasks of an epic are picked up."
---

# Backlog-regie

For **the main session** of a client project, next to `regie`. `regie` drives the chain of Socrates, Atlas, Trace and the backlog-manager; this skill is the work the main session does itself: the stand, the plan-werkmap and planbranch, the fixed checks, the Jira read-back and the uitbreidingslijst. You decide nothing for the user and build nothing. The backlog-manager (`devloop:backlog-manager`) writes only in Jira; git you do yourself (plan-werkmap, planbranch, spec-PR). All output to the user is Dutch.

> Paths are the default. If the project prescribes other places (CLAUDE.md, AGENTS.md, docs/README.md), follow the project. `<root>` is the main worktree of the client repo; `<werkmap>` is the plan-werkmap `<root>/.worktrees/plan-<slice>` (`plan-SL-1` for a new project, `plan-<wens>` for a wens).

## De bestanden

| Bestand | Wat | Wie schrijft |
| --- | --- | --- |
| `<root>/.devloop/stand-van-de-keten.md` | the stand of the chain (below); outside git, never in a PR | only the main session |
| `<root>/.devloop/uitbreidingslijst.md` | later-pages from the paginalijst and user wensen, in his order; outside git, never in a PR | only the main session, the user decides the order |
| Jira | per epic an epic, per slice one slice task (`devloop:jira-taakstroom`); status lives only in Jira | the backlog-manager |

In Loop 1 never write in the main worktree, except `<root>/.devloop/`. You make the plan-werkmap with `worktree-lifecycle` (ACT-02.66), after the conditions and the start-point guard from `regie` ("Plan-werkmap en planbranch"); at most one at a time.

**The stand** has six sections:
- **Lopende stap:** proces, stap, maker, datum.
- **Akkoorden:** per akkoord the date, the document with version, the user's literal questions and answers, and whether there was a nacontrole. This is the proof of an akkoord.
- **Rondes:** per check or question loop the rounds, with or without progress.
- **Afkeuringen:** per document the count.
- **Blokkades:** reason, owner, first or second report.
- **Doorloop:** the running doorloop (at most one), the plan-werkmap and planbranch, the basisbranch (`regie`, "Plan-werkmap en planbranch") and the Jira project key.

Atlas also keeps `STATUS.md` for his own documents. On a difference the stand wins. Agents read the stand; only you write in it. Update it after every step that touches a section.

## Bij het openen of hervatten van de sessie

Do this first, before other work:

1. **Read the stand** in `<root>/.devloop/`. Missing: create it with the six sections.
2. **Melding bij openen.** Report in at most one screen what waits on the user: open questions (also waiting Loop 1 questions), akkoorden, escalations, blockades, a doorloop waiting on Jira, an epic whose slice tasks are all picked up, and a planbranch on origin that is not on `origin/<basisbranch>` (after `git fetch origin`, as in `regie`). For that planbranch the user chooses: wait (recommended), merge it himself, or delete. Also name a local planbranch the user chose to keep ("Planbranch en opruimen") and a merged planbranch still on origin; for the latter the user chooses before the next `maak-plan` whether it goes. Whether all slice tasks of an epic are picked up is not in the stand: have the backlog-manager read the epic's slice tasks (Read in `devloop:jira-taakstroom`). In plain words, from the stand and that read. If the doorloop in the stand waits for the merge of its spec-PR, read its state first (`gh pr view <n> --json state`): `MERGED`: finish it now ("Planbranch en opruimen"); `OPEN`: restart the background loop (`regie`, "De spec-PR", point 6).
3. **A doorloop waiting on Jira**: retry that step: the Jira project (ACT-02.59), the epic and slice tasks, or the read-back check.

You start no new doorloop here. Done when the stand is read, the notice given and a waiting Jira step retried.

## Volgende slice of wens

A doorloop starts only on user request (for a new project: the opdracht, before the analysis). Slice 1 of a new project continues in the same doorloop.

1. **A doorloop already running**: nothing starts. A user request goes at the top of `<root>/.devloop/uitbreidingslijst.md`; report that.
2. **Plan-werkmap.** Make it yourself with `worktree-lifecycle maak-plan` (ACT-02.66), after the conditions and the start-point guard in `regie` (first `git fetch`): from `origin/<basisbranch>`; map `.worktrees/plan-<slice>` (new project `plan-SL-1`, wens `plan-<wens>`; the first slice of a wens continues in `plan-<wens>`), planbranch per the project's branch pattern.
3. **Choose** the next slice from the approved sliceplan. Plan empty: take the top wens of the uitbreidingslijst, or the wens from the user's request.
4. **Unclear**, or nothing left: ask the user for a choice, with "niets" as one of the answers. On "niets" the doorloop ends without spec. With approved documents in the werkmap: commit and push the planbranch and open a PR with only those already approved documents (PR text "Al goedgekeurd", with date); the user merges it; then clean up the werkmap (ACT-02.67, as in `regie`, "Opruimen") and the planbranch ("Planbranch en opruimen"). Without approved documents: nothing is pushed; first commit or discard what is in the werkmap (the tool refuses a dirty werkmap), then clean it up and the planbranch too ("Planbranch en opruimen"; the tool never deletes a planbranch, and a later `maak-plan` with the same name refuses: `bestaat_lokaal`). If he does not answer, the doorloop waits with its werkmap and the melding bij openen names the open question.
5. Record the doorloop in the stand and pass the slice or wens on per `regie`.

Done when the doorloop is in the stand and Atlas (or for a wens or new project Socrates) is started, or the user chose "niets".

## Uitbreidingslijst

- After the akkoord on the sliceplan of a new project: put the later-pages from the paginalijst and the user's own wensen on the list.
- A new user wens goes on the list. He decides the order; you change neither content nor order. A planwijziging goes on top.
- After the merge of the last spec-PR of a wens: mark that wens afgehandeld and add the new later-pages (ACT-02.17).

Per line: the wens or page, the reason "later" and a reference to the paginalijst. The list has no checker; content and order are the user's.

Done when every later-page and every user wens is on the list.

## Na het akkoord op het sliceplan: Jira

With a new client you ask for the Jira project already at the opdracht (ACT-01.2) and let the backlog-manager run Inspect, so that a missing status is known in time; no answer holds up nothing before this point. Now: is there a usable Jira project in the stand (key known; types, statuses and links per `devloop:jira-taakstroom`)? No: ask the user directly for the key and record it in the stand; have the backlog-manager run Inspect (`devloop:jira-taakstroom`). An answer without usable project counts as an attempt; after 2 attempts the user gets the options project aanpassen, ander project or doorloop stoppen.

**Epic per slice.** Before Create check that every slice has an epic in the sliceplan (column "epic"). Column or an epic missing: Atlas adds it as a change of the approved sliceplan (route planwijziging in `regie`, one question to the user); Create waits for that. You never choose epics yourself.

Then the backlog-manager makes the epic and all its slice tasks (Create in `devloop:jira-taakstroom`). Its read-back is the only read round: compare it once with the sliceplan (keys, parent, links of type Blocks with the predecessor blocking the successor, type, status To Do). A difference goes back to the backlog-manager.

**Niet koppelbaar.** If Inspect or Create reports a rol (a fixed status step of the loop) as niet koppelbaar, with the project's statuses (naam, id): put the koppeling to the user once per project, with a proposal ("welke status is In Review?"), and give his answer as an order to Inspect, with the id per rol. Only if no status fits, ask the user to add one to the project's workflow before the first build run. Create does not wait for it. Ids per rol that are already known go along in the order to Inspect, without a question.

Jira unreachable or waiting: the doorloop waits and the melding bij openen names it. Done when the project is usable and the read-back matches the sliceplan.

## Vóór de spec-PR

### 1. Vaste controles (ACT-02.53)
On the slice-spec, the bouwcontract, the werkpakketten and the OpenAPI file in the werkmap, before the spec-PR, on a clean werkmap (after your commit, `regie`); again after every change of the spec (`regie`, "De spec-PR"):
1. every werkpakket refers to an eis, use case or acceptatiecriterium;
2. no new eis or scope;
3. the OpenAPI file revision equals that in the approved contract: the content hash atop the readable version (`git hash-object <path>`) equals that of the OpenAPI file on the planbranch (`git rev-parse <ref>:<path>`) (not for a CMS project without API);
4. for slice 1: the conventiebestand, `CONSTRAINTS.md`, `CLAUDE.md` and `AGENTS.md` exist in the werkmap.

A check fails:
- (1) back to Atlas for the implementatieplan; a werkpakket unclear: ask Atlas in a session (`regie`);
- (2) a question via the question loop; a new eis is a wijzigingsverzoek to the user;
- (3) Atlas makes a new readable version and decides whether the change stays; then the contract passes the akkoord again;
- (4) back to Atlas for the missing file (`architect-conventions`, `regelbestanden-en-kwaliteitslat`).

After 2 rounds, or if (3) fails a second time for the same slice, put it to the user. Done when all checks pass; then atlas-licht checks the spec (`regie`).

### 2. Planbranch en opruimen
You commit in the werkmap (ACT-02.64) and open the spec-PR as in `regie`. Notice the merge with the background loop from `regie` ("De spec-PR", point 6). After the merge of the spec-PR (GOV-31), without waiting for a message from the user: update the uitbreidingslijst and the stand (ACT-02.17), then clean up the werkmap with `worktree-lifecycle opruim --repo <root> --pad <werkmap> --archief <dir>` (ACT-02.67; `regie`, "Opruimen").

After every cleanup of a plan-werkmap (here, after the PR with only approved documents, and on "niets" without approved documents) the planbranch: `git fetch origin`, then `git merge-base --is-ancestor <planbranch> origin/<basisbranch>`.
- Exit 0: `git branch -D <planbranch>`. `-D`, not `-d`: `-d` tests against the main worktree, which can lag behind `origin/<basisbranch>`; this check replaces that test.
- Exit 1: ask the user whether the branch with unmerged work may go. On no it stays and the melding bij openen names it.
- Any other exit is an error, not a no: stop and report.

On origin the planbranch disappears at the merge when the user turned on "Automatically delete head branches" for the client repo (next to merge commits only). Is it still on origin, report it before the next `maak-plan` (melding bij openen). A planbranch that was never pushed has no remote.

Done when the spec-PR is merged and the werkmap and the planbranch are cleaned up.

### 3. Afsluiten (ACT-02.17)
After the merge of the spec-PR and the cleanup record the closing of the doorloop in `<root>/.devloop/stand-van-de-keten.md`. Done when the doorloop is in the stand as afgesloten.

## Grenzen

- You make no epics or tasks and write nothing in Jira; the backlog-manager puts slice tasks only in To Do. After To Do the dev-loop sets the status.
- Git only for the plan-werkmap, the planbranch and the spec-PR.
- Slice, wens, order and product choices are the user's; you propose and ask.
- The spec gets a second reader (atlas-licht). Your other work here (fixed checks, Jira read-back, uitbreidingslijst, stand) deliberately has no second reader.
