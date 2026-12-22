# Voorstel CHG-218 – Groottegrens per feature: hoogstens 10 taken, circa 4000 gewijzigde regels als richtlijn

Status: Goedgekeurd (2026-12-18, Carlo; vragen 1-5) · Versie: 1.0 · Datum: 2026-12-18 · Door: Socrates (AGT-02)
Bouwt op (Goedgekeurd, nog niet doorgevoerd): [voorstel-chg-214.md](voorstel-chg-214.md) v0.11 (ASM-255, OPEN-236, §4.4), [voorstel-chg-215.md](voorstel-chg-215.md) v0.9 (§9.1: ACT-30.11, PRC-30 X10; ASM-134, r.704), [voorstel-chg-216.md](voorstel-chg-216.md) v0.3. Raakt verder: `processen/PRC-30-taken-oppakken.md` v1.2, `register.yaml` 0.13, [ADR-007](../10-adr/ADR-007-cloud-sentinel.md) (geaccepteerd 2026-12-14, Atlas) V15, `werkmiddelen-staging/itemplan/SPEC.md`, model 1.0 `organisatie/processen/PRC-01-nieuwe-klant.md` v1.0.9 (ACT-01.16) en `PRC-02-backlog-vullen.md` v1.0.20 (ACT-02.5, 02.9, 02.11, 02.54, G-02.17, pakket r.87; met de rijen van CHG-215 §7.3 en CHG-216 §4), model 1.0 `register.yaml` (ASM-131). ASM-134 (CHG-215 r.704: geen `omvang` in het item) blijft ongewijzigd (antwoord 1). In model 1.0 wordt dit CHG-086 (= dev-loop CHG-218). Doorvoer samen met CHG-214..217.

**Legenda:**
- **Agents:** AGT-03 Atlas; AGT-08 hoofdsessie; AGT-11 Morpheus (model 1.0; dev-loop AGT-22); AGT-32 backlog-manager (model 1.0 AGT-12). **Rol:** ROL-01 Carlo.
- **Stappen:** ACT-0x.x en G-02.x: stap en beslispunt in model 1.0 (Loop 1); ACT-3x.x en X: stap en beslispunt in de dev-loop (Loop 2). GOV-06 akkoord bouwcontract per slice; GOV-08 escalatie; GOV-17 akkoord sliceplan; GOV-18 akkoord backlog per slice.
- **Termen:**
  - **groottegrens** = per feature (één slice, één epic) hoogstens 10 taken met plan (hard, telbaar), met als richtlijn hoogstens circa 4000 gewijzigde regels inclusief de plandocumenten (zacht, geen harde eis; antwoord 1);
  - **planregels** = gewijzigde regels van de plandocumenten van de slice ten opzichte van de basis, gemeten met de vaste telregel;
  - **vaste telregel** = `git diff --numstat` tegen `origin/<basis>` (na `git fetch`, drie punten) met de standaarduitsluitingen van Sentinel (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `*.min.js`, `*.min.css`, `dist/**`); de som van toegevoegde en verwijderde regels. Overschrijft een project `excludeGlobs` in zijn AGENTS.md, dan volgt de telregel dat project.
- ASM aanname, OPEN open vraag, CHG wijziging, B besluit van Carlo.

## 1. Aanleiding
- **Feit (2026-12-18, doorvoerlijst stap 3a):** cloud-Sentinel v0.1.4 reviewt een PR in delen van 200-400 regels, standaard hoogstens 10 delen (circa 4000 gewijzigde regels na uitsluiting); daarboven `error=too_big` (ADR-007 S7). Sentinel slaat `.md` niet over. Een project kan `excludeGlobs`, `partLines` en `maxParts` in zijn eigen AGENTS.md overschrijven. De override `parts=<n>` gaat tot 12 delen (circa 4800 regels), begrensd door de wachtgrens van `review-poll` (180 min; 12 delen circa 171 min).
- **Vangnet bestaat al:** ASM-255 (CHG-214 vragen 34, 52, 53): feature-PR boven 10 delen één keer opnieuw met `parts=<n>` tot 12 delen; daarboven epic geparkeerd. Een te grote taak-PR wordt geparkeerd.
- **Wens Carlo (via de hoofdsessie, 2026-12-18):** voorkomen dat een feature-PR zo groot wordt; bewaken bij de planning (Atlas, Morpheus), controleren bij het klaarzetten (PRC-30).
- **Antwoorden Carlo op v0.2 (2026-12-18):**
  1. Nee (afwijkend): geen schatting per taak. Letterlijk: "mochten we over de 4000 heen gaan moet sentinel dit nog steeds kunnen testen met meer shards. 4000 is geen harde eis maar een zachte." Gevolg: 4000 regels is een richtlijn voor Atlas; de harde telbare grens is alleen het aantal taken.
  2. Ja: de hoofdsessie telt al bij de backlogcontrole, vóór GOV-18.
  3. Nee (afwijkend): bij een te grote feature krijgt Carlo ook "toch bouwen", naast opsplitsen en stoppen.
