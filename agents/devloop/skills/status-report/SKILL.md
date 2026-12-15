---
name: status-report
description: "Use when the loop must tell Carlo something: the Feature Brief in the feature-PR, the message at Klaar voor merge, or a VR comment for a question or decision."
---

# Status report (backlog-manager)

**Status:** concept, not activated. **Language:** this skill is English. All output is for Carlo and is Dutch, in plain language; templates below are verbatim.

## Purpose
Carlo sees at a glance what is going on and what waits for him, without reading reports. The state lives in Jira: status and short outcome per step (`jira-taakstroom`). There is no STATUS.md, state file or event log.

## Who
The backlog-manager (AGT-32) writes the VR comments, the Feature Brief (ACT-34.6) and the Klaar voor merge message (ACT-34.8). For a VR the main session supplies the recommended choice and the options; the backlog-manager never judges. The vragenpakket (ACT-27.3) is the main session's own, via `question-pack`.

## Question for Carlo (VR)
Jira comment on the epic, placed by AGT-32. Template:
```
[backlog-manager] VR-<nr> op <epic>  [type] korte titel  urgentie 🟡/🔴
Taak: <sleutel> | geen
Vraag: Het gaat om …
Waarom: …
Aanbevolen keuze: …
Opties en gevolgen: A … / B …
Blokkerend: ja/nee · Risicovol of onomkeerbaar: ja/nee
Standaardantwoord als je niet antwoordt: … (alleen technisch, omkeerbaar en niet blokkerend)
```
🔴 = blocking and (risky or irreversible). Types and their decision: escalatie (GOV-37), planafwijking (GOV-38), modelkeuze (GOV-46; also a lower model for a reviewer, Atlas or Trace), open securityrisico (GOV-47), vragenpakket (GOV-45; written by the main session), design system (design request, ACT-36.1), ontwerp goedkeuren (frontend with mock data, GOV-48). One VR per decision.

## Feature Brief (at most one page, in the feature-PR)
Wat is er veranderd · criteria met bewijs · afwijkingen · bewuste shortcuts · risico's · diff-omvang · tests (+X regels, Y uitgebreid, Z nieuw) · rework en kosten. **Every claim ends with a reference** to its source, for example `[→ PROJ-12 commentaar Trace]`, `[→ PR #34 review code]` or `[→ .devloop/<epic>/<taak>/<rapport>#AC-2]`. Build it only from those sources (Jira comments, review outcomes, local reports), never from memory.
Write it when the feature-PR is opened (ACT-34.6). Always update it after the security review (ACT-34.7) and the CI (ACT-34.11), before Klaar voor merge (ACT-34.8), with their outcome. A skipped security review reads in the PR: "Securityreview overgeslagen (besluit Carlo)".

## Mechanical check (when writing and after each update)
For every sentence with a claim: does it end with a reference, and does the comment, review or file and section it names exist? If not: drop the claim or request the report. There is no second reader.

## Message at Klaar voor merge (Jira comment on the epic with the usual agent prefix; the main session shows the same text without it)
```
<epic> <titel> staat op Klaar voor merge: <PR-link>
Securityreview geslaagd | Securityreview overgeslagen op jouw besluit; CI groen. Feature Brief staat in de PR.
```
Choose one of the two security phrases. "Overgeslagen op jouw besluit" is only for this message to Carlo; the PR text uses "Securityreview overgeslagen (besluit Carlo)".

## Validation
No VR without 'Het gaat om', recommendation, blocking and risky; no claim without reference; the message fits one screen.
