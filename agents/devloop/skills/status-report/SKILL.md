---
name: status-report
description: "Use when the loop must tell a human something: the message after a slice-run (ACT-39.17), the message at Klaar voor merge, a pause for the limit, a direct question (GOV-37), the measurement after a slice, or the one short line in Jira."
---

# Status report

**Language:** this skill is English. All output is for a human and is Dutch, in plain language.

## Purpose
The assigned human sees at a glance what happened and what waits for them, without reading logs. Jira holds the status per slice (`jira-taakstroom`); logs and decisions stay local (`.devloop/`); there is no state file and no statuskolom in the sliceplan.

## Who
The main session (AGT-08) writes the messages. The backlog-manager (AGT-32) posts only the short line in Jira (ACT-39.23); it judges nothing.

## Short line in Jira (ACT-39.23)
One line per status change, with a link, in the form of `jira-taakstroom`. No VR, no BES, no review outcomes, no logs.

## Message after a run (ACT-39.17, in the session)
Per run: the end status and its reason; the slice-PR link; per review the verdict and head, and the CI (a flaky check named); fix rounds used; then what waits for whom: product questions, open P2/P3 and design questions, each with your advice, to the owner per profile (`dev-loop-orchestration`). One bundle per run; one screen.

## Message at Klaar voor merge
```
<SL-n> <titel> staat op Klaar voor merge: <PR-link>
Code- en securityreview approved op <head>; CI groen. <Open punten: n | Geen open punten.>
```

## Other messages
- **Pause for the limit:** "Gepauzeerd: <5-uurs- of weeklimiet> op <p>%. Er start geen run; hervatten zodra de limiet-poort normaal is."
- **Direct question (GOV-37):** what happened, what was tried, what fails, recommended choice, options (opnieuw, planwijziging, stoppen).
- **Measurement after each slice** (first real slices: OPEN-240, OPEN-243, OPEN-245, OPEN-256): duration per phase, tokens and duration per AC-group (Trace), peak memory and number of npm processes, CI duration and flaky checks, Sentinel parts and duration per review, fix rounds and vervolgrondes, disruptions.

## Validation
Each message fits one screen; nothing in Jira beyond the short line; every question starts with "Het gaat om" (`question-pack`).
