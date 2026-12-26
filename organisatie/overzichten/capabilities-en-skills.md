# Capabilities en skills

| | |
| --- | --- |
| Model | 1.0, versie 1.0.19, ronde 3 (rollen- en skillmodel) Goedgekeurd (2026-11-25, Carlo, B-46, B-47, B-48); in 1.0.22 administratief gecorrigeerd na de feitencontrole van Atlas (CHG-062); PRP-085 verwerkt (CHG-069, CHG-070); model 1.0 Goedgekeurd (2026-11-25, Carlo, B-51); CHG-081 (B-58): CAP-13, CAP-14, `backlog-regie` (uitbreiden), `dependency-management`; CHG-082 (B-59): CAP-12, CAP-20, CAP-37, CAP-38 (vervallen), `architect-implementation-plan`, `regelbestanden-en-kwaliteitslat` en `ontwerp-controle` (uitbreiden), `backlog-regie`, `weekmoment`, `delivery-management`; CHG-083 (B-60): `requirements-clarification` (uitbreiden); CHG-087 (B-62, Goedgekeurd 2026-12-22): CAP-12, CAP-13, CAP-14, CAP-35, `backlog-regie`, `architect-implementation-plan` en `regelbestanden-en-kwaliteitslat` (bestaat), `regie`, `ontwerp-controle`, nieuw `slice-spec`, en uit de plugin devloop `testplan-economy` en `jira-taakstroom`; CHG-088 (B-63; Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf): `ontwerp-controle` (bestaat), CAP-12, CAP-13, `regie`, `backlog-regie`, `slice-spec`, `architect-vertical-slices`, `architect-implementation-plan`, `jira-taakstroom`, `testplan-economy` |
| Afgeleid uit | `register.yaml` (`capabilities`, `skills`, `skills_niet_in_1_0`, `raci`) |
| Datum | 2026-11-25 |

**Legenda.** CAP = capability · ACT = stap · AGT = agent (AGT-02 Socrates, AGT-03 Atlas, AGT-08 hoofdsessie, AGT-09 Socrates-licht, AGT-10 Atlas-licht, AGT-31 Trace, AGT-32 backlog-manager) · ROL = rol · PRP = voorstel · FND = bevinding · OPEN = open vraag · ASM = aanname · r. = regelnummer.

**Status van een skill** (`bpmn-conventies`):
- **bestaat:** de skill dekt de capability en is gekoppeld aan de agent;
- **uitbreiden:** de skill bestaat, maar dekt de capability niet volledig;
- **koppelen:** de skill bestaat, maar is niet gekoppeld (komt in 1.0.13 niet voor);
- **nieuw:** de skill ontbreekt (met een werknaam);
- **onbekend:** niet vastgesteld of de agent de skill kan gebruiken.

**Gekoppeld** betekent in 1.0: voorgeladen in `skills:` van de agentdefinitie, of bij naam genoemd in de definitie (ASM-36). Dat bewijst niet dat de koppeling technisch werkt. Skills uit een andere plugin (agent-skills, mattpocock-skills) staan daarom op **onbekend**: of een agent ze kan laden, staat niet in de feiten (OPEN-33). De werking van alle skills is niet vastgesteld (OPEN-11).

## 1. Capabilities

Nummers uit 0.18 blijven (B-28). CAP-28 t/m CAP-34 gaan over de bouw en vallen buiten de scope (B-29). CAP-35 t/m CAP-39 zijn nieuw.

