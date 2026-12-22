# SL-1 – Takenlijst (spec voor de proef slice-build)

Status: **Ter goedkeuring** (de merge van de spec-PR is het akkoord van Carlo) · Versie: 0.2 · Datum: 2026-12-21 · Doel: dezelfde slice als S01 van de proef fase 5, nu met één spec in plaats van een backlog.
Bij de proef staat dit bestand als `docs/slices/SL-1.md` op main van `carlokop/test-slice` (basis: inhoud van `carlokop/test` 5865d1d); de spec-PR is het akkoord van Carlo.

## 1. Opdracht

Bouw pagina P-01 Takenlijst (`/`): taken toevoegen, afvinken en uitvinken, verwijderen, filteren en bewaren in `localStorage`, met alle foutpaden. Browser-only, geen server, geen database, geen API (ADR-0001..0003). Eén slice, vier werkpakketten.

Bronnen (goedgekeurd, staan op main, **niet kopiëren**; bij verschil gaat de bron voor):

| Wat | Waar |
|---|---|
| Eisen en AC's (volledige tekst) | `docs/analyse/use-cases.md` v0.5, `requirements.md` v0.5, `business-rules.md` v0.5 |
| Pagina en meldingen | `docs/analyse/pages.md` v0.7 (brief P-01), "Vaste meldingen" in `use-cases.md` |
| Ontwerp en UI-afspraken | `docs/architectuur/component-design.md` v0.4 |
| Contract (signaturen, gedrag, bouwregels, eigenaar per bestand) | `docs/architectuur/contracts/S01-bouwcontract.md` v0.5 |
| Opslagformaat | `docs/adr/0003-opslagformaat-localstorage.md`, ook ADR-0001 en ADR-0002 |
| Conventies en kwaliteitslat | `docs/architectuur/conventions.md`, `CONSTRAINTS.md`, `AGENTS.md` |

Grootte: ~1100 regels code en tests (grens van een slice: 2000). Geen breaking changes (bouwcontract, "breaking changes").

## 2. Acceptatiecriteria en testplan

Elke AC krijgt minstens één automatische test met het AC-id in de testnaam (`conventions.md`). Niveau: **lib** = unittest in `src/lib`, **opslag** = `loadTasks`/`saveTasks` met nep-`Storage`, **scherm** = `TaskApp` met Testing Library (herladen = unmount en opnieuw renderen op dezelfde `localStorage`).

