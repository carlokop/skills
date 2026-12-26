# Procescatalogus

| | |
| --- | --- |
| Model | 1.0, versie 1.0.19. Ronde 1 Goedgekeurd (2026-11-25, Carlo, versie 1.0.4, B-43); ronde 2 Goedgekeurd (2026-11-25, Carlo, versie 1.0.11, B-44, B-45); ronde 3 Goedgekeurd (2026-11-25, Carlo, versie 1.0.19, B-46 t/m B-48); ronde 4 en model 1.0 Goedgekeurd (2026-11-25, Carlo, B-51). PRC-04 is in 1.0.27 en 1.0.28 bijgewerkt (B-50, CHG-069, CHG-070). PRC-02 is bijgewerkt met CHG-081 (B-58): drie stappen en twee beslispunten erbij; einde in Jira. PRC-02 en PRC-07 bijgewerkt met CHG-082 (B-59): aanleiding van PRC-02, plan van Atlas, het ritme vervalt; PRC-07 is de melding bij openen (1 stap, 0 beslispunten). Bijgewerkt met CHG-087 (B-62, Goedgekeurd 2026-12-22): PRC-02 heet "spec per slice" (27 stappen: ACT-02.11 en 02.54 vervallen, zes nieuw), einde met de gemergde spec-PR; GOV-06 opgegaan in GOV-18; PRC-01 eindigt met epic en slice-taken in Jira; PRC-07 meldt ook een opgepakt epic en een open planbranch. Bijgewerkt met CHG-088 (B-63; Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf): PRC-01, 02, 03 en 07 volgen dev-loop CHG-225 t/m CHG-227; de tellingen zijn gelijk; FND-108, OPEN-56 en OPEN-57 erbij |
| Afgeleid uit | `register.yaml` (`processen`, `activiteiten`, `beslissingen`, `buiten_scope`) |
| Datum | 2026-11-25 |

**Legenda.** PRC = proces · GOV = akkoordmoment van Carlo · ROL = rol · AGT = agent · ASM = aanname · OPEN = open vraag · FND = bevinding · B = besluit van Carlo · UC1 / UC2 = nieuwe klant / spec per slice (tot CHG-087 backlog per slice). Soort: primair (levert een resultaat voor de klant), subproces (herbruikbaar, wordt aangeroepen), sturend (stuurt andere processen). Korte namen van de FND- en OPEN-codes staan in de laatste tabel.

## Processen in 1.0

| ID | Naam | Soort | Eigenaar | Status / versie | Start | Einde | Akkoorden | Roept aan | Was in 0.18 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| PRC-01 | nieuwe klant tot ontwerp en sliceplan (UC1) | primair | ROL-02 regie | Goedgekeurd (procesniveau) / stappen Goedgekeurd (B-44, B-45) | Opdracht van Carlo in de hoofdsessie; klantrepo bestaat (ASM-79 – één hoofdsessie per klantproject) | GOV-11 en GOV-17 goedgekeurd; epic en slice-taken in Jira (ACT-02.60, 02.61); vervolg PRC-02 voor slice 1 in dezelfde plan-werkmap (CHG-087) | GOV-10 (analysepakket), GOV-15 (richting: architectuur en ontwerpen), GOV-11 (technisch ontwerp volgens profiel), GOV-17 (voorlopig sliceplan) | PRC-03, PRC-04, PRC-05, PRC-06 | PRC-01 nieuwe klant: opdracht tot eerste backlog (0.17) |
| PRC-02 | spec per slice (UC2, herhaalbaar; tot CHG-087 backlog vullen per slice) | primair | ROL-02 regie | Goedgekeurd (procesniveau) / stappen Goedgekeurd (B-44, B-45); Loop 1 zoals doorgevoerd (CHG-087, B-62) | Verzoek van Carlo, of einde van PRC-01 (slice 1, in dezelfde plan-werkmap); het signaal van de backlog-manager (ASM-129 – PRC-02 op verzoek of signaal) vervalt (CHG-087); GOV-17 goedgekeurd; geen andere doorloop (ASM-33 – hoogstens één doorloop per project); voorwaarden voor de plan-werkmap (ACT-02.66) | GOV-18: Carlo heeft de spec-PR gemerged, en de hoofdsessie merkt dat zelf op (CHG-088); spec op de basisbranch, uitbreidingslijst en stand bijgewerkt, plan-werkmap en planbranch opgeruimd; of "niets" bij GOV-07 | GOV-07 (keuze volgende slice of wens), GOV-18 (akkoord op de slice: spec-PR mergen; GOV-06 is daarin opgegaan); in de wens-tak ook GOV-10, GOV-15 (alleen bij een wijziging van architectuur of profiel of een nieuw paginaontwerp), GOV-11 en GOV-17 (ASM-82, ASM-86) | PRC-03, PRC-04, PRC-05, PRC-06 | PRC-02 backlog uitbreiden met volgende slice (0.17) |
| PRC-03 | akkoord-poort van de project owner | subproces | ROL-01 project owner | Goedgekeurd (procesniveau) / stappen Goedgekeurd (B-44, B-45) | Deliverable ter goedkeuring ingediend; de controle is de eerste stap | Goedgekeurd (na nacontrole bij afwijkende antwoorden; bij GOV-18 de spec-PR, Carlo merget); afgekeurd naar PRC-05, of bij GOV-12 terug naar PRC-04; of escalatiebesluit | alle poorten; GOV-08 | PRC-05 | PRC-03 (0.12), kaart op issue |
| PRC-04 | vragenloop en grill-sessie | subproces | ROL-02 regie | Goedgekeurd (procesniveau) / stappen Goedgekeurd (B-44, B-45) | Vraag die het werk blokkeert, of grill-moment | Bevestigd contextverslag, GOV-12, GOV-08 of blokkade | GOV-12 (wijzigingsverzoek of productkeuze), GOV-08 (escalatiebesluit van Carlo) | PRC-03, PRC-06 | PRC-04 (0.17), vragen op issues |
| PRC-05 | afkeuring en herziening | subproces | ROL-02 regie | Goedgekeurd (procesniveau) / stappen Goedgekeurd (B-44, B-45) | Afkeuring met reden | Herzien en opnieuw ter goedkeuring, of escalatie | GOV-08 | PRC-03 | PRC-05 (0.10) |
| PRC-06 | blokkade afhandelen | subproces | ROL-02 regie | Goedgekeurd (procesniveau) / stappen Goedgekeurd (B-44, B-45) | Agent meldt status geblokkeerd | Opgelost, of escalatie | GOV-08 | PRC-04 | PRC-06 (0.3), blocker op issue |
| PRC-07 | melding bij openen (tot CHG-082: ritme: weekmoment en dagstart) | sturend | ROL-02 regie | Goedgekeurd (procesniveau) / stappen Goedgekeurd (B-44, B-45); teruggebracht tot de melding bij openen (B-59) | Sessie geopend of hervat (K8) | Melding aan Carlo (ook een epic waarvan alle slice-taken zijn opgepakt en een open planbranch, CHG-087; planbranches die bleven staan, CHG-088); een wachtende PRC-02-stap opnieuw geprobeerd; een doorloop met een gemergde spec-PR afgemaakt | — | PRC-02 (alleen de stap die op Jira wacht, of het afmaken na de merge) | PRC-07 weekmoment en prioriteren (context), routines van Dr. Evil |
| PRC-08 | organisatie aanpassen | sturend (context, niet uitgewerkt) | ROL-02 regie | n.v.t. | Behoefte aan wijziging of goedgekeurd voorstel | Besluit van Carlo en uitvoering | besluit van Carlo | — | PRC-08 (context), Dr. Evil voerde uit |