- **Antwoorden Carlo op v0.3 (2026-12-18):** 4 ja ("toch bouwen" blijft gelden na een planwijziging); 5 ja (ook bij het akkoord op het sliceplan de keuze "toch bouwen").

## 2. Geraakte rijen
### 2.1 Model 1.0, Loop 1 (op de tekst na CHG-215 en CHG-216)
| ID | Huidige tekst (kern) | Nieuwe tekst |
| --- | --- | --- |
| ACT-01.16 (PRC-01) Voorlopig sliceplan opstellen | slices met UC/AC, technische volgorde en wat elke slice aantoonbaar laat werken; slice 1 | erbij: elke slice blijft naar grove schatting binnen de groottegrens (ASM-158) |
| ACT-02.5 Wens opdelen in slices en sliceplan bijwerken | bijgewerkt sliceplan | erbij: elke slice blijft naar grove schatting binnen de groottegrens (ASM-158). Start ook vanuit ACT-02.9 als een slice te groot is |
| ACT-02.9 Implementatieplan opstellen | … taken van circa 400 gewijzigde regels (ASM-131); sectie Breaking changes; §8 met `S<n>` en markering (CHG-216) | erbij: per slice hoogstens 10 werkpakketten; Atlas mikt op hoogstens circa 4000 gewijzigde regels voor de slice, inclusief de plandocumenten (richtlijn, ASM-158). Meer dan 10 werkpakketten, of naar het oordeel van Atlas ruim boven de richtlijn: route "slice te groot" hieronder. Na "toch bouwen" bij GOV-17 gaat Atlas verder met de slice zoals ze is (vraag 5) |
| **Route "slice te groot"** (nieuw, vanuit ACT-02.9) | — | ACT-02.9 → ACT-02.5 (slice splitsen, sliceplan bijwerken) → pakket met GOV-17, zoals r.87 voorschrijft bij een gewijzigd sliceplan → terug naar G-02.12, zoals na G-02.13. Atlas maakt ACT-02.7 en ACT-02.8 opnieuw of snijdt ze bij vóór GOV-06. Na 2 rondes zonder passende slice: GOV-08 |
| GOV-17 Akkoord sliceplan (in de route "slice te groot") | akkoord of afwijzing van het sliceplan | erbij (vraag 5): uitgang **toch bouwen**: het sliceplan blijft zoals het was, de slice wordt niet gesplitst; terug naar ACT-02.9. Het GOV-17-commentaar legt het grootte-akkoord vast |
| ACT-02.11 Backlog-items maken (AGT-11, na CHG-215) | itemconcepten en epic-item; … | erbij: Morpheus telt de taken met plan; meer dan 10 zonder grootte-akkoord (GOV-17) → geen items, terug naar Atlas (ACT-02.9) |
| ACT-02.54 Backlog gereed controleren (AGT-08) | met `itemplan` over de concepten van het hele epic; … het epic-item is machineleesbaar en onder de tekengrens (CHG-216) | erbij (antwoord 2): `itemplan` (conceptmodus) geeft `taken_met_plan`; meer dan 10 zonder grootte-akkoord (GOV-17) is een bevinding. Planregels: alleen als er al een planbranch is (bij een planwijziging) meet AGT-08 ze met de vaste telregel; vóór de eerste GOV-18 is er geen meting en meldt AGT-08 "planregels niet gemeten". De uitkomst, of die melding, staat in het GOV-18-commentaar; boven circa 4000 alleen als signaal, geen route (antwoord 1) |
| G-02.17 Backlog gereed? | routes per soort (CHG-215, CHG-216) | erbij: meer dan 10 taken met plan → ACT-02.9; uitgang **toch bouwen** (vraag 5): grootte-akkoord bij GOV-17 → verder zoals bij "ja", en het GOV-18-commentaar noemt het grootte-akkoord |
| ACT-02.60 Items in Jira zetten (AGT-12) | epic met beschrijving uit het epic-item; commentaar `Planbranch: <naam>` (CHG-216) | erbij: bij een grootte-akkoord (GOV-17) zet AGT-12 het label `grootte-akkoord` op het epic |
| ASM-158 (nieuw) | — | Groottegrens per feature: hoogstens 10 taken met plan (hard, telbaar); hoogstens circa 4000 gewijzigde regels inclusief de plandocumenten, geteld zoals ASM-131, als richtlijn voor Atlas, geen harde eis (antwoord 1). 4000 is de standaard van Sentinel (10 delen van 400 regels); de grens van 10 taken is een eigen afleiding (10 × circa 400 regels per taak), geen limiet van Sentinel. Atlas bewaakt de grens in het sliceplan (grof) en het implementatieplan; Morpheus telt bij de items. Carlo kan bij GOV-17 en in PRC-38 "toch bouwen" kiezen; dat wordt het label `grootte-akkoord` op het epic. ASM-131 (circa 400 regels per taak, geen harde grens) en ASM-134 (geen `omvang` in het item) blijven |