| AC | Kern | Niveau | WP |
|---|---|---|---|
| AC-01.1 | toevoegen met spaties getrimd, onderaan, invoer leeg met focus | scherm | 4 |
| AC-01.2 | alleen spaties: geen taak, "Vul een taak in" | lib + scherm | 1, 4 |
| AC-01.3 | 200 tekens of 199 + emoji mag, 201 niet (grafemen) | lib + scherm | 1, 4 |
| AC-01.4 | na herladen staat de taak er nog | scherm | 4 |
| AC-01.5 | twee taken met dezelfde titel mogen | lib + scherm | 1, 4 |
| AC-01.6 | `<img onerror>` blijft letterlijke tekst | scherm | 4 |
| AC-01.7 | filter "Klaar": taak erbij maar niet zichtbaar, filter blijft | scherm | 4 |
| AC-01.8 | invoermelding weg zodra de gebruiker typt | scherm | 4 |
| AC-01.9 | Enter voegt toe | scherm | 4 |
| AC-01.10 | bewaren faalt: taak in beeld, bewaarmelding, niets bewaard na herladen | scherm | 4 |
| AC-01.11 | invoerveld heeft label "Nieuwe taak" | scherm | 4 |
| AC-01.12 | invoerfout gekoppeld aan het veld (`aria-describedby`, `role="alert"`) | scherm | 4 |
| AC-02.1 | afvinken: Done, zelfde plek | lib + scherm | 1, 4 |
| AC-02.2 | uitvinken: Open | lib + scherm | 1, 4 |
| AC-02.3 | afgevinkt blijft na herladen | scherm | 4 |
| AC-02.4 | filter "Open": afgevinkte taak verdwijnt, focus naar invoerveld | scherm | 4 |
| AC-02.5 | bewaren faalt bij afvinken: melding | scherm | 4 |
| AC-02.6 | afvinkvakje heeft de titel als naam | scherm | 4 |
| AC-03.1 | verwijderen zonder bevestiging, volgorde blijft | lib + scherm | 1, 4 |
| AC-03.2 | verwijderd blijft weg na herladen | scherm | 4 |
| AC-03.3 | bij twee gelijke titels verdwijnt er één | lib + scherm | 1, 4 |
| AC-03.4 | bewaren faalt bij verwijderen: melding | scherm | 4 |
| AC-03.5 | na verwijderen staat de focus in het invoerveld | scherm | 4 |
| AC-03.6 | laatste taak weg: "Nog geen taken" of "Geen open taken" | scherm | 4 |
| AC-03.7 | knopnaam "Verwijderen <titel>" | scherm | 4 |
| AC-04.1 | filter "Open" toont alleen open | lib + scherm | 1, 4 |
| AC-04.2 | filter "Klaar" toont alleen klaar | lib + scherm | 1, 4 |
| AC-04.3 | filter "Alle" toont alles | lib + scherm | 1, 4 |
| AC-04.4 | eerste bezoek: "Alle" aan | scherm | 4 |
| AC-04.5 | filter wordt niet bewaard | scherm | 4 |
| AC-04.6 | alleen open taken en "Klaar": "Geen taken die klaar zijn" | scherm | 4 |
| AC-04.7 | alleen klaar en "Open": "Geen open taken" | scherm | 4 |
| AC-04.8 | lege lijst bij elke filter: "Nog geen taken" | scherm | 4 |
| AC-05.1 | volgorde en status zoals toegevoegd | scherm | 4 |
| AC-05.2 | drie taken blijven na sluiten en openen | scherm | 4 |
| AC-05.3 | eerste bezoek: "Nog geen taken", geen toestemmingsvraag | scherm | 4 |
| AC-05.4 | opslag niet beschikbaar: direct de bewaarmelding | opslag + scherm | 2, 4 |
| AC-05.5 | geen lijst van taken: lege lijst en inleesmelding | opslag + scherm | 2, 4 |
| AC-05.6 | onleesbare gegevens: precies één kopie, geen tweede bij herladen | opslag | 2 |
| AC-05.7 | twee tabbladen: laatste schrijfactie wint | scherm | 4 |
| AC-05.8 | één ongeldige taak maakt alles onleesbaar | lib + opslag | 1, 2 |
| AC-05.9 | kopie mislukt: beide meldingen, origineel blijft | opslag + scherm | 2, 4 |
| AC-05.10 | eerdere kopie blijft naast de nieuwe | opslag | 2 |

Daarnaast per functie een unittest op de signaturen van het bouwcontract (`validateTitle`, `addTask`, `toggleTask`, `deleteTask`, `filterTasks`, `isTaskList`, `getStorage`, `loadTasks`, `saveTasks`), inclusief dat de functies hun invoer niet wijzigen en dat `loadTasks` nooit gooit. Een test voor `layout.tsx` (`lang="nl"`) en één erbij in `page.test.tsx`: `Home` toont het invoerveld "Nieuwe taak".

Een rode test mag rood zijn doordat een module uit het contract nog niet bestaat; de import-paden en exportnamen liggen vast in het bouwcontract.

## 3. Werkpakketten (in bouwvolgorde)

Eén lijn na elkaar; de bestanden zijn van het bouwcontract, "eigenaar per bestand".

