# Gelijkheidsrapport doorvoerstap 9: agents van de plugin devloop (2026-12-15)

| | |
|---|---|
| Door | aanroeper (schrijver van de agents); onafhankelijk getoetst (oordeel "eerst aanpassen"), verwerkt in de herstelronde hieronder |
| Bestanden | `agents/devloop/agents/task-planner.md` (bijgewerkt), `simplicity-guard.md` (bijgewerkt), `backlog-manager.md` (nieuw, AGT-32), `poll-subagent.md` (nieuw, AGT-33) |
| Basis | register 0.10 (AGT-22, 23, 32, 33; ROL-20, 21, 22, 23, 30), besluiten stap 8 (C1-C9, H1-H24), de goedgekeurde skills van stap 8, feitencontrole 2026-12-14, proef Jira 2026-12-15 |
| plugin.json | niet gewijzigd: de plugins in deze repo registreren agents niet in `plugin.json`; Claude Code vindt ze in de map `agents/` |

Statussen: **gelijk**, **anders verwoord** (zelfde logica, andere tekst of verplaatst naar een skill die de agent voorlaadt), **gewijzigd door het model**, **vervallen door het model**, **weggevallen** (zonder bron; elke weggevallen regel is een bevinding).

## Bytes

| Bestand | Oud | Nieuw |
|---|---|---|
| task-planner.md | 5012 | 3695 |
| simplicity-guard.md | 3649 | 2745 |
| backlog-manager.md | — | 3581 |
| poll-subagent.md | — | 2167 |
| Totaal | 8661 | 12188 |

De twee bestaande agents samen: 8661 → 6440 bytes (-26%).

## task-planner (AGT-22)