### 2.2 Dev-loop, PRC-30 en parkeren (op de tekst van CHG-215 §9.1 en CHG-214 §4.4)
| ID | Huidige tekst (kern) | Nieuwe tekst |
| --- | --- | --- |
| ACT-30.11 Taakgraaf uit Jira lezen | AGT-32 schrijft `.devloop/<epic>/graaf.json`; AGT-08 draait `itemplan graaf`; … Vervolg X10 | erbij: `itemplan graaf` (exportmodus) geeft naast de bevindingen `taken_met_plan`; AGT-08 telt niet met de hand. Verder ongewijzigd |
| PRC-30 X10 | geldig → ACT-37.3 (PRC-37); nee → epic naar ACT-37.7, reden "graaf ongeldig" | geldig → **X12**; nee ongewijzigd |
| **PRC-30 X12** (nieuw) | — | **Feature binnen de groottegrens?** Hoogstens 10 taken met plan (`taken_met_plan`), of label `grootte-akkoord` op het epic (uit GOV-17 via ACT-02.60, of uit PRC-38) → ACT-37.3. Anders → epic naar ACT-37.7, reden "feature te groot (PRC-30 X12)"; er start geen taak. Loopt ook na ACT-30.13 (planwijziging) en ACT-38.5, want die gaan via ACT-30.11 en X10 (ASM-276) |
| CHG-214 §4.4, PRC-38 (reden en keuzes) | rijen per reden; o.a. "graaf ongeldig (PRC-30 X10)" (CHG-215) | nieuwe rij: **"feature te groot (PRC-30 X12)"**, keuzes (antwoord 3): planwijziging via Loop 1 om op te splitsen (CHG-215 §7.4; aanbevolen); **toch bouwen**: AGT-32 zet label `grootte-akkoord` op het epic en geeft het vrij via ACT-38.5 (vervolg ACT-30.11, X10, X12 ja); stoppen. Bij toch bouwen reviewt Sentinel de feature-PR in meer delen volgens ASM-255 |
| ASM-276 (nieuw) | — | X12 telt alle taken met plan van het epic, ook taken die al gemerged zijn (bij een herstart of na een planwijziging); het epic-item, herstel- en antwoordtaken tellen niet. Het label `grootte-akkoord` geldt voor de rest van de feature, ook na een planwijziging (vraag 4, ja). Wordt de feature-PR te groot voor de review, dan geldt ASM-255 ongewijzigd |
| ASM-255 | vangnet bij `too_big` | ongewijzigd |
| **OPEN-239** (nieuw) | — | Carlo wil dat Sentinel ook een feature boven circa 4800 regels kan reviewen "met meer shards". Nu: override tot 12 delen, begrensd door de wachtgrens van `review-poll` (180 min, CHG-214 vraag 53); daarboven `too_big` en ASM-255. Een hogere bovengrens is een aparte wijziging aan Sentinel en `review-poll`, buiten dit voorstel. Wie: ROL-01 (pakket B) |

