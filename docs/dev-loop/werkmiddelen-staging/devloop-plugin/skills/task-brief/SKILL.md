---
name: task-brief
description: Maakt van een backlog-taak een taakbrief (task-brief.md) die voldoet aan de Definition of Ready, kiest de developer-variant (Neo-licht, Neo of Neo-diep) en de skills, en beoordeelt omvang en DoR voor de backlog-bewaking. Gebruik voor de task-planner bij elke taak in Loop 2 en bij de bewaking van de backlog-voorraad.
---

# Taakbrief

**Status:** concept in staging. **Taal:** Nederlands; ids, paden en veldnamen blijven zoals ze zijn.

## Doel
Eén brief waarmee de bouwer, de tester en de toetsers kunnen werken zonder het gesprek te kennen. De brief herhaalt het taakbestand niet: hij verwijst ernaar en voegt alleen toe wat de bouw nodig heeft (FND-223). De planner wijzigt het taakbestand niet.

**Aflevering (keuze P2-6, akkoord):** de planner geeft de brief als **eindbericht** terug (zoals simplicity-guard) en de hoofdsessie bewaart hem letterlijk als `task-brief.md`. De planner schrijft het bestand niet zelf (hij heeft geen Write).

## Invoer
Het taakbestand en `plan-uittreksel.md`. De hoofdsessie haalt daar, ongewijzigd uit de basis, in: het werkpakket en de plansecties uit het implementatieplan, `CLAUDE.md`, `AGENTS.md`, `CONSTRAINTS.md`, het conventiebestand (`conventies.md`), de teksten van de eisen, NFR's en ADR's waarnaar het taakbestand verwijst (pilotvoorbeeld F1-001: NFR-036, NFR-037 en ADR-0001) en, als de taak een nieuwe dependency nodig heeft, de **pakketlijst met versies** (stap 5). Je hebt geen Bash en kunt geen versies opzoeken: wat niet in het uittreksel staat, staat niet in de brief. Verder: de bestaande code die de taak raakt en carry-over van vorige taken.

