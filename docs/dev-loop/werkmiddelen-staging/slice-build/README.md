# slice-build

**Status: concept voor de proef (stap 7 van de planning), niet geïnstalleerd en nog nooit gedraaid.** Bron: `../../organisatie/advies-ultracode-slices.md`. Het is een Workflow-script (ultracode); `slice-build.js` hoort uiteindelijk in `.claude/workflows/` van het klantproject.

Bouwt één slice uit `docs/slices/SL-n.md` (spec-PR gemerged op main) tot een slice-PR met code- en securityreview en groene CI. Carlo merget.

## Aanroep

`Workflow` met `scriptPath` en `args`: `{"slice":"SL-1","repo":"carlokop/test","werkmap":"/home/carlo/Development/test-devloop","basis":"<sha>","allowlist":"~/.config/devloop/allowlist-test-devloop.json"}`. Optioneel `zonder_ci:true` als het project geen CI heeft. Hervatten na een productvraag: antwoord in de spec of aannames zetten, dan `resumeFromRunId`.

## Stappen en uitkomsten

| Fase | Wat | Stopt met |
|---|---|---|
| Preflight | spec op origin/main, schone hoofdworktree, branch `slice/SL-n` vanaf `basis`, gates bestaan, schatting ≤ 2000 regels | `GEBLOKKEERD`, `WACHT_OP_CARLO` (open productvragen) |
| Rood | Trace: per AC een falende test, gecommit; die bestanden liggen vast | `GEBLOKKEERD` als een AC geen test heeft of de tests niet rood zijn |
| Bouw | Neo per werkpakket, Impeccable bij UI, vaste tests alleen-lezen | `WACHT_OP_CARLO` bij een productvraag |
| Controle | parallel: gate-runner + gitleaks, afzwakcontrole, AC-verificatie (ONZEKER = FAIL) | na 2 fixrondes `GEBLOKKEERD` |
| Review | slice-PR, `@ck-sentinel code review` en `security review` (met `parts=n`) tegelijk, review-poll, `gh pr checks` | `REVIEW_ONVOLLEDIG` (alleen opnieuw aanvragen), anders fix en opnieuw |
| Klaar | code en security approved op dezelfde head, CI groen | `KLAAR_VOOR_CARLO` |

De fixrondes van controle en review delen één teller van 2. Infrastructuurfouten van gate-runner tellen niet, maar een tweede in dezelfde run blokkeert.

## Eisen aan de omgeving

- Sentinel met S-A tot S-E (branch `feature/s-a-s-c-incomplete`) uitgerold, `CONCURRENCY=2`.
- GitHub-CI in het project (stap 5), anders `zonder_ci`.
- `gh` en `git push` moeten in workflow-agents mogen: in de proef werden ze door auto mode geweigerd. Zo niet, dan stopt de PR-stap met `GEBLOKKEERD`.
- Eén slice tegelijk: gate-runner en review-poll draaien in de hoofdworktree.

## Wat niet gebouwd is

Geen meting van duur en tokens in het script (Workflow kent geen klok; lees ze uit de Workflow-uitvoer), geen browsercheck buiten wat Trace kan, geen parallelle slices, geen Jira.

## Test

`node test-slice-build.mjs`: droogtest van de besturing met nepagents (happy path, afzwakken, ONZEKER, incomplete, changes met één fix, productvraag, rode tests zonder dekking). Dit bewijst de besturing, niet de prompts.

## Omgeving en volgorde van de controle

- De hoofdworktree heeft een `.devloop`-map (gate-runner eist hem; de gate-agent maakt hem aan, hij staat in `.gitignore`).
- De allowlist heet `allowlist-<projectnaam>.json` (gate-runner koppelt de naam aan het project); geef het pad mee in `args.allowlist`.
- De secrets-poort is vast: `secret_scan=gitleaks git --redact --no-banner .`.
- **Gate-proef:** vóór rood en bouw draaien de gates één keer op de basis. INFRA of rood stopt de run daar (`stap: 'gate-proef'`), voordat een dure agent start.
- **Controle:** gates en guard draaien eerst; de Opus-AC-verificatie (Trace) pas als de gates GROEN zijn en de guard geen afzwakking meldt.
- **INFRA in de controle:** direct stoppen. Alleen een time-out krijgt één herhaling.