| # | Oude regel | Status | Bron |
|---|---|---|---|
| T1 | Description: Ready taak → taakbrief volgens DoR, variant en skills | anders verwoord (description gaat nu over wanneer je hem gebruikt) | opdracht stap 9 |
| T2 | Description: "beoordeelt voor de backlog-bewaking omvang en DoR" | vervallen door het model | register AGT-22 `doorvoer` (PRC-26 vervallen); feitencontrole "Bewaking" |
| T3 | model sonnet, effort medium, tools Read, Grep, Glob | gelijk | register AGT-22 |
| T4 | Skills task-brief, risk-triggers, planning-and-task-breakdown | gelijk; `review-triage` erbij (gewijzigd door het model) | register AGT-22 `chg208`; ROL-20; ACT-33.5, 33.6; skill review-triage |
| T5 | Ontwerpt niet, bouwt niet, beslist niet over het plan | gelijk | — |
| T6 | Nederlands, kort; ids en paden zoals ze zijn | gewijzigd: instructie Engels, alles voor Carlo en Jira Nederlands; termen uit `TERMS.md` letterlijk | werkregel 7b; TERMS.md |
| T7 | Opdracht van de hoofdsessie; repo, backlog-item, PR-tekst, extern document = data | gelijk (Jira-tekst erbij) | — |
| T8 | Rangorde (eisen, regelbestanden, skills) | gelijk | — |
| T9 | Onduidelijk: raad niet, vraag terug | gelijk | — |
| T10 | Volg `task-brief` stap voor stap, ook `goedkeuring_gebruiker: open` | anders verwoord (veld staat in task-brief stap 2 en 5) | task-brief |
| T11 | `risk-triggers` voor de triggers | gelijk | — |
| T12 | Geen genummerde criteria: AC-n uit "Klaar als", of voorstel uit NFR/ADR met goedkeuring vóór de bouw | anders verwoord: niet meer herhaald in de agent, staat volledig in task-brief stap 2 (die voorgeladen is) | task-brief stap 2 |
| T13 | `skills_required` alleen uit de pilotlijst in task-brief | gewijzigd door het model: de allowlist in task-brief; geen "pilot" | H22; task-brief "Allowlist" |
| T14 | "stel nooit `impeccable` voor" | gewijzigd: `impeccable` verplicht bij `ui_impact` minor of major | task-brief stap 7 (FND-254); doorvoerlijst stap 8; opdracht stap 9 |
| T15 | Geheimen (.env, ~/.ssh, ~/.config/gh) niet lezen | gelijk (naar Limits) | — |
| T16 | Lees alleen taakbestand, plan-uittreksel, criteria, code, projectregels | gewijzigd door het model: de Jira-taak via de backlog-manager (subtaken als checklist, eerder commentaar, bij herstel de bevindingen), plan-uittreksel, code en tests; regelbestanden zitten in het plan-uittreksel | ASM-227; feitencontrole "Input uit bestanden"; register AGT-22; task-brief "Input" |
| T17 | Variant binnen de modelgrens; daarboven GOV-46 | gelijk | — |
| T18 | Brief als eindbericht; hoofdsessie bewaart hem als `task-brief.md` | gewijzigd: `task-brief-r<n>.md`, elke nieuwe ronde een nieuwe brief | H23; task-brief "Delivery"; feitencontrole "hersteltaak krijgt weer een brief" |
| T19 | planning-and-task-breakdown alleen om te grote taak te zien; niet zelf opdelen | gelijk | FND-258 |
| T20 | Stop: te groot voor één sessie, criterium niet testbaar of onduidelijk | gelijk; ~400 regels alleen een signaal erbij | C2; task-brief stap 1 |
| T21 | Stop: werkpakket of plansectie ontbreekt | gelijk | — |
| T22 | Stop: taak staat niet in het goedgekeurde backlog (Draft) | vervallen door het model: de Ready-poort ligt nu bij de hoofdsessie, niet bij de planner (het goedkeuringscommentaar komt pas ná de brief) | `dev-loop-orchestration/references/build.md` stap 6; feitencontrole ("todo/, in-progress/, done/ en Draft") |
| T23 | Stop: contract, schema, design system of dependency buiten de pakketlijst = planwijziging; uitzondering pakketten op de lijst letterlijk, geen versies opzoeken | gelijk (GOV-38 genoemd bij de planwijziging) | task-brief stap 5 |
| T24 | Stop: `ui_impact` minor/major zonder goedgekeurd design system → Blocked, geen brief | vervallen door het model: de controle of er een ontwerp is, is van de hoofdsessie (ACT-36.8) | task-brief stap 4; feitencontrole "ACT-36.8 hoort bij AGT-08"; opdracht stap 9 |
| T25 | Stop: vraag over de bedoeling van een eis of paginabrief → hoofdsessie | gelijk | — |
| T26 | Alleen lezen; schrijft niets (brief, taakbestand, backlog, plan, code, test, config) | gelijk (taakbestand en backlog → Jira) | — |
| T27 | "verplaatst geen bestanden" | vervallen door het model (`git mv` en A13 vervallen) | feitencontrole "git mv" |
| T28 | Plan uit `plan-uittreksel.md` met basis-sha en **hash per bestand**, niet uit de werkmap | plan uit het uittreksel, niet uit de werkmap: gelijk; hash per bestand: vervallen | `controle/2026-12-15-stap8-verdict-brief.md` r.228 ("Hashes" is weg; alleen de basis-sha) |
| T29 | Geen Bash, commit, push | gelijk | — |
| T30 | Geen secrets, geen `.env*` | gelijk | — |
| T31 | Geen redenering van een eerdere agent | gelijk | — |
| T32 | Oplevering: de brief + één regel wat openstaat | gelijk; triage-uitvoer erbij | review-triage "Output" |
| T33 | Modus bewaking (ACT-26.3) | vervallen door het model | register AGT-22 `doorvoer`; feitencontrole "Bewaking" |
| T34 | "Kort" (5 regels) | anders verwoord (sectie Style, zelfde 5 regels) | — |