### 2.3 ADR-007 (eigenaar Atlas; tekstvoorstel, na de doorvoer van CHG-214)
| Rij | Huidige tekst | Nieuwe tekst |
| --- | --- | --- |
| V15 | geen grootte per taak · Carlo: een codereview is idealiter niet meer dan 400 regels (2026-12-14) · (a) Atlas mikt in het plan op werkpakketten waarvan de taak-PR hoogstens circa 400 gewijzigde regels heeft; geen harde grens · model 1.0: `architect-implementation-plan` (eigen CHG, zoals PRP-239) | geen grootte per taak of per feature · Carlo: een codereview is idealiter niet meer dan 400 regels (2026-12-14); Sentinel v0.1.4 reviewt standaard hoogstens 10 delen (circa 4000 gewijzigde regels na uitsluiting), daarboven standaard `too_big`; de override `parts=` gaat tot 12 delen (ASM-255) en een project kan `maxParts` overschrijven; `.md` telt mee (2026-12-18) · (a) per taak: Atlas mikt op een taak-PR van hoogstens circa 400 gewijzigde regels; geen harde grens. Per feature: hoogstens 10 taken (eigen vuistregel, 10 × circa 400, telbaar), en als richtlijn hoogstens circa 4000 gewijzigde regels inclusief de plandocumenten, geteld zoals S7 (ASM-131); 4000 is geen harde eis (Carlo, 2026-12-18). Bewaakt bij de planning door Atlas (sliceplan, implementatieplan) en Morpheus (items), gecontroleerd vóór GOV-18 en bij het klaarzetten (PRC-30 X12); te veel taken: Carlo kiest bij GOV-17 opsplitsen of toch bouwen, en bij het klaarzetten opsplitsen, toch bouwen of stoppen. Te groot bij de review: ASM-255; een hogere bovengrens: OPEN-239 · model 1.0: `architect-vertical-slices`, `architect-implementation-plan`, `task-allocation`, ASM-131, ASM-158 (CHG-086); dev-loop: PRC-30 X12 (CHG-218) |
| Gevolgen r.83 | (na de doorvoer van CHG-214, ASM-255) | erbij aan het eind: "De planning houdt een feature op hoogstens 10 taken en hoogstens circa 4000 gewijzigde regels (V15)." |

## 3. Diagrammen (geraakte delen)
**3a PRC-30**
```mermaid
flowchart LR
  subgraph bm["AGT-32 Backlog-manager"]
    A11["ACT-30.11 graaf.json schrijven"]
    A385["ACT-38.5 Vrijgeven, label grootte-akkoord"]
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    X10{"X10 Graaf geldig? (itemplan graaf: ook taken_met_plan)"}
    X12{"X12 Hoogstens 10 taken, of grootte-akkoord?"}
  end
  subgraph carlo["ROL-01 Carlo (PRC-38)"]
    K{{"Keuze: opsplitsen, toch bouwen, stoppen"}}
  end
  A11 --> X10
  X10 -->|"ja"| X12
  X10 -.->|"nee: graaf ongeldig"| PG(["ACT-37.7 Epic parkeren, eigen keuzes (CHG-215)"])
  X12 -->|"ja"| A373(["ACT-37.3 (PRC-37)"])
  X12 -.->|"nee: feature te groot"| P(["ACT-37.7 Epic parkeren"]) --> K
  K -->|"toch bouwen"| A385 --> A11
  K -.->|"opsplitsen"| LW(["Planwijziging via Loop 1"])
  K -.->|"stoppen"| ST(["Feature gestopt"])
```

