# PRC-03 – Akkoord-poort van de project owner
Status: procesniveau Goedgekeurd (2026-11-25, Carlo, B-43; start en einde gewijzigd met CHG-042, B-44); stappen Goedgekeurd (2026-11-25, Carlo, B-44, B-45; model 1.0.11); Loop 1 zoals doorgevoerd met CHG-087 (B-62); CHG-087 Goedgekeurd (2026-12-22, Carlo); CHG-088 Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf · Versie: 1.0.12

**Legenda.** PRC = proces · ACT = stap · G = beslispunt · GOV = akkoordmoment van Carlo · ROL / AGT = rol / agent · ASM = aanname · OPEN = open vraag · FND = bevinding · B = besluit van Carlo · "de poort" = het akkoord waarvoor PRC-03 wordt aangeroepen · eenvoudscheck = SCHRAPPEN, VEREENVOUDIGEN of RECHTVAARDIGEN per bevinding (dev-loop ACT-21.2).

## Doel en uitkomst
Een deliverable laten goedkeuren of afkeuren door ROL-01 (project owner) via korte vragen over de keuzes in de hoofdsessie, na controle door ROL-09 (controleur). Bij de slice-spec (GOV-18 – akkoord op de slice: spec-PR mergen) controleert AGT-10 (Atlas-licht) met de eenvoudscheck in dezelfde aanroep, vóór de spec-PR; het akkoord is de merge van de spec-PR (CHG-087, B-62). Tot CHG-087 toetste ROL-04 (systeemarchitect) bij GOV-18 de backlog-items (ASM-83, vervallen).

Herbruikbaar subproces, aangeroepen voor:
- GOV-10 (akkoord analysepakket);
- GOV-15 (akkoord richting: architectuur en ontwerpen);
- GOV-11 (akkoord technisch ontwerp volgens profiel);
- GOV-17 (akkoord voorlopig sliceplan);
- GOV-18 (akkoord op de slice: spec-PR mergen); GOV-06 (akkoord bouwcontract per slice) is daarin opgegaan (CHG-087);
- GOV-12 (akkoord wijzigingsverzoek of productkeuze).

## Trigger, start- en eindconditie
- **Trigger:** een maker dient een document of pakket in.
- **Start:** het document is ter goedkeuring ingediend. De controle vóór het akkoord is de eerste stap van de poort (CHG-042, B-44).
- **Einde:** een van de volgende uitkomsten:
  - Goedgekeurd: de maker zet de status. Week een antwoord af van het advies, dan gebeurt dat pas na de nacontrole (B-44, antwoord 3). Bij GOV-18 zet niemand een status: de hoofdsessie opent de spec-PR (ACT-02.69) en Carlo merget hem (CHG-087).
  - Afgekeurd naar PRC-05 (afkeuring en herziening). Bij GOV-12 is een afwijzing geen afkeuring: het document gaat terug naar PRC-04.
  - Escalatiebesluit (GOV-08 – escalatiebesluit van Carlo) na een vastgelopen controle.

## Eigenaar, rollen en systemen
- **Eigenaar:** ROL-01.
- **Lanes:**
  - ROL-01 en AGT-08 (hoofdsessie);
  - de maker: AGT-02 (agent Socrates) of AGT-03 (agent Atlas), ook bij GOV-18 (de slice-spec; tot CHG-087 AGT-08) (de rol per stap volgt in de RACI van ronde 3);
  - de controleur: AGT-09 (Socrates-licht) voor het werk van Socrates, AGT-10 (Atlas-licht) voor het werk van Atlas, bij GOV-18 met de eenvoudscheck (tot CHG-087 AGT-03).
- **Systemen:** Claude Code (vragendialoog met hoogstens 4 vragen, alleen in de hoofdsessie) en de klantrepo (document en stand, ASM-80; tijdens een doorloop de plan-werkmap, de stand in `<root>/.devloop/`; bij GOV-18 de spec-PR op GitHub).

## Input en output
- **Input:** het document of pakket, met de open vragen in het eindbericht van de maker.
- **Output:** een goedgekeurd document met status en datum en een bijgewerkte stand; of een afkeuring met reden; of een escalatiebesluit.

## Relatie met andere processen
- **Aangeroepen door:** PRC-01, PRC-02 en PRC-04 (bij GOV-12).
- **Roept aan:** PRC-05 bij afkeuring.
- **Escalatie:** GOV-08 vanuit dit proces (ACT-03.10).

