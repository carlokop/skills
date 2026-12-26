# PRC-07 – Melding bij openen
Status: procesniveau Goedgekeurd (2026-11-25, Carlo, B-43); stappen Goedgekeurd (2026-11-25, Carlo, B-44, B-45; model 1.0.11); teruggebracht tot de melding bij openen (2026-12-15, Carlo, B-59; CHG-082); Loop 1 zoals doorgevoerd met CHG-087 (B-62); CHG-087 Goedgekeurd (2026-12-22, Carlo); CHG-088 Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf · Versie: 1.0.13

Tot CHG-082 heette dit proces "Ritme: weekmoment en dagstart". Weekmoment, cron-taak, inhaalcheck en dagstart met telling zijn vervallen (B-59 – model 1.0 volgt de dev-loop). De vervallen stappen en beslispunten staan in het register met status "vervallen"; hun ID's worden niet hergebruikt. De oude tekst staat in de git-geschiedenis.

**Legenda.** PRC = proces · ACT = stap · G = beslispunt · GOV = akkoordmoment van Carlo · ROL / AGT = rol / agent · ASM = aanname · OPEN = open vraag · FND = bevinding · B = besluit van Carlo · K = kanaal (communicatiemodel).

## Doel en uitkomst
Bij het openen of hervatten van de sessie meldt de hoofdsessie Carlo (ROL-01, project owner) wat op hem wacht: open vragen, akkoorden, escalaties, blokkades, een doorloop die op Jira wacht, een epic waarvan alle slice-taken zijn opgepakt en een planbranch op origin die niet op de basisbranch (de standaardbranch van origin) staat (CHG-087). Ook een lokale planbranch die Carlo liet staan en een gemergde planbranch die nog op origin staat (CHG-088). Wacht een doorloop op de merge van zijn spec-PR, dan leest ze eerst of die er is en maakt ze de doorloop zo nodig af. Voor een doorloop die op Jira wacht probeert ze de wachtende stap van PRC-02 (spec per slice) opnieuw. Dit proces telt niets en start geen nieuwe doorloop (B-59). PRC-02 start alleen op verzoek van Carlo of na PRC-01 voor slice 1; het signaal van de backlog-manager vervalt (dev-loop B-213 vraag 80; CHG-087).

## Trigger, start- en eindconditie
- **Start:** Carlo opent of hervat de sessie van het project (K8), in de terminal of in de VS Code-extensie.
- **Einde:** de melding is gedaan; een wachtende PRC-02-stap is opnieuw geprobeerd; een doorloop met een gemergde spec-PR is afgemaakt.

## Eigenaar, rollen en systemen
- **Eigenaar:** ROL-02 (regie), uitgevoerd door AGT-08 (hoofdsessie).
- **Lanes:** AGT-08 en ROL-01.
- **Systemen:**
  - Claude Code: sessie hervatten met `--resume` of `--continue` (K8); geplande taken gebruikt de keten niet meer (B-59);
  - de klantrepo: de stand in `<root>/.devloop/`, buiten git (ASM-104; CHG-087); `git fetch` voor de open planbranches;
  - Jira: een doorloop die op Jira wacht, en het lezen van een epic door AGT-32 (backlog-manager) (K10, OPEN-55).

## Input en output
- **Input:** de stand.
- **Output:**
  - een melding van wat op Carlo wacht: open vragen, akkoorden, escalaties, blokkades, een doorloop die op Jira wacht, een epic waarvan alle slice-taken zijn opgepakt, een planbranch op origin die niet op de basisbranch staat (Carlo kiest wachten, mergen of verwijderen), en planbranches die bleven staan;
  - voor die doorloop een nieuwe poging van de wachtende stap (G-02.15, ACT-02.60 of ACT-02.61).

## Relatie met andere processen
- **Roept aan:** PRC-02, alleen de stap die op Jira wacht (uitzondering "Jira niet bereikbaar") of het afmaken na een gemergde spec-PR, geen nieuwe doorloop.
- **Gebruikt door:** G-02.1, G-02.15 en GOV-07 in PRC-02, en PRC-03, PRC-04 en PRC-06: antwoordt Carlo niet, dan noemt de melding bij openen de open vraag of blokkade.

