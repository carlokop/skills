# Loop 2 (development-loop): samenvatting bij Checkpoint 1

> **Historisch (2026-12-15).** Dit is pakket 1 van de dev-loop. Wat nu geldt: [organisatie/](organisatie/) (model 0.11, `register.yaml`), [ADR-007](10-adr/ADR-007-cloud-sentinel.md), [ADR-008](10-adr/ADR-008-branch-en-pr-model.md) en de plugin `agents/devloop`. De doorvoer staat in [organisatie/doorvoerlijst.md](organisatie/doorvoerlijst.md).

Status: **Pakket 1 klaar, wacht op jouw goedkeuring** (zie `GOEDKEURING-PROCES.md`). Checkpoint 1 was beantwoord (4 van 6 vragen; 2 aannames). Pakket 2 (agentbestanden, skills, modelkeuzes, pilot) is niet gemaakt en komt pas na jouw goedkeuring.

## Wat ik las (Fase 0)

| Bron | Gevonden | Commit | Licentie |
|---|---|---|---|
| carlokop/skills (lokaal) | Neo/-licht/-diep, Trace, Sentinel, Socrates, Atlas, `backlog-regie` (weekmoment, dagstart) | 15c5d08 | MIT |
| addyosmani/agent-skills | 27 skills, 5 agents; agents hebben geen `model` en geen `tools` | 57d90c8 | MIT |
| DietrichGebert/ponytail | 6 skills, geen agents; hooks activeren automatisch | ebd8654 | MIT |
| obra/superpowers (canoniek) | 15 skills; `subagent-driven-development` dekt veel van §4.3 | 22f0b46 | MIT |
| affaan-m/ecc | 328 skills, ~80 agents; nuttig: `orch-pipeline`, `loop-design-check`, `verification-loop` | 4adeee6 | MIT |
| mattpocock/skills | grilling, to-questionnaire, wait-what, retro, pr; **plugin werkt zichzelf bij** | 1fffdf0 | MIT |
| pbakaus/impeccable | 24 commando's; zie "Afwijkingen" | 446a8aa | Apache-2.0 |
| dotnet/skills | **17** plugins (niet 16); agents in Copilot-vorm | be664fd | MIT |
| vercel/next.js `skills/` | 7 skills (performance, cache, prefetching, dev-loop) | 69c94e3 | MIT |

