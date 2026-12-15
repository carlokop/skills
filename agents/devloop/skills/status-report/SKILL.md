---
name: status-report
description: "Use when the loop must tell Carlo something: the Feature Brief in the feature-PR, the message at Klaar voor merge, or an inbox item for a decision."
---

# Status report (backlog-manager)

**Status:** concept, not activated. **Language:** this skill is English. All output is for Carlo and is Dutch, in plain language; templates below are verbatim.

## Purpose
Carlo sees at a glance what is going on and what waits for him, without reading reports. The state lives in Jira: status and short outcome per step (`jira-taakstroom`). There is no STATUS.md, state file or event log.

## Who
The backlog-manager (AGT-32) writes the inbox items, the Feature Brief (ACT-34.6) and the Klaar voor merge message (ACT-34.8). Recommendation and options of an inbox item come from the main session; the backlog-manager never judges. Agents do not read the inbox.

## Inbox item
In `.devloop/` of the hoofdworktree, via the `decision-inbox` tool. Template:
```
[type] korte titel                    urgentie 🟡/🔴
Context (één regel):
Aanbevolen keuze: …
Opties en gevolgen: A … / B … / C …
Standaardantwoord als je niet reageert: … (alleen bij niet-risicovol)
```
Types and their decision: development starten (start gate, once: GOV-32), escalatie (GOV-37), planafwijking (GOV-38), modelkeuze (GOV-46; also a lower model for a reviewer, Atlas or Trace), open securityrisico (GOV-47), vragenpakket (GOV-45), design system (design request, ACT-36.1), ontwerp goedkeuren (frontend with mock data, GOV-48), PR klaar (Klaar voor merge, GOV-42), release-go (GOV-43; outside the pilot). One item per decision. Only 🔴 and truly blocking interrupts; the rest waits.

## Feature Brief (at most one page, in the feature-PR)
Wat is er veranderd · criteria met bewijs · afwijkingen · bewuste shortcuts · risico's · diff-omvang · tests (+X regels, Y uitgebreid, Z nieuw) · rework en kosten. **Every claim ends with a reference** to its source, for example `[→ PROJ-12 commentaar Trace]`, `[→ PR #34 review code]` or `[→ .devloop/<feature>/<task>/<rapport>#AC-2]`. Build it only from those sources (Jira comments, review outcomes, local reports), never from memory.
Write it when the feature-PR is opened; update it after the security review and the CI, before Klaar voor merge.

## Mechanical check (when writing and after each update)
For every sentence with a claim: does it end with a reference, and does the comment, review or file and section it names exist? If not: drop the claim or request the report. There is no second reader.

## Message at Klaar voor merge (via `notify`)
```
<epic> <titel> staat op Klaar voor merge: <PR-link>
Securityreview geslaagd | Securityreview overgeslagen op jouw besluit; CI groen. Feature Brief staat in de PR.
```
Choose one of the two security phrases.

## Validation
No inbox item without recommendation; no claim without reference; the message fits one screen.