**3b PRC-02, route "slice te groot" (nieuw)**
```mermaid
flowchart LR
  subgraph atlas["AGT-03 Atlas"]
    A9["ACT-02.9 Implementatieplan, hoogstens 10 werkpakketten"]
    A5["ACT-02.5 Slice splitsen, sliceplan bijwerken"]
  end
  subgraph carlo["ROL-01 Carlo"]
    G17{{"GOV-17 Akkoord sliceplan (pakket, PRC-03)"}}
  end
  subgraph mor["AGT-11 Morpheus"]
    A11["ACT-02.11 Items, taken tellen"]
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A54["ACT-02.54 Backlog gereed (taken; planregels als er een planbranch is)"]
    G217{"G-02.17 Backlog gereed?"}
  end
  subgraph bm["AGT-12 Backlog-manager"]
    A60["ACT-02.60 Items in Jira, label grootte-akkoord"]
  end
  A9 -.->|"slice te groot"| A5 --> G17
  G17 -->|"akkoord gesplitst sliceplan"| G12(["G-02.12, daarna ACT-02.7 en 02.8 opnieuw of bijgesneden, GOV-06"])
  G17 -->|"toch bouwen"| A9
  G17 -.->|"2 rondes zonder passende slice"| G08(["GOV-08 escalatie"])
  A9 -.-> A11 --> A54 --> G217
  G217 -.->|"meer dan 10 taken, geen grootte-akkoord"| A9
  G217 -->|"ja, of toch bouwen (grootte-akkoord)"| G18{{"PRC-03, GOV-18"}} --> A60
```

## 4. Gevolgen voor agents, skills en werkmiddelen
| Wie of wat | Gevolg |
| --- | --- |
| AGT-03 Atlas: `architect-vertical-slices`, `architect-implementation-plan` (uitbreiden) | hoogstens 10 werkpakketten per slice; richtlijn circa 4000 regels inclusief plandocumenten; route "slice te groot"; toets in PRC-03 |
| AGT-11 Morpheus: `task-allocation` (nieuw, CHG-215; uitbreiden) | taken tellen; meer dan 10 terug naar Atlas |
| AGT-08: `backlog-regie`, `regie` (ACT-02.54), `dev-loop-orchestration` (PRC-30 X12) (uitbreiden) | `taken_met_plan` uit `itemplan` lezen; planregels meten met de vaste telregel (letterlijk commando in `backlog-regie`) en als signaal in het GOV-18-commentaar; X12 met het label `grootte-akkoord` |
| AGT-32 (dev-loop) en AGT-12 (model 1.0): `jira-taakstroom` (uitbreiden) | label `grootte-akkoord` zetten bij "toch bouwen": in ACT-38.5, of in ACT-02.60 na een grootte-akkoord bij GOV-17; het label blijft tot het einde van de feature |
| Werkmiddel `itemplan` (Atlas) | SPEC: `taken_met_plan` in de uitvoer van conceptmodus en exportmodus (§3.2); tests in §6.1. Geen nieuwe sleutel in het yaml-blok, de vingerafdruk verandert niet, ADR-010 besluit 4 blijft. Bouwwerk met Sentinel-review |
| Capabilities | ongewijzigd; CAP-12 (model 1.0) krijgt in de omschrijving "en de groottegrens per slice (ASM-158)" |
| RACI | ongewijzigd: X12 valt onder de rij van ACT-30.11 (R AGT-08, A ROL-02, controle `itemplan graaf`); de keuze in PRC-38 bij ROL-01; de route "slice te groot" onder ACT-02.5 en GOV-17 |

## 5. Zelf beantwoord (volgt uit goedgekeurd werk)
- **Hoe tellen?** Zoals Sentinel, met dezelfde uitsluitingen; documentatie telt mee: ASM-131.
- **Feature-PR te groot voor de review?** Review in meer delen tot 12 delen, daarboven geparkeerd: ASM-255 (CHG-214 vragen 34, 53). Een hogere bovengrens: OPEN-239.
- **Taak-PR te groot?** Geparkeerd: CHG-214 vraag 52.
- **Akkoord als Atlas een slice splitst?** GOV-17 opnieuw: PRC-02 r.87 schrijft GOV-17 voor "als het sliceplan veranderde"; GOV-06 is het akkoord op het contract (toets Atlas, punt c).

## 6. Vragen aan Carlo
1. Schatting per taak: **nee** (Carlo, 2026-12-18; 4000 is een zachte richtlijn).
2. Tellen bij de backlogcontrole vóór je akkoord: **ja** (Carlo, 2026-12-18).
3. Alleen opsplitsen of stoppen: **nee**, ook "toch bouwen" (Carlo, 2026-12-18).
4. "Toch bouwen" geldt voor de rest van de feature, ook na een planwijziging: **ja** (Carlo, 2026-12-18).
5. Ook bij het akkoord op het sliceplan de keuze "toch bouwen", naast opsplitsen: **ja** (Carlo, 2026-12-18; vraag uit de nacontrole).