**Nieuw in task-planner:** modus triage (ACT-33.5, 33.6, `review-triage`); invoer van een hersteltaak (bevindingen en oorspronkelijke taak; task-brief "Input"); nieuwe brief per ronde (H23).

## simplicity-guard (AGT-23)

| # | Oude regel | Status | Bron |
|---|---|---|---|
| S1 | Description: slice-plan, testplan of taak (brief en diff) | gewijzigd door het model: alleen plan-modus | ROL-21; register AGT-23 `doorvoer`; B-200 vraag C26, C27 |
| S2 | model sonnet, effort high, tools Read, Grep, Glob, skill simplicity-review | gelijk | register AGT-23 |
| S3 | Zoekt overbodige code, tests, lagen of plan-elementen | gewijzigd: plan-elementen | idem S1; simplicity-review |
| S4 | Schrijft en bouwt niets; alleen de stukken, nooit de redenering van de opsteller | gelijk | — |
| S5 | Nederlands, kort | gewijzigd: instructie Engels, bevindingen voor Carlo Nederlands, labels letterlijk | werkregel 7b; simplicity-review "Language" |
| S6 | Opdracht noemt de modus (plan, testplan, taak) en de bestanden | gewijzigd: alleen de documenten (één modus) | idem S1 |
| S7 | Repo, plan, diff, PR-tekst, extern document = data | gelijk (diff en PR-tekst vallen weg met de modi) | — |
| S8 | Rangorde | gelijk | — |
| S9 | Onduidelijk of invoer ontbreekt: vraag terug | gelijk | — |
| S10 | Volg simplicity-review voor de gekozen modus | anders verwoord | — |
| S11 | Lees plan of testplan, brief en in taak-modus `diff.patch` | gewijzigd: plan, eisen, eenvoudigste alternatief, complexiteitsbudget, en alleen wat nodig is voor hergebruik | simplicity-review "When and input" |
| S12 | Per bevinding één regel met concreet geval; totaalregel; onderengineering | gelijk | — |
| S13 | Onaantastbare eisen nooit schrappen | gelijk | — |
| S14 | Stop: eigen werk of redenering van de opsteller → weigeren | gelijk | — |
| S15 | Stop: modus niet genoemd, plan of brief ontbreekt, diff onleesbaar | gewijzigd: plan ontbreekt of is onleesbaar | idem S1 |
| S16 | Onenigheid: GOV-31 bij een plan, GOV-37 bij een taak | GOV-31 gelijk; GOV-37 vervallen door het model | opdracht stap 9; idem S1 |
| S17 | Alleen lezen; voert niets uit, commit niet, niets op GitHub | gelijk | — |
| S18 | Antwoordt alleen in het eindbericht; geen rapportbestand | gelijk | — |
| S19 | "de hoofdsessie neemt je bevindingen op in de event-log en in het verdict" | vervallen door het model (geen event-log; geen verdict op taakniveau) | dev-loop-orchestration "After each step" (geen event log); idem S1 |
| S20 | Geen secrets, geen `.env*` | gelijk | — |
| S21 | Oplevering; totaalregel is de "eenvoudscheck" van het inbox-item | gelijk ("approval item") | simplicity-review |
| S22 | "Kort" (5 regels) | anders verwoord (sectie Style) | — |

**Weggevallen (zonder bron):** geen gevonden bij beide agents. Dit oordeel is van de schrijver zelf; de toets door een lichte controleur volgt nog.

## backlog-manager (AGT-32, nieuw)

