# Modelcontrole eindontwerp (stap 6a), 2026-12-15

**Scope:** `docs/dev-loop/organisatie/eindontwerp.html` (één pagina voor Loop 1 en de dev-loop). Bron: dev-loop register 0.9 (Goedgekeurd 2026-12-14, B-200, B-201) met PRC-30..36; model 1.0 `organisatie/register.yaml` met CHG-082 (B-59) en PRC-01..07. Alleen de checks voor het eindontwerp en de daarvoor nodige structuurchecks; de modellen zelf zijn al gecontroleerd en goedgekeurd.
**Door:** Socrates (AGT-02), `bpmn-modelcontrole`.

## Checks

| Check | Resultaat | Bewijs |
|---|---|---|
| Elk ACT-ID uit de goedgekeurde modellen staat precies één keer in de gegevens van de pagina | voldoet | dev-loop 144 (98 geldend in `ACTS09`, 46 vervallen in `VV`; register 73 uit pakket 1 + 71 uit CHG-208); model 1.0 88 (85 in `ACTS10`, ACT-07.1..07.3 in `VV`). Geen ID in twee lijsten. Een ACT kan in meer diagrammen als verwijzing staan (ACT-35.3 in PRC-30 en PRC-35) |
| Elk GOV-ID precies één keer | voldoet | `GOVL`: 12 dev-loop (GOV-31, 32, 37, 38, 39, 42..48) en 9 model 1.0 (GOV-06, 07, 08, 10, 11, 12, 15, 17, 18) |
| Elk geldend ACT- en GOV-ID staat in een diagram | voldoet | elke geldende ACT is een knoop; GOV-07, 31, 32, 42, 43, 45, 46, 47 via de taak van Carlo (ACT-02.2, 21.3, 21.4, 21.7, 29.5, 27.4, 21.6), de rest als akkoordknoop. GOV-39 en GOV-44 (vervallen) alleen in de tabel |
| Status en versie per proces komen overeen met het register | voldoet | `PR` in de pagina tegen `processen:` in beide registers (PRC-01 1.0.9 … PRC-07 1.0.12; PRC-30, 31, 36 1.0; PRC-32..35 1.1; PRC-21, 25, 27, 29 pakket 1 zonder versie) |
| Skillstatus komt overeen met het register | voldoet | `SK` met twee kolommen (dev-loop 0.9, model 1.0); per stap de status van het model van die stap |
| Geen gegevens die niet in het register staan | voldoet, met afleidingen | zie FND-W1 en FND-W2: agentstatus en vier stromen zijn afgeleid en op de pagina gemarkeerd |
| Elke code heeft een korte naam en er is een legenda | voldoet | codes worden knoppen met de naam als `title`; legenda bovenaan |
| Menselijke goedkeuring gemarkeerd | voldoet | akkoordknopen en taken van Carlo met GOV in blauw met dubbele rand; legenda |
| Loops zichtbaar | voldoet | terugpijlen en stippelpijlen paars gestippeld; afspelen neemt elke loop één keer |
| De pagina laadt zonder fouten | niet te beoordelen | geen Bash in deze run; de hoofdsessie laadt de pagina headless. De pagina toont onderaan een eigen gegevenscontrole (dubbele codes, onbekende verwijzingen, taken of akkoorden zonder diagram, onbekende skills) |
| Huidige en gewenste situatie gescheiden | voldoet | alle processen to-be; as-is in een eigen blok (sectie Samenhang) |

## Bevindingen

- **FND-W1 (waarschuwing):** de registers hebben geen veld "status" per agent. De pagina leidt die af: bestaat (definitie verandert niet), uitbreiden (definitie of skills veranderen, doorvoerlijst stap 8-9), nieuw (AGT-22, 23, 32, 33), extern (AGT-34), later (AGT-26..28), vervalt (AGT-24, 25). Bron per agent in het veld "Bij de doorvoer".
- **FND-W2 (waarschuwing):** voor PRC-21, 25, 27 en 29 staat geen Mermaid-diagram in `processen/`; de stroom is afgeleid uit input en resultaat in het register (ook de beslispunten "Smoke geslaagd?", "Gezond?" en X_risk). De `.bpmn` van pakket 1 (m01, m05, m07, m09) is niet gelezen. De diagrammen van model 1.0 zijn getekend uit `vervolg` en `beslissingen` in het register, niet uit de Mermaid in `organisatie/processen/`.
- **FND-W3 (waarschuwing, tussen de registers, niet op de pagina):** requirements-clarification, regie en vragen-en-akkoordrondes staan in model 1.0 op bestaat en in dev-loop 0.9 op uitbreiden. De pagina toont beide.
- **FND-W4 (waarschuwing, tussen de registers):** dev-loop register `as_is` zegt dat het ritme van model 1.0 (weekmoment, dagstart) nog geldt; model 1.0 schrapte dat met B-59 (CHG-082). De pagina noemt beide in het as-is-blok.
- **FND-W5 (waarschuwing):** doorvoerlijst 0.9 markeert stap 3 (CHG voor model 1.0) niet als gedaan, terwijl CHG-082 (B-59) in model 1.0 is doorgevoerd. De pagina toont alleen stap 7-13.
- **FND-W6 (waarschuwing):** in PRC-33 zijn per paar knopen twee Mermaid-pijlen samengevoegd tot één pijl met beide labels (X1 naar X16, X1 naar ACT-33.17, X0 naar ACT-33.17, X2 naar ACT-33.9). De emoji 👀 heet op de pagina "eyes".

## Oordeel

Kan worden ingediend: geen blokkerende bevindingen. Niet getoetst: of de pagina laadt en werkt (headless door de hoofdsessie), de stromen van PRC-21, 25, 27, 29 tegen de `.bpmn` van pakket 1, en de teksten van bevindingen (FND) en capabilities (CAP), die niet op de pagina staan.

## Akkoord

2026-12-15: Carlo (ROL-01) keurt het eindontwerp goed. FND-W1 en FND-W2 aanvaard volgens advies; FND-W3 en FND-W4 gaan naar voorstel CHG-210 vóór doorvoerstap 7; FND-W5 is rechtgezet in de doorvoerlijst.
