---
feature: fase 4E werkmiddelen (review-poll, worktree-lifecycle)
type: code
besluit: OPMERKINGEN
bereik: uncommitted op 28ee3a12660260421ccfad2f0f0acc6825195185 (git diff, review-poll/ en worktree-lifecycle/)
hoogste_ernst: P2
ci: ontbreekt en gemeld (niet gecommit; tests lokaal gedraaid)
ontwerpvragen: []
specvragen: []
niet_uitgevoerde_controles:
  - dependency-audit (geen dependency-wijziging)
  - rls-isolation-reviewer (n.v.t., geen multi-tenant code)
  - design-drift (n.v.t., geen klasse, tabel, endpoint of pakket)
---

# Review fase 4E

## Besluit
OPMERKINGEN. De diff doet wat de drie doelen vragen, zonder regressie en met tests die de wijzigingen vangen. Geen goedkeuring: de wijziging is niet gecommit (geen CI, geen commits om goed te keuren) en doel 3 werkt end-to-end pas als P2-1 is opgelost.

## Gereviewd bereik
Niet-gecommitte wijzigingen (`git diff`) op HEAD `28ee3a12660260421ccfad2f0f0acc6825195185`, 6 bestanden, +53/-15: `review-poll/{review-poll.py,test_review_poll.py,README.md}`, `worktree-lifecycle/{worktree-lifecycle.py,test_worktree_lifecycle.py,README.md}`. Niets gestaged.

## Methode
Codereview. Assen Standards, Spec en Security zelf na elkaar (geen subagents), `code-review-and-quality` als leidraad, met vier mutaties op kopieën in de scratchpad. Spec: opdracht, `voorstel-chg-218.md`, doorvoerlijst stap 3a, `REVIEW-SENTINEL-S1-S2-S7.md`, `REVIEW-SENTINEL-SHA256.md`, Sentinel-bron (`../docker/sentinel`, `99a9dc6`). Secrets: gitleaks over de diff. Aanvalsvlak ongewijzigd (zelfde invoer, strakkere of gelijkwaardige validatie).

## Samenvatting
- Doel 1: `soort()` geeft bij een fout `lines`/`parts` mee als ze geldige getallen zijn (`\d{1,9}`); `_draai` zet ze bij `too_big` in de uitvoer, anders `null`. Klopt met Sentinel `marker.ts:27` en `job.ts:134` (`lines=N;parts=K`, K kan boven 12 liggen). Additief: bestaande velden ongewijzigd.
- Doel 2: `parts=(?:[1-9]|1[0-2])` laat precies 1..12 toe (geen `0`, `13`, `01`), gelijk aan `MAX_PARTS_OVERRIDE = 12` in Sentinel `command.ts:9`.
- Doel 3: `[0-9a-f]{40}|[0-9a-f]{64}` met `fullmatch` in beide scripts; 41..63 tekens en hoofdletters blijven geweigerd. Overige sha-gebruik in review-poll is stringvergelijking; `SKIP_TEKST` met 7 tekens past bij Sentinel `slice(0, 7)`.
- Andere werkmiddelen in staging: geen vaste 40-tekens-eis. gate-runner `BASIS_SHA` = `[0-9a-fA-F]{7,64}`; taak-merge en rebase-push gebruiken sha's van git zelf; itemplan `HEX64` en integrity-check gaan over inhoudshashes, geen git-sha; limiet-poort heeft geen sha.

## Blokkerende bevindingen (P0/P1)
Geen.

## Niet-blokkerende bevindingen (P2/P3)

**[P2-1] De poll-subagent weigert een sha256-head nog vóór review-poll draait: `agents/devloop/agents/poll-subagent.md:26`** (buiten de diff, bestaand, geverifieerd)
- Tekst: "head a 40-character hex sha ... A value that does not match ...: do not run; stop and report."
- Impact: in een sha256-projectrepo stopt de subagent met een melding; review-poll wordt nooit aangeroepen, dus doel 3 is end-to-end niet bereikt. Faalt gesloten, geen vals oordeel.
- Aanbeveling: "a 40- or 64-character lowercase hex sha", in dezelfde doorvoer. Zelfde oude tekst (geen gedrag) in `WIJZIGINGEN-CHG-214-216-SPEC.md:119` en `organisatie/controle/2026-12-15-stap9-devloop-agents.md:166` (PS9); bijwerken of laten staan als historisch.

**[P3-1] Geïnstalleerde kopieën wijken af** (informatief)
- `~/.config/devloop/bin/review-poll.py` en `worktree-lifecycle.py` verschillen van staging. Tot de installatie geldt het oude gedrag (40 tekens, geen `lines`/`parts`).

**[P3-2] Verdwaalde testcache: `review-poll/node_modules/.vitest-cache/`** (niet in de diff, untracked, niet genegeerd)
- Hoort niet bij dit Python-werkmiddel; niet meecommitten (`git add -A` zou hem oppakken).

## Ontwerpvragen
Geen.

## Specvragen
Geen.

## Verificatie
- review-poll: `python3 -m pytest -q` 132 passed; `python3 -I -W error::ResourceWarning test_review_poll.py` Ran 132, OK (omgeving zonder secrets, `env -i`).
- worktree-lifecycle: `python3 -m pytest -q` 212 passed.
- Mutaties (alle rood, dus gevangen): verzoekregel terug naar `\d+` (2 failed); `--head` als `{40,64}` (1 failed); `lines`/`parts` vast op `None` (1 failed); `eis_sha` als `{40,64}` (2 failed).
- gitleaks over de diff: geen lekken.
- CI: ontbreekt (niet gecommit).

## Beperkingen
Geen end-to-end proef met een echte sha256-repo en een echte `too_big`-marker van Sentinel; alleen unit- en CLI-tests met nep-`gh`.