## Activiteiten

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-07.4 | Melding bij openen uitvoeren | AGT-08 (ROL-02) | stand (K5); sessie geopend of hervat (K8) | melding van wat op Carlo wacht: open vragen, akkoorden, escalaties, blokkades, een doorloop die op Jira wacht (ASM-104), een epic waarvan alle slice-taken zijn opgepakt (AGT-32 leest het epic; een losse taak telt niet mee), een planbranch op origin die niet op de basisbranch staat (na `git fetch`; Carlo kiest wachten, mergen of verwijderen), een lokale planbranch die Carlo liet staan en een gemergde planbranch die nog op origin staat (Carlo kiest vóór de volgende `maak-plan` of die weggaat). Wacht de doorloop op de merge van zijn spec-PR, dan eerst de status lezen: gemerged → ACT-02.17 en ACT-02.67; nog open → de leeslus opnieuw starten (ACT-02.69). Voor een doorloop die op Jira wacht probeert de hoofdsessie de wachtende stap van PRC-02 opnieuw (G-02.15, ACT-02.60 of ACT-02.61). Geen telling en geen start van een nieuwe doorloop (B-59) | einde; of de wachtende stap in PRC-02; of ACT-02.17 na een gemergde spec-PR |

Vervallen met B-59: ACT-07.1 (weekmoment uitvoeren), ACT-07.2 (cron-taak controleren), ACT-07.3 (gemist weekmoment melden).

## Beslissingen en goedkeuringen

Geen. Vervallen met B-59: G-07.1 (weekmoment gemist?), G-07.2 (10 of minder open items?), G-07.3 (gemist weekmoment alsnog?). GOV-07 (keuze volgende slice of wens) hoort alleen bij PRC-02.

## Uitzonderingen en loops
- **Geen sessie open:** er gebeurt niets tot Carlo de sessie opent; dat geldt voor de hele keten (feiten, afleiding 3).
- **Jira opnieuw niet bereikbaar:** de teller van mislukte pogingen in PRC-02 loopt door; na 2 mislukte pogingen GOV-08 via ACT-04.53 (PRC-02, uitzondering "Jira niet bereikbaar").
- **Niets wacht:** de melding zegt dat er niets op Carlo wacht.

## Tussendiagram

```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    O(["Sessie geopend of hervat (K8)"])
    M(["Melding: wat op jou wacht"])
  end
  subgraph hs["AGT-08 Hoofdsessie (ROL-02)"]
    A4["ACT-07.4 Melding bij openen uitvoeren"]
  end
  O --> A4 --> M
  A4 -. epic lezen .-> BM(["AGT-32 leest het epic (K10)"])
  A4 -. doorloop wacht op Jira .-> P(["Wachtende stap in PRC-02 opnieuw (G-02.15, ACT-02.60 of ACT-02.61)"])
  A4 -. spec-PR gemerged .-> F(["Doorloop afmaken: ACT-02.17 en ACT-02.67"])
  A4 --> E(["Einde"])
```

## Interactiediagram

Status: afgeleide weergave van de stap hierboven en van het communicatiemodel (K1 t/m K10); geen nieuwe inhoud. Bij een verschil geldt de tabel hierboven. Bijgewerkt met CHG-082 (B-59), CHG-087 (B-62) en CHG-088 (B-63).

```mermaid
sequenceDiagram
  participant C as Carlo
  participant H as Hoofdsessie
  C->>H: ACT-07.4 sessie geopend of hervat (K8)
  Note over H: ACT-07.4 leest de stand in .devloop/ (K5), git fetch, laat AGT-32 het epic lezen (K10)
  H->>C: ACT-07.4 melding van wat op jou wacht: open vragen, akkoorden, escalaties, blokkades, doorloop die op Jira wacht, epic met alle slice-taken opgepakt, open of achtergebleven planbranch (K6)
  opt doorloop wacht op de merge van zijn spec-PR
    Note over H: status van de PR lezen, gemerged dan ACT-02.17 en ACT-02.67, nog open dan de leeslus opnieuw
  end
  opt doorloop wacht op Jira
    Note over H: wachtende stap van PRC-02 opnieuw (K10), na 2 mislukte pogingen GOV-08 via ACT-04.53
  end
```

## Aannames en open vragen
- **Bevestigd:**
  - ASM-104: stand in één bestand van de hoofdsessie (sinds CHG-087 in `<root>/.devloop/`);
  - ASM-129: PRC-02 op verzoek of signaal (B-59); het signaal vervalt met CHG-087 (PRC-02, aanleiding).
