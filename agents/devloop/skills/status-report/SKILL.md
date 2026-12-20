---
name: status-report
description: "Use when the loop must tell Carlo something: a VR comment for an applied choice or a decision, the overview on the epic, the measurement after a slice, a pause or stilstand alert, the Feature Brief in the feature PR, or the message at Klaar voor merge."
---

# Status report

**Language:** this skill is English. All output is for Carlo and is Dutch, in plain language; templates below are verbatim.

## Purpose
Carlo sees at a glance what happened and what waits for him, without reading reports. The state lives in Jira (`jira-taakstroom`); there is no state file.

## Who
The backlog-manager (AGT-32) posts VR comments, the overview, the Feature Brief (ACT-34.6) and the Klaar voor merge message (ACT-34.8). The main session supplies number, content, recommended choice and options, and writes the session messages; the backlog-manager never judges.

## VR (ACT-27.9, applied choice)
Jira comment on the epic. Template:
```
[backlog-manager] VR-<nr> op <epic>  [type] korte titel  status: aangenomen
Taak: <sleutel> | geen
Vraag: Het gaat om …
Waarom: …
Toegepaste keuze: …
Opties en gevolgen: A … / B …
Gevolg bij een ander antwoord: <antwoordtaak "Antwoord VR-<nr>">
```
One VR per decision. The number comes from the main session. Hard questions are no VR: the task or epic is parked with its reason and choices (`jira-taakstroom`, ACT-37.7).

## Messages in the session (main session)
- **Overview** (`question-pack` step 4).
- **Stilstand:** "De loop staat stil: <reden>. Wat wacht: <punten>. Het overzicht volgt."
- **Pause for the limit:** "Gepauzeerd tot <tijd>: <5-uurs- of weeklimiet> op <p>%. Lopende agents maken hun werk af; hervatten om <tijd>." With a weekly reset more than 24 h away: "… hervat de loop zelf na <tijd>."
- **Direct question** (GOV-37): what happened, what was tried, recommended choice, options opnieuw or pauzeren.
- **Measurement after each slice:** duration per phase (bouwen, testen, review, merge, gates), peak memory, disruptions, N and M used, number of AGT-32 orders and Trace starts.

## Feature Brief (at most one page, in the feature PR)
Wat is er veranderd · DoD van de feature met bewijs · afwijkingen · bewuste shortcuts · risico's · diff-omvang · tests (+X regels, Y uitgebreid, Z nieuw) · rework en kosten. **Every claim ends with a reference** to its source, for example `[→ PROJ-12 commentaar Trace]`, `[→ PR #34 review code]` or `[→ .devloop/<epic>/_feature/featuretest-r1.md#S03-F1]`. Build it only from those sources, never from memory.
Write it when the feature PR is opened (ACT-34.6). Update it after the security review (ACT-34.7) and the CI (ACT-34.11), before Klaar voor merge. A skipped security review reads in the PR: "Securityreview overgeslagen (besluit Carlo)".

## Mechanical check (when writing and after each update)
For every sentence with a claim: does it end with a reference, and does the comment, review or file and section exist? If not: drop the claim or request the report.

## Message at Klaar voor merge (Jira comment on the epic; the main session shows the same text without the prefix)
```
<epic> <titel> staat op Klaar voor merge: <PR-link>
Securityreview geslaagd | Securityreview overgeslagen op jouw besluit; CI groen. Feature Brief staat in de PR.
```
Choose one of the two security phrases.

## Validation
No VR without "Het gaat om", applied choice and consequence of another answer; no claim without reference; each message fits one screen.