## Activiteiten

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-03.1 | Document ter goedkeuring indienen | maker | document of pakket | document in de klantrepo; eindbericht met één open vraag per keuze en aanname, met advies | ACT-03.5 |
| ACT-03.5 | Controle laten uitvoeren | AGT-08 (ROL-02) | paden, open vragen | controleur gestart: AGT-09 voor Socrates, AGT-10 voor Atlas; bij de slice-spec AGT-10 met de spec, het implementatieplan, de open vragen van Atlas en `CONSTRAINTS.md`, met de eenvoudscheck in dezelfde aanroep; bij een pakket met een ontwerppagina eerst een commit van de pagina, haar map `controle/` en de modellen (ACT-02.64; CHG-088); rondes en voortgang in de stand | ACT-03.6 |
| ACT-03.6 | Controle uitvoeren | AGT-09 of AGT-10 (bij GOV-18 AGT-10 met de eenvoudscheck; rol ROL-09, bij GOV-18 ook dev-loop ROL-21) | document, vragen; bij GOV-18 ook `CONSTRAINTS.md` | "volledig gecontroleerd" of bevindingen per document. AGT-10 maakt een ontwerppagina nooit opnieuw: hij gebruikt de opgeleverde pagina en gaat met git na of ze actueel is; is ze dat niet, dan is dat een bevinding en maakt Atlas haar opnieuw (CHG-088). Bij GOV-18 met `ontwerp-controle`: ook of elk pad dat de spec noemt op de planbranch bestaat, of §11 (Vóór de start) gelijk is aan het plan, en de eenvoudscheck met de regel "eenvoudscheck: n schrappen, n vereenvoudigen, n te rechtvaardigen; onderengineering: ja of nee"; bevindingen naar AGT-03, een testplanrij naar AGT-31 (Trace); na elke wijziging van de spec opnieuw (CHG-087; tot CHG-087 toetste AGT-03 de items) | G-03.2 |
| ACT-03.7 | Bevindingen verwerken | maker | bevindingen | herzien document en vragen | ACT-03.5 |
| ACT-03.8 | Vragen aan de project owner stellen | AGT-08 | open vragen, uitslag | vragendialogen van hoogstens 4, aanbevolen optie eerst; loopt de dev-loop, dan als bericht in de sessie. Een open vraag houdt alleen tegen wat ervan afhangt (CHG-088) | ACT-03.2 |
| ACT-03.2 | Document beoordelen en besluiten | ROL-01 | vragen | het akkoord van de poort: antwoord per vraag (bij een pakket per document, ASM-26, ASM-37), een vraag of opmerking, of een afwijzing | G-03.4 |
| ACT-03.4 | Vraag of opmerking van Carlo beantwoorden | maker | vraag of opmerking (ASM-10 – vraag van Carlo is geen afkeuring) | antwoord; zo nodig aangepast document en nieuwe vragen | ACT-03.1 |
| ACT-03.9 | Antwoorden letterlijk teruggeven | AGT-08 | antwoorden | antwoorden met datum aan de maker; akkoord expliciet gemeld | ACT-03.3 |
| ACT-03.3 | Antwoorden verwerken | maker | antwoorden en akkoord; bij herstel de bevindingen van de nacontrole | document verwerkt; de status blijft nog staan | G-03.5 |
| ACT-03.12 | Verwerking laten nacontroleren | AGT-08 | afwijkende antwoorden, verwerkt document | controleur van de poort gestart | ACT-03.14 |
| ACT-03.14 | Verwerking nacontroleren | controleur van de poort (AGT-09, AGT-10; bij GOV-18 AGT-10, ook met de eenvoudscheck) | afwijkende antwoorden, verwerkt document | verwerking in orde, of bevindingen | G-03.7 |
| ACT-03.13 | Goedkeuring vastleggen | maker | verwerkt (en zo nodig nagecontroleerd) document | status Goedgekeurd (datum, Carlo); stand bijgewerkt. Bij de slice-spec zet niemand een status: na de verwerking volgen ACT-02.64 (commit), ACT-02.53 (vaste controles), opnieuw ACT-03.6 en dan ACT-02.69 (spec-PR); het akkoord is de merge door Carlo (CHG-087) | einde |
| ACT-03.10 | Vastgelopen controle voorleggen | AGT-08 | bevindingen van 2 controle- of nacontrolerondes zonder voortgang; bij GOV-18 ook een SCHRAPPEN of VEREENVOUDIGEN die Atlas weigert, als vraag aan Carlo vóór de spec-PR met beide standpunten (CHG-087) | opties voor Carlo, met beide standpunten | GOV-08 |
| ACT-03.11 | Besluit over de controle doorgeven | AGT-08 | besluit | telling van de rondes op 0; doorgaan, herzien of stoppen | **Na de controle vóór het akkoord:** doorgaan → ACT-03.8, herzien → ACT-03.7. **Na de nacontrole:** doorgaan → ACT-03.13, herzien → ACT-03.3. Stoppen → einde. |