Ontbreekt: een officiële Laravel-skillset (alleen community-repo's, niet geverifieerd).

## Afwijkingen van jouw aannames (met bron)

1. **Subagents kunnen wél subagents starten** (diepte 3, `code.claude.com/docs/en/sub-agents.md`). Optie A/B uit §4.6 valt daarmee niet af op dat punt. tmux blijft alleen nodig voor procesisolatie.
2. **Impeccable heeft geen `context.mjs`.** Het is een Rust-binary die bij gebruik van `~/.impeccable/bin/` wordt gedownload (curl, sha256-controle). Hij doet een update-check en heeft telemetrie (uit te zetten met `DO_NOT_TRACK`). Dat is uitvoerbare code van buiten.
3. **`next-best-practices` bestaat niet meer.** De kennis zit in de gebundelde Next.js-docs; `next dev` schrijft zelf een AGENTS.md.
4. **Matt Pocock-plugin staat al actief bij jou** en werkt zichzelf bij. Plugin én kopieën tegelijk mag niet (jouw regel).
5. **Sentinel plaatst nu niets op GitHub** en gebruikt geen 👀. De cloudvariant uit §4.15 bestaat nog niet. De 👀-reactie van de GitHub Action is niet bevestigd.

## Roster (voorstel, R24: klein beginnen)

| Agent | Basis | Fase |
|---|---|---|
| Orchestratie | hoofdsessie + klein script (geen aparte LLM-agent) | pilot |
| `task-planner` | nieuw (Sonnet) | pilot |
| `developer` | Neo | pilot |
| `test-engineer` | Trace | pilot |
| `code-reviewer`, `security-reviewer` | Sentinel (één definitie) | pilot |
| `simplicity-guard` | nieuw (ponytail, addy) | pilot |
| `atlas` | ongewijzigd | pilot |
| `pr-manager` | nieuw, bijna alles script | pilot |
| `status-reporter` | script; Haiku alleen voor de Feature Brief | pilot |
| `ui-designer`, `design-reviewer`, `release-manager`, `loop-retro`, `build-fixer` | pas na de pilot | later |

## Hoofdproces in 10 regels

1. Loop 1 levert slices, `Draft` tot jouw akkoord, daarna `Ready`.
2. De plan-eenvoudscheck loopt op het slice-plan.
3. **Startpoort:** jij geeft de go, of start zelf. Zonder go start niets.
4. Per feature één worktree, één branch, één draft-PR.
5. Per taak: brief, testplan, bouwen met TDD, gate-script, test, review.
6. Afkeuring: herstel, hoogstens 3 rondes, dan escalatie naar jou.
7. Laatste taak: ook MINOR/NIT oplossen en herreviewen.
8. Atlas toetst de feature aan het plan.
9. Draft wordt ready; jij krijgt een bericht en merget zelf.
10. Release-handoff naar je eigen server; jij geeft go.

Jouw touchpoints: batch goedkeuren, escalatie of planafwijking, PR mergen, release-go.

## Antwoorden en aannames

| # | Vraag | Besluit | Bron |
|---|---|---|---|
| 1 | Parallelle eenheid | De feature. Pilot met 1, daarna 2 tegelijk. | **Aanname** (niet gevraagd) |
| 2 | Drempel en rustige uren | 🟡 bij minder dan 2 startbare features of runway onder 3 werkdagen; 🔴 onder 1 werkdag. Rustige uren 20:00 tot 08:00 en weekend; alleen 🔴 onderbreekt. Gekalibreerd in de pilot. | **Aanname** (niet gevraagd) |
| 3 | Orkestratie | Hoofdsessie met rol-subagents. tmux per feature alleen als de pilot erom vraagt (meetpunt). | Jouw antwoord |
| 4 | Eerste project | **Een project met beide stacks** (.NET-API plus Next.js): contract eerst, twee instanties, integratiecontrole zitten dus al in de pilot. Gevolg: de pilot leert meer, maar een fout is lastiger te herleiden. Welk project het is, vraag ik bij Pakket 2. | Jouw antwoord |
| 5 | Impeccable | Binary toegestaan **na review**. De binary zelf kan ik niet lezen; de broncode (`crates/`) en de launcher wel. Voorstel: eerst de broncode van de gepinde versie reviewen (netwerk, schrijfpaden, telemetrie), dan pas toestaan, met `DO_NOT_TRACK` aan. Niets wordt nu geïnstalleerd. | Jouw antwoord |
| 6 | Sentinel | **Geen GitHub.** De codereview draait binnen Claude Code, lokaal, per taak en per feature vóór `ready`. De cloudgate (§4.15 punt 2, 5) vervalt uit het model, met alles wat daaraan hing (commentaar plaatsen, wachten op uitkomst, 👀, time-out). Sentinel blijft zoals nu: antwoordt alleen aan de aanroeper. | Jouw antwoord |

## Vier touchpoints
Batch goedkeuren (slice-plan en startpoort) · escalaties en planafwijkingen · PR reviewen en mergen · release-go.

## Relatieve kosten (nog niet gemeten)
Per taak: 1 planner, 1 testplan met toets, 1 bouwer, tot 4 parallelle toetsers; dat is grof het dubbele tot drievoudige van een bouwsessie alleen. Per feature komen Atlas en een feature-review erbij. Scripts (gates, geheugen, worktree) kosten niets. Echte getallen en modelkeuzes komen uit de pilot (pakket 2); er is **niets** vastgelegd.

## Open vragen voor Carlo
Of UI-taken in de pilot zitten (en dus `ui-designer` en `design-reviewer`) · statusvariant in het Loop 1-voorstel · of branch protection en een agent-identiteit op GitHub beschikbaar zijn · welke Next.js-versie en welke .NET-plugins · welke Matt Pocock-skills moeten blijven werken.

## Open en niet geverifieerd

Hook-scripts van ECC en ponytail, schrijfpaden van de Impeccable-binary, de 👀-reactie van de GitHub Action, en de inhoud van de meeste addy-skills (alleen kopjes gelezen). Dat lees ik per skill vóór het kopiëren.
