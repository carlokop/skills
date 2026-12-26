# PRC-02 – Spec per slice (tot CHG-087: backlog vullen per slice)
Status: procesniveau Goedgekeurd (2026-11-25, Carlo, B-43); stappen Goedgekeurd (2026-11-25, Carlo, B-44, B-45; model 1.0.11; gewijzigd met CHG-056, B-47; B-48; CHG-081, B-58; CHG-082, B-59); Loop 1 zoals doorgevoerd met CHG-087 (B-62 = dev-loop B-218 vraag 129 en 134); CHG-087 Goedgekeurd (2026-12-22, Carlo); CHG-088 Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf · Versie: 1.0.22

**Legenda.**
- **Codes:** PRC = proces · ACT = stap · G = beslispunt · GOV = akkoordmoment van Carlo · GS = grill-moment · ROL / AGT = rol / agent · ASM = aanname · OPEN = open vraag · FND = bevinding · B = besluit van Carlo. Codes met "dev-loop" staan in `docs/dev-loop/organisatie/register.yaml`.
- **Profielen:** P1 / P2 / P3 = architectuurprofiel (CMS / component-app / maatwerk). UC2 = dit proces.
- **Plan-werkmap:** `<root>/.worktrees/plan-<slice>` op een eigen planbranch; `<root>` is de hoofdworktree van de klantrepo.
- **Basisbranch:** de standaardbranch van origin in de klantrepo, bijvoorbeeld `master` (CHG-088).
- **Rol (Jira):** een vaste statusstap van de loop: To Do, In Progress, In Review, Klaar voor merge of Done. **Niet koppelbaar:** de status in Jira die bij een rol hoort, is niet zeker.
- **Korte namen:** de korte naam staat de eerste keer bij de code. Stappen dragen hun naam als korte naam.

## Doel en uitkomst
Voor de volgende slice van het plan het program design maken (ontwerp per slice waar nodig, het implementatieplan met werkpakketten en aanpak), het API-contract, het testplan deel A en de slice-spec `docs/slices/<slice-id>.md`. Die gaan met alle andere documenten van de doorloop via één spec-PR naar de basisbranch (B-62 – Loop 1 zoals doorgevoerd). Is het een nieuwe wens buiten het plan, dan eerst de begintak: eisen, ontwerp en sliceplan bijwerken, met epic en slice-taken in Jira (B-36 – begintak voor een nieuwe wens). Herhaalbaar.

## Trigger, start- en eindconditie
- **Triggers:**
  - een verzoek van ROL-01 (project owner); dat kan ook vooraf, voor een genoemde volgende slice. Zonder zo'n verzoek begint na een merge geen nieuwe doorloop (CHG-088);
  - het einde van PRC-01 voor slice 1, in dezelfde plan-werkmap `plan-SL-1` (ASM-95).
  - Het signaal van de backlog-manager vervalt (dev-loop B-213 vraag 80). De melding bij openen noemt een epic waarvan alle slice-taken zijn opgepakt (ACT-07.4).
- **Start:** GOV-17 (akkoord voorlopig sliceplan) is goedgekeurd (in de begintak van een wens volgt hij), er loopt geen andere doorloop (G-02.8, ASM-33 – hoogstens één doorloop per project) en de voorwaarden voor de plan-werkmap gelden (ACT-02.66).
- **Einde:** ROL-01 heeft de spec-PR gemerged (GOV-18 – spec-PR mergen); spec en documenten van de doorloop staan op de basisbranch; uitbreidingslijst en stand zijn bijgewerkt (ACT-02.17) en de plan-werkmap en planbranch zijn opgeruimd (ACT-02.67). Of "niets" bij GOV-07. Daarna bouwt de dev-loop de slice (PRC-39), buiten de scope (B-29).

## Eigenaar, rollen en systemen
- **Eigenaar:** ROL-02 (regie), uitgevoerd door AGT-08 (hoofdsessie).
- **Lanes:**
  - ROL-01 (Carlo, ook ontwerper);
  - AGT-08;
  - AGT-02 (agent Socrates), alleen in de begintak;
  - AGT-03 (agent Atlas);
  - AGT-31 (Trace), alleen ACT-02.63;
  - AGT-32 (backlog-manager), alleen ACT-02.60 en het nagaan van het Jira-project binnen ACT-02.59 (Inspect);
  - ROL-09 met AGT-09 en AGT-10, binnen PRC-03.
- **Systemen:** Claude Code; de klantrepo met de plan-werkmap op een planbranch (`worktree-lifecycle`); `<root>/.devloop/` met de stand en de uitbreidingslijst, buiten git; het contextverslag in `<werkmap>/.devloop/`; Jira met per epic een epic en per slice één slice-taak; GitHub voor de spec-PR.
- **Overdracht:** elke pijl tussen agents loopt via de hoofdsessie (B-38). De backlog-manager doet geen git; git doet de hoofdsessie.

## Input en output
- **Input:**
  - het goedgekeurde sliceplan, het technisch ontwerp, de eisen en de brieven;
  - de stand en de uitbreidingslijst in `<root>/.devloop/`;
  - bij een wens: de wens van Carlo;
  - de sleutel van het Jira-project en de basisbranch in de stand; `origin/<basisbranch>` van de klantrepo.
- **Output:**
  - bij een wens: bijgewerkte eisen, use cases, brieven, ontwerp en sliceplan, en in Jira het epic met alle slice-taken;
  - per slice: waar nodig het ontwerp per slice, het bouwcontract, in slice 1 het conventiebestand, de kwaliteitslat en de regelbestanden (CHG-056), het implementatieplan, het testplan deel A en de slice-spec;
  - een gemergde spec-PR met alle documenten van de doorloop.

## Relatie met andere processen
- **Gestart door:** ROL-01 of PRC-01. PRC-07 (melding bij openen) start geen doorloop, maar probeert een stap die op Jira wacht opnieuw.
- **Roept aan:** PRC-03, PRC-04, PRC-05 en PRC-06.
- **Daarna:** de dev-loop (PRC-39) bouwt de slice vanaf de gemergde spec.