| CAP | Naam | Wat | Stappen | Skills |
| --- | --- | --- | --- | --- |
| CAP-01 | intake en overdracht van werk | opdracht vastleggen, agent starten of hervatten | ACT-01.2, 01.8, 03.5, 03.12, 04.57, 04.58, 06.6 | `regie` |
| CAP-02 | requirementsanalyse | eisen, bedrijfsregels, juridische keuzes, visie, kern | ACT-01.3, 01.6, 01.26, 01.54, 02.3 | `requirements-analysis`, `domain-analysis`, `architectuurprofielen`, `domain-modeling`, `idea-refine`, `spec-driven-development`, `grilling` |
| CAP-03 | use cases opstellen | UC- en AC-ID's | ACT-01.9, 02.12 | `uml-use-cases`, `grilling` |
| CAP-04 | use cases toetsen | genoeg om op te ontwerpen? | ACT-01.23, 02.13 | `architect-use-case-review` |
| CAP-05 | architectuurkeuze | profiel-ADR, diagrammen | ACT-01.11, 02.6 | `architect-architecture-choice`, `architectuurprofielen`, `domain-modeling`, `doubt-driven-development`, `grilling` |
| CAP-06 | domeinmodellering | intern domeinmodel, glossary | ACT-01.10, 02.6 | `architect-modeling`, `uml-domain-modelling`, `domain-modeling` |
| CAP-07 | gedragsmodellering | sequentiediagrammen | ACT-01.12, 01.59, 02.6, 02.7 | `architect-modeling`, `uml-sequence-diagrams`, `architect-implementation-plan` |
| CAP-08 | structuurontwerp | klassendiagram, modules per slice | ACT-01.13, 02.6, 02.7 | `architect-modeling`, `uml-class-diagram`, `architect-implementation-plan` |
| CAP-09 | databaseontwerp | databasemodel | ACT-01.24, 01.59, 02.6 | `architect-database`, `architect-modeling`, `doubt-driven-development` |
| CAP-10 | opdelen in slices | sliceplan met volgorde | ACT-01.16, 02.5 | `architect-vertical-slices`, `planning-and-task-breakdown` |
| CAP-11 | bouwcontract ontwerpen | OpenAPI met leesbare versie, of templatecontract | ACT-02.8, 02.58 | `architect-api-contracts`, `api-and-interface-design`, `deprecation-and-migration`, `doubt-driven-development` |
| CAP-12 | implementatieplanning | werkpakketten met aanpak, Vóór de start en testdata per werkpakket (CHG-088); per scherm frontend en backend apart (ASM-130); slice-spec samenstellen (CHG-087; de taken van circa 400 regels, ASM-131, vervallen) | ACT-02.9, 02.68 | `architect-implementation-plan`, `slice-spec`, `planning-and-task-breakdown` |
| CAP-13 | backlog opbouwen | plan-werkmap en planbranch beheren, epic en slice-taken in Jira laten maken en vergelijken met het sliceplan, spec-PR openen en de merge opmerken (CHG-088); uitbreidingslijst (CHG-087; tot CHG-087 concept van epic, taken en subtaken, na GOV-18 in Jira, B-58) | ACT-01.29, 02.59, 02.60, 02.64, 02.66, 02.67, 02.69 | `backlog-regie`, `regie`, `jira-taakstroom` (devloop, ACT-02.59 en 02.60) |
| CAP-14 | poortcontrole | vaste controles op de spec vóór de spec-PR, teruglezen van Jira (CHG-087; "backlog gereed" vervalt) | ACT-02.53, 02.61 | `backlog-regie` |
| CAP-15 | goedkeuring aanvragen en vastleggen | indienen, verwerken, status zetten | ACT-03.1, 03.3, 03.4, 03.7, 03.13, 05.2 | `vragen-en-akkoordrondes`, `documenten-bijwerken` |
| CAP-16 | productbesluit en antwoord (mens) | alleen Carlo | ACT-01.1, 02.2, 03.2, 05.5 | n.v.t. |
| CAP-17 | vragen en grill-sessies | vragen, antwoorden, wijzigingsverzoek, contextverslag | ACT-01.3, 02.3, 04.1 t/m 04.6, 04.55, 04.56 | `vragen-en-akkoordrondes`, `grilling`, `requirements-clarification`, `architect-clarification`, `api-and-interface-design`, `deprecation-and-migration` |
| CAP-18 | escaleren | opties voorleggen, besluit uitvoeren | ACT-03.10, 03.11, 04.52 t/m 04.54, 05.3, 05.4, 05.6, 06.5, 06.7 | `regie`, `vragen-en-akkoordrondes` |
| CAP-19 | blokkades bewaken | melden, vastleggen, oplossen | ACT-06.1, 06.4 | `regie`; ACT-06.1: geen skill, instructie in de agentdefinitie (OPEN-46) |
| CAP-20 | volgorde en flow bewaken | volgende slice of wens, melding bij openen (tot CHG-082: weekmoment, dagstart) | ACT-01.29, 02.1, 02.17, 07.4 | `backlog-regie` |
| CAP-21 | ontwerpbesluiten vastleggen | ADR's | ACT-01.11, 01.24, 02.9, 02.55, 04.4 | `documentation-and-adrs` |
| CAP-22 | ontwikkelafspraken vastleggen | conventiebestand; in slice 1 ook kwaliteitslat en regelbestanden (B-46; stap volgens voorstel CHG-056) | ACT-02.57; ACT-02.6 en 02.7 bij bijwerken | `regelbestanden-en-kwaliteitslat`, `architect-conventions`, `constraint-driven-development`, `context-engineering` |
| CAP-23 | rondes tellen en begrenzen | rondes en afkeuringen in de stand | ACT-03.5, 03.11, 04.51, 04.52, 05.1 | `vragen-en-akkoordrondes`, `regie` |
| CAP-24 | paginalijst en paginabrieven | nu en later, brieven, afstemmen | ACT-01.27, 01.58, 02.15, 02.56 | `paginalijst-en-paginabrieven` |
| CAP-25 | paginaontwerp (mens) | alleen Carlo (ASM-28) | ACT-01.52, 01.28, 02.16 | n.v.t. |
| CAP-26 | contentmodel en configuratie (P1) | | ACT-01.60, 02.7 | `architect-cms-configuratie` |
| CAP-27 | componenten-, route- en dataontwerp (P2) | | ACT-01.59, 02.7 | `architect-componentontwerp` |
| CAP-35 | controle vóór het akkoord | controle, nacontrole; bij GOV-18 de controle van de slice-spec door AGT-10 met de eenvoudscheck (CHG-087; tot CHG-087 toets van backlog-items door Atlas); testplan deel A | ACT-03.6, 03.14, 02.63 | `requirements-validation`, `ontwerp-controle`, `testplan-economy` (devloop, ACT-02.63) |
| CAP-36 | vragendialoog met de project owner | vragen stellen, antwoorden letterlijk teruggeven | ACT-01.2, 02.59, 03.8, 03.9, 04.57 | `regie`, `backlog-regie` (Jira-project vragen, B-58) |
| CAP-37 | stand van de keten bijhouden | stand in de klantrepo (ASM-80, ASM-104) | ACT-01.2, 02.17, 03.5, 03.13, 06.4, 07.4 | `regie`, `backlog-regie` |
| CAP-38 | wekmechanisme beheren (vervallen, B-59) | was: cron-taak van het weekmoment | — (ACT-07.2 vervallen) | — |
| CAP-39 | ontwerppagina maken | HTML-pagina van een ontwerpdocument met akkoord; publiceren als Artifact optioneel | ACT-01.13, 01.24, 01.59, 01.60, 02.8; 02.6 en 02.7 bij een wijziging | `ontwerppagina` |