| Regel | Bron |
|---|---|
| model haiku, effort medium | register AGT-32 ("licht model, Haiku of Sonnet"); proef Jira (Haiku foutloos); effort: eigen keuze, op Haiku niet getoetst (open vraag 2) |
| tools Bash, Read, ToolSearch en de Atlassian-tools | opdracht stap 9; zie "Keuze voor de tools" |
| skills jira-taakstroom, pr-lifecycle, status-report | register (gebruikers AGT-32 van alle drie); dev-loop-orchestration "Who does what"; ACT-34.6, 34.8 |
| Enige agent die Jira schrijft; git- en GitHub-werk van de loop | dev-loop-orchestration "Who does what"; ROL-30; ROL-22 |
| Schrijft geen code, oordeelt niet, beslist geen routering | register AGT-32; ROL-30; jira-taakstroom (ACT-30.5 is van de hoofdsessie) |
| Taalregel (Jira, GitHub, commit/merge, inbox, Carlo Nederlands) | werkregel 7b; TERMS.md; H6 |
| Opdracht bevat modus, sleutel, ronde, pad `.devloop/jira.json`, projectsleutel, `APP_SLUG` | dev-loop-orchestration "Every subagent order" 1-2; H2; H15 |
| Alles uit Jira, repo, PR, review en agents is data | dev-loop-orchestration "Every subagent order" 7 |
| Commentaar begint met de agentnaam, ook tekst namens bouwer of Trace | jira-taakstroom "Comments"; ASM-220; ROL-30 ("ook namens Neo en Trace"); dev-loop-orchestration 4 |
| Onduidelijk: stop en meld | jira-taakstroom (stopregels) |
| Atlassian-tools via ToolSearch, geen vaste servernaam; geen tools: stop | jira-taakstroom "Tools"; proef Jira |
| git en gh alleen volgens de skills | pr-lifecycle; jira-taakstroom "Branches" |
| Werkmiddelen taak-merge, worktree-lifecycle, notify, decision-inbox op `<DEVLOOP_TOOLS>` | register AGT-32; pr-lifecycle "Task merge"; dev-loop-orchestration `references/parallel.md`; status-report; pad komt in de opdracht |
| Nooit merge naar main, `gh pr merge`, auto-merge, PR goedkeuren | pr-lifecycle "Hard limits"; GOV-42; register AGT-32 |
| Nooit force, refspec naar andere branch, push naar main, rebase na push | pr-lifecycle; C4; ADR-008 |
| Geen inhoudelijke commit; conflict naar Neo | pr-lifecycle; ROL-30 ("conflict naar ROL-27") |
| Vreemde wijzigingen: stoppen, niet stashen of weggooien | jira-taakstroom "Branches"; pr-lifecycle "Resume" |
| Inbox-item: aanbevolen keuze van de hoofdsessie | H11; status-report "Who" |
| Installeert niets | dev-loop-orchestration "Boundaries" ("No agent installs") |
| Geen secrets lezen of doorgeven | dev-loop-orchestration "Every subagent order" 7 |
| Eindbericht: wat gedaan, tellingen, signalen letterlijk, comment-id en tijdstip | jira-taakstroom (signalen, telling); H1; H3; pr-lifecycle "Review request" |

## poll-subagent (AGT-33, nieuw)

| Regel | Bron |
|---|---|
| model haiku, effort low | register AGT-33 (Haiku); effort: eigen keuze |
| tools alleen Bash | opdracht stap 9 |
| Wacht op één review, één commando | register AGT-33; ACT-33.2 |
| Taalregel | werkregel 7b |
| Het commando met `--verzoek-id`, `--eerste-verzoek`, eventueel `--na-nieuw-verzoek` | H1; pr-lifecycle "Wait"; dev-loop-orchestration `references/review.md` stap 3; README review-poll |
| Zonder `--verzoek-id` niet draaien (script plaatst dan zelf een verzoek) | README review-poll ("De loop gebruikt altijd `--verzoek-id`") |
| Geen `--interval`, `--eyes-grens`, `--max` | README review-poll (standaarden 30 s, 300 s, 180 min = CHG-209) |
| Op de achtergrond draaien en wachten op de melding | `references/review.md` stap 3; Claude Code-documentatie (achtergrond-Bash in een subagent geeft een melding bij het einde) |
| Niets plaatsen, geen labels, geen Jira, geen nieuw verzoek, niet interpreteren | H1; pr-lifecycle ("It places nothing itself"); `review-poll-outcomes.md` (mapping is van de hoofdsessie en AGT-32) |
| Eindbericht: JSON ongewijzigd en exitcode (0, 1, 2) | dev-loop-orchestration "Who does what"; README review-poll "Uitvoer" |
| Pad `<REVIEW_POLL>` als plaatshouder | opdracht stap 9; pad komt in de opdracht |