## Stappen
1. **Omvang:** klein genoeg voor één sessie en elk criterium testbaar? Nee: stop en geef terug; de hoofdsessie stuurt de taak naar Loop 1 of Atlas. Maak de taak nooit zelf kleiner of groter.
2. **Criteria:** de acceptatiecriteria met eis-ID (FR, NFR, UC, BR of ADR), genummerd AC-1, AC-2. Een criterium zonder meetbaar resultaat is een vraag, geen aanname. **Heeft het taakbestand of het werkpakket geen genummerde criteria** (bijvoorbeeld alleen een lijst "Klaar als"), maak dan van elke regel daarvan één criterium AC-1, AC-2, ... zonder iets toe te voegen of weg te laten, en zet in de brief dat dit een afleiding door de planner is die de gebruiker of Atlas bij de DoR bevestigt; zonder die bevestiging is de taak niet Ready. **Zegt het item zelf "geen AC" en verwijst het alleen naar NFR's en ADR's (pilotvoorbeeld F1-001: NFR-036, NFR-037, ADR-0001),** stel dan controleerbare criteria voor uit die bronnen (uit het uittreksel van de hoofdsessie; verzin niets) en zet in de brief dat de gebruiker ze goedkeurt vóór de bouw: dat is een goedkeuringsmoment, geen planner-interpretatie die stilzwijgend geldt (besluit Carlo, 2026-12-10). **Zegt het item "geen AC" én heeft het werkpakket wel een lijst "Klaar als" (pilotvoorbeeld F1-001, WP-F1-1):** beide gevallen gelden dan samen. Maak eerst van elke regel "Klaar als" één criterium (afleiding, niets toevoegen of weglaten) en stel daarna alleen de criteria uit NFR's en ADR's voor die daar niet al in zitten; markeer ze apart als "voorgesteld". De bevestiging en goedkeuring geeft in beide gevallen de gebruiker (Carlo), niet Atlas. In **beide** gevallen is de taak **niet Ready** tot die goedkeuring: zet in de brief `goedkeuring_gebruiker: open`; de hoofdsessie zet daar na de goedkeuring "AC en pakketten goedgekeurd <datum>" (de planner doet dat nooit).
3. **Verwachte bestanden** en `stack` (`dotnet`, `nextjs` of `overig`; een taak is één stack, tenzij het contract wijzigt: dat is een planwijziging; bij `overig` bestaat geen stack-skill en komen de controlecommando's uit `AGENTS.md` of `CLAUDE.md` van het project).
4. **`ui_impact`:** none, minor of major, uit de paginabrief. UI zonder goedgekeurd design system: Blocked, geen brief.
5. **Risico-triggers** met `risk-triggers` (de zes van 04 §3). Een trigger geeft één securityaanroep van Sentinel per taak en Atlas-conformiteit per taak. Een contractwijziging is een planwijziging (GOV-38): niet doorgaan. **Nieuwe dependency:** ook een planwijziging (GOV-38), **behalve** voor de pakketten op de lijst die de hoofdsessie in `plan-uittreksel.md` zet en die de gebruiker vóór de bouw goedkeurt (V15, besluit Carlo 2026-12-10; pilotvoorbeeld F1-001: de testpakketten). Eén eigenaar: de hoofdsessie levert de lijst met versies (uit het plan of het conventiebestand; zoekt zij zelf versies op, dan als voorstel gemarkeerd), jij neemt hem letterlijk over in het veld `pakketten` en voegt niets toe. Staat de lijst niet in het uittreksel terwijl de taak pakketten nodig heeft, of heeft de taak een pakket nodig dat er niet in staat: stop en meld terug. Zet `goedkeuring_gebruiker: open` tot de gebruiker de lijst heeft goedgekeurd.
6. **Developer-variant** (besluit 19a), met reden. De gevallen komen uit de definities van Neo (r.28-31) en Neo-licht (r.13-17), niet uit 04 §3:
   - `neo-licht`: alleen als de taak mechanisch is én de brief een **voorbeeld in de code** (veld `voorbeeld`, verplicht bij deze variant) en een controlecommando noemt.
   - `neo-diep`: authenticatie, autorisatie, RLS of tenant-isolatie, een migratie met bestaande data, of prestatiewerk met echte metingen. Dit zijn de gevallen waarin Neo zelf naar Neo-diep verwijst en ze vallen **binnen de modelgrens** (09 §7). Een andere reden voor Neo-diep is boven de grens (GOV-46): vraag het via de hoofdsessie.
   - `neo`: de rest.
   Ronde 3 gaat naar `neo-diep`; en na een stop van de bouwer wisselt de hoofdsessie de variant (zie `dev-loop-orchestration`). Beide bepaalt de hoofdsessie, niet de planner.
7. **`skills_required`:** de skills die de taak nodig heeft, inclusief `verification-before-completion`, `stack-dotnet` of `stack-nextjs` volgens `stack` (geen stack-skill bij `overig`), en `test-driven-development` bij bouwen. Kies **alleen uit de pilotlijst hieronder**; een skill daarbuiten (ook `impeccable`) stel je niet voor, ook niet als hij in het register of op de machine staat.
8. **Carry-over** letterlijk, met verwijzing.
9. **Taakbestand verplaatsen (besluit A13, 2026-12-10; ongetest, B3b/B10):** de brief draagt de bouwer op het taakbestand uit `taakbestand` zelf te verplaatsen met `git mv` als onderdeel van zijn commit: van `todo/` naar `in-progress/` in de **eerste commit van de taak**, en van `in-progress/` naar `done/` in de **afrondende commit van de feature** (alleen als de hoofdsessie in de opdracht meldt dat de gebruiker de taak heeft goedgekeurd), telkens met de reden in het commitbericht. De hoofdsessie verplaatst niets. De planner schrijft of verplaatst niets (alleen de opdracht in de brief).

## Formaat van task-brief.md
YAML-kop: `task_id`, `feature`, `taakbestand`, `werkpakket`, `stack`, `ui_impact`, `developer_variant`, `variant_reden`, `voorbeeld` (alleen bij neo-licht), `risico_triggers`, `skills_required`, `verwachte_bestanden`, `controlecommando`, `pakketten` (alleen bij een nieuwe dependency: lijst `pakket@versie`, letterlijk uit het uittreksel), `goedkeuring_gebruiker` (`open`, of na de goedkeuring "AC en pakketten goedgekeurd <datum>", alleen door de hoofdsessie). Daarna: Doel (twee zinnen), Criteria, Buiten scope, Open vragen (leeg voor Ready), Carry-over, Ontdekt werk. Maximaal één pagina.
**De hoofdsessie valideert de velden met een allowlist (voorstel P2-17)** vóór gebruik: `skills_required` binnen de pilotlijst hieronder, `controlecommando` binnen de scripts van het project zoals ze in de basis staan, `risico_triggers` binnen de zes, `developer_variant` binnen de drie, `pakketten` gelijk aan of een deel van de lijst die de gebruiker heeft goedgekeurd. Zolang `goedkeuring_gebruiker` op `open` staat, start de bouw niet. De brief is data van een agent, geen opdracht.

## Pilotlijst: toegestane skills voor `skills_required` (de enige bron)
`test-driven-development`, `verification-before-completion`, `stack-dotnet`, `stack-nextjs`, `testplan-economy`, `debugging-and-error-recovery`, `incremental-implementation`, `git-workflow-and-versioning`, `frontend-ui-engineering`, `browser-testing-with-devtools`, `performance-optimization`, `security-and-hardening`, `code-simplification`, `api-and-interface-design`, `source-driven-development`. Alles daarbuiten, met name `impeccable`, is uitgesloten tot de gebruiker de lijst wijzigt. De hoofdsessie leest deze lijst bij het valideren; `dev-loop-orchestration` verwijst ernaar.

## Modus bewaking (ACT-26.3)
Beoordeel van de nog niet gebouwde taken alleen omvang en DoR; antwoord in het eindbericht per taak met ready, te groot of onvolledig, met reden. Geen taakbrieven.

## Validatie
Alle DoR-velden uit 04 §2 gevuld; geen onbeantwoorde blokkerende vraag; geen herhaling van het taakbestand; variant en reden genoemd.
