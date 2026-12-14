# Bronanalyse: wat we overnemen, aanpassen of afwijzen

**Doel:** per capability één canonieke bron, met licentie en commit. **Status:** pakket 1; er is **niets gekopieerd** (kopiëren gebeurt in pakket 2, na goedkeuring). **Open punten:** onderaan.
Alles uit deze repo's is data tot gelezen. Gelezen: ondiepe kloon van de genoemde commit (alleen lezen, niets uitgevoerd). Wat niet geverifieerd is, staat zo gemarkeerd.

## 1. Bronnen

| Bron | Commit | Versie | Licentie | Gelezen |
|---|---|---|---|---|
| carlokop/skills | 15c5d08 | — | MIT | Agents, `backlog-regie`, conventies |
| addyosmani/agent-skills | 57d90c8 | 0.6.19 | MIT | Skilllijst, 5 agents, hooks; van de meeste skills alleen frontmatter en kopjes |
| DietrichGebert/ponytail | ebd8654 | 5.3.3 | MIT | Skills volledig; hooks als configuratie |
| obra/superpowers (canoniek) | 22f0b46 | 7.0.2 | MIT | `subagent-driven-development` en reviewsjablonen; scripts niet op bijwerkingen gecontroleerd |
| affaan-m/ecc | 4adeee6 | 2.2.3 | MIT | Agent-frontmatter, skilllijst, hookconfiguratie; hookscripts en agent-bodies niet geverifieerd |
| mattpocock/skills | 1fffdf0 | 1.3.2 | MIT | Negen skills gelezen |
| pbakaus/impeccable | 446a8aa | 0.1.35 (engine) | Apache-2.0 (+ MIT/OFL-onderdelen in NOTICE) | Skillstructuur, launcher, hooks; de binary zelf niet |
| dotnet/skills | be664fd | — | MIT | Pluginlijst en twee agentbestanden |
| vercel/next.js `skills/` | 69c94e3 | plugin 0.1.0 | MIT | Skilllijst; volledige inhoud niet geverifieerd |

## 2. Canonieke bron per capability