## Beslissingen en goedkeuringen

| ID | Vraag | Uitkomsten | Bij afwijzing of afwijking |
| --- | --- | --- | --- |
| G-03.2 | Volledig gecontroleerd? (beslisser ROL-09) | ja → ACT-03.8 (bij GOV-18 alleen als er open vragen zijn, anders ACT-02.69) · nee → G-03.3 | — |
| G-03.3 | Controle naar Carlo? Bij GOV-18 ook: weigert Atlas een SCHRAPPEN of VEREENVOUDIGEN? (ROL-02) | nee → ACT-03.7 · ja → ACT-03.10 | Ja na 2 controlerondes achter elkaar zonder voortgang (ASM-90). **Bij GOV-18:** een geweigerde SCHRAPPEN of VEREENVOUDIGEN wordt een vraag aan Carlo met beide standpunten, vóór de spec-PR (dev-loop GOV-31); RECHTVAARDIGEN beantwoordt Atlas met een aanname in §9 van de spec, zonder vraag. De GOV-18-tak met toetsrondes en het laatste woord van Atlas (ASM-83) vervalt (CHG-087). |
| G-03.4 | Wat is de uitkomst? (ROL-01) | alle vragen beantwoord → ACT-03.9 · vraag of opmerking → ACT-03.4 · document afgewezen → PRC-05 | Een ander antwoord dan het advies is geen afwijzing (ASM-91). Een afgewezen wijzigingsverzoek of productkeuze (GOV-12) gaat niet naar PRC-05: het goedgekeurde document blijft ongewijzigd, en de vrager krijgt dat als antwoord (PRC-04, ACT-04.58). |
| G-03.5 | Levert de verwerking een nieuwe keuze op? (maker) | nee → G-03.6 · ja → ACT-03.1 met de nieuwe vraag | Geen afkeuring; de telling van PRC-05 loopt niet op (ASM-91). |
| G-03.6 | Week een antwoord van Carlo af van het advies? (ROL-02) | ja → ACT-03.12 (nacontrole) · nee → ACT-03.13 | B-44, antwoord 3 |
| G-03.7 | Is de verwerking in orde? (ROL-09) | ja → ACT-03.13 · nee → ACT-03.3 (herstel), daarna opnieuw G-03.5 | Na 2 nacontrolerondes achter elkaar zonder voortgang → ACT-03.10 (GOV-08), zoals ASM-90. |
| GOV-08 | Escalatiebesluit van Carlo (ROL-01) na een vastgelopen controle | besluit → ACT-03.11 | n.v.t. |

Het akkoord zelf (GOV-10, 11, 12, 15 of 17) is de beslissing van Carlo in ACT-03.2. Welk akkoord het is, hangt af van de poort die PRC-03 aanroept. Bij GOV-18 beantwoordt Carlo in ACT-03.2 de vragen; het akkoord zelf is de merge van de spec-PR (CHG-087).