| WP | Inhoud | Bestanden | UI |
|---|---|---|---|
| 1 | Regels: types, titelcontrole (grafemen), toevoegen, afvinken, verwijderen, filteren, `isTaskList` | `src/lib/tasks.ts` + test | nee |
| 2 | Opslag: `getStorage`, `loadTasks` (kopie, alle foutpaden), `saveTasks` | `src/lib/task-storage.ts` + test | nee |
| 3 | Opmaak en taal van de pagina: `lang="nl"`, Geist en `next/font/google` eruit, systeemlettertype, `<main>` van ca. 40rem, browserkleuren licht en donker | `src/app/layout.tsx`, `globals.css`, `layout.test.tsx`, `page.tsx` (zonder proefzin) | ja |
| 4 | Scherm: `TaskApp` met eigen CSS-module, `<Suspense>`-grens in `page.tsx`, één test erbij in `page.test.tsx` | `src/app/task-app.tsx`, `task-app.module.css`, `task-app.test.tsx`, `page.tsx`, `page.test.tsx` | ja |

`page.tsx` wordt door WP-3 en WP-4 gewijzigd. Omdat ze nu na elkaar lopen, is er geen conflict; WP-4 bouwt voort op de versie van WP-3.

## 4. UI

Pagina P-01 volgens de brief in `pages.md` en de "UI-afspraken" in `component-design.md`. Teksten letterlijk uit het bouwcontract. Er is geen design systeem en geen patroonbibliotheek (vraag 28, vraag 35): standaard-HTML-bedieningen, browserkleuren, geen inline styles, geen eigen kleuren.

Impeccable is verplicht voor WP-3 en WP-4, binnen die afspraken: het levert toegankelijke structuur, focusgedrag en leesbaarheid, geen nieuw visueel systeem (zie aanname A-1).

## 5. Poorten

Vaste gates (allowlist van het project): `lint`, `typecheck`, `suite` (`npm test`), `build`, `secret_scan` (gitleaks). `build` haalt na WP-3 geen lettertypen meer op bij Google. Verder de vloer en de regels van `CONSTRAINTS.md` (geen `@ts-ignore`, geen `eslint-disable`, geen overgeslagen tests, geen nieuwe afhankelijkheden, geen `dangerouslySetInnerHTML`, geen netwerkcode).

Handcontroles door Carlo bij oplevering, niet door de workflow (`CONSTRAINTS.md`): NFR-001 (vier browsers), NFR-002 (axe, toetsenbord, schermlezer), NFR-003 (Network-paneel), NFR-005 (500 taken, Chrome Performance), NFR-007 (alle teksten Nederlands).

## 6. Aannames

| Nr | Aanname | Gevolg als het niet klopt |
|---|---|---|
| A-1 | Impeccable bepaalt hier geen visuele richting: de afspraken uit het ontwerp (browserkleuren, één smalle kolom) gaan voor. | Bevestigd door Carlo op 2026-12-21. Anders ontwerpt Impeccable een eigen stijl en breekt dat ontwerppunt 35. |
| A-2 | De vier werkpakketten na elkaar bouwen is genoeg; parallel is niet nodig voor ~1100 regels. | Geen. |
| A-3 | De rode tests mogen op een ontbrekende module falen, zolang paden en namen uit het bouwcontract komen. | Trace vraagt een vraag aan Atlas bij een pad dat het contract niet vastlegt. |
| A-4 | De volgorde van de meldingen en de focusregels zijn zoals in `component-design.md` v0.4 (inleesmelding boven bewaarmelding; focus naar het invoerveld na verwijderen of verdwijnen door het filter). | Geen. |

## 7. Open vragen

Geen.

## 8. Bewust niet overgenomen (voor de vergelijking met de oude werkwijze)

Wat de oude proef pas bij de review vond en dus niet in het goedgekeurde plan stond, staat hier niet in de spec, zodat de proef meet wat de nieuwe werkwijze zelf vindt: onder meer het gat in ADR-0003 voor `id` groter dan 2^53 (Atlas, bij de securityreview van feature-PR #7) en de hersteltaken TEST-11 en TEST-12.
