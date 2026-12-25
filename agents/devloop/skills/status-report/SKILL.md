---
name: status-report
description: "Use when the loop must tell a human something: the message after a slice-run (ACT-39.17), at Klaar voor merge, a pause for the limit, a direct question (GOV-37), the measurement after a slice, or the short line in Jira."
---

# Status report

**Language:** English skill. All output is for a human and is Dutch, plain.

## Purpose
The assigned human sees at a glance what happened and what waits, without reading logs. Jira holds the status per slice (`jira-taakstroom`); logs and decisions stay local (`.devloop/`); no state file, no statuskolom in the sliceplan.

## Who
The main session (AGT-08) writes the messages. The backlog-manager (AGT-32) posts only the short line in Jira (ACT-39.23); it judges nothing.

## Short line in Jira (ACT-39.23)
One line per status change, with a link, in the form of `jira-taakstroom`. No VR, BES, review outcomes or logs.

## Message after a run (ACT-39.17, in the session)
Per run: end status and reason; every line of `meldingen`; slice-PR link; per review verdict and head, and the CI (flaky check named); fix rounds used; then what waits for whom: product questions, open P2/P3 and design questions, each with your advice, to the owner per profile (`dev-loop-orchestration`). One bundle per run; one screen.

## Message at Klaar voor merge
```
SL-<slice-id> <titel> staat op Klaar voor merge: <PR-link>
Code- en securityreview approved op <head>; CI groen. <Open punten: n | Geen open punten.>
Aanvaarde afwijkingen in tests of checks: <per stuk bestand, wijziging, bron | geen | onbekend>.
```
"geen" only when `aanvaarde_afwijkingen` is there and empty; missing: see `dev-loop-orchestration`, End status.

## Other messages
- **Pause for the limit:** "Gepauzeerd: <5-uurs- of weeklimiet> op <p>%. Er start geen run; hervatten zodra de limiet-poort normaal is."
- **Direct question (GOV-37):** what happened, what was tried, what fails, recommended choice, options (opnieuw, planwijziging, stoppen).
- **Measurement after each slice** (first real slices: OPEN-240, OPEN-243, OPEN-256): run `python3 -I ~/.config/devloop/bin/slice-meting.py <runmap> [<runmap> …]` over all runs of the slice (runmap = the folder of the run with `journal.jsonl`: `~/.claude/projects/<project>/*/subagents/workflows/<run-id>/`, also those of earlier sessions); it only reads. Add its line to `.devloop/metingen.md` with the reason of the longest waiting time, and what the script cannot see: tokens, duration per AC-group, peak memory, npm processes, flaky checks, Sentinel parts, disruptions. Report it in one or two sentences.

## Validation
Each message fits one screen; nothing in Jira beyond the short line; every question starts "Het gaat om" (`question-pack`).
