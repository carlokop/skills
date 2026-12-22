# Design-route en stacks in de pilot (pakket 2)

**Versie 1.17.** Akkoord van Carlo op de vragen 1 t/m 11 (2026-12-10); vraag 12 tot en met 14 zijn beantwoord (2026-12-10); invulplek deels open (Next.js-versie, pas relevant voor F1-003). Wie wat getoetst heeft staat in [CONTROLE-PAKKET-2.md](CONTROLE-PAKKET-2.md), de stand van de bouw en de tests in [BOUWPLAN.md §Stand](BOUWPLAN.md#stand) (enige plek). Doorvoeren volgt pas na de voorwaarden in [VERVOLG-NA-AKKOORD.md](VERVOLG-NA-AKKOORD.md). Er is niets geactiveerd en geen bestaand agentbestand gewijzigd.
**Grondslag:** m08 (UI-route) en m02, m03 uit pakket 1; besluit 22a-c, 23, 37, 24a-b; ASM-208; FND-211, 226, 230; 01-bronanalyse §4 en §5; register `activiteiten` ACT-28.x.
**Algemeen en pilot (1.9):** de loop is niet aan asp-facturen of .NET gebonden; hij moet voor elk project werken. Dit document beschrijft de cross-stackflow en de stackskills voor de twee stacks waarvoor een skill bestaat (.NET en Next.js); het pilotproject staat hieronder gemarkeerd als pilot. **Beperking voor andere stacks:** voor andere talen (Python, Go, Java, PHP, ...) bestaat geen stack-skill; de task-planner zet dan `stack: overig`, de loop vraagt de controlecommando's uit `AGENTS.md` of `CLAUDE.md` van het project en de hoofdsessie meldt aan de gebruiker dat er geen stack-skill is. Wat de bouwer dan niet krijgt is stackspecifieke begeleiding, geen ander deel van de loop.
**Pilotproject (alleen de pilot):** `/home/carlo/Development/docker/asp-facturen` (één repo; Carlo, 2026-12-10). .NET 10 volgens het plan (solution in `api/`); `api/`, `app/`, `deploy/compose.*` en `scripts/dev/` bestaan op `slice_1` nog niet. **Correctie (0.8):** in 0.6 en 0.7 stond dat .NET 10 op de branch `task/110-solution-skelet` het skelet voor de pilot was. Dat klopt niet: die branch is een oud WEB-110-skelet ("DCD v7", `dotnet/` met `App.slnx`, `src/Api` en `src/Modules/...` met de modules Api, Audit, Billing, Home, gesplitst in `*.Contracts` en `Internal`; 15 commits die niet op `slice_1` zitten, merge-base b851031f) uit de oude architectuur, en niet het skelet van de goedgekeurde backlog (`Fv.Api`, `Fv.Modules` met `Public` en `Internal`). Het skelet wordt nieuw gebouwd op `slice_1` volgens het implementatieplan; de oude branch blijft ongemoeid. De .NET-versie voor de pilot blijft 10 (plan: .NET 10 solution in `api/`), maar de bron is het plan en de ADR's, niet die branch. De Next.js-applicatiefrontend bestaat nog niet en de versie is niet gekozen (`marketing/` is read-only en heeft next ^16.4.6). Geen dotnet- of Next.js-plugins gevonden in `.claude/`. Eerste pilottaak: F1-001 (WP-F1-1; .NET 10-solution met `Fv.Api`, `Fv.Modules`, `Fv.Infrastructure`, testprojecten en architectuurtest; geen endpoint, geen frontend). Daarna F1-002 en F1-003 (de enige UI-taak). `docs/archive/` wordt niet gelezen. Design system aanwezig en goedgekeurd volgens Carlo (niet door mij gecontroleerd). Carlo koos eerder een project met beide stacks (.NET-API plus Next.js; 00-samenvatting.md vraag 4).

## 1. Cross-stackflow: contract eerst, twee instanties

Doel: een feature die zowel de .NET-API als de Next.js-frontend raakt, zo bouwen dat de integratie niet pas aan het eind blijkt.

1. **Contract is de grens.** *(Voorstel P2-25, geldt voor de stappen 1 t/m 7 van deze flow; uitgewerkt uit m02 en de skill `architect-api-contracts`; niet getest.)* Atlas legt per slice het bouwcontract vast (OpenAPI met leesbare versie bij P2 en P3; `architect-api-contracts`). Dat contract is goedgekeurd vóór de taken ontstaan. Een taak wijzigt het contract nooit: dat is een planwijziging voor Carlo (GOV-38; risico-trigger 5 in `risk-triggers`).
2. **Eén stack per taak** (*feit uit m02: veld `stack`; de keuze voor één stack per taak is een voorstel*). De task-planner zet `stack: dotnet`, `stack: nextjs` of (zonder stack-skill) `stack: overig` in de brief; een taak die beide raakt, wordt in Loop 1 opgesplitst. De bouwer laadt de bijbehorende `stack-*`-skill. Dit volgt uit m02 (veld `stack`) en uit het feit dat de stackskills los zijn.
3. **Volgorde** (*voorstel*): eerst de backend-taak(en) die het contract implementeren (met contracttests tegen het OpenAPI-bestand), daarna de frontend-taken die de client tegen hetzelfde contract bouwen. Taken binnen een feature zijn sequentieel (ADR-002); ook een frontend-taak die alleen het contract nodig heeft, loopt dus pas na de taak ervoor. De volgorde komt uit de afhankelijkheden in het implementatieplan van Atlas, niet uit mijn voorstel.
4. **Twee instanties.** Carlo's antwoord bij de keuze van het project zegt dat "contract eerst, twee instanties, integratiecontrole" in de pilot zitten (00-samenvatting, vraag 4); wat "twee instanties" betekent is daar niet vastgelegd. *Voorstel (advies, besloten (U4): Carlo volgde het advies bij vraag 11, bijlage van GOEDKEURING-PAKKET-2, punt U4):* twee bouwer-aanroepen, één per stack, elk met zijn eigen stack-skill, na elkaar via dezelfde hoofdsessie; geen tweede sessie of tmux (ADR-001: eerst optie C). Het alternatief, backend- en frontend-taak echt gelijktijdig, past niet bij ADR-002 (taken sequentieel) en vraagt een tweede sessie; dat blijft een meetpunt voor na de pilot (09 §6).
5. **Integratiecontrole** (*besluit 15; de invulling is een voorstel*): de feature-test door Trace na de laatste taak (besluit 15, PRP-207) draait de keten: frontend tegen een draaiende backend (of een door het contract gegenereerde mock als de backend niet in de worktree draait). Wat draait en wat niet, meldt Trace per criterium; "niet getest" is FAIL (besluit 12c).
6. **Conformiteit** (*besluit 16; `design-drift` r.24-29 is feit, gelezen*): Atlas toetst op feature-niveau ook of de implementatie het contract volgt, via het design-drift-rapport van Sentinel (dat contract en code vergelijkt, `design-drift` r.24-29).
7. **Eén worktree per feature** (*voorstel; één repo volgens Carlo, 2026-12-10*). Beide stacks staan in dezelfde repo en dezelfde worktree. Poort en testdatabase per worktree is werk voor `worktree-lifecycle` (nog te bouwen).

*Niet getest en niet bekend:* hoe de frontend het contract gebruikt (gegenereerde client, handmatig); hoe de testdatabase per worktree wordt gestart. Het pilotproject is één repo (Carlo, 2026-12-10); bij twee repo's zou een feature twee worktrees en twee PR's hebben.

## 2. UI-route in de pilot (m08)

**Let op (0.8):** de eerste pilottaak F1-001 heeft geen UI. De UI-route wordt pas bij F1-003 (app met design system) beproefd, dus niet in run 1; de tekst hieronder over de UI-taak geldt voor dat latere moment.

Alleen bij `ui_impact` minor of major.

| Stap | ACT | In de pilot | Wie |
|---|---|---|---|
| Voorwaarde | m08 | een door Carlo goedgekeurd design system; zonder is de taak Blocked | Carlo |
| Ontwerpbrief | ACT-28.1 | de paginabrief van Socrates is de ontwerpbrief (besluit 22b); de skill `design-brief` is niet nodig | Socrates (AGT-02) |
| Ontwerp maken | ACT-28.2 | Carlo ontwerpt zelf binnen zijn design system (besluit 22a); geen ui-designer, geen Impeccable | Carlo |
| Ontwerp goedkeuren | ACT-28.3 | alleen bij `major`: Carlo keurt zijn eigen ontwerp apart goed op screenshots per viewport, geen code (besluit 23 en 37, GOV-39, ASM-208). Bij `minor` geen akkoord | Carlo |
| Bouwen | ACT-28.4 | Neo (of de variant uit de brief) met `stack-nextjs`, `frontend-ui-engineering`, `test-driven-development` | AGT-30 |
| UI-gates | ACT-28.5 | script: a11y, drie viewports, console, budget; werkmiddel `ui-gates` (nog te bouwen); de hoofdsessie draait het. **Besluit Carlo (2026-12-10): het script start de browser met `--isolated` en verbindt nooit met zijn eigen draaiende browser (`--autoConnect` verboden)** | AGT-08 |
| Design review | ACT-28.6 | Trace toetst het gebouwde scherm tegen de paginabrief en het design system (besluit 22c); `design-review` bestaat nog niet | AGT-31 |

**Afkeuring:** terug naar bouwen of ontwerp, hoogstens drie rondes, daarna GOV-37. Het design system wijzigt de loop nooit.

**Restrisico (FND-230, bewust aanvaard):** niemand toetst het ontwerp zelf onafhankelijk; Trace en de UI-gates toetsen alleen het gebouwde resultaat. Dat is de uitkomst van besluit 23 (tegen het advies in); het blijft hier zichtbaar.

**Wat Trace nodig heeft** (*voorstel*): de paginabrief en het design system als invoer; geen redenering van de bouwer. Dat zijn extra invoerbestanden in de opdracht van de hoofdsessie bij een UI-taak. Trace heeft geen UI-reviewvaardigheid in zijn definitie behalve trace.md r.24 (*feit*: "Toegankelijkheid en UI toets je tegen het designsysteem van het project"). Een design review van het gebouwde scherm tegen de paginabrief is dus een uitbreiding van zijn taak via de opdracht, niet iets dat zijn definitie beschrijft. Dat geldt voor de UI-taak F1-003 (run 3), niet voor run 1, en alleen als V7 (design system) vervuld is (09 §3).

**Impeccable (OPEN-206, 01 §4):**
- *Feit uit 01 §4 (pakket 1; in pakket 2 niet opnieuw gecontroleerd):* Impeccable is een afstammeling van Anthropic's `frontend-design` en vervangt die; nooit beide tegelijk.
- *Feit uit 01 §4 (idem):* gebruikt een gecompileerde Rust-binary die bij gebruik wordt gedownload, doet een update-check en heeft telemetrie (uit met `DO_NOT_TRACK`); de hooks draaien die binary bij elke edit (01 §4, pakket 1; niet opnieuw gecontroleerd in pakket 2).
- Carlo's besluit (Checkpoint 1, vraag 5): toestaan **na review**. Die review is niet gedaan en wordt niet in dit pakket gedaan.
- De skill staat al als gewone map in `~/.claude/skills/` (gezien met `ls -l`: geen symlink; inhoud niet gelezen). Ik heb hem niet geladen en niet gebruikt. **Open risico:** de skill reageert zelf op frontendwerk (zijn beschrijving noemt het ontwerpen of herontwerpen van een frontend), dus ook op de frontend-taak van de pilot. Zonder afdwinging kan een bouwer hem laden. **Besluit van Carlo (2026-12-10, vraag 7): geen weigerregel, het risico is aanvaard.** Impeccable mag dus in de pilot reageren op frontendwerk. Gevolg dat hij moet weten: de skill start volgens 01 §4 een binary die bij gebruik wordt gedownload en een update-check doet, met jouw rechten; dat is niet onderzocht.
- **Niet overnemen in de pilot.** Impeccable staat niet op de lijst skills die een taakbrief mag noemen en de loop laadt hem niet zelf; de ui-designer-rol is Carlo. Dat hij zelf kan reageren is aanvaard risico (vraag 7). Pas na een reviewrapport van de gepinde versie kan Carlo besluiten hem op te nemen.

**Later (niet in de pilot):** `design-brief`, `design-review`, AGT-26 ui-designer, AGT-27 design-reviewer: staan in het register als later; er is hier geen definitie voor gemaakt.

## 3. Stackskills

| Skill | Status | Wat er staat | Wat ontbreekt |
|---|---|---|---|
| stack-dotnet | concept, .NET 10 ingevuld op de versieregel | leesvolgorde van het project, testplatform lezen, API-regels (contract, DTO's, Problem Details, annulering), EF Core- en testregels, veiligheid | plaatshouders voor wat per .NET-versie verschilt (OpenAPI en validatie in minimal APIs); niet getest |
| stack-nextjs | concept, versieplaatshouders | leesvolgorde (versie, router, meegeleverde docs als data), server en client, tests, veiligheid, omgang met beheerde blokken van `next dev` in `AGENTS.md` | Next.js-versie (plaatshouders); niet getest |

Bronnen gelezen op 2026-12-10 met toestemming van Carlo (alleen lezen): `dotnet/skills` (MIT), `vercel/next.js` `skills/` (MIT) en de Next.js-documentatie; beoordeling, risico's en kandidaten voor het pilotproject in [BRONNEN-STACKSKILLS.md](BRONNEN-STACKSKILLS.md). De zeven Next.js-skills zijn niet overgenomen: het zijn optimalisatieprocedures die installatie vragen. Het pilotproject is asp-facturen (Carlo, 2026-12-10).

Voorwaarde om de plaatshouders in te vullen: de .NET-versie is nu bekend (10, uit het plan en de ADR's, niet uit de oude branch) en kan in een aparte opdracht worden ingevuld; de Next.js-versie is nog niet gekozen en blijft plaatshouder. Geen dotnet-plugins gevonden. Zonder dat zijn het geen volwaardige stackskills; de bouwers vallen terug op wat Neo en Trace nu al doen (de scripts van het project lezen).

### Besluiten over de bronbeoordeling (Carlo, 2026-12-10)
- Next.js-optimalisatieskills en de dotnet-test-skills: niet in de pilot; verder lezen van de dotnet-test-bronnen is niet nodig.
- `agentRules: false` in het Next.js-project: voorstel voor Carlo's projectbestand, niet uitgevoerd (er is nog geen Next.js-app); dan wijzigt `next dev` zijn `AGENTS.md` niet.
- **Voorstel aan Atlas** voor het conventiebestand van het project: per endpoint een `.http`-bestand, per service een interface, `TypedResults` in de endpoints. Het is een algemene regel voor .NET-projecten en gaat in Atlas' eigen document; zijn agentbestand verandert niet. Ik heb niets aan Atlas voorgelegd of doorgevoerd.
- UI-gates en de design review van F1-003: `browser-testing-with-devtools` start de browser met `--isolated`; verbinden met Carlo's eigen browser (`--autoConnect`) is verboden. Niet getest, en een regel in de instellingen die dat afdwingt is niet onderzocht; het staat in de opdracht en in weigertest (r) in 09 §4.2.
- Het pilotplan leest `docs/archive/` van het pilotproject niet (de `AGENTS.md` van dat project verbiedt het).

## 4. Wat dit pakket hier niet doet
- Geen design system gemaakt of beoordeeld.
- Geen UI-taak uitgewerkt; geen screenshotproces gebouwd; geen `ui-gates`.
- Geen keuze voor een testframework of generator voor de client.