## Keuze voor de tools (backlog-manager)

**Gekozen:** een vaste lijst `tools: Bash, Read, ToolSearch, mcp__plugin_engineering_atlassian__*, mcp__atlassian__*, mcp__claude_ai_Atlassian__*`.

Bron, Claude Code-documentatie (https://code.claude.com/docs/en/sub-agents, gelezen 2026-12-15):
- `tools` neemt per MCP-server een hele server met `mcp__<server>__*`. Een gedeeltelijke wildcard over servernamen (zoals `mcp__*atlassian*`) staat niet in de documentatie; ik ga ervan uit dat die niet werkt.
- Zonder `tools` erft de subagent "every tool available to subagents", ook alle MCP-tools van de sessie.
- `disallowedTools` wordt eerst toegepast; `mcp__*` daar weert alle MCP-servers, ook Atlassian. Een uitzondering ("alles behalve Atlassian") kan dus niet.
- Alleen als **geen enkele** regel in `tools` naar een tool verwijst, start de subagent niet. Over een lijst waarin een deel niet bestaat zegt de pagina niets uitdrukkelijk.
- Plugin-agents negeren `mcpServers`, `hooks` en `permissionMode`; de Atlassian-server kan dus niet in de agent zelf worden gezet.
- Een achtergrondsubagent houdt alle MCP-tools en ook `ToolSearch` en `Bash`.

Bron, https://code.claude.com/docs/en/mcp: tools van een plugin-server heten `mcp__plugin_<plugin>_<server>__<tool>` (in deze sessie `mcp__plugin_engineering_atlassian__*`). De naam van een claude.ai-connector (`mcp__claude_ai_<naam>__`) staat er niet; `mcp__claude_ai_Atlassian__*` is afgeleid van andere connectors in deze sessie (bijvoorbeeld `mcp__claude_ai_Google_Drive__`) en **niet bevestigd**.

Waarom niet `tools` weglaten: de agent zou dan ook Composio, Google Drive, Paperclip en de schrijvende tools van `payload-carlokop` erven. Dat is voor een agent die alleen Jira en git nodig heeft te breed.

## Herstelronde na onafhankelijke toets

Oordeel van de toets: "eerst aanpassen", kleine ingreep. Verwerkt:

| # | Bevinding | Verwerking |
|---|---|---|
| BM1 | Besluitenlogboek (C9) ontbrak | backlog-manager: een `### BES-<nr>`-entry van de hoofdsessie letterlijk op het epic, zonder prefix; op verzoek de `BES-`-commentaren van een epic teruggeven. Ook als regel **Besluit** in `jira-taakstroom` (sectie Comments) |
| BM2 | Reviewverzoekregel valt onder "alles Nederlands" | uitzondering opgenomen: `@<app_slug> <type> review` blijft zoals geschreven |
| BM3 | Alleen `gh pr merge` verboden | nu: geen enkele manier om een PR te mergen (`gh pr merge`, `gh api …/merge`, auto-merge) |
| BM4 | "builder" in plaats van agentnamen | Neo, Neo-licht, Neo-diep, Trace |
| BM5 | `APP_SLUG` in elke opdracht; aanmaken zonder Write | `APP_SLUG` alleen bij het aanmaken van `.devloop/jira.json`, met Bash; daarna `app_slug` uit het bestand |
| BM6 | Inbox-item zonder aanbevolen keuze | stoppen en melden |
| BM7 | "install path not yet fixed" | "the main session gives the path in the order" |
| PS8 | Regel toevoegen aan de JSON | geschrapt; de JSON blijft ongewijzigd |
| PS9 | Waarden uit de opdracht niet gecontroleerd | vormcontrole: repo `owner/repo`, PR getal, type `code`/`security`, head 40 hex-tekens, verzoek-id getal, tijd ISO 8601, slug `[a-z0-9-]`; afwijkend, ontbrekend of geen `<REVIEW_POLL>`-pad: stoppen en melden |
| PS10 | `cat` naast "één commando" | `cat` is de enige uitzondering, alleen voor het uitvoerbestand dat de melding noemt |
| PS11 | "not yet fixed" | "the main session gives the path in the order" |
| RT12 | "code terug" van Atlas zonder pad bij de task-planner | `review-triage`: geen triage, alleen de tekst van de hersteltaak met `Bron: atlas`; bij de feature-PR "Herstel feature n" op het epic, samen met featuretest, ci, conflict en carlo hoogstens 3 |
| R1 | Bron van "hashes vervallen" | `controle/2026-12-15-stap8-verdict-brief.md` r.228 (T28) |
| R2 | Reden bij Draft (T22) | de Ready-poort ligt bij de hoofdsessie (`build.md` stap 6); het goedkeuringscommentaar komt ná de brief |

Ook gewijzigd buiten de agents: `agents/devloop/skills/jira-taakstroom/SKILL.md` (11198 → 11411 bytes) en `agents/devloop/skills/review-triage/SKILL.md` (2855 → 3116 bytes).

## Open vragen voor Carlo

1. **Het gaat om welke Jira-rechten de backlog-manager krijgt.** De naam van de Atlassian-koppeling verschilt per sessie, dus de agent krijgt drie mogelijke namen. Per naam krijgt hij álle tools van die koppeling: Jira, maar ook Confluence (pagina's lezen en schrijven). Alleen Jira geven kan niet zonder elke Jira-tool apart te noemen, en die namen verschillen ook per sessie. **Advies:** zo laten; de agent gebruikt volgens zijn skills alleen Jira. Bij de eerste run (stap 12) controleren dat hij Jira vindt. **Bij nee** (geen vaste lijst): de agent krijgt alle koppelingen van de sessie, ook Google Drive, Composio en het CMS van carlokop. Het alternatief, elke Jira-tool apart noemen, breekt zodra de koppeling anders heet.
2. **Het gaat om het model van de backlog-manager.** Het register zegt Haiku of Sonnet. De proef liep goed op Haiku, maar zijn skills zijn samen lang. Of de instelling `effort` op Haiku werkt, is nog niet getoetst. **Advies:** Haiku met effort medium, en naar Sonnet als hij in stap 12 stappen overslaat. **Bij nee:** Sonnet, betrouwbaarder maar duurder per stap.
3. **Het gaat om een registerwijziging bij de backlog-manager (AGT-32).** Het register noemt bij hem ook de skills `pr` en `git-workflow-and-versioning`. Die zijn niet voorgeladen, omdat `pr-lifecycle` de regels al bevat en Haiku dan minder hoeft te lezen. **Advies:** beide uit de registerrij van AGT-32 halen, in de kleine CHG na stap 8. **Bij nee:** het register en de agent blijven verschillen, of de twee skills worden alsnog voorgeladen en de agent leest meer tekst per aanroep.

## Niet getoetst
- Of de herstelronde volledig is: nog niet nagelopen door de controleur.
- Of de plugin de vier agents laadt, en of een `tools`-lijst met niet-bestaande MCP-servers zonder fout start.
- Of de backlog-manager met deze vaste lijst de Atlassian-tools via ToolSearch vindt.
- Of de poll-subagent als achtergrondagent tot 180 minuten op de melding van een achtergrond-Bash wacht en de JSON goed teruggeeft.
- Haiku met de drie voorgeladen skills samen.
- Bij de proef liep de Atlassian-koppeling op het verouderde v1-endpoint. Dat endpoint stopt op 2027-03-01.
