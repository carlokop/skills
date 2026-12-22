---
name: backlog-regie
description: 'Main-session work around a client project''s Jira backlog: the stand, plan-werkmap, fixed checks, "backlog gereed" with `itemplan` and size limit, read-back check with fingerprint, uitbreidingslijst, opening notice. Use when opening or resuming a client-project session, after approval of a bouwcontract, on a request for the next slice or wens, and on the backlog-manager signal that the last epic was picked up.'
---

# Backlog-regie

For **the main session** of a client project, next to `regie`. `regie` drives the chain of Socrates, Atlas, Morpheus, Trace and the backlog-manager; this skill is the work the main session does itself: the stand, the backlog checks and the uitbreidingslijst. You decide nothing for the user, build nothing and write nothing in Jira or git: the backlog-manager (`devloop:backlog-manager`) does that. All output to the user is Dutch.

> Paths are the default. If the project prescribes other places (CLAUDE.md, AGENTS.md, docs/README.md), follow the project. `<root>` is the main worktree of the client repo; `<werkmap>` is the plan-werkmap `<root>/.worktrees/plan-<slice>`.

## De bestanden

| Bestand | Wat | Wie schrijft |
| --- | --- | --- |
| `<werkmap>/docs/stand-van-de-keten.md` | the stand of the chain (below); goes along on the planbranch. Without plan-werkmap: `<root>/.devloop/stand-van-de-keten.md` | only the main session |
| `<werkmap>/docs/uitbreidingslijst.md` | later-pages from the paginalijst and user wensen, in his order. A request while a doorloop is already running goes first into `<root>/.devloop/uitbreidingslijst.md`; the next plan-werkmap takes it over | the main session, the user decides the order |
| `<root>/.devloop/plan-<slice>/` | item concepts (`<item-ID>.md`) and the epic item (`<slice>-EPIC.md`) until the items are in Jira, outside git | Morpheus |
| Jira | the backlog: per slice an epic, per werkpakket a task, per task its subtasks; status lives only in Jira | the backlog-manager |

In Loop 1 never write in the main worktree, except `<root>/.devloop/`. The backlog-manager makes the plan-werkmap (see "Volgende slice of wens"); at most one at a time.

**The stand** has six sections:
- **Lopende stap:** proces, stap, maker, datum.
- **Akkoorden:** per akkoord the date, the document with version, the user's literal questions and answers, and whether there was a nacontrole. This is the proof of an akkoord. A "toch bouwen" at the akkoord on the sliceplan is recorded here as **grootte-akkoord** with the slice.
- **Rondes:** per check or question loop the rounds, with or without progress.
- **Afkeuringen:** per document the count.
- **Blokkades:** reason, owner, first or second report.
- **Doorloop:** the running doorloop of the backlog per slice (at most one), the plan-werkmap and planbranch, and the Jira project key.

Atlas also keeps `STATUS.md` for his own documents. On a difference the stand wins. Agents read the stand; only you write in it. Update it after every step that touches a section. When you make a new plan-werkmap and the stand is still in `<root>/.devloop/`, move it to the werkmap; do the same with `<root>/.devloop/uitbreidingslijst.md` (at the top of the list in the werkmap).

## Bij het openen of hervatten van de sessie

Do this first, before other work:

1. **Read the stand**: in the plan-werkmap if present, else in `<root>/.devloop/`. Missing: create it with the six sections.
2. **Melding bij openen.** Report in at most one screen what waits on the user: open questions (also waiting Loop 1 questions), akkoorden, escalations, blockades, a doorloop waiting on Jira, and an open planbranch without feature (a doorloop without backlog). For that planbranch the user chooses: wait for the next slice (recommended), merge it himself, or delete. In plain words, from the stand.
3. **A doorloop waiting on Jira**: retry that step: the Jira project (G-02.15), items into Jira (ACT-02.60) or the read-back check (ACT-02.61).

You start no new doorloop here and count no tasks. Done when the stand is read, the notice given and a waiting Jira step retried.

## Volgende slice of wens

A doorloop starts only on user request, on the backlog-manager signal that he picked up the last epic in To Do, or after the akkoord on the sliceplan of a new project for slice 1.