- **Vervallen met B-59:** ASM-84 (tijden van het ritme), ASM-85 (cron in de hoofdsessie), ASM-97 (gemist weekmoment alleen melden); OPEN-31, OPEN-38, OPEN-40, OPEN-41 (vragen over cron en geplande taken).
- **Open:**
  - OPEN-32: melding van een achtergrond-subagent;
  - OPEN-55: Jira-koppeling in de hoofdsessie?
- **Bekende risico's:** FND-094 (geen skill voor het ritme; de melding bij openen staat in `backlog-regie`, ASM-105). FND-013 (ritme mist momenten) is vervallen met B-59.

## Wijzigingshistorie

| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 1.0.5 | 2026-11-25 | Eerste uitwerking in model 1.0 (CHG-041). In 0.18 was dit proces context, zonder stappen. ACT-07.4 vervangt 0.18 ACT-02.51 en het herinneringsbericht. | AGT-02 |
| 1.0.6 | 2026-11-25 | Na de controles (CHG-043): in het register zet ACT-07.1 de datum van het weekmoment in de stand, zoals deze beschrijving al zei. De inhoud is verder niet veranderd. | AGT-02 |
| 1.0.9 | 2026-11-25 | Antwoorden van ronde 2 verwerkt (CHG-046, B-44). ACT-07.3 heet "Gemist weekmoment melden"; nieuw is G-07.3, waarbij Carlo beslist (antwoord 10). De dagstart telt taakbestanden die niet in `docs/backlog/done/` staan (antwoord 13 en 14). | AGT-02 |
| 1.0.11 | 2026-11-25 | ASM-101 bevestigd (CHG-048, B-45). De stappen zijn niet veranderd. | AGT-02 |
| 1.0.23 | 2026-11-25 | Sectie "Interactiediagram" toegevoegd (CHG-064, Concept): afgeleide weergave op verzoek van Carlo; stappen en beslispunten ongewijzigd. | AGT-02 |
| 1.0.24 | 2026-11-25 | Interactiediagram (CHG-065): weekmoment en dagstart als twee aparte starts in een `alt`, met de voorwaarde van de cron-taak (K7). | AGT-02 |
| 1.0.25 | 2026-11-25 | Interactiediagram: wat het weekmoment en de dagstart lezen, en de datum van het weekmoment in de stand als "Document:"-notitie (CHG-067, alleen weergave). | AGT-02 |
| 1.0 | 2026-11-25 | Model 1.0 Goedgekeurd (Carlo, B-51; CHG-071). | AGT-02 |
| 1.0 (CHG-081) | 2026-12-11 | De dagstart telt de open taken in Jira (B-58): doel (r.8), systemen, input, ACT-07.4 (input, telling, melding over een doorloop die op Jira wacht), G-07.2 (vraag), interactiediagram, aannames, OPEN-55, kop "K1 t/m K10". Overlap met CHG-080 (Concept): die wijzigt in dezelfde rijen het starten en melden (r.8, ACT-07.4, G-07.2-uitkomsten); wordt CHG-080 doorgevoerd, dan past hij zijn tekst toe op deze. | AGT-02 |
| 1.0.12 (CHG-082) | 2026-12-15 | Teruggebracht tot de melding bij openen (B-59, voorstel-model-chg082.md): weekmoment, cron-taak, inhaalcheck en dagstart met telling vervallen (ACT-07.1 t/m 07.3, G-07.1 t/m 07.3, ASM-84, 85, 97, OPEN-31, 38, 40, 41); ACT-07.4 heet "Melding bij openen uitvoeren" en probeert een wachtende PRC-02-stap opnieuw; naam, doel, trigger, systemen, input en output, relaties, uitzonderingen, beide diagrammen, aannames. CHG-080 is achterhaald door B-59. | AGT-02 |
| 1.0.12 (CHG-087) | 2026-12-22 | Loop 1 zoals doorgevoerd (B-62): de melding noemt ook een epic waarvan alle slice-taken zijn opgepakt en een open planbranch; stand in `.devloop/`; signaal van de backlog-manager vervalt; doel, systemen, output, ACT-07.4, beide diagrammen, aannames. Alleen weergave van het register. | AGT-02 |
| 1.0.13 (CHG-088) | 2026-12-26 | Loop 1 volgt dev-loop CHG-225 t/m CHG-227 (B-63, doorlopende go; Carlo evalueert achteraf): de melding noemt ook planbranches die bleven staan, een losse taak telt niet mee, een doorloop die op de merge wacht wordt nagelezen en zo nodig afgemaakt; basisbranch in plaats van main; beide diagrammen. | AGT-02 |