## Activiteiten

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-02.66 | Plan-werkmap maken | AGT-08 (ROL-02) | verzoek of opdracht, origin | plan-werkmap op een planbranch met `worktree-lifecycle maak-plan` vanaf `origin/<basisbranch>`; hoogstens één. Voorwaarden: git-repo waarvan de basisbranch bekend is (`git symbolic-ref refs/remotes/origin/HEAD`, anders `git ls-remote --symref origin HEAD`, anders stoppen en Carlo vragen; vastgelegd in de stand); `ignore-voorstel` zonder ontbrekende regel voor `.devloop/` en `.worktrees/`; padregels voor `<werkmap>/docs/` en `<werkmap>/.devloop/`. Eerst `git fetch`, dan alleen lezend `for-each-ref` en `merge-base --is-ancestor`; een planbranch op origin die niet op de basisbranch staat, eerst melden, Carlo kiest; een al gemergde planbranch die nog op origin staat, ook eerst melden, anders start `maak-plan` voor dezelfde slice vanaf die oude branch | ACT-02.1 (in PRC-01: ACT-01.2) |
| ACT-02.1 | Volgende slice of wens bepalen | AGT-08 | sliceplan, uitbreidingslijst, verzoek | volgende slice of wens (ASM-14) | G-02.1 |
| ACT-02.2 | Volgende slice of wens kiezen | ROL-01 | vraag van de hoofdsessie, met de optie "niets" | keuze (GOV-07 – keuze volgende slice of wens) | G-02.9; bij "niets": met al goedgekeurde documenten een PR met alleen die documenten, die Carlo merget, dan ACT-02.67; zonder: ACT-02.67 |
| ACT-02.3 | Eisen van de wens analyseren | AGT-02 (ROL-03) | wens, visie | aanvulling op eisen en bedrijfsregels, met juridische keuzes; GS9 via PRC-04 | ACT-02.12 |
| ACT-02.12 | Use cases van de wens opstellen | AGT-02 | aanvulling op de eisen | nieuwe of gewijzigde UC- en AC-ID's; GS10 via PRC-04 | ACT-02.15 |
| ACT-02.15 | Ontwerpbehoefte bepalen en brieven opstellen | AGT-02 | use cases, paginalijst, patronen, visie | paginalijst, ontwerpniveau en brieven | ACT-02.13 |
| ACT-02.13 | Wens: use cases en brieven toetsen | AGT-03 (ROL-04) | use cases, brieven, eisen, technisch ontwerp | opmerkingen of geen; GS11 via PRC-04 | G-02.5 |
| ACT-02.16 | Pagina's en nieuwe patronen ontwerpen | ROL-01 (ontwerper) | goedgekeurde brieven, design systeem | ontwerpen met export in de klantrepo | ACT-02.56 |
| ACT-02.56 | Brieven en ontwerp van wens afstemmen | AGT-02 | ontwerp-export, brieven | bijgewerkte brieven met verschillenlijst | ACT-02.5 |
| ACT-02.5 | Wens opdelen in slices en sliceplan bijwerken | AGT-03 | wens, eisen, brieven, ontwerpen, sliceplan | bijgewerkt sliceplan, elke slice met precies één epic (kolom epic); ook het aanvullen van een ontbrekende epic uit G-02.15 | G-02.3 |
| ACT-02.6 | Globaal ontwerp of profiel bijwerken | AGT-03 | wens of slice die het globale ontwerp raakt | bijgewerkt technisch ontwerp (zo nodig ook het sliceplan); zo nodig het conventiebestand, de kwaliteitslat, CLAUDE.md of AGENTS.md bijgewerkt bij een nieuwe NFR of afspraak (CHG-056); GS14 via PRC-04 als architectuur of profiel verandert | ACT-02.55 |
| ACT-02.55 | Ontwerpbesluit vastleggen bij wijziging | AGT-03 | bijgewerkte documenten | ADR (bij profielwijziging een nieuw profiel-ADR) | PRC-03 → pakket |
| ACT-02.59 | Jira-project vragen en vastleggen | AGT-08 | stand zonder (bruikbaar) Jira-project (G-02.15) | vraag aan Carlo, direct in de vragendialoog (K4): geen vragenloop, geen contextverslag; sleutel in de stand; daarna gaat AGT-32 het project na met Inspect (`jira-taakstroom`): bruikbaar, of wat ontbreekt (ASM-126 – eigen Jira-project per klant). Is een rol niet koppelbaar, dan vraagt de hoofdsessie Carlo één keer per project, met een voorstel, welke status erbij hoort, en geeft ze zijn antwoord aan Inspect; pas als geen status past, voegt Carlo er een toe, vóór de eerste bouwrun. Create wacht daar niet op. Een antwoord zonder bruikbaar project telt als poging (B-58) | G-02.15 |
| ACT-02.60 | Epic en slice-taken in Jira maken | AGT-32 (backlog-manager), gestart door AGT-08 | goedgekeurd sliceplan (GOV-17) met een epic per slice, sleutel, projecttabel deel 1 (Inspect) | per epic het epic en al zijn slice-taken in To Do, met het issuetype uit de projecttabel (slice-taak = Task of Taak), titel `SL-<slice-id> <titel>`, parent, koppelingen van het type Blocks (de voorganger blokkeert de opvolger) en het pad naar de spec (`docs/slices/<slice-id>.md`), en de koppeling tussen een deel-epic en zijn epic; eerst zoeken, alleen maken wat ontbreekt, nooit een losse taak (Create in `jira-taakstroom`); ontbreken de statussen in de projecttabel, dan To Do vullen uit de eerste net gemaakte slice-taak en de rest volgens ASM-126; daarna teruglezen: sleutels, parents, koppelingen, type en status in het eindbericht; geen git | ACT-02.61 |
| ACT-02.61 | Epic en slice-taken teruglezen | AGT-08 | sliceplan, eindbericht van AGT-32 | de teruglezing van AGT-32 één keer vergeleken met het sliceplan: sleutels, parent, koppelingen (Blocks), type en status To Do; geen tweede leesronde in Jira; zonder tweede lezer (ASM-110) | G-02.16 |
| ACT-02.7 | Ontwerp per slice opstellen | AGT-03 | slice, technisch ontwerp, brieven, ontwerpen | ontwerp per slice per profiel; bij P2 en P3 sequenties van nieuwe flows door Atlas zelf (ASM-88); zo nodig het conventiebestand, de kwaliteitslat, CLAUDE.md of AGENTS.md bijgewerkt (CHG-056) | G-02.13 |
| ACT-02.8 | Bouwcontract opstellen | AGT-03 | ontwerp per slice of technisch ontwerp, goedgekeurde brieven en ontwerpen | P2/P3: OpenAPI-bestand met leesbare versie; P1: templatecontract, met OpenAPI alleen waar echt een API is; geldig; bovenaan de leesbare versie de inhoudshash van het OpenAPI-bestand | G-02.10; na een herziening via G-02.14: ACT-02.9 of direct ACT-02.68 |
| ACT-02.57 | Conventiebestand, kwaliteitslat en regelbestanden opstellen (slice 1) | AGT-03 | technisch ontwerp, design systeem, NFR's, architectuurkeuze en ADR's, bestaande CLAUDE.md en AGENTS.md (ASM-113) | één conventiebestand met UI-conventies; CONSTRAINTS.md met de kwaliteitslat en de definition of done (grenzen uit de NFR's, anders de vloer); CLAUDE.md kort, met commands, de indeling van docs/ en verwijzingen met leesmoment, zonder imports; AGENTS.md met werkregels voor de bouw (ASM-116 t/m ASM-119; CHG-056) | ACT-02.9 |
| ACT-02.9 | Implementatieplan opstellen | AGT-03 | ontwerp (per slice), bouwcontract | werkpakketten met AC's, brief en afhankelijkheden, hoogstens 10; per scherm met backendwerk een frontendpakket met mockdata en een backendpakket dat ervan afhangt (ASM-130 – frontend en backend apart per scherm); per werkpakket de aanpak standaard of oordeel, bij oordeel met reden; per werkpakket Vóór de start (pakketten met exacte versie, handelingen voor Carlo, wijzigingen aan bestaande tests) of "geen"; gedeelde testdata in een nieuw bestand per werkpakket, nooit in een vast bestand dat moet groeien; sectie Breaking changes; geen regelgrens (ASM-131 vervallen), maar boven circa 4.000 geschatte regels het totaal en een voorgestelde snede | ACT-02.63 |
| ACT-02.63 | Testplan deel A opstellen | AGT-31 (Trace) | criteria en use cases van de slice, contract, klassediagram | per criterium één rij (AC-id, niveau, case-type), alleen in het eindbericht; geen bestanden of tests | ACT-02.68 |
| ACT-02.68 | Slice-spec samenstellen | AGT-03 | criteria, testplan deel A, werkpakketten, contract, sliceplan | `docs/slices/<slice-id>.md` (het slice-id uit het sliceplan, zonder `SL-`) met de vaste velden: bronnen met pad en versie (bij het contract de inhoudshash), criteria, testplan, werkpakketten met Aanpak, Reden en Afhankelijk van, contract, stack, poorten, schatting (§7), breaking changes, aannames (§9), open vragen (§10) en Vóór de start (§11: pakketten, handelingen voor Carlo, bekende wijzigingen aan bestaande tests; elk deel ingevuld of "Geen", nooit waarden). Boven circa 4.000 geschatte regels een open vraag aan Carlo: splitsen of bewust zo laten; het antwoord staat vóór de merge in §7 | ACT-02.64 |
| ACT-02.64 | Plan-werkmap vastleggen (commit) | AGT-08 | werkmap na een run van een maker | commit op de planbranch, altijd vóór de vaste controles; na elke verwerking opnieuw; bij een pakket met een ontwerppagina ook de pagina, haar map `controle/` en de modellen, vóór de controle door AGT-10 | ACT-02.53 |
| ACT-02.53 | Vaste controles uitvoeren | AGT-08 | spec, contract, werkpakketten, OpenAPI-bestand (schone werkmap) | (1) werkpakket ↔ FR/UC/AC; (2) geen nieuwe scope; (3) inhoudshash in de leesbare versie gelijk aan die van het OpenAPI-bestand op de planbranch, niet bij P1 zonder API; (4) bij slice 1 conventiebestand, CONSTRAINTS.md, CLAUDE.md en AGENTS.md aanwezig. Vóór de spec-PR en na elke wijziging van de spec | G-02.11 |
| ACT-02.58 | Leesbare versie opnieuw maken | AGT-03 | huidig OpenAPI-bestand | nieuwe leesbare versie met de nieuwe inhoudshash (ASM-56) | G-02.14 |
| ACT-02.69 | Spec-PR openen | AGT-08 | spec volledig gecontroleerd door AGT-10, vragen beantwoord | spec-PR van de planbranch naar de basisbranch, gepusht; alle documenten van de doorloop, nooit `.devloop/`, geen code; PR-tekst: ter akkoord, al goedgekeurd met datum, ter informatie, en de eenvoudscheck-regel uit de laatste run van AGT-10; conflict met de basisbranch: `origin/<basisbranch>` in de planbranch met `--no-ff`. Daarna merkt AGT-08 de merge zelf op: direct de status van de PR lezen, dan één leeslus op de achtergrond, hoogstens 12 uur; alleen lezen | GOV-18 |
| ACT-02.17 | Uitbreidingslijst en stand bijwerken | AGT-08 | gemergde spec-PR, zelf opgemerkt | uitbreidingslijst en stand in `<root>/.devloop/` bijgewerkt | ACT-02.67 |
| ACT-02.67 | Plan-werkmap opruimen | AGT-08 | schone werkmap na een gemergde spec-PR, na een PR met alleen goedgekeurde documenten, of na "niets" | werkmap opgeruimd met `worktree-lifecycle opruim`, met `--archief` als er `.devloop/` in staat; daarna de lokale planbranch: `git fetch`, `git merge-base --is-ancestor <planbranch> origin/<basisbranch>`. Uitkomst 0: `git branch -D`. Uitkomst 1: Carlo kiest; bij nee blijft de branch staan en noemt de melding bij openen hem. Andere uitkomst: fout, stoppen en melden. Op origin verdwijnt hij bij de merge als Carlo "Automatically delete head branches" aanzette | einde |

**Vervallen met CHG-087 (B-62):** ACT-02.11 (backlog-items maken) en ACT-02.54 (backlog gereed controleren); hun ID's worden niet hergebruikt. ACT-02.62 en ACT-02.65 zijn nooit gebruikt (gereserveerd door dev-loop CHG-215).

## Beslissingen en goedkeuringen

| ID | Vraag | Uitkomsten | Bij afwijzing of afwijking |
| --- | --- | --- | --- |
| G-02.8 | Loopt er al een doorloop? (ROL-02) | nee → ACT-02.66, daarna ACT-02.1 · ja → geen tweede start; een verzoek van Carlo gaat bovenaan de uitbreidingslijst en wordt gemeld | — |
| G-02.1 | Is de volgende slice of wens duidelijk? (ROL-02) | ja → G-02.9 · nee → ACT-02.2 | Antwoordt Carlo niet, dan wacht de doorloop met zijn werkmap. De melding bij openen noemt de vraag (ACT-07.4), en G-02.8 start geen tweede doorloop (ASM-98). |
| GOV-07 | Keuze volgende slice of wens (ROL-01) | gekozen → G-02.9 · "niets" → einde zonder spec (ASM-98), met de route van ACT-02.2 | n.v.t. |
| G-02.9 | Slice uit het plan, of wens? (ROL-02) | slice → G-02.12 · wens → G-02.2 | — |
| G-02.2 | Zijn eisen en brieven al goedgekeurd? (ROL-03) | alle drie → G-02.7 · brieven niet → ACT-02.15 · use cases niet → ACT-02.12 · eisen niet → ACT-02.3 | — |
| G-02.5 | Toets uitbreiding: use cases of brieven aanpassen? (ROL-04 over opmerkingen ja of nee; welk document verandert, beslist ROL-03) | nee → PRC-03 → GOV-10 · use cases → ACT-02.12 · brieven → ACT-02.15 | Na 2 toetsrondes beslist Carlo (GOV-08 via ACT-04.53). |
| GOV-10 | Akkoord analysepakket van de wens (ROL-01), controle door AGT-09 | akkoord → G-02.7 | PRC-05 → ACT-02.3, 02.12 of 02.15; daarna opnieuw de toets ACT-02.13. |
| G-02.7 | Is er een ontwerp nodig? (ROL-01, via het ontwerpniveau uit GOV-10) | ja → ACT-02.16 · nee → ACT-02.5 | — |
| G-02.3 | Raakt de wens het globale ontwerp? (ROL-04) | ja → ACT-02.6 · nee → PRC-03 → pakket | — |
| Pakket | GOV-15, GOV-11 en GOV-17 via PRC-03 (ROL-01), één oordeel per document (ASM-26). **GOV-15** alleen bij een wijziging van architectuur of profiel (ASM-82) of een nieuw paginaontwerp met afgestemde brieven (ASM-86). **GOV-11** alleen als een document van het technisch ontwerp met akkoord veranderde. **GOV-17** als het sliceplan veranderde, en in de begintak altijd. | akkoord op alle documenten → G-02.15 (epic en slice-taken in Jira), daarna G-02.12 | PRC-05, per document naar de eigen stap: ADR → ACT-02.55; technisch ontwerp → ACT-02.6; ontwerp → ACT-02.16; brieven → ACT-02.56; sliceplan → ACT-02.5. |
| G-02.15 | Staat er een bruikbaar Jira-project in de stand (sleutel bekend, nagegaan met Inspect volgens ASM-126), en heeft elke slice een epic in het sliceplan? (ROL-02) | ja, beide → ACT-02.60 · geen bruikbaar project → ACT-02.59 · een epic of de kolom epic ontbreekt → Atlas vult het aan (ACT-02.5, in PRC-01 ACT-01.16), daarna GOV-17 met één vraag; ACT-02.60 wacht, en de hoofdsessie kiest nooit zelf epics · Jira niet bereikbaar → de doorloop wacht (uitzondering "Jira niet bereikbaar") | De grens telt pogingen, geen vragenrondes (ASM-94): na 2 antwoorden zonder bruikbaar project krijgt Carlo opties (GOV-08 via ACT-04.53): project aanpassen, ander project of stoppen; na het besluit gaat de teller op 0. Een rol die niet koppelbaar is, houdt Create niet tegen (ACT-02.59). Antwoordt Carlo niet, dan wacht de doorloop en noemt de melding bij openen de vraag. |
| G-02.16 | Kloppen epic en slice-taken in Jira met het sliceplan (sleutels, parent, koppelingen, type, status)? (ROL-02) | ja → in PRC-01 ACT-01.29; in de begintak van een wens G-02.12 · nee → ACT-02.60 voor de ontbrekende of foute slice-taken · Jira niet bereikbaar → de doorloop wacht | Na 2 herstelrondes achter elkaar zonder volledig resultaat → GOV-08 via ACT-04.53; na het besluit gaat de teller op 0. |
| G-02.12 | Ontwerp per slice nodig? Alleen buiten de kern of bij een uitbreiding (ROL-04; `architect-vertical-slices`, `architect-api-contracts`, ASM-09) | ja → ACT-02.7 · nee → ACT-02.8 (het goedgekeurde technisch ontwerp is dan het detailontwerp uit B-31) | — |
| G-02.13 | Raakt de slice het globale ontwerp? (ROL-04) | nee → ACT-02.8 · ja → ACT-02.6, daarna ACT-02.55 en het pakket; na akkoord terug naar G-02.12 | — |
| G-02.10 | Eerste slice van het project? (ROL-04) | ja → ACT-02.57 · nee → ACT-02.9 | — |
| G-02.11 | Slagen de vaste controles? (ROL-02) | ja → PRC-03: controle van de spec door AGT-10 met de eenvoudscheck (ACT-03.5, ACT-03.6) · (1) faalt → ACT-02.9; een onduidelijk werkpakket: vraag aan Atlas (PRC-04) · (2) nieuwe scope → PRC-04 (GOV-12) · (3) inhoudshash wijkt af → ACT-02.58 · (4) bestand van slice 1 ontbreekt → ACT-02.57 | (1) na 2 rondes, of (3) de 2e keer voor dezelfde slice → GOV-08 via ACT-04.53. Bron: 0.18 ACT-02.53 en ASM-56. |
| G-02.14 | Blijft er een inhoudelijke wijziging tegenover het goedgekeurde contract? (ROL-04; Atlas kiest tussen terugdraaien en houden) | nee → ACT-02.68 · ja → ACT-02.8: contract herzien, met de controle of het past bij het ontwerp en op breaking changes en de herleidbaarheid per veld. Daarna ACT-02.9 alleen als de werkpakketten of de breaking changes veranderen, anders direct ACT-02.68 | — |
| PRC-03 (spec) | Controle van de spec door AGT-10 met de eenvoudscheck in dezelfde aanroep (ACT-03.6), daarna de open vragen van Atlas aan Carlo (ACT-03.8) | volledig gecontroleerd en vragen beantwoord → ACT-02.69 · bevindingen → AGT-03 (een testplanrij → AGT-31), daarna ACT-02.64, ACT-02.53 en opnieuw ACT-03.6 | RECHTVAARDIGEN wordt een aanname in §9. Een SCHRAPPEN of VEREENVOUDIGEN die Atlas weigert, wordt een vraag aan Carlo met beide standpunten, vóór de spec-PR; ook de vraag boven circa 4.000 geschatte regels. Een open vraag houdt alleen tegen wat ervan afhangt: andere bevindingen gaan eerst terug naar Atlas; de spec-PR wacht wel op het antwoord. Na 2 controlerondes zonder voortgang GOV-08 (ASM-90). |
| GOV-18 | Spec-PR mergen (ROL-01; in een team de product owner): akkoord op contract, spec, aanpak en de bekende testwijzigingen in §11; GOV-06 valt samen (= dev-loop GOV-31). Geen agent merget. | gemerged → ACT-02.17; de hoofdsessie merkt dat zelf op, zonder bericht van Carlo | Gesloten zonder merge: de hoofdsessie meldt het en ruimt niets op. Na 12 uur wachten leest ze nog één keer en meldt ze wat dat geeft; de melding bij openen pakt het op. Niet gemerged of opmerkingen: Atlas herziet de spec (ACT-02.68), daarna ACT-02.64, ACT-02.53, ACT-03.6 met eenvoudscheck en een bijgewerkte PR-tekst. Afwijzing als geheel: PRC-05. |

## Uitzonderingen en loops
- **Herhaalbaar:** na het einde start PRC-02 opnieuw bij de volgende trigger.
- **Trigger tijdens een lopende doorloop:** er komt geen tweede start (G-02.8); het verzoek gaat bovenaan de uitbreidingslijst.
- **Voorwaarde voor de werkmap ontbreekt** (ACT-02.66): de hoofdsessie meldt het aan Carlo en maakt geen werkmap.
- **Open planbranch op origin** (ACT-02.66): eerst de melding en de keuze van Carlo (wachten, mergen of verwijderen); een open spec-PR laat de volgende doorloop dus wachten.
- **Sliceplan leeg en geen wens:**
  - Carlo kiest bij GOV-07 uit de wensen of "niets". Bij "niets" eindigt de doorloop zonder spec (ASM-98), met de route van ACT-02.2.
  - Antwoordt Carlo niet, dan wacht de doorloop met zijn werkmap.
- **Slice raakt het globale ontwerp** (G-02.13): Atlas stopt en werkt eerst het globale ontwerp bij (ACT-02.6, ACT-02.55). Na het akkoord op het pakket gaat de slice verder.
- **Slice te groot** (meer dan 10 werkpakketten): Atlas splitst de slice met `architect-vertical-slices`; het bijgewerkte sliceplan gaat opnieuw langs GOV-17; na 2 rondes zonder passende slice beslist Carlo.
- **Slice boven circa 4.000 geschatte regels** (CHG-088): geen grens. Atlas noemt een snede bij het sliceplan en in het plan, en vraagt bij de spec: splitsen of zo laten. Bij splitsen dezelfde route als "slice te groot"; anders staat het besluit in §7.
- **Epic ontbreekt in het sliceplan** (G-02.15; CHG-088): Atlas vult het aan als planwijziging, met één vraag aan Carlo (GOV-17). Create wacht.
- **Geen pagina geraakt:** G-02.7 → nee.
- **Bouwcontract kan een brief niet dragen:** Atlas stelt een vraag of wijzigingsverzoek via PRC-04 (GOV-12). Het contract past de brief nooit zelf aan.
- **Inhoudshash wijkt af** (G-02.11, controle 3):
  - Atlas maakt de leesbare versie opnieuw (ACT-02.58) en kiest of hij de wijziging terugdraait of houdt (G-02.14).
  - Houdt hij haar, dan herziet hij het contract (ACT-02.8). Het plan (ACT-02.9) past hij alleen aan als de werkpakketten of de breaking changes veranderen.
  - Daarna werkt hij de spec bij (ACT-02.68) en volgen commit, vaste controles en de controle van AGT-10 opnieuw.
  - Bij P1 zonder API is deze controle niet van toepassing.
- **Planwijziging** (uit de dev-loop, GOV-37 of een wijzigingsverzoek van Atlas na GOV-45, of een verzoek van Carlo): een doorloop als hierboven; Atlas past ontwerp en spec aan, Trace alleen als criteria veranderen; een nieuwe spec-PR met dezelfde controle en merge. Loopt er al een doorloop, dan bovenaan de uitbreidingslijst. Een specwijziging van een slice die al in de bouw is, wacht op het voorstel over de vervolgrun (dev-loop PRP-288).
- **Toets-lussen:** hoogstens 2 toetsrondes, daarna beslist Carlo.
- **Controle-lus:** in PRC-03 (ASM-90 – controle vastgelopen na 2 rondes).
- **Afkeuring:** PRC-05.
- **Blokkade:** PRC-06.
- **Jira niet bereikbaar** (G-02.15, ACT-02.60, ACT-02.61): de doorloop wacht, zoals bij een open vraag (G-02.1). De hoofdsessie zet "wacht op Jira" met datum en aantal pogingen in de stand (ASM-104). Bij elke opening of hervatting noemt de melding bij openen het en probeert de hoofdsessie de wachtende stap opnieuw (ACT-07.4). Na 2 mislukte pogingen legt ze Carlo de opties voor (GOV-08 via ACT-04.53): koppeling herstellen en opnieuw, blijven wachten, of stoppen. Na elk besluit gaat de teller op 0. PRC-06 wordt niet aangeroepen: dat gaat over een agent die geblokkeerd meldt.
- **Flowlimiet:** vervalt (ASM-93 – flowlimiet vervalt). Een doorloop start alleen op verzoek of na PRC-01 voor slice 1 (ASM-95); Carlo houdt de controle via GOV-18.

## Tussendiagram

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo (ook ontwerper)"]
    A2["ACT-02.2 Volgende slice of wens kiezen"]
    GOV07{{"GOV-07 Keuze volgende slice of wens"}}
    GOV10{{"GOV-10 Akkoord analysepakket (PRC-03)"}}
    A16["ACT-02.16 Pagina's en nieuwe patronen ontwerpen"]
    GOVW{{"Pakket: GOV-15 / GOV-11 / GOV-17 (PRC-03)"}}
    JQ(["Sleutel van het Jira-project (K4)"])
    GOV18{{"GOV-18 Spec-PR mergen"}}
    GOV08{{"GOV-08 Escalatiebesluit (via ACT-04.53)"}}
  end
  subgraph hs["AGT-08 Hoofdsessie (ROL-02)"]
    G8{"G-02.8 loopt er al een doorloop?"}
    A66["ACT-02.66 Plan-werkmap maken"]
    A1["ACT-02.1 Volgende slice of wens bepalen"]
    G1{"G-02.1 is de volgende slice of wens duidelijk?"}
    G9{"G-02.9 slice uit het plan of wens?"}
    G15{"G-02.15 Jira-project bekend? En een epic per slice?"}
    A59["ACT-02.59 Jira-project vragen en vastleggen"]
    A61["ACT-02.61 Epic en slice-taken teruglezen"]
    G16{"G-02.16 klopt Jira met het sliceplan?"}
    W(["Doorloop wacht op Jira; melding bij elke opening, daarna opnieuw"])
    A64["ACT-02.64 Plan-werkmap vastleggen (commit)"]
    A53["ACT-02.53 Vaste controles uitvoeren"]
    G11{"G-02.11 slagen de vaste controles?"}
    A69["ACT-02.69 Spec-PR openen en de merge zelf opmerken"]
    A17["ACT-02.17 Uitbreidingslijst en stand bijwerken"]
    A67["ACT-02.67 Plan-werkmap opruimen, met de planbranch"]
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A60["ACT-02.60 Epic en slice-taken in Jira maken"]
  end
  subgraph soc["AGT-02 Socrates (ROL-03), begintak"]
    G2{"G-02.2 zijn eisen en brieven al goedgekeurd?"}
    A3["ACT-02.3 Eisen van de wens analyseren (GS9)"]
    A12["ACT-02.12 Use cases van de wens opstellen (GS10)"]
    A15["ACT-02.15 Ontwerpbehoefte bepalen en brieven opstellen"]
    A56["ACT-02.56 Brieven en ontwerp van wens afstemmen"]
  end
  subgraph atl["AGT-03 Atlas (ROL-04)"]
    A13["ACT-02.13 Wens: use cases en brieven toetsen (GS11)"]
    G5{"G-02.5 toets uitbreiding: use cases of brieven aanpassen?"}
    G7{"G-02.7 is er een ontwerp nodig?"}
    A5["ACT-02.5 Wens opdelen in slices en sliceplan bijwerken"]
    G3{"G-02.3 raakt de wens het globale ontwerp?"}
    A6["ACT-02.6 Globaal ontwerp of profiel bijwerken (GS14)"]
    A55["ACT-02.55 Ontwerpbesluit vastleggen bij wijziging"]
    G12{"G-02.12 ontwerp per slice nodig?"}
    A7["ACT-02.7 Ontwerp per slice opstellen"]
    G13{"G-02.13 raakt de slice het globale ontwerp?"}
    A8["ACT-02.8 Bouwcontract opstellen"]
    G10{"G-02.10 eerste slice van het project?"}
    A57["ACT-02.57 Conventiebestand, kwaliteitslat en regelbestanden opstellen (slice 1)"]
    A9["ACT-02.9 Implementatieplan opstellen"]
    A68["ACT-02.68 Slice-spec samenstellen"]
    A58["ACT-02.58 Leesbare versie opnieuw maken"]
    G14{"G-02.14 blijft er een inhoudelijke wijziging?"}
  end
  subgraph trc["AGT-31 Trace"]
    A63["ACT-02.63 Testplan deel A opstellen"]
  end
  subgraph ctl["AGT-10 Atlas-licht (PRC-03)"]
    C6["ACT-03.6 Controle van de spec met eenvoudscheck"]
  end

  S(["Verzoek of einde PRC-01"]) --> G8
  G8 -- ja --> X(["Geen tweede start; verzoek bovenaan de uitbreidingslijst"])
  G8 -- nee --> A66 --> A1 --> G1
  G1 -- nee --> A2 --> GOV07
  GOV07 -- gekozen --> G9
  GOV07 -- niets --> X2(["Einde zonder spec; PR met al goedgekeurde documenten of opruimen"])
  G1 -- ja --> G9
  G9 -- slice uit plan --> G12
  G9 -- wens --> G2
  G2 -- eisen niet --> A3 --> A12 --> A15 --> A13 --> G5
  G2 -- use cases niet --> A12
  G2 -- brieven niet --> A15
  G2 -- alles goedgekeurd --> G7
  G5 -- nee --> GOV10
  G5 -. use cases .-> A12
  G5 -. brieven .-> A15
  GOV10 -- akkoord --> G7
  GOV10 -. afgekeurd: PRC-05 .-> A3
  G7 -- ja --> A16 --> A56 --> A5
  G7 -- nee --> A5
  A5 --> G3
  G3 -- ja --> A6
  G3 -- nee --> GOVW
  A6 --> A55 --> GOVW
  GOVW -. afgekeurd: PRC-05 .-> A5
  GOVW -- akkoord --> G15
  G15 -- ja --> A60 --> A61 --> G16
  G15 -- nee --> A59 --> JQ --> INS(["Inspect door AGT-32"]) --> G15
  G15 -. epic ontbreekt in het sliceplan .-> A5
  G15 -. tweede poging zonder bruikbaar project .-> GOV08
  G15 -. Jira niet bereikbaar .-> W
  G16 -- ja --> G12
  G16 -. nee: ontbrekende of foute slice-taak .-> A60
  G16 -. na 2 herstelrondes .-> GOV08
  W -. na 2 mislukte pogingen .-> GOV08
  G12 -- ja --> A7 --> G13
  G12 -- nee --> A8
  G13 -- nee --> A8
  G13 -- ja --> A6
  A8 --> G10
  G10 -- ja --> A57 --> A9
  G10 -- nee --> A9
  A9 --> A63 --> A68 --> A64 --> A53 --> G11
  G11 -- ja --> C6
  G11 -. werkpakket .-> A9
  G11 -. inhoudshash wijkt af .-> A58 --> G14
  G14 -- nee --> A68
  G14 -. ja: contract herzien .-> A8
  G11 -. nieuwe scope: PRC-04 en GOV-12 .-> A9
  C6 -. bevindingen: Atlas verwerkt, daarna commit en opnieuw .-> A68
  C6 -- volledig gecontroleerd, vragen beantwoord --> A69 --> GOV18
  GOV18 -. niet gemerged of opmerkingen .-> A68
  GOV18 -. gesloten zonder merge .-> X3(["Melden, niets opruimen"])
  GOV18 -- gemerged --> A17 --> A67 --> E(["Spec op de basisbranch; slice-taak op te pakken in de dev-loop"])
```

Elke poort loopt via PRC-03: eerst de controle, dan de vragen aan Carlo. Bij de slice-spec is de controleur AGT-10 met de eenvoudscheck in dezelfde aanroep, en is het akkoord de merge van de spec-PR (GOV-18). In PRC-01 volgen G-02.15, ACT-02.60, ACT-02.61 en G-02.16 direct na GOV-17, daarna ACT-01.29 en dit proces voor slice 1 bij G-02.12. Niet getekend: de escalaties (GOV-08) en de afkeuringsroutes per document; die staan in de tabel.

## Interactiediagram

Status: weergave van model 1.0 met CHG-087 (B-62) en CHG-088 (B-63); afgeleid van de stappen, beslispunten en akkoorden hierboven. Bij een verschil gelden de tabellen hierboven. De begintak van een wens (eisen, use cases, toets, brieven, sliceplan) is gelijk aan de versie vóór CHG-087 (git) en staat hier in het kort.

```mermaid
sequenceDiagram
  participant C as Carlo
  participant H as Hoofdsessie
  participant S as Socrates
  participant A as Atlas
  participant T as Trace
  participant B as Backlog-manager
  participant K as Atlas-licht
  Note over C,K: de paden zijn de standaard, tenzij het project iets anders voorschrijft
  Note over H: G-02.8 loopt er al een doorloop? Dan geen tweede start
  Note over H: ACT-02.66 git fetch, basisbranch bepalen, voorwaarden, controle startpunt, maak-plan
  Note over H: ACT-02.1 volgende slice of wens bepalen (G-02.1)
  opt G-02.1 niet duidelijk
    H->>C: ACT-02.2 welke slice of wens, of niets? (K4)
    C-->>H: GOV-07 keuze, of niets
  end
  opt G-02.9 nieuwe wens (begintak)
    H->>S: ACT-02.3 wens analyseren, met het pad van de werkmap (K1)
    Note over S,A: ACT-02.3, 02.12, 02.15, toets ACT-02.13 (vaste sessie), GOV-10, zo nodig ACT-02.16 en 02.56
    H->>A: ACT-02.5 wens in slices opdelen (K1)
    A-->>H: GOV-17 pakket ter goedkeuring (K2)
    H->>C: GOV-17 vragen per document, na de controle (K4)
    C-->>H: GOV-17 akkoord
    opt G-02.15 geen bruikbaar Jira-project
      H->>C: ACT-02.59 welk Jira-project? (K4)
      C-->>H: ACT-02.59 sleutel
      H->>B: ACT-02.59 project nagaan (Inspect)
      B-->>H: ACT-02.59 bruikbaar of wat ontbreekt, en rollen die niet koppelbaar zijn
      opt rol niet koppelbaar
        H->>C: ACT-02.59 welke status hoort bij deze rol? één keer per project, met een voorstel (K4)
        C-->>H: ACT-02.59 status per rol, terug naar Inspect
      end
    end
    Note over H: G-02.15 heeft elke slice een epic in het sliceplan? Zo niet, dan vult Atlas het aan (ACT-02.5, GOV-17)
    H->>B: ACT-02.60 epic en slice-taken maken (Create)
    B-->>H: ACT-02.60 teruggelezen sleutels, parents, koppelingen (Blocks), type en status
    Note over H: ACT-02.61 één keer vergelijken met het sliceplan (G-02.16)
  end
  H->>A: G-02.12 program design van de slice, met het pad van de werkmap (K1 of K3)
  Note over A: ACT-02.7 waar nodig, ACT-02.8 bouwcontract, slice 1 ACT-02.57, ACT-02.9 werkpakketten met aanpak, Vóór de start en testdata per werkpakket
  A-->>H: werkpakketten en bouwcontract klaar (K2)
  H->>T: ACT-02.63 testplan deel A (criteria, use cases, contract, klassediagram)
  T-->>H: ACT-02.63 één rij per criterium, alleen in het eindbericht
  H->>A: ACT-02.68 slice-spec samenstellen, met deel A letterlijk (K3)
  A-->>H: ACT-02.68 spec met §11 Vóór de start en open vragen, boven circa 4.000 regels ook splitsen of zo laten (K2)
  Note over H: ACT-02.64 commit in de werkmap, dan ACT-02.53 vaste controles (G-02.11)
  loop tot volledig gecontroleerd (PRC-03)
    H->>K: ACT-03.6 spec, implementatieplan, open vragen en CONSTRAINTS.md, met eenvoudscheck
    K-->>H: volledig gecontroleerd met de eenvoudscheck-regel, of bevindingen
    opt bevindingen
      H->>A: bevindingen (een testplanrij naar Trace)
      A-->>H: spec verwerkt, RECHTVAARDIGEN als aanname in §9
      Note over H: ACT-02.64 commit, ACT-02.53 opnieuw
    end
  end
  Note over H: een open vraag houdt alleen tegen wat ervan afhangt, de spec-PR wacht wel op het antwoord
  opt open vragen of een geweigerde SCHRAPPEN of VEREENVOUDIGEN
    H->>C: ACT-03.8 vragen, vóór de spec-PR (K4)
    C-->>H: antwoorden, bij een wijziging van de spec opnieuw commit, vaste controles en ACT-03.6
  end
  H->>C: ACT-02.69 spec-PR van de planbranch, met alle documenten van de doorloop en de eenvoudscheck-regel
  Note over H: ACT-02.69 leest de status van de PR, daarna één leeslus op de achtergrond, hoogstens 12 uur
  alt GOV-18 gemerged
    C-->>H: GOV-18 merge op GitHub, de hoofdsessie merkt hem zelf op
    Note over H: ACT-02.17 uitbreidingslijst en stand in .devloop/, dan ACT-02.67 werkmap en planbranch opruimen
  else gesloten zonder merge
    H->>C: GOV-18 PR gesloten, niets opgeruimd (K6)
  else niet gemerged of opmerkingen
    C-->>H: opmerkingen
    H->>A: ACT-02.68 spec herzien, daarna commit, vaste controles, ACT-03.6 en PR-tekst bijwerken
  end
```

## Aannames en open vragen
- **Bevestigd:**
  - ASM-09: Atlas ontwerpt buiten de kern per slice;
  - ASM-14: volgende wens uit de volgorde;
  - ASM-20: kleine ontwerpwijziging ook langs akkoord;
  - ASM-21: poort bouwcontract in de vaste controles;
  - ASM-33: hoogstens één doorloop per project;
  - ASM-46: contentmodel bij CMS-projecten;
  - ASM-49, ASM-50, ASM-52, ASM-53, ASM-56, ASM-57: OpenAPI-bestand en leesbare versie;
  - ASM-82 t/m ASM-89 (ASM-84 vervallen met B-59; ASM-83 vervallen met B-62).
- **Bevestigd in ronde 2 (B-44):**
  - ASM-93: flowlimiet vervalt;
  - ASM-95: slice 1 start direct;
  - ASM-96: uitbreidingslijst (sinds CHG-087 in `<root>/.devloop/`);
  - ASM-98: leeg plan en geen wens.
- **Bevestigd in B-45, gewijzigd:**
  - ASM-100: dev-loop zet statussen na To Do (gewijzigd door B-58 en B-59);
  - ASM-101: epic per slice (gewijzigd door B-58 en B-62: per epic uit het sliceplan één epic, per slice één slice-taak);
  - ASM-102: naam en inhoud van een Jira-taak (vervallen met B-62).
- **Bevestigd in B-58 (CHG-081):**
  - ASM-126: eigen Jira-project per klant (gewijzigd met CHG-088: issuetypen, Blocks, status per rol, nagaan met Inspect);
  - ASM-127: rest van de loop blijft;
  - ASM-128: conceptbestand per slice (vervallen met B-62).
- **Bevestigd in B-59 (CHG-082):**
  - ASM-129: PRC-02 op verzoek of signaal (het signaal vervalt; dev-loop B-213 vraag 80);
  - ASM-130: frontend en backend apart per scherm;
  - ASM-131: taken van circa 400 regels (vervallen met B-62; dev-loop B-213 vraag 90).
- **Uit de dev-loop (B-218):** ASM-312 (de hoofdsessie vraagt Atlas bij de vaste controles), ASM-315 (stand, uitbreidingslijst en contextverslag in `.devloop/`), ASM-318 (documentlocaties op de basis).
- **Open:**
  - OPEN-13: drempel voor een aparte agent naast Atlas;
  - OPEN-55: Jira-koppeling in de hoofdsessie;
  - OPEN-58: wie zet het epic op Done als alle slice-taken Done zijn (advies: Carlo, zelf in Jira);
  - dev-loop OPEN-255 (overstap Atlassian-endpoint). Dev-loop OPEN-267 t/m OPEN-270 zijn beantwoord (dev-loop B-219) en verwerkt met CHG-088.
- **Bekende risico's:**
  - FND-018: Atlas als knelpunt;
  - FND-097: slice 1 twee keer goedgekeurd (opgelost met PRP-079, CHG-078);
  - dev-loop FND-339: een vervolgrun na een nieuwe spec-PR bouwt op de oude basis (PRP-288, later).

## Wijzigingshistorie

| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0.5 | 2026-11-25 | Eerste procesbeschrijving in model 1.0 (CHG-041), op basis van 0.18 `prc-02.md`. Slice 1 hoort nu hierbij (B-35); het conventiebestand is ACT-02.57 (was ACT-01.56). Niet overgenomen: ACT-02.4, ACT-02.14, ACT-02.51, G-02.6 en de losse akkoorden GOV-01, 02, 05, 09 en 14. | AGT-02 |
| 1.0.6 | 2026-11-25 | Na de controles (CHG-043). **Nieuw:** G-02.12 (ontwerp per slice alleen waar nodig), G-02.13 (uitgang als een slice het globale ontwerp raakt), ACT-02.58 en G-02.14 (kortere route bij een afwijkende revisie). **Aangepast:** het pakket na ACT-02.55 met voorwaarden per akkoord; GOV-07 met de uitkomst "niets"; de afkeuring bij GOV-06 alleen naar ontwerp of plan als die meegingen; de eindconditie volgt de goedgekeurde tekst. **Namen:** teruggezet naar 0.18 bij ACT-02.9, 02.12, 02.13, 02.15, 02.55, 02.56, G-02.2 en G-02.5. | AGT-02 |
| 1.0.7 | 2026-11-25 | Na de hercontrole (CHG-044). G-02.14 gaat nu over terugdraaien of houden; bij houden volgt eerst een herziening van het contract (ACT-02.8) en ACT-02.9 alleen als dat nodig is. Afkeuring van het ADR in het pakket gaat naar ACT-02.55. De bron bij G-02.12 is r.18. "Ontwerp per slice waar nodig" staat in CHG-042 deel B. | AGT-02 |
| 1.0.9 | 2026-11-25 | Antwoorden van ronde 2 verwerkt (CHG-046, B-44). Het backlog staat in `docs/backlog/`, met een bestand per taak of epic in de statusmappen todo, in-progress en done (ACT-02.11, ACT-02.54). CHG-042 is goedgekeurd. | AGT-02 |
| 1.0.11 | 2026-11-25 | ASM-100 t/m ASM-102 bevestigd (CHG-048, B-45). De stappen zijn niet veranderd. | AGT-02 |
| 1.0.18 | 2026-11-25 | CHG-056 doorgevoerd (goedgekeurd in B-47, ronde 3 vraag 26 en 35): ACT-02.57 heet "Conventiebestand, kwaliteitslat en regelbestanden opstellen (slice 1)" en maakt ook CONSTRAINTS.md, CLAUDE.md en AGENTS.md; ACT-02.54 controleert ze; ACT-02.6 en ACT-02.7 werken ze zo nodig bij. Geen nieuwe stap, beslispunt of akkoord; de routes in het diagram zijn gelijk (CHG-058). | AGT-02 |
| 1.0.19 | 2026-11-25 | ACT-02.11: de kop van elk taakbestand verwijst ook naar CLAUDE.md, AGENTS.md, het conventiebestand en CONSTRAINTS.md (B-48, ronde 3 vraag 37; CHG-059). | AGT-02 |
| 1.0.23 | 2026-11-25 | Sectie "Interactiediagram" toegevoegd (CHG-064, Concept): afgeleide weergave op verzoek van Carlo; stappen, beslispunten en akkoorden ongewijzigd. | AGT-02 |
| 1.0.24 | 2026-11-25 | Interactiediagram na de feitencontrole van Atlas (CHG-065): G-02.13 terug naar G-02.12; afkeuring bij GOV-06 per document; vaste controles volgens G-02.11 en G-02.14, met de escalatie en de aanname over controle 3; verwerking tussen de toetsrondes bij GOV-18 en "K1 of K3"; regelbestanden bijwerken (ASM-120); contextverslag bij nieuwe scope. | AGT-02 |
| 1.0.25 | 2026-11-25 | Interactiediagram: wanneer een document ontstaat ("Document:"-notities) en wat de ander leest (CHG-067, alleen weergave, op verzoek van Carlo). | AGT-02 |
| 1.0.26 | 2026-11-25 | Documentnotities na de feitencontrole van Atlas en socrates-licht (CHG-068): regelbestanden in de root, plek van sliceplan, OpenAPI-bestand en implementatieplan, input van het bouwcontract; notitie dat de paden de standaard zijn. | AGT-02 |
| 1.0.27 | 2026-11-25 | Interactiediagram: de toets als vaste sessie Socrates–Atlas, met lopend verslag en de productvraag aan Carlo midden in de sessie (CHG-069, B-50). Stappen ongewijzigd. | AGT-02 |
| 1.0.28 | 2026-11-25 | Interactiediagram na de feitencontrole van Atlas (CHG-070): binnen een toetsronde gaan de antwoorden van Socrates terug naar dezelfde Atlas (K3), die ze beoordeelt en het verslag bijwerkt; buitenste lus per toetsronde (K1), binnenste per vraagronde (K3). | AGT-02 |
| 1.0 | 2026-11-25 | Model 1.0 Goedgekeurd (Carlo, B-51; CHG-071). De toetssessie met twee lussen (1.0.28) is een uitwerking van CHG-066, gebaseerd op het goedgekeurde tekstdeel (PRC-04 "Toets door Atlas", communicatiemodel §4); diagram (c) van het voorstel toonde haar niet letterlijk. | AGT-02 |
| 1.0 (CHG-073) | 2026-11-25 | ACT-02.11 en ACT-02.54 bijgewerkt na B-53: werkpakket met het pad van het plan, paginatype, "Opruimen vanaf", "n.v.t.", en de controle op paginataken en opruimtaken bij "backlog gereed". | AGT-02 |
| 1.0 (CHG-081) | 2026-12-11 | Het backlog in Jira (B-58, voorstel-model-chg081.md): doel, einde, systemen en input; ACT-02.11 maakt een concept (ASM-128) met één taak per werkpakket en subtaken; ACT-02.54 op het concept; nieuw ACT-02.59 (Jira-project vragen), ACT-02.60 (in Jira zetten), ACT-02.61 (controleren), G-02.15 en G-02.16 met hun grenzen; G-02.11 ja → G-02.15; GOV-18 akkoord → ACT-02.60; uitzonderingen "Jira niet bereikbaar" en "Herstel in Jira"; diagrammen; kop "K1 t/m K10"; aannames, open vragen en risico's. Trigger dagstart (r.15) telt in Jira; CHG-080 (Concept) schrapt die regel. De skills volgen samen met de dev-loop. | AGT-02 |
| 1.0.20 (CHG-082) | 2026-12-15 | Model 1.0 volgt de dev-loop (B-59, voorstel-model-chg082.md): triggers alleen verzoek, signaal van de backlog-manager (ASM-129) en einde PRC-01; weekmoment en dagstart vervallen; "Gestart door"; ACT-02.9 met de splitsing per scherm en taken van circa 400 regels (ASM-130, ASM-131); G-02.1, G-02.15 en "Jira niet bereikbaar" met de melding bij openen; trigger tijdens een lopende doorloop; flowlimiet; beide diagrammen; aannames. | AGT-02 |
| 1.0.21 (CHG-087) | 2026-12-22 | Loop 1 zoals doorgevoerd (B-62 = dev-loop B-218 vraag 129 en 134; zonder eigen akkoord): naam "Spec per slice"; doel, triggers, start, einde, lanes, systemen, input en output; nieuw ACT-02.66, 02.63, 02.68, 02.64, 02.69, 02.67; ACT-02.60 en 02.61 maken en lezen epic en slice-taken na GOV-17; ACT-02.53 met inhoudshash en controle 4, vóór de spec-PR; ACT-02.11 en 02.54 vervallen; G-02.8, G-02.11, G-02.14, G-02.15, G-02.16, het pakket en GOV-18 (merge van de spec-PR; GOV-06 valt samen); de controle van de spec door AGT-10 met eenvoudscheck; uitzonderingen (voorwaarden werkmap, open planbranch, slice te groot, planwijziging); beide diagrammen opnieuw; aannames en risico's. | AGT-02 |
| 1.0.21 (CHG-087 akkoord) | 2026-12-22 | CHG-087 Goedgekeurd (Carlo): antwoorden op vraag 129 en 134 (B-62) en zijn akkoord op CHG-087. Alleen de statusregel; inhoud ongewijzigd. | AGT-02 |
| 1.0.22 (CHG-088) | 2026-12-26 | Loop 1 volgt dev-loop CHG-225, CHG-226 en CHG-227 (B-63, doorlopende go; Carlo evalueert achteraf): basisbranch in plaats van main (doel, einde, input, ACT-02.66, 02.69); Inspect en "niet koppelbaar" (ACT-02.59); issuetype, Blocks, titel en teruglezen door AGT-32 (ACT-02.60, 02.61, G-02.16); epic per slice uit het sliceplan (ACT-02.5, G-02.15); Vóór de start, testdata per werkpakket en de vraag boven circa 4.000 regels (ACT-02.9, 02.68); ontwerppagina eerst vastleggen (ACT-02.64); merge zelf opmerken (ACT-02.69, 02.17, GOV-18); planbranch opruimen (ACT-02.67); open vraag houdt alleen tegen wat ervan afhangt; beide diagrammen, uitzonderingen, open vragen. Geen nieuwe stap of beslispunt. Na de toets door atlas-licht: specpad met het slice-id (OPEN-57 beantwoord), ACT-02.60 aangevuld, OPEN-58. | AGT-02 |
