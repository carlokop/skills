# ADR-010: Jira als enige bron van het itemplan, met vingerafdruk, en het werkmiddel `itemplan`

**Status:** Geaccepteerd (2026-12-17, Carlo; ja op vier vragen, zie "Besluiten van Carlo"). Opgesteld door Atlas. Rust op [voorstel-chg-215.md](../organisatie/voorstel-chg-215.md) v0.9 (Goedgekeurd 2026-12-17): §3a, §5 (rij ADR-010), §6, §7.1, §8, §9.1, §9.4, §11 (ASM-132, 133, 136, 139, 147, 148, 152, 153, 256, 257, 259, 261) en §13 punt 4. Daarnaast op de proef OPEN-237 ([2026-12-17-proef-open-237.md](../organisatie/controle/2026-12-17-proef-open-237.md)). Bouwspecificatie: [werkmiddelen-staging/itemplan/SPEC.md](../werkmiddelen-staging/itemplan/SPEC.md).

**Context:** Carlo koos Jira als enige bron van de inhoud van een item (CHG-215 vraag 2 "nee"), met een vingerafdruk in het GOV-18-commentaar. Per taak staan de afhankelijkheden als tekst in Jira (vraag 3).

De proef OPEN-237 liep alleen via de Atlassian MCP met `contentFormat: markdown`. Ze laat zien:
- het YAML-codeblok komt byte-gelijk terug;
- twee keer lezen geeft dezelfde tekst;
- opnieuw opslaan geeft ook dezelfde tekst (vast punt). Dat is op het oog vergeleken, niet byte voor byte;
- tekst buiten codeblokken wordt genormaliseerd:
  - cosmetisch: `|---|` → `| --- |`, `*x*` → `_x_`, `__x__` → `**x**`, en in een geneste lijst `-` → `*`, met andere inspringing en lege regels;
  - inhoudelijk: `2*3*4` → `2_3_4` en `&amp;` → `&`;
- de MCP-tool accepteert hoogstens 32.000 tekens (Jira zelf 32.767). Een groter item is niet getest.

## Besluiten van Carlo (2026-12-17)
Alle vier met "ja", volgens advies:
1. Tekengrens: een waarschuwing vanaf 20.000 tekens, een blokkade boven 30.000 (besluit 7).
2. Ontbreekt de lokale goedgekeurde kopie, dan wordt de taak geparkeerd tot Carlo "huidige tekst accepteren" kiest (besluit 2).
3. Inspringing, lege regels en het soort opsommingsteken in vrije tekst tellen bij de vergelijking niet mee (besluit 3).
4. Elk item zonder voorganger heeft de regel "Afhankelijk van: geen" (besluit 5).

## Besluit
1. **Bron.** De beschrijving van het item in Jira is de enige bron van het itemplan. Daaronder valt: het ontwerp per taak, het taakplan, de extra DoD, de subtaken, "Afhankelijk van" en testplan deel A.
   - Tot GOV-18 staat het itemconcept in `.devloop/plan-<slice>/` (buiten git).
   - In de repo komen geen itembestanden.
   - Lezen en schrijven gaat alleen via de MCP met `contentFormat: markdown`, het kanaal van de proef. Een ander kanaal (REST, ADF) is niet getoetst en valt buiten dit besluit.
2. **Vingerafdruk.** De vingerafdruk is de sha256 over de genormaliseerde beschrijving (besluit 3), zoals die uit Jira is teruggelezen.
   - Alleen de beschrijving telt. Titel, velden, labels, koppelingen en commentaren (Reviewverzoek, Reviewuitkomst, besluiten, stapcommentaren) vallen erbuiten. Zo verandert het werk van de loop de vingerafdruk niet.
   - **Twee ankers:**
     - het GOV-18-commentaar "AC, pakketten en model goedgekeurd <datum> (GOV-18); vingerafdruk <sha256>", zichtbaar voor Carlo;
     - een lokale kopie `.devloop/<epic>/goedgekeurd/<item-ID>.md` in de hoofdworktree, met de genormaliseerde tekst. De vingerafdruk is de sha256 van dat bestand.

     De kopie staat buiten de plan-werkmap en buiten `.devloop/plan-<slice>/`, zodat ACT-02.67 haar niet opruimt.
   - **Brief alleen bij gelijke waarden.** `itemplan brief` maakt alleen een taakbrief als drie waarden gelijk zijn: de huidige vingerafdruk, die uit het laatste commentaar met een vingerafdruk, en die van de lokale kopie. Anders parkeert XP23 de taak met een harde vraag (ACT-37.7).
     - Verschillen commentaar en lokale kopie, dan volgt ook een melding (§13).
     - Ontbreekt de lokale kopie, dan wordt de taak geparkeerd tot Carlo "huidige tekst accepteren" kiest (besluit Carlo 2).
   - **Huidige tekst accepteren (vraag 18).** `brief` toont het verschil met de lokale kopie, en Carlo ziet dat. Na zijn akkoord:
     1. AGT-32 plaatst het commentaar "tekst geaccepteerd <datum>; vingerafdruk <sha256>";
     2. `itemplan vergelijk --accepteer` schrijft de nieuwe lokale kopie, maar alleen als de tekst nog die vingerafdruk heeft.