## Uitzonderingen en loops
- **Controle-lus:** ACT-03.5 → 03.6 → G-03.2 → G-03.3 → 03.7 → 03.5. Uitgang: na 2 rondes zonder voortgang; bij GOV-18 ook een geweigerde SCHRAPPEN of VEREENVOUDIGEN. Na het besluit (ACT-03.11) begint de telling opnieuw.
- **Spec gewijzigd (GOV-18):** na elke wijziging van de spec opnieuw ACT-02.64, ACT-02.53 en ACT-03.6 met de eenvoudscheck, ook in de nacontrole; de PR-tekst krijgt de regel uit de laatste run (CHG-087).
- **Open vraag naast andere bevindingen (CHG-088):** bevindingen die los staan van de open vraag, gaan eerst terug naar de maker (ACT-03.7); daarna stelt de hoofdsessie de vraag. Alleen het werk dat van het antwoord afhangt, wacht. De spec-PR wacht wel op het antwoord.
- **Nacontrole-lus:** ACT-03.3 → G-03.5 → G-03.6 → ACT-03.12 → 03.14 → G-03.7 → 03.3. Dezelfde uitgang als de controle-lus. Na het besluit van Carlo gaat het verder bij de nacontrole: doorgaan is goedkeuring vastleggen (ACT-03.13), herzien is de verwerking herstellen (ACT-03.3).
- **Vraag van Carlo:** ACT-03.4 → ACT-03.1. Dit is geen afkeuring en geen ronde.
- **Nieuwe keuze na de antwoorden:** G-03.5 → ACT-03.1. Dit is geen afkeuring.
- **Pakket met meer makers** (GOV-15): elke maker dient zijn eigen document in, met een eigen controleur en een eigen oordeel (ASM-26). Het pakket is pas akkoord als elk document een oordeel heeft.
- **Carlo antwoordt niet:** de status blijft "wacht op antwoorden"; de melding bij openen noemt de open vragen (PRC-07, ACT-07.4).

## Tussendiagram

```mermaid
flowchart TB
  subgraph maker["Maker: AGT-02 of AGT-03 (bij GOV-18 AGT-03)"]
    A1["ACT-03.1 Document ter goedkeuring indienen"]
    A7["ACT-03.7 Bevindingen verwerken"]
    A4["ACT-03.4 Vraag of opmerking van Carlo beantwoorden"]
    A3["ACT-03.3 Antwoorden verwerken"]
    G5{"G-03.5 nieuwe keuze uit de verwerking?"}
    A13["ACT-03.13 Goedkeuring vastleggen"]
  end
  subgraph hs["AGT-08 Hoofdsessie (ROL-02)"]
    A5["ACT-03.5 Controle laten uitvoeren"]
    G3{"G-03.3 controle naar Carlo?"}
    A8["ACT-03.8 Vragen aan de project owner stellen"]
    A9["ACT-03.9 Antwoorden letterlijk teruggeven"]
    G6{"G-03.6 antwoord afwijkend van advies?"}
    A12["ACT-03.12 Verwerking laten nacontroleren"]
    A10["ACT-03.10 Vastgelopen controle voorleggen"]
    A11["ACT-03.11 Besluit over de controle doorgeven"]
  end
  subgraph ctl["Controleur: AGT-09 of AGT-10 (bij GOV-18 AGT-10 met eenvoudscheck)"]
    A6["ACT-03.6 Controle uitvoeren"]
    G2{"G-03.2 volledig gecontroleerd?"}
    A14["ACT-03.14 Verwerking nacontroleren"]
    G7{"G-03.7 verwerking in orde?"}
  end
  subgraph carlo["ROL-01 Carlo"]
    A2["ACT-03.2 Document beoordelen en besluiten (akkoord van de poort)"]
    G4{"G-03.4 uitkomst van de beoordeling?"}
    GOV08{{"GOV-08 Escalatiebesluit van Carlo"}}
  end

  S(["Document ter goedkeuring"]) --> A1 --> A5 --> A6 --> G2
  G2 -- ja --> A8 --> A2 --> G4
  G2 -. "GOV-18 zonder open vragen" .-> PR(["ACT-02.69 spec-PR; akkoord = merge door Carlo"])
  G2 -- nee --> G3
  G3 -- nee --> A7 -. herzien .-> A5
  G3 -- ja --> A10 --> GOV08 --> A11
  A11 -- "controle: doorgaan" --> A8
  A11 -. "controle: herzien" .-> A7
  A11 -- "nacontrole: doorgaan" --> A13
  A11 -. "nacontrole: herzien" .-> A3
  A11 -- stoppen --> X(["Gestopt"])
  G4 -- alle vragen beantwoord --> A9 --> A3 --> G5
  G4 -. vraag of opmerking .-> A4 -.-> A1
  G4 -- afgewezen --> R(["Naar PRC-05; bij GOV-12 terug naar PRC-04"])
  G5 -. ja: nieuwe vraag .-> A1
  G5 -- nee --> G6
  G6 -- nee --> A13
  G6 -- ja --> A12 --> A14 --> G7
  G7 -- ja --> A13
  G7 -. nee: herstel .-> A3
  G7 -. 2 rondes zonder voortgang .-> A10
  A13 --> E(["Goedgekeurd; bij GOV-18: ACT-02.64, 02.53, opnieuw ACT-03.6, dan ACT-02.69"])
```