1. **A doorloop already running**: nothing starts. A user request goes at the top of `<root>/.devloop/uitbreidingslijst.md`; report that. A backlog-manager signal lapses.
2. **Plan-werkmap.** Have the backlog-manager make it (ACT-02.66): after `git fetch`, from the newest planbranch not yet on the main branch, else from `origin/<basis>`; map `.worktrees/plan-<slice>`, planbranch per the project's branch pattern. Move the stand and uitbreidingslijst out of `.devloop/` (see "De bestanden").
3. **Choose** the next slice from the approved sliceplan. Plan empty: take the top wens of the uitbreidingslijst, or the wens from the user's request.
4. **Unclear**, or nothing left: ask the user for a choice, with "niets" as one of the answers. On "niets" the doorloop ends without backlog: the backlog-manager records the approved documents on the planbranch (ACT-02.64) and cleans up the werkmap (ACT-02.67). If he does not answer, the doorloop waits with its werkmap and the melding bij openen names the open question.
5. Record the doorloop in the stand and pass the slice or wens on per `regie`.

Done when the doorloop is in the stand and Atlas (or for a wens Socrates) is started, or the user chose "niets".

## Uitbreidingslijst

- After the akkoord on the sliceplan of a new project: put the later-pages from the paginalijst and the user's own wensen on the list.
- A new user wens goes on the list. He decides the order; you change neither content nor order. A planwijziging goes on top.
- After the approved backlog of a wens: mark that wens afgehandeld and add the new later-pages.

Per line: the wens or page, the reason "later" and a reference to the paginalijst. The list has no checker; content and order are the user's.

Done when every later-page and every user wens is on the list.

## Na het akkoord op een bouwcontract

### 1. Vaste controles
On the approved bouwcontract, werkpakketten and OpenAPI file:
1. every werkpakket refers to an eis, use case or acceptatiecriterium;
2. no new eis or scope;
3. the OpenAPI file revision equals that in the approved contract: the commit hash atop the readable version is that of the last commit that changed the OpenAPI file (not for a CMS project without API).

A check fails:
- (1) back to Atlas for the implementatieplan;
- (2) a question via the question loop; a new eis is a wijzigingsverzoek to the user;
- (3) Atlas makes a new readable version and decides whether the change stays; then the contract passes the akkoord again.

After 2 rounds, or if (3) fails a second time for the same slice, put it to the user. Done when all three checks pass.

### 2. Jira-project
Is there a usable Jira project in the stand (key known; types Epic, Task and Sub-task; statuses To Do, In Progress, Tests, In Review, Klaar voor merge and Done; link type "herstel van")? No: ask the user directly for the key and record it in the stand; have the backlog-manager inspect the project. An answer without usable project counts as an attempt; after 2 attempts the user gets the options project aanpassen, ander project or doorloop stoppen. Jira unreachable: the doorloop waits and the melding bij openen names it. Done when the project is usable.

### 3. Taken, testplan en concepten (via `regie`)
Morpheus works out the tasks per werkpakket (ACT-02.62), Trace writes deel A of the testplan (ACT-02.63) and Morpheus makes the item concepts, the epic item and the graph file (ACT-02.11). You make no items. A werkpakket unclear: Morpheus asks Atlas in the session (`regie`).

### 4. Backlog gereed (ACT-02.54)
Check the concepts of the whole epic, also on a planwijziging:

```sh
python3 -I ~/.config/devloop/bin/itemplan.py graaf --concepten <root>/.devloop/plan-<slice> --controleer <graafbestand> --acs <root>/.devloop/plan-<slice>/acs.json [--hotspotlijst <root>/.devloop/hotspots.json]
```

