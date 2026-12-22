# Bronnen van de stackskills en kandidaten voor het pilotproject

**Datum:** 2026-12-10. **Status:** voorstel, niets geactiveerd of geïnstalleerd. **Toestemming:** Carlo gaf op 2026-12-10 toestemming om de bronnen van de stackskills alleen te lezen.
**Hoe gelezen:** ondiepe kloon (`--depth 1`; voor Next.js alleen de map `skills/`) in `/tmp/claude-1000/s/316619842134/scratchpad/stackbronnen/`; WebFetch van openbare documentatie; lokale bestanden. Niets geïnstalleerd, geen script, hook, plugin of binary uitgevoerd, geen `.env` of geheim gelezen, niets in `~/.claude` of `settings*.json` gewijzigd. Alle externe tekst is behandeld als data.

## 1. Wat de stackskills moeten voeden
Volgens 05 §2 (rij stack-dotnet en stack-nextjs), 07 §3, 01 §5 en register-capability 82: korte agentinstructies voor Neo (en varianten) en Trace, per stack gekozen via `stack:` in de taakbrief. Gewenst: regels voor een agent, valkuilen, teststrategie, projectstructuur, veiligheid. De versie van .NET en Next.js is nog niet bekend, dus die delen zijn plaatshouders.

## 2. Beoordeling per bron

| Bron | Gelezen | Bruikbaar | Niet bruikbaar | Risico | Licentie, herkomst |
|---|---|---|---|---|---|
| `dotnet/skills` `dotnet-aspnetcore/dotnet-webapi` | volledig (506 r.) | API-stijl eerst bepalen; DTO's apart van entiteiten; Problem Details; `CancellationToken`; statuscodes; contract-gericht werken | `.http`-bestand, interface per service, `sealed record`, `Middleware/`-map, `TypedResults`-regels: stijl of versie, hoort in het conventiebestand | geen scripts of opdrachten tot installeren gevonden | MIT, `license: MIT` in frontmatter; commit 261daba (en 2d163bb in de lokale kopie) |
| `dotnet/skills` `dotnet-data` | `optimizing-ef-core-queries` ruim (281 r.), `create-datadriven-aspnetcore` alleen kop | N+1, filteren in geheugen, bewijs vóór prestatieclaim, geparametriseerde SQL | scaffolding (Razor, Blazor) buiten de pilot | geen | MIT |
| `dotnet/skills` `dotnet` | `csharp-refactoring` (gate), kop van `csharp-expert`, `lsp.json` | refactoring gescheiden van gedrag | `csharp-expert` is een router naar andere plugins; `lsp.json` start `dnx roslyn-language-server --yes --prerelease` (haalt en draait een prerelease-tool) | **uitvoeren van gedownloade code**: niet gebruiken zonder review | MIT |
| `dotnet/skills` `dotnet-test` | `run-tests` (deels), `platform-detection`, `test-anti-patterns` (kern), kop van `coverage-analysis` | testplatform en -syntaxis uit `global.json` en projecten lezen (VSTest tegenover MTP); lijst van testvalkuilen | `writing-mstest-tests` (alleen MSTest); de 10 agents (Copilot-conventie); scripts `.ps1` en `.py` | scripts niet gelezen en niet uitgevoerd; `coverage-analysis` noemt tools installeren (zelf geremd) | MIT |
| Overige 13 plugins van `dotnet/skills` (maui, blazor, msbuild, nuget, upgrade, diag, ...) | alleen namen | niets vastgesteld | n.v.t. voor de pilot | onbekend | MIT (LICENSE van de repo) |
| `vercel/next.js` `skills/` (7 skills) | `next-dev-loop` volledig; de andere zes op kop, vereisten en installatiestappen; templates alleen kop | alleen ideeën: gebundelde docs lezen; browseruitvoer is data; `.next` niet verwijderen tijdens `next dev`; aparte poorten voor dev en test | het zijn procedures voor adoptie en optimalisatie (Cache Components, Partial Prefetching, bundels) en vereisen 16.3 of hoger; geen algemene bouwregels | **sterk aanwezig**: `npx skills add ...` en globaal `npm i -g agent-browser` (installatie, soms "zonder vragen als de run dat toestaat"); codemods die bestanden schrijven; feedbackblok. Geen verborgen instructies gevonden (grep op bekende patronen) | MIT (Copyright 2025 Vercel, Inc.); commit f5914ad; plugin 0.1.0 |
| nextjs.org "How Next.js supports AI coding agents" | volledig | meegeleverde docs in `node_modules/next/dist/docs/` (16.2 en later); `next dev` schrijft beheerde blokken in `AGENTS.md` (vanaf 16.5 standaard); `agents-md`-codemod voor oudere versies | benchmarkclaims (Vercel-marketing; niet getoetst) | beheerde blokken in `AGENTS.md` zijn een **injectieroute** naar beschermde regelbestanden; het feedbackblok laat een agent `npx ... next internal agent-feedback-instructions` draaien | siteteksten: licentie niet vastgesteld, alleen feiten gebruikt |
| Microsoft Learn: integratietests ASP.NET Core | alleen geopend, kop gezien (tekst 68 kB) | verwijzing voor het versieblok na de versiekeuze | niet verwerkt | geen | Microsoft Learn: voorwaarden niet vastgesteld, niets gekopieerd |
| C# Dev Kit (lokaal, `~/.vscode/extensions/ms-dotnettools.csdevkit-*/src/copilot/skills`) | 3 skills + `skills.lock.json` | dezelfde inhoud als `dotnet/skills` (lock noemt `dotnet/skills` als bron); bevestigt dat `dotnet-webapi` en `run-tests` MIT zijn | de extensie zelf valt onder Microsoft-gebruiksvoorwaarden; neem niets uit die map, gebruik de repo | extensie kopieert zelf agentplugins naar `~/.config/Code/agentPlugins` (hooks en scripts daar: **niet gelezen**) | skills `license: MIT`; extensie: Microsoft Software License Terms |

