---
name: slice-spec
description: Assembles per slice the spec `docs/slices/<slice-id>.md` in the fixed form slice-build reads (ACs with testplan, werkpakketten, bouwcontract, stack, poorten, schatting, aannames, open vragen). Merging the spec-PR is the akkoord on contract and spec together. Use per slice in Loop 1 after the implementatieplan, bouwcontract and Trace's testplan, and on a decision that changes a slice's spec.
---

# Slice-spec

Output to the user is Dutch; the spec template below stays Dutch.

> The paths in this skill are the default. If the project prescribes other places (CLAUDE.md, AGENTS.md, docs/README.md), follow the project. In Loop 1 you write only in the plan-werkmap (absolute path from the order), the contextverslag in `<werkmap>/.devloop/`; in the hoofdworktree you write nothing. All paths are relative to that folder.

## Goal
One spec `docs/slices/<slice-id>.md` per slice (`<slice-id>` literally from the sliceplan, without `SL-`; the build and the link in Jira look for that name) in a fixed form: the output of Loop 1 before the slice build; no backlog items, itemplan or plan-PR. The backlog-manager makes the epic and slice-taak in Jira; the slice-taak refers to this file. The slice-build workflow reads the fixed fields; Trace writes a failing test per AC from it and Neo builds the werkpakketten.

You own the fixed form. Take content from approved documents: Socrates's ACs, Trace's testplan, your own werkpakketten and the bouwcontract. You invent no new requirements or design choices here.

## Trigger
- A caller's order per slice, once the implementatieplan (`architect-implementation-plan`), bouwcontract (`architect-api-contracts`) and Trace's testplan per AC exist.
- A decision that changes a slice's spec, also after the build started (e.g. an approved wijzigingsverzoek after a design deviation): the changed spec goes via a new spec-PR.

## Input
The sliceplan (the slice and its UC and AC IDs); approved use cases with ACs; Trace's testplan per AC; your implementatieplan with the werkpakketten; the bouwcontract with version; the paginabrieven of the UI werkpakketten; the conventiebestand and `CONSTRAINTS.md`. For a change also the valid spec and the decision.

## Output
`docs/slices/<slice-id>.md` at the project's document location; give the path in your final message. The hoofdsessie commits, does her fixed checks, then atlas-licht checks the spec with the eenvoudscheck; the hoofdsessie opens the spec-PR from the planbranch with all documents the doorloop made or changed. After the merge the spec is on the basisbranch; only then can the slice be built.

## Template (fixed form)