`<graafbestand>` is the path at the sliceplan that Morpheus names; `--hotspotlijst` only if that file exists. You write `acs.json` beforehand from the slice's use cases: `{"acs": [{"id": "<AC-id>"}]}` (`tekst` allowed, not counted); `itemplan` reports every AC whose ID is in no task criterion and not as `Bron` in the epic item (`ac_niet_gedekt`, CHG-216). Backlog gereed when:
- `itemplan` gives `GROEN`: graph valid and equal to the graph file, every section present, machine-readable, under Jira's character limit, within the allowlists of `task-brief`, every criterion with a test row, also for the epic item;
- every line "Afhankelijk van: <item-ID>" (not "geen") has exactly one row in deel A with source `voorganger <item-ID>`: level integratie, or "n.v.t." with reason; "Mag parallel met" has no row;
- every AC of the slice's use cases is at a task or is a feature criterion in the epic item; every scenario in §8 of the plan marked `feature` is a feature criterion; every feature criterion has a row in deel A;
- every werkpakket is covered by tasks; every page task names a paginabrief and a paginatype, and every cleanup task "Opruimen vanaf";
- for slice 1 the conventiebestand, CONSTRAINTS.md, CLAUDE.md and AGENTS.md exist;
- `taken_met_plan` is at most 10, or the stand has a grootte-akkoord for this slice, or (planwijziging) the epic has label `grootte-akkoord`. More than 10 without grootte-akkoord is a finding;
- items from `gov18` (derived criteria, pakketten, model above the limit) are marked for the questions at the akkoord on the backlog.

**Planregels** (signal, not route). Only if a planbranch is already on `origin` (planwijziging) measure with the fixed counting rule:

```sh
git fetch origin && git diff --shortstat origin/<basis>...origin/<planbranch> -- . ':(exclude)package-lock.json' ':(exclude)pnpm-lock.yaml' ':(exclude)yarn.lock' ':(exclude)*.min.js' ':(exclude)*.min.css' ':(exclude)dist/**'
```

Planregels are insertions plus deletions; one missing, or empty output, counts as 0. If the project overrides `excludeGlobs` in its AGENTS.md, use those exclusions. Before the first GOV-18 measure nothing and note "planregels niet gemeten". The result, or that note, goes to the GOV-18 comment; above about 4000 only as signal.

On a finding `regie` follows the routes of G-02.17. Done when all above holds; then Atlas checks the concepts and the akkoord on the backlog follows (`regie`).

### 5. Na het akkoord op het backlog
1. **Planbranch vastleggen** (ACT-02.64): first update the uitbreidingslijst in the werkmap (ACT-02.17); then commit and push the plan documents from the werkmap. No pull request.
2. **Items in Jira** (ACT-02.60): the backlog-manager puts them in plan order, with the text from the concepts, the derived links (also between epics), the comment `Planbranch: <naam>` on the epic, and with a grootte-akkoord the label `grootte-akkoord` on the epic.
3. **Terugleescontrole en vingerafdruk** (ACT-02.61): the backlog-manager exports the epic to `<root>/.devloop/<epic>/graaf.json`. Then:

   ```sh
   python3 -I ~/.config/devloop/bin/itemplan.py graaf --export <root>/.devloop/<epic>/graaf.json
   python3 -I ~/.config/devloop/bin/itemplan.py vergelijk --concepten <root>/.devloop/plan-<slice> --export <root>/.devloop/<epic>/graaf.json --goedkeuren [--items <geraakte item-ID's>]
   ```

   `--items` only on a planwijziging. Both `GROEN`: the backlog-manager puts per item and on the epic the GOV-18 comment "AC, pakketten en model goedgekeurd <datum> (GOV-18); vingerafdruk <sha256>", with the planregels or "planregels niet gemeten", and with a grootte-akkoord "grootte-akkoord (GOV-17)". A difference goes back to step 2 for repair.
4. **Compleet** (G-02.16): all items equal, links equal to the text "afhankelijk van", planbranch pushed. Jira waiting: the doorloop waits (melding bij openen). Then the backlog-manager cleans up the werkmap and concepts (ACT-02.67); the planbranch stays.

Done when G-02.16 passes and the werkmap is cleaned up.

### 6. Afsluiten (ACT-02.17)
After cleanup record the closing of the doorloop in `<root>/.devloop/stand-van-de-keten.md`. After a planwijziging it continues in Loop 2 (`regie`, "Planwijziging"). Done when the doorloop is in the stand as afgesloten.

## Grenzen

- You make no items and write nothing in Jira or git; the backlog-manager puts items only in To Do. After To Do the dev-loop sets the status.
- Slice, wens, order and product choices are the user's; you propose and ask.
- The concepts get a second reader (Atlas). Your other work here (fixed checks, `itemplan` checks, uitbreidingslijst, stand) deliberately has no second reader.
