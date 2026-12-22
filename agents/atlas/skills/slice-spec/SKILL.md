---
name: slice-spec
description: Stelt per slice de spec `docs/slices/SL-n.md` samen in de vaste vorm die slice-build leest (AC's met testplan, werkpakketten, bouwcontract, stack, poorten, schatting, aannames, open vragen). De merge van de spec-PR is het akkoord op contract en spec samen. Gebruik per slice in Loop 1 na het implementatieplan, het bouwcontract en het testplan van Trace, en bij een besluit dat de spec van een slice wijzigt.
---

# Slice-spec

> De paden in deze skill zijn de standaard. Schrijft het project andere plekken voor (CLAUDE.md, AGENTS.md, docs/README.md), volg dan het project. Noemt de opdracht een plan-werkmap, dan zijn alle paden relatief aan die map (absoluut pad uit de opdracht); in de hoofdworktree schrijf je niets.

## Doel
Per slice één spec `docs/slices/SL-n.md` in een vaste vorm. De spec is de uitvoer van Loop 1 voor de bouw van de slice: geen backlog-items, itemplan of plan-PR. Het epic en de slice-taak in Jira maakt de backlog-manager; de slice-taak verwijst naar dit bestand. De workflow slice-build leest de vaste velden; Trace schrijft er per AC een falende test uit en Neo bouwt de werkpakketten.

Jij bent eigenaar van de vaste vorm. De inhoud neem je over uit goedgekeurde documenten: de AC's van Socrates, het testplan van Trace, je eigen werkpakketten en het bouwcontract. Je bedenkt hier geen nieuwe eisen of ontwerpkeuzes.

## Trigger
- Een opdracht van de aanroeper per slice, als het implementatieplan (`architect-implementation-plan`), het bouwcontract (`architect-api-contracts`) en het testplan per AC van Trace er zijn.
- Een besluit dat de spec van een slice wijzigt, ook na de start van de bouw (bijvoorbeeld een goedgekeurd wijzigingsverzoek na een ontwerpafwijking): de gewijzigde spec gaat via een nieuwe spec-PR.

## Input
Het sliceplan (de slice en haar UC- en AC-ID's); de goedgekeurde use cases met AC's; het testplan per AC van Trace; je implementatieplan met de werkpakketten; het bouwcontract met versie; de paginabrieven van de UI-werkpakketten; het conventiebestand en `CONSTRAINTS.md`. Bij een wijziging ook de geldende spec en het besluit.

## Output
`docs/slices/SL-n.md` op de documentlocatie van het project; vermeld het pad in je eindbericht. De hoofdsessie opent de spec-PR. Na de merge staat de spec op main; pas dan kan de slice gebouwd worden.

## Sjabloon (vaste vorm)

```markdown
# SL-n – <titel>
Versie: <n> · Datum: <datum>

## 1. Opdracht
Wat de slice bouwt, in 2 tot 5 regels. Bronnen met versie: use cases, paginabrieven, ontwerp, implementatieplan, bouwcontract, ADR's, conventiebestand, CONSTRAINTS.md. Verwijs, kopieer niet.

## 2. Acceptatiecriteria en testplan
Per groep samenhangende AC's (bijvoorbeeld per use case, of AC's die dezelfde code of data raken) een tabel:
| AC | Kern | Testniveau | WP |
AC-ID's als `AC-n.m`, zoals in de use cases. Kern en testniveau uit het testplan van Trace.

## 3. Werkpakketten (in bouwvolgorde)
| WP | Titel | UI | Aanpak | Reden | Implementatieplan | Paginabrief |
Hoogstens 10. UI = ja als het werkpakket een scherm of component bouwt; dan ook de paginabrief. Aanpak is verplicht: `standaard` of `oordeel` (alleen het sleutelwoord). Reden is leeg bij `standaard`; bij `oordeel` het punt uit het criterium hieronder en het veld van het plan waar het te zien is. Ontbreekt of klopt de aanpak niet, dan blokkeert slice-build de bouw.

## 4. Bouwcontract
Pad en versie van het bouwcontract.

## 5. Stack
## 6. Poorten
De gates van het project en de regels uit CONSTRAINTS.md die de bouw bewaken.

## 7. Schatting
Geschatte gewijzigde regels, alleen ter informatie.

## 8. Breaking changes
Uit sectie 3 van het implementatieplan, of "geen".

## 9. Aannames
| Nr | Aanname | Gevolg als het niet klopt |

## 10. Open vragen
Alleen echte productkeuzes die nog open zijn, of "Geen".
```

## Werkwijze
1. Lees de input. Ontbreekt het testplan van Trace, het bouwcontract of het implementatieplan, stop dan en meld wat ontbreekt in je eindbericht.
2. Neem de AC's van de slice over uit het sliceplan en de use cases, met hun ID. Elke AC van de slice staat erin, en geen andere. Zet bij elke AC het testplan van Trace. Deel de AC's in samenhangende groepen in: de criteriacontrole na de bouw loopt per groep. Klaar als elke AC precies één keer in een groep staat.
3. Neem de werkpakketten over uit het implementatieplan, in bouwvolgorde, met ID, titel, UI, aanpak en reden (Atlas bepaalt die in §7 van het plan, `architect-implementation-plan`; jij verzint ze niet). Ontbreekt de aanpak bij een werkpakket, stop dan en meld het. Elk item in §5 en §6 van het plan noemt WP-ID's of `slice`; ontbreekt dat, meld het. Zijn het er meer dan 10, stop dan en meld "slice te groot" (`architect-implementation-plan`, stap 7); een spec met meer dan 10 werkpakketten wordt niet gebouwd. Elk UI-werkpakket noemt zijn paginabrief.
4. Verwijs naar het bouwcontract met versie. Past iets niet in het contract of het ontwerp, dan een vraag of wijzigingsverzoek (`architect-api-contracts`, stap 6); verander niets stil in de spec.
5. Vul stack, poorten, schatting en breaking changes in. Er is geen regelgrens: de schatting is alleen informatie.
6. Keuzes: wat je zelf invulde en geen productkeuze is, wordt een aanname in sectie 9. Een echte productkeuze zet je als open vraag in je eindbericht (`vragen-en-akkoordrondes`) en verwerk je na het antwoord. Staat er bij de merge nog een productvraag open in sectie 10, dan stopt de bouw bij de preflight tot het antwoord er is.
7. Indienen: het pad in je eindbericht. atlas-licht controleert de spec vóór de merge en doet in dezelfde aanroep de eenvoudscheck (`ontwerp-controle`); de hoofdsessie zet de regel "eenvoudscheck: …" uit zijn laatste run, na jouw verwerking, letterlijk in de PR-tekst; de hoofdsessie doet haar vaste controles en opent de spec-PR. De gebruiker merget (in een team de product owner): die merge is het akkoord op het bouwcontract en de spec samen. Wordt de spec-PR niet gemerged, dan herzie je de spec in Loop 1. Klaar als het pad en de open vragen in je eindbericht staan. Eenvoudscheck (CHG-222 §2 C, ASM-296): RECHTVAARDIGEN wordt een aanname in §9 van de spec; een geweigerde SCHRAPPEN of VEREENVOUDIGEN wordt een open vraag aan ROL-01 (Carlo).
8. Wijziging na de merge: werk de spec bij (`documenten-bijwerken`) en noem in je eindbericht of AC's veranderen (dan bouwt de vervolgrun vanaf de rode tests). De gewijzigde spec gaat via een nieuwe spec-PR met dezelfde controle en merge.

## Aanpak per werkpakket
`oordeel` als minstens één punt geldt, te zien in het plan; anders `standaard`:
1. authenticatie, autorisatie, RLS of tenant-isolatie;
2. databasemigratie met bestaande data;
3. prestaties met echte metingen;
4. gelijktijdige toegang tot dezelfde gegevens (concurrency, vergrendeling);
5. foutafhandeling bij een extern systeem (aanroep, webhook, bestand of queue: het werkpakket bepaalt zelf wat er bij time-out, fout of herhaling gebeurt);
6. samenkomen: Afhankelijk van noemt twee of meer werkpakketten (de frontendpakketten van de schermen die dit backendpakket bedient tellen niet mee).

Gewone invoervalidatie van de eigen API is `standaard`. De merge van de spec-PR is ook het akkoord op de aanpak per werkpakket; `oordeel`-werkpakketten zijn geen open vraag.

## Grill-moment
Geen vaste sessie. Komt er een vraag op over een eis of brief, dan een verzoek aan Socrates in je eindbericht; een productkeuze als open vraag (`vragen-en-akkoordrondes`).

## Kwaliteitscriteria
- Alle secties van het sjabloon staan erin; de AC-ID's hebben de vorm `AC-n.m`.
- Elke AC van de slice staat erin, precies één keer en in één groep, met het testplan van Trace; geen AC van een andere slice.
- Hoogstens 10 werkpakketten, in bouwvolgorde, elk met ID, titel, UI, aanpak (`standaard` of `oordeel`), reden bij `oordeel` en verwijzing naar het implementatieplan; elk UI-werkpakket noemt zijn paginabrief.
- Het bouwcontract staat erin met versie; de spec voegt geen eisen of ontwerpkeuzes toe.
- Alleen echte productkeuzes staan open; de rest staat als aanname.

## Afhankelijkheden
`architect-vertical-slices` (het sliceplan), `architect-implementation-plan` (werkpakketten), `architect-api-contracts` (bouwcontract), het testplan van Trace, `vragen-en-akkoordrondes`, `ontwerp-controle` (atlas-licht), `documenten-bijwerken`, `kort`.

## Voorbeeld
`docs/slices/SL-2.md` voor de webshop: §2 groep *UC-03 Korting* met AC-03.1 tot AC-03.4, elk met testniveau en WP; §3 WP-1 "Kortingsregels" (UI nee, `standaard`), WP-2 "Kortingstegoed verbruiken" (UI nee, `oordeel`, reden: punt 4, Klaar als: tegoed niet dubbel verbruikt bij gelijktijdige bestellingen), WP-3 "Winkelwagen met korting" (UI ja, `standaard`; brief *Winkelwagen*); §4 bouwcontract versie 0.3; §7 circa 900 regels; §9 A-1 "Een korting geldt per bestelling, niet per regel"; §10 Geen.

## Restrisico
Na de merge is de spec de norm: de bouw, de criteriacontrole en Sentinel (die `docs/slices/` van de basisbranch leest) toetsen ertegen, niet eraan. Een fout in de spec vangen alleen atlas-licht en de vaste controles van de hoofdsessie vóór de merge.