## Interactiediagram

Status: Goedgekeurd als weergave van model 1.0 (2026-11-25, Carlo, B-51; opgezet in 1.0.23, CHG-064). Afgeleide weergave van de goedgekeurde stappen en beslispunten hierboven en van het communicatiemodel (K1 t/m K10); geen nieuwe inhoud. Bij een verschil gelden de tabellen hierboven. Kolommen en pijlen als in PRC-01. De maker is als Socrates getekend; voor Atlas zijn de berichten gelijk.

```mermaid
sequenceDiagram
  participant C as Carlo
  participant H as Hoofdsessie
  participant S as Socrates
  participant A as Atlas
  participant K as Controleurs
  Note over S,A: de maker is Socrates of Atlas (hier Socrates getekend). Bij GOV-18 is Atlas de maker en atlas-licht de controleur, met de eenvoudscheck, en het akkoord is de merge van de spec-PR (CHG-087)
  S-->>H: ACT-03.1 document ter goedkeuring, paden en open vragen met advies (K2, K5)
  loop G-03.2 controle tot volledig gecontroleerd
    H->>K: ACT-03.5 controle laten uitvoeren, leest document en open vragen (K1, K5)
    Note over H: Document: controlerondes met of zonder voortgang in de stand (.devloop/stand-van-de-keten.md in de root, tot CHG-087 docs/stand-van-de-keten.md)
    K-->>H: ACT-03.6 volledig gecontroleerd of bevindingen (K2)
    H->>S: ACT-03.7 bevindingen verwerken (K3)
    Note over S: Document: herzien document en vragen
    Note over H: bevindingen los van een open vraag gaan eerst terug, de vraag houdt alleen tegen wat ervan afhangt
  end
  opt G-03.3 2 controlerondes zonder voortgang
    H->>C: ACT-03.10 vastgelopen controle voorleggen met opties (K4)
    C-->>H: GOV-08 besluit, doorgaan, herzien of stoppen
    H->>S: ACT-03.11 besluit doorgeven, telling op 0 (K3)
  end
  H->>C: ACT-03.8 vragen, hoogstens 4 per dialoog, aanbevolen optie eerst (K4)
  Note over C: ACT-03.2 document beoordelen en besluiten (G-03.4)
  alt alle vragen beantwoord
    C-->>H: ACT-03.2 antwoorden
    H->>S: ACT-03.9 antwoorden letterlijk terug, met datum (K3)
    Note over S: ACT-03.3 antwoorden verwerken. G-03.5 een nieuwe keuze, dan terug naar ACT-03.1
    opt G-03.6 antwoord wijkt af van het advies
      loop G-03.7 nacontrole tot de verwerking in orde is
        H->>K: ACT-03.12 verwerking laten nacontroleren (K1)
        K-->>H: ACT-03.14 in orde of bevindingen (K2)
        H->>S: ACT-03.14 bij bevindingen herstel in ACT-03.3 (K3)
      end
      Note over H,K: 2 nacontrolerondes zonder voortgang, dan ACT-03.10 en GOV-08
    end
    Note over H,S: ACT-03.13 status Goedgekeurd door de maker, stand bijgewerkt door de hoofdsessie (K5)
    Note over H,S: Document: status Goedgekeurd met datum in het document, in de stand het akkoord met datum, document en versie, de letterlijke vragen en antwoorden en of er een nacontrole was (.devloop/stand-van-de-keten.md in de root). Bij GOV-18 geen status: spec-PR (ACT-02.69), Carlo merget
  else vraag of opmerking
    C-->>H: ACT-03.2 vraag of opmerking
    H->>S: ACT-03.4 beantwoorden, dan opnieuw ACT-03.1 (K3)
  else afgewezen
    C-->>H: ACT-03.2 afgewezen met reden
    H->>S: ACT-03.2 naar PRC-05, bij GOV-12 terug naar PRC-04 (K3)
  end
```

## Aannames en open vragen
- **Bevestigd** (B-43, B-44):
  - ASM-10, ASM-26, ASM-37, ASM-80;
  - ASM-90;
  - ASM-91, met de nacontrole.