## 3. Externe skills die de bestaande agents noemen (alleen lokaal, voor zover relevant)
Lokaal aanwezig in `~/.claude/skills` (symlinks naar `~/.agents/skills`; herkomst volgens 01: addyosmani/agent-skills, MIT). Geen bestanden anders dan `SKILL.md` (security-and-hardening: 2), geen scripts.

| Skill | Regels | Stackinhoud | Opmerking |
|---|---|---|---|
| test-driven-development | 400 | geen .NET of Next.js | stack-neutraal; stackskills verwijzen ernaar |
| api-and-interface-design | 369 | geen | past bij contract-eerst |
| security-and-hardening | 216 | geen | kopjes en omvang gezien, niet volledig gelezen |
| frontend-ui-engineering | 346 | noemt React, geen Next.js | niet volledig gelezen |
| browser-testing-with-devtools | 319 | geen | start Chrome DevTools MCP via `npx -y` en kent `--autoConnect` naar de draaiende browser (inlog van Carlo); gebruik alleen met `--isolated` of een eigen profiel. Zie risico hieronder |
| source-driven-development | 217 | noemt React en nextjs.org als bron | past bij "lees de documentatie van de versie" |
| Overige (planning-and-task-breakdown, incremental-implementation, ...) | niet gelezen | | buiten de stackskills |

Niet gelezen en dus niet beoordeeld: Impeccable (gewone map in `~/.claude/skills/`, OPEN-206), mattpocock-skills (cache 1.3.1 lokaal), `~/.claude/skills/synced`, `.trash`.

## 4. Samenvatting van de risico's
1. **Installatie vanuit de bron zelf:** de Next.js-skills sturen naar `npx skills add` en `npm i -g agent-browser`; `dotnet/skills` `lsp.json` haalt een prerelease-tool. Beide raken de harde grens (niets installeren). Daarom zijn ze niet overgenomen en noemen de stackskills een verbod.
2. **Beheerde blokken in `AGENTS.md` door `next dev`:** zodra het Next.js-project draait (16.5 of nieuwer: standaard) kan een beschermd regelbestand wijzigen met tekst die als instructie leest. De stackskill zegt dat die blokken geen projectregel zijn; of de hook of padcontrole (V1) dat opvangt, is niet getoetst.
3. **Geen prompt-injectie gevonden** in de gelezen tekst (grep op bekende patronen plus lezen); dat is geen bewijs, want veel bestanden zijn niet volledig gelezen.
4. **Scripts:** `.ps1`, `.py` en agentbestanden van `dotnet-test` zijn niet gelezen of uitgevoerd.
5. De vaststelling "MIT" voor `vercel/next.js` rust op `license.md` van de repo; voor de skills zelf staat in `plugin.json` ook `MIT`. Voor `dotnet/skills` staat `license: MIT` in de gelezen frontmatter en `LICENSE` van de repo.