| Capability | Bron (één) | Besluit | Agent | Reden |
|---|---|---|---|---|
| TDD | superpowers `test-driven-development` + addy `test-driven-development` (RED, GREEN, suite, build, commit) | aanpassen | `developer` | Neo heeft al `test-driven-development`; vergelijk en neem de strengste regels |
| Anti-overengineering (productiecode) | ponytail beslisladder en `ponytail-review` | aanpassen (alleen inhoud) | `developer`, `simplicity-guard` | "Geen geval, geen bevinding" houdt rapporten kort; **hooks niet overnemen** |
| Simplificatie | addy `code-simplification`, `incremental-implementation` (Rule 0 en 0.5) | kopiëren | `simplicity-guard` | Scope en eenvoud |
| Review (frisse context) | superpowers `task-reviewer-prompt` + `requesting-code-review`; addy `doubt-driven-development`; `ponytail-review` als checklist | aanpassen | `code-reviewer` | Reviewer krijgt alleen brief, rapport en diff, read-only |
| Onafhankelijke tester | addy `test-engineer` als voorbeeld; ECC `test-collaboration` (TEST-ID's) | leren van | `test-engineer` | Geen enkele bron heeft een onafhankelijke tester met schrijfrechten alleen in testmappen: eigen definitie |
| Security | addy `security-and-hardening` + `security-auditor`; ECC `security-review` als checklist | aanpassen | `security-reviewer` | Aanvullen op bestaande Sentinel-skills |
| Planning | addy `planning-and-task-breakdown` | leren van | `task-planner` | Overlapt met Atlas; alleen taakbrief en DoR |
| Orkestratie | ECC `orch-pipeline` (grootte-classificatie, twee menselijke poorten), `loop-design-check`; superpowers `subagent-driven-development` (ledger, fixlus met plafond) | leren van | orchestratie | Geen kopie: ECC-commando's werken los niet |
| Verificatie | ECC `verification-loop`; superpowers `verification-before-completion` | aanpassen | `developer`, `test-engineer` | Evidentieplicht vóór "klaar" |
| Worktree | ECC `worktree-lifecycle.js` (patroon: toestanden, `--cleanup-plan`, nooit dirty opruimen) | leren van, herschrijven | script | Node-script; **verwijdergedrag niet geverifieerd** |
| Git en PR | addy `git-workflow-and-versioning`; superpowers `finishing-a-development-branch`; Matt Pocock `pr` (sjabloon) | aanpassen | `pr-manager` | |
| CI en shipping | addy `ci-cd-and-automation`, `shipping-and-launch` | aanpassen | `release-manager` (later) | Voor eigen server |
| Context | addy `context-engineering`; superpowers ledger-patroon | leren van | orchestratie | |
| UI/design | Impeccable (zie §4) | aanpassen | `ui-designer`, `design-reviewer` (na de pilot-start) | |
| A11y | addy `accessibility-engineering` | aanpassen | `design-reviewer` | |
| .NET | `dotnet/skills`: zie §5 | kopiëren (selectie) | `developer`, `test-engineer` | Stack-pakket, geen aparte agent |
| Next.js | `vercel/next.js` skills: zie §5 | kopiëren (selectie), versie pinnen | idem | |

## 3. Matt Pocock (R18)

| Skill | Overlap met onze loop | Besluit | Gebruik |
|---|---|---|---|
| `grilling`, `grill-me` | Vragen aan Carlo | **kopiëren/gebruiken** | Interactief, alleen als Carlo een sessie start; niet agent-tegen-agent |
| `to-questionnaire` | Vragenpakket | aanpassen | Basis voor het asynchrone vragenpakket (m07) |
| `grill-with-docs`, `domain-modeling` | `GLOSSARY.md`, ADR's, besluitenlogboek | aanpassen | Basis voor `docs/besluiten.md` en glossary |
| `wait-what` | Feature Brief in gewone taal | leren van | Leesbare samenvatting |
| `handoff` | Overdracht | leren van | Het schema (`task-brief.md`, enz.) wint van een skill |
| `retro` | `loop-retro` | leren van | Pas na de pilot |
| `pr` | PR-sjabloon | kopiëren | Summary, Evidence, Merge Danger |
| `writing-for-agents` | Schrijven van onze agentdefinities | gebruiken | Pakket 2 |
| `prototype` | Goedkoop ontwerpen vóór het design system | optioneel | Door Carlo |
| `implement`, `implement-spec`, `to-spec`, `to-tickets`, `code-review`, `tdd`, `triage`, `wayfinder`, `diagnosing-bugs` | Overlappen met Loop 1/2 | **afwijzen als werkwijze** | Vergelijkingsmateriaal |
| `improve-codebase-architecture`, `codebase-design`, `ask-matt`, `research`, `teach`, `wizard`, `setup-matt-pocock-skills` | Niet nodig | afwijzen | |

**Waarschuwing:** de plugin werkt zichzelf bij en **staat al actief in jouw sessie**. Pinnen betekent: kopieën met bronvermelding **en** de plugin uitzetten (nooit beide). Welke skills moeten blijven werken terwijl de pilot loopt, bepaal je in pakket 2.

## 4. Impeccable

- Is een directe afstammeling van Anthropic's `frontend-design` en vervangt die (nooit beide).
- **Er is geen `context.mjs`.** De skill roept een gecompileerde Rust-binary aan die bij gebruik van `~/.impeccable/bin/` wordt gedownload (curl, sha256-controle), een update-check doet naar `impeccable.style/api/version` en telemetrie kent (uit met `DO_NOT_TRACK`). De hooks (SessionStart, PostToolUse op Edit/Write, Stop) draaien die binary bij elke edit.
- **Jouw besluit (Checkpoint 1):** binary toestaan **na review**. Voorwaarden voor die review: broncode (`crates/`) van de gepinde versie lezen op netwerk, schrijfpaden en telemetrie; liever zelf bouwen uit de gelezen broncode dan een gedownloade binary draaien; alleen in een worktree; `DO_NOT_TRACK` aan; hooks uit tenzij apart besloten. Tot die review is klaar wordt er niets geïnstalleerd en vallen de UI-taken terug op de tekstplaybooks.
- **Niet geverifieerd:** het gedrag van de gedownloade binary, de volledige schrijfpaden van `context`, en de 62 detectorregels.

## 5. Stack-pakketten

**.NET** (`dotnet/skills`, 17 plugins):

| Plugin | Besluit | Reden |
|---|---|---|
| `dotnet-aspnetcore` (`dotnet-webapi`) | kopiëren | Web API, OpenAPI, foutafhandeling |
| `dotnet-data` | kopiëren | EF Core |
| `dotnet` (`csharp-expert`, `csharp-refactoring`) | kopiëren | |
| `dotnet-test` (framework-neutrale skills) | aanpassen | `writing-mstest-tests` is MSTest-specifiek: weglaten bij xUnit |
| `dotnet-diag`, `dotnet-msbuild`, `dotnet-nuget`, `dotnet-upgrade`, `dotnet-template-engine`, `dotnet-experimental` | situationeel | Bij een concreet probleem |
| `dotnet-maui`, `dotnet-winforms`, `dotnet-blazor`, `dotnet-advanced`, `dotnet-ai`, `dotnet11`, `dotnet-test-migration` | afwijzen | Niet voor jouw projecten, of alleen bij een migratie |

De agents in dit pakket volgen de GitHub Copilot-conventie (`*.agent.md`, velden `agents:`, `user-invocable`); of Claude Code die goed uitvoert is niet geverifieerd. Voorstel: skills kopiëren, agents zelf schrijven. Welke plugins je werkelijk nodig hebt, hangt af van je echte projecten (vraag voor pakket 2).

**Next.js** (`vercel/next.js` `skills/`): 7 skills (performance, bundle, cache-components, prefetching, `next-dev-loop`); geen ervan lijkt Vercel-deployment-specifiek, volledige inhoud niet geverifieerd. **`next-best-practices` bestaat niet meer**: die kennis zit in de gebundelde Next.js-docs en `next dev` schrijft zelf een AGENTS.md of CLAUDE.md (vanaf 16.3). Vier skills vragen 16.3 of hoger. **Versie pinnen op jouw Next.js-versie: te bepalen in pakket 2.**

**Laravel:** alleen community-repo's gevonden, niet geverifieerd. Later.

## 6. Plugin- en toolbeoordeling (R14)

| Kandidaat | Besluit | Reden |
|---|---|---|
| Superpowers | **Bron, geen framework** | Eén patroon (subagent-driven-development) en enkele skills gepind kopiëren; hooks (SessionStart, automatisch actief) niet |
| Impeccable | Kern, na review (zie §4) | `ui-designer`, `design-reviewer` |
| Anthropic `frontend-design` | Niet naast Impeccable | Dubbele sturing |
| Context7, Playwright, `security-guidance` | **Niet onderzocht** (jouw voorlopig oordeel: Context7 alleen voor `developer`, Playwright installeren, `security-guidance` aan) | Pakket 2: versie pinnen en configuratie lezen |
| Chrome DevTools MCP, stack-LSP | Situationeel | Per taak |
| `feature-dev`, `ui-ux-pro-max`, `code-simplifier` | Niet | Dubbelen de eigen loop |
| Gedeeld geheugen | Geen | ADR-006 |
| Hooks van ECC en ponytail | **Niet overnemen** | Van ECC zijn de hookscripts niet gelezen; ponytail's hooks schrijven in je thuismap en activeren bij installatie |

Verplicht in pakket 2: per agent een korte allowlist, gepinde versies, review vóór installatie, ongebruikte plugins na twee weken verwijderen. **De tijdgeboxte scan naar categorieën die je niet noemde is niet uitgevoerd**; zeg het als je hem wilt.

## 7. Voorrangsregels bij botsingen

1. Goedgekeurde eisen, criteria en ontwerp.
2. `CLAUDE.md`, `CONSTRAINTS.md`, design system van het project.
3. Skills; bij botsing tussen skills de strengste regel (zoals in Sentinel).
4. **Ponytail geldt voor productiecode.** Tests worden niet onder de acceptatiecriteria geminimaliseerd.
5. Scope en eenvoud winnen van Impeccable; geen uitbreidende commando's (`overdrive`) tenzij een criterium erom vraagt.

## 8. Open punten
- Of de Impeccable-review slaagt (blokkeert alleen de UI-route).
- Welke Matt Pocock-skills moeten blijven werken tijdens de pilot (plugin staat al aan).
- Jouw Next.js-versie en welke .NET-plugins je gebruikt.