## 2. Skills

| Skill | Plugin | Status | Capability | Gebruikers | Wat er moet veranderen |
| --- | --- | --- | --- | --- | --- |
| `requirements-analysis` | socrates | bestaat | CAP-02 | AGT-02 | — (PRP-078 doorgevoerd in CHG-076) |
| `domain-analysis` | socrates | bestaat | CAP-02 | AGT-02 | — |
| `uml-use-cases` | socrates | bestaat | CAP-03 | AGT-02 | — |
| `paginalijst-en-paginabrieven` | socrates | bestaat | CAP-24 | AGT-02 | — |
| `requirements-validation` | socrates | bestaat | CAP-35 | AGT-09 (voorgeladen), AGT-02 | — (PRP-073 en PRP-081 deel A doorgevoerd in CHG-076) |
| `requirements-clarification` | socrates | uitbreiden | CAP-17 | AGT-02, AGT-09 | vragen over paginabrieven horen er ook bij (ASM-118 regel 3); de skill leest alleen eisen, use cases en bedrijfsregels (r.17). Doorvoeren samen met de dev-loop (CHG-083, B-60) |
| `regie` | socrates | bestaat | CAP-01, 18, 19, 23, 36, 37 | AGT-08 | — (PRP-072, 075, 080, 081 en 085 doorgevoerd in fase 1; herschreven in dev-loop CHG-224, 8e3002c: plan-werkmap, Trace, backlog-manager, slice-spec, controle met eenvoudscheck, spec-PR; ook ACT-02.64, 02.66, 02.67, 02.69, CHG-087; bijgewerkt in dev-loop CHG-225 t/m CHG-227: planbranch, basisbranch, merge zelf opmerken, open vragen; CHG-088) |
| `vragen-en-akkoordrondes` | socrates en atlas | bestaat | CAP-15, 17, 23 | AGT-02, AGT-03 (voorgeladen) | — (PRP-081 en 085 doorgevoerd in fase 1, beide kopieën) |
| `architectuurprofielen` | socrates en atlas | bestaat | CAP-02, 05 | AGT-02, AGT-03 | twee kopieën, samen bijwerken en vergelijken (PRP-083, B-47) |
| `documenten-bijwerken` | socrates en atlas | bestaat | CAP-15 | AGT-02, AGT-03 | idem |
| `overdracht` | socrates en atlas | bestaat | CAP-01 | AGT-02, AGT-03 | idem; geen vaste stap |
| `kort` | socrates en atlas | bestaat | alle schrijvende stappen | AGT-02, 03, 09, 10 (voorgeladen) | idem |
| `architect-use-case-review` | atlas | bestaat | CAP-04 | AGT-03 | — (PRP-085 deel B doorgevoerd in CHG-078: lopend contextverslag, hervatten binnen een toetsronde) |
| `architect-architecture-choice` | atlas | bestaat | CAP-05 | AGT-03 | — (PRP-082 doorgevoerd in CHG-078: r.57 ADR bij elke wijziging van het globale ontwerp) |
| `architect-cms-configuratie` | atlas | bestaat | CAP-26 | AGT-03 | — |
| `architect-componentontwerp` | atlas | bestaat | CAP-27 | AGT-03 | — |
| `architect-modeling` | atlas | bestaat | CAP-06, 07, 08, 09 | AGT-03 | — |
| `uml-domain-modelling` | atlas | bestaat | CAP-06 | AGT-03 | — (CHG-075 doorgevoerd: r.72 traceertabel alleen in het eigen regeldocument, B-55) |
| `uml-sequence-diagrams` | atlas | bestaat | CAP-07 | AGT-03, AGT-10 | — (PRP-082 doorgevoerd in CHG-078: r.12) |
| `uml-class-diagram` | atlas | bestaat | CAP-08 | AGT-03 | — (PRP-082 doorgevoerd in CHG-078: r.12; `render-png.mjs` zonder Paperclip-pad) |
| `architect-database` | atlas | bestaat | CAP-09 | AGT-03 | — |
| `architect-vertical-slices` | atlas | bestaat | CAP-10 | AGT-03 | — (PRP-079 doorgevoerd in CHG-078: akkoord op het sliceplan; kolom epic en de notitie boven circa 4.000 regels, CHG-088) |
| `architect-api-contracts` | atlas | bestaat | CAP-11 | AGT-03 | — (PRP-079 en PRP-074 doorgevoerd in CHG-078: r.41, r.63) |
| `architect-conventions` | atlas | bestaat | CAP-22 | AGT-03 | — (PRP-074 en PRP-084 deel A doorgevoerd in CHG-078: lichte controle, definition of done in CONSTRAINTS.md, bijwerken) |
| `regelbestanden-en-kwaliteitslat` | atlas | bestaat (uitbreiden van CHG-082 t/m CHG-087) | CAP-22 | AGT-03 | — (werkregel 1 en "werkpakket" in plaats van "taak" doorgevoerd in dev-loop CHG-224, 8e3002c; AGENTS.md van lopende klantprojecten niet nagegaan; CHG-087). Eerder: nieuw in fase 3, CHG-078 (CONSTRAINTS.md, CLAUDE.md met de kop "Voor de bouw" en AGENTS.md met de zes werkregels; B-55) |
| `architect-implementation-plan` | atlas | bestaat (uitbreiden van CHG-082 t/m CHG-087) | CAP-12, 07, 08 | AGT-03 | — (Vóór de start, testdata per werkpakket en de snede boven circa 4.000 regels, CHG-088; doorgevoerd in dev-loop CHG-221..224, d8c6123, 8e3002c: splitsing per scherm, aanpak per werkpakket, geen taken van circa 400 regels, de toets van backlog-items eruit; ondersteunt ACT-03.6 en 03.14 bij GOV-18 niet meer; CHG-087). Eerder: PRP-080, PRP-081 deel A en PRP-082 doorgevoerd in CHG-078 |
| `architect-clarification` | atlas | bestaat | CAP-17 | AGT-03, AGT-10 | — |
| `ontwerppagina` | atlas | bestaat | CAP-39 | AGT-03 | — |
| `ontwerp-controle` | atlas | bestaat (uitbreiden van CHG-082 t/m CHG-088) | CAP-35 | AGT-10 (voorgeladen) | — (de rij Implementatieplan controleert nu de splitsing per scherm en de afhankelijkheid van het backendpakket, ASM-130; ook §11 van de spec, en de ontwerppagina wordt niet opnieuw gemaakt; CHG-088). Sinds CHG-087 ook de rij slice-spec met de eenvoudscheck en de controle dat elk pad uit de spec op de planbranch bestaat (2089e9c, 8e3002c). Eerder: nieuw in fase 2, CHG-078 (controlelijst voor al het werk van Atlas, met nacontrole; PRP-074) |
| `slice-spec` | atlas | bestaat | CAP-12 | AGT-03 | — (nieuw in model 1.0 met CHG-087; 8e3002c; §11 Vóór de start en de vraag boven circa 4.000 regels, en de bestandsnaam `docs/slices/<slice-id>.md`, CHG-088) |
| `testplan-economy` | devloop | zie dev-loop register (bestaat) | CAP-35 | AGT-31 | — (alleen deel A, ACT-02.63; CHG-087) |
| `jira-taakstroom` | devloop | zie dev-loop register (bestaat) | CAP-13 | AGT-32 | — (Create en Read van een epic, ACT-02.60, 07.4; CHG-087. Inspect, issuetype, Blocks en status per rol, ACT-01.2, 02.59; CHG-088) |
| `backlog-regie` | socrates | bestaat (uitbreiden van CHG-081 t/m CHG-087) | CAP-13, 14, 20, 36, 37 | AGT-08 | — (herschreven in dev-loop CHG-224, 8e3002c: stand en uitbreidingslijst in `<root>/.devloop/`, plan-werkmap, Jira na GOV-17 met één keer teruglezen, vaste controles op de spec, melding bij openen; ACT-02.11 en 02.54 vervallen; CHG-087; daarna epic per slice vóór Create, Inspect, planbranch opruimen, basisbranch, merge zelf opmerken en het Jira-project vragen bij de opdracht, CHG-088). Tot CHG-087: het backlog staat in Jira (B-58): Jira-project vragen, concept, in Jira zetten en controleren; doorvoeren samen met de dev-loop (B-58 vraag 13; register `meta.openstaand_chg081`). Sinds CHG-082 (B-59): weekmoment, cron-taak, inhaalcheck en dagstart eruit, melding bij openen, statussen en koppeltype van ASM-126, aanleiding van PRC-02 (ASM-129; `meta.openstaand_chg082`). Eerder: PRP-077 doorgevoerd in fase 1 |
| `grilling` | mattpocock-skills | onbekend | CAP-02, 03, 05, 17 | AGT-02, AGT-03 | — (OPEN-33) |
| `domain-modeling` | mattpocock-skills | onbekend | CAP-02, 06, 21 | AGT-02, AGT-03 | — (OPEN-33) |
| `research` | mattpocock-skills | onbekend | geen vaste stap | AGT-03, AGT-10 | — (OPEN-33) |
| `idea-refine` | agent-skills | onbekend | CAP-02 | AGT-02 | — (OPEN-33) |
| `spec-driven-development` | agent-skills | onbekend | CAP-02 | AGT-02 | — (OPEN-33) |
| `planning-and-task-breakdown` | agent-skills | onbekend | CAP-10, 12 | AGT-03 | — (OPEN-33) |
| `documentation-and-adrs` | agent-skills | onbekend | CAP-21 | AGT-03 | — (OPEN-33) |
| `doubt-driven-development` | agent-skills | onbekend | CAP-05, 09, 11 | AGT-03 | — (OPEN-33) |
| `api-and-interface-design` | agent-skills | onbekend | CAP-11, 17 | AGT-03 | — (OPEN-33) |
| `deprecation-and-migration` | agent-skills | onbekend | CAP-11, 17 | AGT-03 | — (OPEN-33) |
| `constraint-driven-development` | agent-skills | onbekend | CAP-22 (kwaliteitslat, B-46) | AGT-03 | — (OPEN-33) |
| `context-engineering` | agent-skills | onbekend | CAP-22 (regelbestanden, B-47 vraag 36) | AGT-03 | — (`atlas.md` r.61 noemt hem, PRP-084 deel B doorgevoerd in CHG-078) (OPEN-33) |