## Procesbeschrijvingen en tellingen (ronde 2)

| Proces | Beschrijving | Stappen (ACT) | Beslispunten (G) | Akkoorden (GOV) |
| --- | --- | --- | --- | --- |
| PRC-01 | `processen/PRC-01-nieuwe-klant.md` | 22 | 5 | GOV-10, GOV-15, GOV-11, GOV-17 |
| PRC-02 | `processen/PRC-02-backlog-vullen.md` | 27 (23 tot CHG-087) | 14 | GOV-07, GOV-10, GOV-15, GOV-11, GOV-17, GOV-18 (GOV-06 opgegaan in GOV-18, CHG-087) |
| PRC-03 | `processen/PRC-03-akkoordpoort.md` | 14 | 6 | elke poort; GOV-08 |
| PRC-04 | `processen/PRC-04-vragenloop.md` | 14 | 5 | GOV-12, GOV-08 |
| PRC-05 | `processen/PRC-05-afkeuring.md` | 6 | 2 | GOV-08 |
| PRC-06 | `processen/PRC-06-blokkade.md` | 5 | 2 | GOV-08 |
| PRC-07 | `processen/PRC-07-ritme.md` | 1 (4 tot CHG-082) | 0 (3 tot CHG-082) | — |
| PRC-08 | context, niet gemodelleerd | — | — | — |
| **Totaal** | | **89** (85 tot CHG-087; 88 tot CHG-082) | **34** (37 tot CHG-082) | **8 akkoordmomenten** (GOV-07, 08, 10, 11, 12, 15, 17, 18; GOV-06 opgegaan in GOV-18 met CHG-087). PRC-03 voert het akkoord uit van de poort die hem aanroept. |

Het wijzigingsvoorstel op goedgekeurde rijen staat in `voorstel-model-chg042.md`. Het is goedgekeurd (B-44) en doorgevoerd in 1.0.9:
- **Deel A:** start en einde van PRC-03, GOV-08 bij PRC-03, de aanleiding van PRC-02 en de uitbreidingslijst in de output van PRC-01.
- **Deel B:** de naam van PRC-04, "ontwerp per slice waar nodig" bij PRC-02, OPEN-41 bij PRC-07, PRC-06 roept PRC-04 aan, GOV-12 bij PRC-03, de opmerking bij GOV-06, PRP-074, FND-098 en PRP-080.

De namen van stappen en beslispunten, vergeleken met 0.18, staan in `overzichten/namen-stappen-en-beslispunten.md`.