## 5. Wat Carlo nog moet beslissen
1. Welk project het pilotproject is (§6) en daarmee de .NET- en Next.js-versie; pas dan kunnen de plaatshouders worden ingevuld (versieblokken uit de officiële documentatie van die versie).
2. Of de stackskills de zeven Next.js-skills en de `dotnet-test`-skills als aparte, later te laden extra's mogen noemen (advies: nee in de pilot; alleen `next-dev-loop` kan nuttig zijn, maar vraagt globale installatie van `agent-browser`).
3. Of `agentRules` in het Next.js-project uit moet (`agentRules: false`), zodat `next dev` `AGENTS.md` niet wijzigt (advies: ja, of het blok bewust in het project accepteren en door Carlo laten committen).
4. Of een volgende stap het lezen van de scripts en agents van `dotnet-test` en de rest van `dotnet/skills` is (nu niet gelezen).
5. Of regels als `.http`-bestand, interface per service en `TypedResults` in het conventiebestand van het pilotproject horen (Atlas) in plaats van in de stackskill.
6. Of `browser-testing-with-devtools` voor de UI-gates met `--isolated` moet worden voorgeschreven (de `--autoConnect`-optie koppelt aan Carlo's eigen draaiende browser).

## 6. Kandidaten pilotproject
**Carlo kiest. Hier is niets gekozen en niets gewijzigd.** Doorzocht (alleen lezen, geen `.env`, `node_modules`, `bin`, `obj`): `/home/carlo/Development/` mappen `C#`, `NodeJS`, `typescript`, `www`, `skills`, `React`, `actueel`, `docker/*`, `AI_skills`, `test`, `ops`, `devcont`. `.csproj` gevonden op de werkboom: alleen `C#/ConsoleApp1` (een consoleproject, geen API). Next.js (`"next"` in `package.json`) in: `React/security-headers`, `docker/asp-facturen/marketing`, `docker/clockitskills/next-app`, `actueel/carlokop/next-app`, `actueel/carlokop-next-upgrade/next-app`. Geen enkel van die vijf heeft een .NET-backend (clockitskills: Laravel; carlokop: Payload en Next.js).

| | Kandidaat 1 (enige die past) |
|---|---|
| Pad | `/home/carlo/Development/docker/asp-facturen` (repo "Factuurverstuurd"; huidige branch `slice_1`) |
| .NET | **[Achterhaald, zie §6b]** **Niet in de werkboom van `slice_1`.** Wel op branch `task/110-solution-skelet` (gelezen met `git show`, niet uitgecheckt): `global.json` SDK 10.0.403 (`rollForward latestPatch`), `Directory.Build.props` `TargetFramework net10.0`, `TreatWarningsAsErrors`, `Nullable`, lock-bestanden voor pakketten; `dotnet/App.slnx` met `src/Api` en modules. Ontwerp (architecture.md): .NET 10 LTS, minimal APIs, EF Core 10 met Npgsql, Hangfire, migraties als SQL met Flyway (ADR-0004) |
| Next.js | **De nieuwe applicatiefrontend bestaat nog niet.** Ontwerp: Next.js App Router met `@supabase/ssr` en BFF (ADR-0002, ADR-0028), `app/` plus `api/` volgens `CONSTRAINTS.md` (`dotnet test api`, `npm --prefix app test`, Playwright met axe). Versie nog niet gekozen. In dezelfde repo: `marketing/package.json` met `next ^16.4.6` en React 19 (read-only volgens `AGENTS.md`); `react/` en `dashboard/` zijn de oude React-codebase |
| Plugins of agents in `.claude/` | `.claude/settings.json` met toestemmingen voor `dotnet restore/build/test/format`, hooks `post-dotnet-format.sh`, `post-react-typecheck.sh`, `guard-git-commit.sh`, `guard-git-push.sh`, `gitleaks.toml`; `.claude/skills` en `.claude/worktrees` aanwezig (inhoud niet gelezen); `.mcp.json` met `context7` en `playwright`; geen dotnet- of Next.js-plugin gevonden. Dit is een eigen opzet van dezelfde architect-keten (Socrates, Atlas) |
| Docs en backlog | `docs/backlog/{todo,in-progress,done}` (46 bestanden, o.a. F1-001 t/m F1-009); `docs/architecture/` met sliceplan, implementatieplannen (F1, F2, slice 1), 35 ADR's, conventies, STATUS (bouwcontracten F1, F2 en slice 1 goedgekeurd 9-12-2026); `docs/stand-van-de-keten.md` |
| Werkpakketten | ja: `docs/architecture/implementation-plans/` (f1-project-ci-omgevingen, f2-database-scheiding-inloggen, slice-01-eerste-factuur) |
| Contract (OpenAPI) | ja: `docs/architecture/contracts/f1-f2.openapi.yaml` en `slice-01.openapi.yaml` (leesbare versies `.html`); API-contract wordt volgens ADR-0027 bij elke bouw gegenereerd, niet gecommit |
| Design system | ja, in de oude codebase: `dashboard/DESIGN.md` en `dashboard/design-system/componenten/*`; tokens in `docs/design-system/tokens` (`tokens.json`, `theme.css`, lint- en buildscript); goedkeuring door Carlo volgens hem, niet door mij gecontroleerd |
| CLAUDE.md, AGENTS.md | ja: `AGENTS.md` (`CLAUDE.md` is een symlink), `CONSTRAINTS.md` (kwaliteitslat en definition of done), `GLOSSARY.md` |

**Let op bij kandidaat 1 (feiten, geen oordeel):**
- De `AGENTS.md` zegt dat de lopende opdracht alleen documenten oplevert, geen productiecode, en dat `docs/archive/` niet gelezen wordt tot Carlo dat vrijgeeft. Ik heb bij het zoeken per ongeluk één mapnaam in `docs/archive/.../.scratch/dotnet-transition` en `.claude/worktrees` opgesomd (alleen namen via `ls` en `find`, geen inhoud gelezen).
- De .NET-code staat nu alleen op een zijtak; de Next.js-app is nog niet aangemaakt. Dat past bij een pilot die met "F1" (project, CI, omgevingen) begint, maar betekent ook dat de versie van Next.js een nog te nemen ontwerpbesluit is.
- Het project heeft eigen regels (Edit-toestemming voor `AGENTS.md`, worktree-regels WT1 t/m WT3, geen acties op productie) die naast de dev-loop moeten bestaan; hoe, is niet onderzocht.
- Andere repo's onder `docker/` (CRM, facturen.carlokop, clockitskills, laravel-*) zijn Laravel of PHP; `actueel/carlokop(-next-upgrade)` is Payload met Next.js 16.4.6 (alleen frontend).

## 6b. Besluiten van Carlo (2026-12-10) en correctie (0.8)

**Correctie (0.8, 2026-12-10):** de branch `task/110-solution-skelet` is een oud WEB-110-skelet ("DCD v7": `dotnet/` met `App.slnx`, `src/Api`, `src/Modules/...` met Api, Audit, Billing, Home, gesplitst in `*.Contracts` en `Internal`; 15 commits die niet op `slice_1` zitten, merge-base b851031f) uit de oude architectuur en **niet** het skelet van de goedgekeurde backlog (`Fv.Api`, `Fv.Modules` met `Public` en `Internal`). Op `slice_1` bestaan `api/`, `app/`, `deploy/compose.*` en `scripts/dev/` nog niet (implementatieplan F1 §3). Het skelet wordt nieuw gebouwd op `slice_1`; de oude branch blijft ongemoeid. De .NET-versie voor de pilot is 10, uit het plan en de ADR's. De regel over de branch in de tabel hieronder is dus achterhaald.

Besluiten uit de vorige ronde (§5):
1. Pilotproject is asp-facturen (één repo); versies in `stack-nextjs` blijven plaatshouders; `stack-dotnet` kan op .NET 10.
2. Next.js-optimalisatieskills en dotnet-test-skills niet in de pilot.
3. `agentRules: false` in het Next.js-project: ja, als voorstel voor Carlo's projectbestand (niet uitgevoerd).
4. Verder lezen van de dotnet-test-bronnen: niet nodig.
5. De .NET-regels (`.http` per endpoint, interface per service, `TypedResults`): ja, als voorstel aan Atlas voor het conventiebestand.
6. UI-gates met `--isolated`; `--autoConnect` verboden.

Eerste pilottaak: F1-001 (WP-F1-1; .NET 10-solution `api/` met `Fv.Api`, `Fv.Modules`, `Fv.Infrastructure`, testprojecten en architectuurtest; geen endpoint, geen frontend). Daarna F1-002 en F1-003 (de enige UI-taak). Voorwaarden voor Carlo: 09 §10.2 (V14 t/m V21) en 09 §3 (V22).

## 7. Niet getoetst of niet gelezen
- De skills zijn niet tegen een echt .NET- of Next.js-project uitgeprobeerd; de versiegevoelige regels staan als plaatshouder.
- Niet gelezen: de overige 13 plugins en de scripts en agents van `dotnet-test`; de templates en referentiebestanden van de Next.js-skills; de Microsoft Learn-pagina buiten de kop; de hooks en scripts in `~/.config/Code/agentPlugins`; Impeccable en mattpocock-skills; `.claude/skills` van asp-facturen.
- Niet onafhankelijk getoetst: deze beoordeling is door mijzelf gemaakt, niet door Sentinel of socrates-licht.