**Telling (CHG-088):** 43 skills uit de plugins socrates, atlas en andere plugins: 30 bestaat, 1 uitbreiden (`requirements-clarification`, sinds CHG-083, B-60; tot CHG-088 ook `ontwerp-controle`), 0 nieuw en 12 onbekend; daarnaast 2 skills uit de plugin devloop (`testplan-economy`, `jira-taakstroom`), met hun status in het dev-loop register. Sinds CHG-087 naar bestaat: `backlog-regie`, `architect-implementation-plan`, `regelbestanden-en-kwaliteitslat`; nieuw en bestaat: `slice-spec`. **Tot CHG-087:** 42 skills: 25 bestaat, 5 uitbreiden (`backlog-regie`, sinds CHG-081, B-58; `architect-implementation-plan`, `regelbestanden-en-kwaliteitslat` en `ontwerp-controle`, sinds CHG-082, B-59; `requirements-clarification`, sinds CHG-083, B-60), 0 nieuw en 12 onbekend (sinds 1.0.27: `architect-use-case-review` naar uitbreiden, PRP-085, B-50; sinds CHG-076: `requirements-analysis` en `requirements-validation` naar bestaat; sinds CHG-077: `regie`, `vragen-en-akkoordrondes` en `backlog-regie` naar bestaat na fase 1; sinds CHG-078: de acht uitbreidingen en de twee nieuwe skills van Atlas naar bestaat na fase 2 en 3). De 12 onbekend zijn de skills uit andere plugins (OPEN-33). Niet in de keten en niet meegeteld: de zes `bpmn-*`-skills van Socrates (alleen PRC-08, op verzoek) en `improve-codebase-architecture` en `codebase-design` van Atlas (bestaande code beoordelen; status onbekend).