3. **Normalisatie, afgeleid uit de proef.**
   - **Binnen omheinde codeblokken** (```` ``` ````, `~~~`) worden alleen regeleinden gelijkgetrokken. Het YAML-blok moet byte-gelijk zijn.
   - **Buiten codeblokken en inline code** worden de cosmetische wijzigingen uit de proef gelijkgetrokken, plus witruimte (precieze regels in SPEC §5):
     - regeleinden;
     - witruimte aan het begin en eind van een regel;
     - lege regels;
     - opsommingsteken `*` en `+` → `-`;
     - de scheidingsregel van een tabel;
     - `__x__` → `**x**` en `*x*` → `_x_`, alleen als het niet midden in een woord staat.
   - **Inhoudelijke wijzigingen** worden niet gelijkgetrokken: `&amp;` tegenover `&`, en `*` of `_` midden in een woord. In ACT-02.61 toont `itemplan vergelijk` ze als afwijking, en Morpheus zet de technische tekst tussen backticks (eis 2 van de proef).
   - De vergelijking en de vingerafdruk gebruiken dezelfde normalisatie. Inspringing, lege regels en het soort opsommingsteken tellen niet mee (besluit Carlo 3).
4. **Machinegegevens.** Alles wat een werkmiddel leest, staat in precies één ```` ```yaml ````-blok, in een beperkte vorm (SPEC §4.2). Elke andere vorm is "niet machineleesbaar" (ACT-02.54). Er komt geen externe YAML-bibliotheek.
5. **Afhankelijkheden.** De regels "Afhankelijk van: <item-ID> – <reden>" in de beschrijving zijn leidend, want ze vallen onder de vingerafdruk (ASM-152). Zonder voorganger staat er "Afhankelijk van: geen" (besluit Carlo 4).
   - In ACT-02.60 leidt AGT-12 (model 1.0; in de dev-loop AGT-32) de koppelingen "wordt geblokkeerd door" ervan af, ook tussen epics.
   - `itemplan graaf` controleert of tekst en koppelingen gelijk zijn (ACT-02.61, PRC-30 X10).
   - Er is geen rangnummer.
   - Het graafbestand bij het sliceplan is naslag: `itemplan graaf` maakt het uit de concepten, en ACT-02.54 controleert of het gelijk is.
   - Item-ID en Jira-key worden gekoppeld via de titel. Die begint met het item-ID, gevolgd door " – " (U+2013).
6. **Hotspots en overlap.**
   - Raken twee taken dezelfde serie-hotspot, dan moet er een pad tussen hen in de graaf zijn. "Mag parallel met" helpt dan niet.
   - Een ander gedeeld bestand vraagt een afhankelijkheid of een regel "Mag parallel met: <item-ID> – <reden>".
   - ACT-37.2 vervalt. Onvoorziene overlap wordt een mergeconflict (ASM-257).
   - Hotspots zijn globs: `**` dekt nul of meer tussenmappen, en een patroon zonder `/` toetst op de bestandsnaam.
   - De serie-lijst staat ingebouwd in het werkmiddel (ASM-139, §13), en een projectbestand kan haar aanvullen.
7. **Tekengrens.** Er wordt geteld in UTF-16-eenheden van de beschrijving.
   - Een waarschuwing vanaf 20.000 en een blokkade boven 30.000 (besluit Carlo 1).
   - Bij een blokkade volgt de route van G-02.17: eerst verwijzingen naar het model in plaats van overgenomen tekst, daarna opsplitsen in ACT-02.9.
   - De marge tot de MCP-grens van 32.000 vangt de verlenging door Jira op; in de proef was die +0,6 %.
   - De waarden staan als constanten in het werkmiddel.
8. **Terugval op itembestanden (ASM-153).**
   - **Vervalt zolang de proef geldt.** Volgens het antwoord van Carlo op vraag 17 geldt de terugval alleen als OPEN-237 mislukt, en de proef is geslaagd. `itemplan` bevat hem daarom niet.
   - **Mislukt een latere proef** (bijvoorbeeld na een wijziging van Jira of de MCP), dan is via een CHG nodig:
     - een melding aan Carlo;
     - `"itembron": "itembestand"` in `.devloop/jira.json`;
     - itembestanden in de plan-werkmap (ACT-02.11), die meegaan op de planbranch;
     - `brief` die het item leest met `git show <basis-sha>:<pad>`, zonder vingerafdruk;
     - `vergelijk` die Jira tegen het itembestand legt;
     - een review en herreview door Sentinel;
     - een aanvulling op ADR-009 (de basis-sha en de plek van de itembestanden).
9. **Werkmiddel `itemplan`.** Het heeft drie opdrachten: `graaf`, `vergelijk` en `brief`. Het is Python 3 met alleen de standaardbibliotheek, en draait als `python3 -I`, zonder subprocess en zonder netwerk. Het geeft JSON-uitvoer en de exitcodes 0/1/2.
   - Het schrijft niet in Jira of git. Het schrijft alleen de taakbrief, het graafbestand en de lokale kopie.
   - Morpheus draait alleen `graaf`. AGT-08 draait alle drie de opdrachten. AGT-32 (in Loop 1 AGT-12) levert de exports en draait `itemplan` niet.
   - De taakbrief heeft een kopblok dat de gate-runner leest (`controlecommando`). De bouwer krijgt geen deel A, Trace wel (ASM-259).
10. **Grens met Morpheus.** Morpheus neemt de klassen en methoden over uit het ontwerpklassediagram, met een verwijzing. Nieuwe publieke methoden gaan eerst naar Atlas (ASM-133, ASM-147), en er komt geen nieuw publiek contract. `itemplan` toetst alleen de vorm: sjabloon, graaf, grens, allowlists en testrijen. De inhoud toetst Atlas in PRC-03.

## Gevolgen
- \+ Eén bron per gegeven. Een wijziging na GOV-18 valt altijd op, want elk verschil verandert de vingerafdruk.
- \+ Het werk van de loop in commentaren en velden verandert de vingerafdruk niet.
- \+ Afhankelijkheden zijn controleerbaar: ACT-02.61 vangt een omgekeerde of ontbrekende koppeling af (ASM-261).
- − De vergelijking ziet bepaalde verschillen niet: de diepte van een lijst, alinea-grenzen en het soort opsommingsteken. De machinegegevens staan wel exact in het YAML-blok.
- − Morpheus moet technische tekst buiten het YAML-blok tussen backticks zetten. Anders volgt in ACT-02.61 een afwijking, en dus een ronde extra.
- − Gaat `.devloop/<epic>/goedgekeurd/` verloren, dan worden alle taken van dat epic geparkeerd tot Carlo per taak "huidige tekst accepteren" kiest.
- − De lokale kopie is toestand, geen rapport. Ze wordt overschreven bij GOV-18 en na "huidige tekst accepteren"; de geschiedenis staat in de Jira-commentaren. Dit is een uitzondering op "nooit overschrijven" (`local-files.md`). Hetzelfde geldt voor de exports `item.md` en `graaf.json`: een export is geen bron, en een nieuwe export vervangt hem.

## Risico's
- **Overtypen door AGT-32.** AGT-32 typt de tekst uit de MCP over in `item.md` en `graaf.json`.
  - Een overtypfout geeft een onterechte afwijking, en de taak wordt geparkeerd. Een onopgemerkte wijziging levert dat nooit op.
  - Opnieuw exporteren vóór de harde vraag van XP23 zou dit opvangen, maar wijzigt het goedgekeurde XP23. Daarom zit het niet in dit besluit.
- **Andere conversie door Jira.** Een latere wijziging van Jira of de MCP kan de conversie veranderen. Dan klopt geen enkele vingerafdruk meer: alle taken worden geparkeerd, maar er wordt niets fout gebouwd. Herstel: de proef opnieuw doen, en anders besluit 8.
- **Grens niet getest.** De grens boven 32.000 tekens is niet getest.
- **Wissel naar een symlink (Sentinel P3-4, geaccepteerd).** Tussen de controle en het gebruik kan `goedgekeurd/`, of een map hoger in het pad (`.devloop`, `<epic>`), door een symlink worden vervangen. De lokale kopie komt dan elders terecht. Dit risico is geaccepteerd, want misbruik vraagt lokaal schrijfrecht op `.devloop/<epic>/`, en wie dat heeft, kan de kopie ook rechtstreeks vervalsen. Carlo heeft dit risico op 2026-12-17 bevestigd als geaccepteerd.
- **Rekentijd van de graaf (Sentinel H-1 en H-6), afgedekt.** Het risico is pas afgedekt met drie grenzen samen: 50 ingangen per item, 1.000 ingangen per graaf (daarboven een invoerfout vóór de overlapcontrole) en 512 tekens per ingang (langer geeft `item_ongeldig`, en het item doet niet mee in de overlap). Met alleen de eerste twee kon één heel lange glob de vergelijking nog lang laten duren. Restpunt H-7 (Sentinel ronde 4, P3): de zwaarste invoer binnen alle grenzen (opzettelijk, 20 items × 50 globs van ±500 tekens zonder voorvoegsel) kan nog tientallen minuten duren; alleen DoS, er wordt niets geschreven. De time-out van de aanroeper (Bash, hoogstens 10 min) vangt dit op. Aanvaard door de hoofdsessie; een werkbudget in `graaf_controles` kan later als het in de praktijk optreedt. Met alle drie blijft de rekentijd ook bij globs zonder voorvoegsel ruim onder 5 s (SPEC T-58, T-61). Een realistische slice blijft ver onder deze grenzen. Een time-out bij de aanroeper blijft aanbevolen.
- **Restrisico "geen plan" (Sentinel H-3).** `brief` geeft nog `geen_plan` (en dus een taak zonder GOV-18-plan, ACT-31.3) als iemand in Jira drie dingen doet: het GOV-18-commentaar verwijderen, de titel zo wijzigen dat er geen item-ID meer in staat (of een ID zonder lokale kopie), én het yaml-blok breken. Dat vraagt het recht om commentaar te verwijderen, plus drie zichtbare wijzigingen. Dit restrisico is aanvaard door Carlo (2026-12-17).
- **Sjabloon niet in Jira geproefd.** Het itemsjabloon (SPEC §4: regels met "Afhankelijk van" met lege regels ertussen, koppen `## …`, de tabel van deel A, de beperkte YAML) is nog niet door Jira heen en terug geweest. Vóór de eerste echte slice volgt een korte proef: één item volgens het sjabloon opslaan, twee keer teruglezen, en `vergelijk` en `graaf --export` erop draaien.

## Alternatieven
- **Itembestanden in de repo als bron** (advies bij vraag 2): afgewezen door Carlo.
- **Vingerafdruk over de ruwe Jira-tekst, zonder normalisatie:** dan parkeert elke afwijking in witruimte of regeleinde bij het overtypen door AGT-32 de taak onterecht. Afgewezen.
- **Vingerafdruk over het concept:** past nooit op de Jira-tekst, want Jira normaliseert. Afgewezen.
- **Ook `&amp;` en `*` midden in een woord gelijktrekken:** dat verbergt een echte wijziging. Afgewezen; daarom backticks.
- **Koppelingen leidend:** die vallen niet onder de vingerafdruk, dus een stille wijziging blijft onopgemerkt (vraag 3, ASM-152). Afgewezen.
- **Commentaren in de vingerafdruk:** dan breekt elke Reviewuitkomst de vingerafdruk. Afgewezen.
- **Alleen het Jira-commentaar als anker:** wie in Jira kan schrijven, kan na een bewerking een passend commentaar plaatsen, en Carlo kan het verschil niet zien. Afgewezen.
- **PyYAML:** een extern pakket, terwijl de werkmiddelen alleen de standaardbibliotheek gebruiken. Afgewezen.

## Verhouding tot ADR-007, ADR-008 en ADR-009
- **ADR-007:** geen wijziging. Het item in Jira hoort niet bij de norm van design-drift (CHG-215 §9.1). `itemplan` krijgt, net als elk werkmiddel, een review en herreview door Sentinel vóór de installatie (§13 punt 4).
- **ADR-008:** geen wijziging; `itemplan` raakt geen branches.
- **ADR-009:** voor `itemplan` niets nodig zolang de terugval vervalt (besluit 8).

## Mee te nemen bij de doorvoer
1. De terugval (ASM-153) blijft voorwaardelijk, net als de terugvalonderdelen in CHG-215 §13 punt 4, XP23 en ACT-37.17. Ze worden alleen gebouwd als een latere proef mislukt (besluit 8).
2. De serie-lijst in `stack-dotnet` en `stack-nextjs` is gelijk aan SPEC §3.5.
3. In M1 meldt AGT-32 de sha uit het laatste commentaar met een vingerafdruk (of `geen`) en de Jira-titel (voor `brief --titel`, SPEC §6.3). Dit komt in `jira-taakstroom`, in CHG-215 §9.5 (M1) en bij ACT-37.17.
4. `goedkeuring_gebruiker` heeft in de brief een vaste waarde (SPEC §6.4). Dit komt in `task-brief` en `dev-loop-orchestration`.