```markdown
# <slice-id> – <titel>
Versie: <n> · Datum: <datum>

## 1. Opdracht
Wat de slice bouwt, in 2 tot 5 regels. Bronnen met pad en versie: sliceplan, use cases, paginabrieven, ontwerp, implementatieplan, bouwcontract (ook de inhoudshash), ADR's, conventiebestand, CONSTRAINTS.md. Verwijs, kopieer niet.

## 2. Acceptatiecriteria en testplan
Per groep samenhangende AC's (bijvoorbeeld per use case, of AC's die dezelfde code of data raken) een tabel:
| AC | Kern | Testniveau | WP |
AC-ID's als `AC-n.m`, zoals in de use cases. Kern en testniveau uit het testplan van Trace.

## 3. Werkpakketten (in bouwvolgorde)
| WP | Titel | UI | Aanpak | Reden | Afhankelijk van | Implementatieplan | Paginabrief |
Hoogstens 10. UI = ja als het werkpakket een scherm of component bouwt; dan ook de paginabrief. Aanpak is verplicht: `standaard` of `oordeel` (alleen het sleutelwoord). Reden is leeg bij `standaard`; bij `oordeel` het punt uit het criterium hieronder en het veld van het plan waar het te zien is. Ontbreekt of klopt de aanpak niet, dan blokkeert slice-build de bouw. Afhankelijk van: de WP-ID's van deze slice letterlijk uit het implementatieplan (zonder de reden), of `-`; alleen informatie, de bouwvolgorde blijft de volgorde van de tabel.

## 4. Bouwcontract
Pad en versie van het bouwcontract.

## 5. Stack
## 6. Poorten
De gates van het project en de regels uit CONSTRAINTS.md die de bouw bewaken.

## 7. Schatting
Totaal aan geschatte gewijzigde regels (som van Omvang uit het implementatieplan) en verwachte reviewdelen (regels gedeeld door 250, naar boven afgerond). Geen harde grens. Boven circa 4.000 regels ook het besluit van de gebruiker: splitsen of bewust zo laten.

## 8. Breaking changes
Uit sectie 3 van het implementatieplan, of "geen".

## 9. Aannames
| Nr | Aanname | Gevolg als het niet klopt |
Gaat een aanname over een wijziging aan een bestaand bestand of een pakket, dan staan in die ene regel het volledige pad vanaf de repo-root (of de pakketnaam) en de precieze wijziging.

## 10. Open vragen
Alleen echte productkeuzes die nog open zijn, of "Geen".

## 11. Vóór de start
Wat klaar moet zijn vóór de bouw. Elk onderdeel ingevuld of "Geen".

**Pakketten**
| WP | Pakket | Versie | Doel | Bijzonderheden |
Alleen nieuwe pakketten of een andere versie. Versie exact, geen bereik. Doel = het csproj of de map met package.json. Bijzonderheden = dev, override, licentie.

**Handelingen voor Carlo**
Wat alleen de eigenaar mag of kan: namen in .env.example, licentiemapping, containers, browser voor e2e. Alleen namen, nooit waarden.

**Bekende wijzigingen aan bestaande tests of checks**
| Bestand | Soort wijziging | Reden |
Per bestand één regel, met het volledige pad vanaf de repo-root en de precieze wijziging: de afzwakcontrole aanvaardt alleen wat hier precies staat.
```