## 3. Skills die in 1.0 niet meer gebruikt worden

Ze stonden in `skills/` (weggehaald na B-55, afbouwlijst C1; de git-geschiedenis bewaart ze) of staan op het Paperclip-platform. Zie `afbouwlijst-paperclip.md`.

| Skill | Paperclip-resten | Wat in 1.0 overgaat |
| --- | --- | --- |
| `backlog-management` | backlog in Paperclip-issues (r.8), issue per uitbreiding (r.33) | uitbreidingslijst en "klaar om op te pakken" naar `backlog-regie` |
| `weekmoment` | weekmoment-issue met kaarten, routine maandag 04:00, `para-memory-files` | het weekmoment vervalt ook in 1.0 (B-59); afname, top 5, retro, focusdoel en limieten vallen weg |
| `quality-gates` | bewijs op het issue, kaarten, vervallen GOV's | revisiecontrole en "backlog gereed" naar `backlog-regie` |
| `delivery-management` | bord met statussen en toewijzing, limieten, budget, herinnering als comment | telling voor de dagstart vervalt (B-59); bord, limieten en budget vallen weg |
| `escalation-management` | issue op geblokkeerd, budget 80% | escalatie via `regie`; GOV-07-vraag via `backlog-regie` |
| `agent-orchestration` | comment op het bovenliggende issue | vervangen door `regie` |
| `requirements-orchestration` | wens als issue, Paperclip-project | vervangen door `regie` |
| `dependency-management` | afhankelijkheden op de issues | als koppeling in Jira (ASM-102, B-58) |
| `sprint-planning` | Paperclip-document en kaart | geen sprints |
| `oordeel-hulp` | Dr. Evil, issue | niet in de keten |
| `code-reviewer`, `frontend-ui-engineering-fork`, `npm-test-project`, `performance-optimization-fork`, `testplan-en-rapport` | niet per regel nagelopen | bouw, buiten de scope (B-29) |
| `paperclip`, `paperclip-converting-plans-to-tasks`, `para-memory-files` | het platform zelf | vervallen met Paperclip |