## Betrokken rollen en agents per proces

| Proces | ROL-01 project owner | ROL-02 regie (AGT-08 hoofdsessie) | ROL-03 business analist (AGT-02 agent Socrates) | ROL-04 systeemarchitect (AGT-03 agent Atlas) | ROL-09 controleur (AGT-09 Socrates-licht, AGT-10 Atlas-licht) | Dev-loop-agents (CHG-087) |
| --- | --- | --- | --- | --- | --- | --- |
| PRC-01 | ja | ja | ja | ja | ja | AGT-32 backlog-manager (Jira-project nagaan, CHG-088; Jira na GOV-17) |
| PRC-02 | ja | ja | alleen in de wens-tak | ja | ja | AGT-31 Trace (testplan deel A), AGT-32 backlog-manager |
| PRC-03 | ja | ja | als maker | als maker | vooraf (bij GOV-18: AGT-10 met de eenvoudscheck; tot CHG-087 toets door ROL-04, ASM-83) | — |
| PRC-04 | bij GOV-12 en GOV-08 | ja | vrager of ontvanger | vrager of ontvanger | — | — |
| PRC-05 | ja | ja | als maker | als maker | — | — |
| PRC-06 | bij escalatie | ja | als melder | als melder | — | — |
| PRC-07 | krijgt de melding | ja | — | — | — | AGT-32 (leest een epic) |
| PRC-08 | ja | ja | — | — | — | — |

## Risico's en open vragen per proces

| Proces | Risico's (FND) | Open (OPEN) |
| --- | --- | --- |
| PRC-01 | FND-005, 018, 022, 033, 044, 089, 090, 091, 092, 093, 095, 096, 097 | OPEN-11, OPEN-35, OPEN-56 |
| PRC-02 | FND-005, 018, 022, 033, 044, 088, 089, 090, 091, 092, 093, 095, 096, 097, 098, 108; dev-loop FND-339 (vervolgrun op de oude basis) (register PRC-02, CHG-087, CHG-088) | OPEN-13, OPEN-55, OPEN-56, OPEN-57 (OPEN-34 beantwoord, B-44; vervangen door B-58; vervallen met de backlog-items, CHG-087); Jira-endpoint: dev-loop OPEN-255 (dev-loop OPEN-267 t/m OPEN-270 beantwoord) |
| PRC-03 | FND-092, 093, 096, 098, 107 | OPEN-37 |
| PRC-04 | FND-092, 096 | — |
| PRC-05 | FND-092, 096 | — |
| PRC-06 | FND-092, 096 | — |
| PRC-07 | FND-089, 092, 094, 096 (FND-013 vervallen, B-59) | OPEN-32, OPEN-55 (OPEN-31, 38, 40, 41 vervallen, B-59) |
| PRC-08 | — | — |

## Korte namen van de codes hierboven

| Code | Naam | Code | Naam |
| --- | --- | --- | --- |
| FND-005 | veel akkoordpoorten bij Carlo | FND-092 | stand en rondes niet vast bewaard |
| FND-013 | orchestrator zonder eigen ritme (vervallen, B-59) | FND-093 | akkoord zonder eigen bewijs |
| FND-018 | alles na analyse hangt aan Atlas | FND-094 | taken van Dr. Evil zonder skill |
| FND-022 | opdeling, plan en taken zonder controle | FND-095 | juridische keuzes zonder plek |
| FND-033 | geen ontwerper behalve Carlo | FND-096 | hoofdsessie als enig knooppunt |
| FND-044 | intern ontwerp zonder tweede lezer | FND-097 | slice 1 twee keer goedgekeurd |
| FND-088 | regie verbiedt backlog-items | OPEN-11 | proefrun van de skills |
| FND-089 | keten van regie past niet op 1.0 | OPEN-13 | drempel voor aparte agent naast Atlas |
| FND-090 | socrates-licht dekt brieven niet | OPEN-31 | desktop-taak zonder open app? (vervallen, B-59) |
| FND-091 | atlas-licht dekt ontwerp en plan niet | OPEN-32 | melding van achtergrond-subagent |
| FND-098 | toets van backlog-items alleen op verzoek | | |
| OPEN-34 | plek en vorm backlog | OPEN-35 | plek van de ontwerp-export |
| OPEN-37 | akkoord vastleggen zonder kaart | OPEN-38 | verloopt een cron-taak? (vervallen, B-59) |
| OPEN-40 | cron in VS Code-extensie? (vervallen, B-59) | OPEN-41 | cron terwijl Claude bezig is? (vervallen, B-59) |
| FND-107 | Atlas leest Jira niet | OPEN-55 | Jira-koppeling in de hoofdsessie? |
| FND-108 | specbestand heet in de skills verschillend | OPEN-56 | wanneer vragen naar het Jira-project? |
| | | OPEN-57 | naam van het specbestand |

## Buiten scope (B-29)

| ID | Naam | Bron |
| --- | --- | --- |
| PRC-09 | uitvoeringsloop | `bronnen/paperclip-0.18/prc-09.md` |
| PRC-10 | feature overdragen | `bronnen/paperclip-0.18/prc-10.md` |