## Steps
1. Read the input. If Trace's testplan, the bouwcontract or the implementatieplan is missing, stop and report what is missing in your final message.
2. Take the slice's ACs from the sliceplan and use cases, with their ID. Every AC of the slice is in it, and no other. Put Trace's testplan at each AC. Divide the ACs into coherent groups: the criteriacontrole after the build runs per group. Done when every AC is in exactly one group.
3. Take the werkpakketten from the implementatieplan, in build order, with ID, titel, UI, aanpak, reden and Afhankelijk van (Atlas decides those in §7 of the plan, `architect-implementation-plan`; you don't invent them). If a werkpakket lacks aanpak, stop and report. Every item in §5 and §6 of the plan names WP IDs or `slice`; if missing, report. If there are more than 10, stop and report "slice te groot" (`architect-implementation-plan`, step 7); a spec with more than 10 werkpakketten is not built. Every UI werkpakket names its paginabrief.
4. Refer to the bouwcontract with version. If something doesn't fit the contract or design, make a question or wijzigingsverzoek (`architect-api-contracts`, step 6); change nothing silently in the spec.
5. Fill in stack, poorten, schatting, breaking changes and §11 "Vóór de start". §11 comes from the plan (field Vóór de start per werkpakket): every new package or version, every action only the owner may or can do (names, never values), every known change to an existing test or check. If the plan lacks one (e.g. the exact version), first add it to the plan at the werkpakket; agents install nothing during the build, so what is missing here stops the run. There is no line limit, and the preflight never stops on the schatting. Above circa 4.000 lines you do ask an open question: split or deliberately leave as is, with your advice and a proposed cut. The answer is in §7 before the merge of the spec-PR, and the question is then gone from §10; on "splitsen" the route is `architect-vertical-slices`.
6. Choices: what you filled in yourself and isn't a product choice becomes an aanname in section 9. A real product choice goes as an open question in your final message (`vragen-en-akkoordrondes`) and you process it after the answer. If a product question is still open in section 10 at the merge, the build stops at the preflight until the answer is there; the question about size or splitting (step 5) is no product question and never stops it.
7. Submit: the path in your final message. The hoofdsessie commits, does her fixed checks, then atlas-licht checks the spec and does the eenvoudscheck in the same call (`ontwerp-controle`); the hoofdsessie opens the spec-PR from the planbranch with all documents the doorloop made or changed, and puts the line "eenvoudscheck: …" from atlas-licht's last run, after your processing, literally in the PR text. The user merges (in a team the product owner): that merge is the akkoord on bouwcontract and spec together, including the test changes in §11. If the spec-PR isn't merged, you revise the spec in Loop 1. Done when the path and open questions are in your final message. Eenvoudscheck (CHG-222 §2 C, ASM-296): RECHTVAARDIGEN becomes an aanname in §9 of the spec; a refused SCHRAPPEN or VEREENVOUDIGEN becomes an open vraag aan ROL-01 (Carlo).
8. Change after the merge: update the spec (`documenten-bijwerken`) and state in your final message whether ACs change (then the vervolgrun builds from the red tests). The changed spec goes via a new spec-PR with the same check and merge.

## Aanpak per werkpakket
`oordeel` if at least one point applies, visible in the plan; otherwise `standaard`:
1. authenticatie, autorisatie, RLS or tenant-isolatie;
2. databasemigratie met bestaande data;
3. prestaties met echte metingen;
4. gelijktijdige toegang tot dezelfde gegevens (concurrency, vergrendeling);
5. foutafhandeling bij een extern systeem (aanroep, webhook, bestand of queue: the werkpakket decides itself what happens on time-out, error or retry);
6. samenkomen: Afhankelijk van names two or more werkpakketten (the frontend pakketten of the screens this backend pakket serves don't count).

Ordinary input validation of the own API is `standaard`. Merging the spec-PR is also the akkoord on the aanpak per werkpakket; `oordeel` werkpakketten are not an open question.

## Grill-moment
No fixed session. A question about an eis or brief: a request to Socrates in your final message; a product choice as open question (`vragen-en-akkoordrondes`).

## Quality criteria
- All template sections are present; AC IDs have form `AC-n.m`.
- Every AC of the slice is in it, exactly once and in one group, with Trace's testplan; no AC of another slice.
- At most 10 werkpakketten, in build order, each with ID, titel, UI, aanpak (`standaard` or `oordeel`), reden for `oordeel`, Afhankelijk van as in the plan and reference to the implementatieplan; every UI werkpakket names its paginabrief.
- The bouwcontract is in with version; the spec adds no requirements or design choices.
- §7 has the total and the expected reviewdelen; above circa 4.000 lines the question is asked and, before the merge, the answer is in §7.
- §11 has all three parts, each filled in or "Geen", and matches the plan; no secret values. Every line in §9 and §11 about a file has its full path from the repo root.
- Only real product choices are open; the rest is an aanname.

## Dependencies
`architect-vertical-slices` (sliceplan), `architect-implementation-plan` (werkpakketten), `architect-api-contracts` (bouwcontract), Trace's testplan, `vragen-en-akkoordrondes`, `ontwerp-controle` (atlas-licht), `documenten-bijwerken`, `kort`.

## Example
`docs/slices/SL-2.md` for the webshop: §2 groep *UC-03 Korting* with AC-03.1 to AC-03.4, each with testniveau and WP; §3 WP-1 "Kortingsregels" (UI nee, `standaard`), WP-2 "Kortingstegoed verbruiken" (UI nee, `oordeel`, reden: punt 4, Klaar als: tegoed niet dubbel verbruikt bij gelijktijdige bestellingen), WP-3 "Winkelwagen met korting" (UI ja, `standaard`; brief *Winkelwagen*); §4 bouwcontract versie 0.3; §7 circa 900 regels, 4 reviewdelen; §9 A-1 "Een korting geldt per bestelling, niet per regel"; §10 Geen; §11 Pakketten: WP-3, `date-fns` 4.1.0, `apps/web`; Handelingen voor Carlo: Geen; Bekende wijzigingen: `apps/web/tests/cart.test.ts`, verwachte totaalprijs met korting, reden AC-03.1.

## Residual risk
After the merge the spec is the norm: the build, the criteriacontrole and Sentinel (which reads `docs/slices/` of the basisbranch) check against it; nothing checks the spec itself. An error in the spec is caught only by atlas-licht and the hoofdsessie's fixed checks before the merge.