Vragen 1 tot en met 5 samen zijn het akkoord op dit voorstel: **Goedgekeurd (2026-12-18, Carlo).**

OPEN-239 (Sentinel boven circa 4800 regels) valt buiten dit voorstel en ligt bij pakket B aan Carlo voor.

## 7. Doorvoer (na akkoord; samen met CHG-214..217)
1. **Model 1.0 (CHG-086):** ACT-01.16, ACT-02.5, 02.9, 02.11, 02.54, 02.60, G-02.17, GOV-17 (uitgang toch bouwen), de route "slice te groot" (tabel en diagram PRC-02); nieuw ASM-158; CAP-12; `wijzigingen.md`.
2. **Dev-loop (CHG-218):** register (ACT-30.11, PRC-30 X10, nieuw X12, ASM-276, OPEN-239, label `grootte-akkoord`, `korte_namen`); `processen/PRC-30` (tabel en diagram); PRC-38 en CHG-214 §4.4 (reden "feature te groot" met drie keuzes); overzichten, `wijzigingen.md`, het artifact.
3. **ADR en werkmiddel (Atlas):** eerst CHG-214 doorvoeren in ADR-007 (ASM-255 staat er nog niet in), daarna V15 en r.83 (§2.3); `itemplan` SPEC §3.2 en §6.1 (`taken_met_plan`), bouw met Sentinel-review.
4. **Skills:** zie §4.

## 8. Risico's
| # | Risico | Maatregel |
| --- | --- | --- |
| 1 | Een feature met hoogstens 10 taken, of met "toch bouwen", komt boven circa 4800 regels; de review geeft `too_big` en het epic wordt geparkeerd | Richtlijn van Atlas bij de planning; planregels als signaal bij GOV-18; ASM-255; OPEN-239 |
| 2 | Gegenereerde ontwerppagina's (html, svg) in de plandocumenten tellen mee in de planregels | Alleen een signaal; de telregel volgt Sentinel, want Sentinel reviewt ze ook |

## 9. Gereserveerde ID's
- **Dev-loop:** CHG-218, B-209 (akkoord), PRC-30 X12, ASM-276, OPEN-239, label `grootte-akkoord`, reden "feature te groot (PRC-30 X12)".
- **Model 1.0:** CHG-086, B-63 (akkoord), ASM-158.

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-18 | Opgesteld op verzoek van de hoofdsessie (wens Carlo, fase 3b); korte modelcontrole; status Ter goedkeuring | Socrates (AGT-02) |
| 0.2 | 2026-12-18 | Controle socrates-licht (punten 2-5) en toets atlas-licht namens Atlas (a1-a4, b, c, d) verwerkt: herkomst ASM-134; 10 taken als afleiding; ASM-276 alle taken met plan; `omvang` als string; `itemplan` geeft `taken_met_plan` en `omvang_som`, `graaf.json` ongewijzigd; vingerafdruk; vaste telregel; route "slice te groot" met GOV-17 (zelf beantwoord, r.87); ADR-007-tekst en volgorde na CHG-214; risico's | Socrates (AGT-02) |
| 0.3 | 2026-12-18 | Antwoorden Carlo: 1 nee, 2 ja, 3 nee. `omvang` vervalt (ASM-134 ongewijzigd; geen yaml-sleutel, geen gevolg voor vingerafdruk en ADR-010); 4000 regels wordt een richtlijn, harde grens alleen 10 taken; planregels bij ACT-02.54 als signaal; X12 alleen taken; keuze "toch bouwen" met label `grootte-akkoord`; OPEN-239 (hogere bovengrens Sentinel); vraag 4 nieuw; ADR-007-tekst, diagram 3a, §4, risico's bijgewerkt | Socrates (AGT-02) |
| 1.0 | 2026-12-18 | Antwoorden Carlo: 4 ja, 5 ja (uitgang "toch bouwen" bij GOV-17 en G-02.17, label via ACT-02.60; ACT-02.9, 02.11, 02.54, diagram 3b). Nacontrole socrates-licht verwerkt: OPEN-239 in §6; ADR-007 r.83 "hoogstens circa 4000"; diagram 3a met eigen route voor X10; planregels alleen meetbaar met een planbranch, anders "niet gemeten". Status Goedgekeurd (2026-12-18, Carlo). Doorvoer in fase 4, samen met CHG-214..217 | Socrates (AGT-02) |