- **Vervallen met CHG-087 (B-62):** ASM-83 (toets van de backlog-items door Atlas, met zijn laatste woord).
- **Open:** OPEN-37 (akkoord vastleggen zonder kaart, ronde 3).
- **Bekende risico's:** FND-093 (akkoord zonder eigen bewijs), FND-098 (toets van backlog-items alleen op verzoek) en FND-107 (Atlas leest Jira niet; bij GOV-18 leest hij het concept, B-58); FND-098 en FND-107 gaan over de toets van items, die met CHG-087 vervalt.

## Wijzigingshistorie

| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0.5 | 2026-11-25 | Eerste procesbeschrijving in model 1.0 (CHG-041), op basis van 0.18 `prc-03.md`. | AGT-02 |
| 1.0.6 | 2026-11-25 | Na de controles (CHG-043): G-03.3 volgens ASM-90 en de regel van Atlas; ACT-03.6 met de uitkomst van Atlas; telling op 0 na ACT-03.11; één afwijzingsroute bij GOV-12; geen "GOV-xx" meer; naam ACT-03.4 volgens 0.18. | AGT-02 |
| 1.0.7 | 2026-11-25 | Laatste woord van Atlas bij G-03.3 (CHG-044). | AGT-02 |
| 1.0.8 | 2026-11-25 | Laatste woord van Atlas als vraag 17 (CHG-045). | AGT-02 |
| 1.0.9 | 2026-11-25 | Antwoorden van ronde 2 verwerkt (CHG-046, B-44): nacontrole van afwijkende antwoorden (antwoord 3). ACT-03.3 heet "Antwoorden verwerken"; nieuw zijn ACT-03.12, ACT-03.13, ACT-03.14, G-03.6 en G-03.7. Start en einde volgen CHG-042. | AGT-02 |
| 1.0.10 | 2026-11-25 | Na de nacontrole door socrates-licht (CHG-047): ACT-03.11 heeft een aparte route na een vastgelopen nacontrole (doorgaan → ACT-03.13, herzien → ACT-03.3), ook in het diagram. De nacontrole bij GOV-18 doet Atlas (ASM-83). | AGT-02 |
| 1.0.23 | 2026-11-25 | Sectie "Interactiediagram" toegevoegd (CHG-064, Concept): afgeleide weergave op verzoek van Carlo; stappen en beslispunten ongewijzigd. | AGT-02 |
| 1.0.25 | 2026-11-25 | Interactiediagram: de stand en het herziene document als "Document:"-notities, en wat de controleur leest (CHG-067, alleen weergave). | AGT-02 |
| 1.0 | 2026-11-25 | Model 1.0 Goedgekeurd (Carlo, B-51; CHG-071). | AGT-02 |
| 1.0 (CHG-081) | 2026-12-11 | FND-107 bij de risico's (B-58); kop "K1 t/m K10". Stappen ongewijzigd. Opmerking, niet gewijzigd: ACT-03.6 verwijst voor de toets naar `architect-implementation-plan` r.194; de toets staat nu op r.196. | AGT-02 |
| 1.0.11 (CHG-082) | 2026-12-15 | "Carlo antwoordt niet": de melding bij openen noemt de open vragen (B-59; de dagstart is vervallen). Stappen ongewijzigd. | AGT-02 |
| 1.0.11 (CHG-087) | 2026-12-22 | Loop 1 zoals doorgevoerd (B-62): bij GOV-18 (nu: spec-PR mergen) is Atlas de maker en controleert AGT-10 met de eenvoudscheck vóór de spec-PR; de toets van items door Atlas (ASM-83) en GOV-06 vervallen; doel, aanroepen, einde, lanes, ACT-03.5, 03.6, 03.13, 03.14, 03.10, G-03.2, 03.3, 03.7, loops, beide diagrammen, aannames. Alleen weergave van het register. | AGT-02 |
| 1.0.12 (CHG-088) | 2026-12-26 | Loop 1 volgt dev-loop CHG-227 (B-63, doorlopende go; Carlo evalueert achteraf): atlas-licht maakt een ontwerppagina niet opnieuw en de hoofdsessie legt haar eerst vast (ACT-03.5, 03.6); een open vraag houdt alleen tegen wat ervan afhangt (ACT-03.8, uitzondering, interactiediagram); §11 van de spec gelijk aan het plan (ACT-03.6). | AGT-02 |
