# Activiteit-skillmatrix

| | |
| --- | --- |
| Model | 1.0, versie 1.0.19, ronde 3 (rollen- en skillmodel) Goedgekeurd (2026-11-25, Carlo, B-46, B-47, B-48); skillstatus per stap bijgewerkt voor PRP-085 en de naam van ACT-04.4 (CHG-069, CHG-070); `regie`, `backlog-regie` en `vragen-en-akkoordrondes` op b na fase 1, `requirements-analysis` en `requirements-validation` op b na CHG-076 (CHG-077); de skills van Atlas op b na fase 2 en 3 (CHG-078); de toelichting tussen haakjes noemt wat is doorgevoerd; model 1.0 Goedgekeurd (2026-11-25, Carlo, B-51); CHG-081 (B-58): ACT-02.59 t/m 02.61 erbij, ACT-01.2 met `backlog-regie`, `backlog-regie` op u (doorvoeren samen met de dev-loop); CHG-082 (B-59): ACT-07.1 t/m 07.3 vervallen, ACT-07.4 heet "Melding bij openen uitvoeren", `architect-implementation-plan`, `regelbestanden-en-kwaliteitslat` en `ontwerp-controle` op u; CHG-083 (B-60): `requirements-clarification` op u bij ACT-04.3 en 04.4; CHG-087 (B-62, Goedgekeurd 2026-12-22): PRC-02 "spec per slice" met ACT-02.63, 02.64, 02.66 t/m 02.69 erbij en ACT-02.11, 02.54 vervallen; `backlog-regie`, `architect-implementation-plan` en `regelbestanden-en-kwaliteitslat` op b; `slice-spec` b; uit de plugin devloop `testplan-economy` en `jira-taakstroom` (status in het dev-loop register, d); bij GOV-18 controleert AGT-10; CHG-088 (B-63; Goedgekeurd op doorlopende go (2026-12-26, Carlo, B-63); Carlo evalueert achteraf): `ontwerp-controle` op b, `jira-taakstroom` ook bij ACT-01.2 en 02.59 (Inspect) |
| Afgeleid uit | `register.yaml` (`raci`: velden `cap` en `skills`) |
| Datum | 2026-11-25 |

**Legenda.** ACT = stap · CAP = capability (namen in `capabilities-en-skills.md`) · AGT = agent · PRP = voorstel · OPEN = open vraag. Status per skill bij deze stap: **b** = bestaat, **u** = uitbreiden, **n** = nieuw, **o** = onbekend (andere plugin, OPEN-33), **d** = skill uit de plugin devloop, status in het dev-loop register (CHG-087). "maker" = AGT-02 of AGT-03 (tot CHG-087 AGT-08 bij GOV-18); "controleur" = AGT-09 of AGT-10, bij GOV-18 AGT-10 met de eenvoudscheck (tot CHG-087 AGT-03). Alle 89 stappen van PRC-01 t/m PRC-07 staan erin (85 tot CHG-087, 88 tot CHG-082, 85 tot CHG-081). De vervallen stappen ACT-07.1 t/m 07.3 staan alleen als naslag onder PRC-07.

## PRC-01 nieuwe klant tot ontwerp en sliceplan (22 stappen)

| ACT | Naam | Uitvoerder | CAP | Skills |
| --- | --- | --- | --- | --- |
| ACT-01.1 | Opdracht geven | ROL-01 | CAP-16 | n.v.t. (mens) |
| ACT-01.52 | Design systeem maken en aanleveren | ROL-01 | CAP-25 | n.v.t. (mens) |
| ACT-01.2 | Opdracht vastleggen en doorgeven aan de analist | AGT-08 | CAP-01, 36, 37 | `regie` b, `backlog-regie` b (Jira-project vragen, B-58, zie OPEN-56; plan-werkmap via ACT-02.66, CHG-087), `jira-taakstroom` d (Inspect door AGT-32; CHG-088) |
| ACT-01.3 | Plan, bedrijf en domein onderzoeken | AGT-02 | CAP-02, 17 | `requirements-analysis` b, `domain-analysis` b, `vragen-en-akkoordrondes` b, `grilling` o, `idea-refine` o |
| ACT-01.6 | Analysedocument opstellen | AGT-02 | CAP-02 | `requirements-analysis` b (PRP-078 doorgevoerd, CHG-076), `domain-analysis` b, `domain-modeling` o, `spec-driven-development` o |
| ACT-01.26 | Visie en projecttype vastleggen | AGT-02 | CAP-02 | `requirements-analysis` b, `architectuurprofielen` b, `idea-refine` o |
| ACT-01.9 | Use cases met acceptatiecriteria opstellen | AGT-02 | CAP-03 | `uml-use-cases` b, `vragen-en-akkoordrondes` b, `grilling` o |
| ACT-01.27 | Paginalijst en paginabrieven opstellen | AGT-02 | CAP-24 | `paginalijst-en-paginabrieven` b, `architectuurprofielen` b |
| ACT-01.23 | Use cases en paginabrieven toetsen | AGT-03 | CAP-04 | `architect-use-case-review` b (PRP-085 doorgevoerd, CHG-078), `vragen-en-akkoordrondes` b (PRP-085: vaste sessie met lopend verslag) |
| ACT-01.54 | Kern markeren | AGT-02 | CAP-02 | `requirements-analysis` b |
| ACT-01.8 | Architectuur en paginaontwerp laten starten | AGT-08 | CAP-01 | `regie` b |
| ACT-01.11 | Architectuurkeuze en profiel vastleggen | AGT-03 | CAP-05, 21 | `architect-architecture-choice` b (PRP-082 doorgevoerd, CHG-078), `architectuurprofielen` b, `vragen-en-akkoordrondes` b, `documentation-and-adrs` o, `domain-modeling` o, `doubt-driven-development` o, `grilling` o |
| ACT-01.28 | Sleutelpagina's en paginatypen ontwerpen | ROL-01 | CAP-25 | n.v.t. (mens) |
| ACT-01.58 | Paginabrieven en ontwerp afstemmen | AGT-02 | CAP-24 | `paginalijst-en-paginabrieven` b |
| ACT-01.60 | Contentmodel en platformconfiguratie opstellen (P1) | AGT-03 | CAP-26, 39 | `architect-cms-configuratie` b, `architectuurprofielen` b, `ontwerppagina` b |
| ACT-01.59 | Componenten-, route- en dataontwerp opstellen (P2) | AGT-03 | CAP-27, 07, 09, 39 | `architect-componentontwerp` b, `uml-sequence-diagrams` b, `architect-database` b, `ontwerppagina` b |
| ACT-01.10 | Domeinmodel opstellen bij maatwerk (intern, P3) | AGT-03 | CAP-06 | `architect-modeling` b, `uml-domain-modelling` b (CHG-075 doorgevoerd, B-55), `domain-modeling` o |
| ACT-01.12 | Sequentiediagrammen opstellen bij maatwerk (intern, P3) | AGT-03 | CAP-07 | `architect-modeling` b, `uml-sequence-diagrams` b (PRP-082 doorgevoerd, CHG-078) |
| ACT-01.13 | Klassendiagram opstellen bij maatwerk (P3) | AGT-03 | CAP-08, 39 | `architect-modeling` b, `uml-class-diagram` b (PRP-082 doorgevoerd, CHG-078), `ontwerppagina` b |
| ACT-01.24 | Databaseontwerp kern opstellen bij maatwerk (P3) | AGT-03 | CAP-09, 21, 39 | `architect-database` b, `architect-modeling` b, `ontwerppagina` b, `domain-modeling` o, `doubt-driven-development` o |
| ACT-01.16 | Voorlopig sliceplan opstellen | AGT-03 | CAP-10 | `architect-vertical-slices` b (PRP-079 doorgevoerd, CHG-078), `planning-and-task-breakdown` o |
| ACT-01.29 | Later-pagina's op uitbreidingslijst zetten | AGT-08 | CAP-13, 20 | `backlog-regie` b (PRP-077; CHG-087) |

## PRC-02 spec per slice (27 stappen; 23 tot CHG-087, 20 tot CHG-081)

| ACT | Naam | Uitvoerder | CAP | Skills |
| --- | --- | --- | --- | --- |
| ACT-02.66 | Plan-werkmap maken | AGT-08 | CAP-13 | `regie` b, `backlog-regie` b (CHG-087) |
| ACT-02.1 | Volgende slice of wens bepalen | AGT-08 | CAP-20 | `backlog-regie` b |
| ACT-02.2 | Volgende slice of wens kiezen | ROL-01 | CAP-16 | n.v.t. (mens) |
| ACT-02.3 | Eisen van de wens analyseren | AGT-02 | CAP-02, 17 | `requirements-analysis` b (PRP-078 doorgevoerd, CHG-076), `domain-analysis` b, `vragen-en-akkoordrondes` b, `grilling` o |
| ACT-02.12 | Use cases van de wens opstellen | AGT-02 | CAP-03 | `uml-use-cases` b, `vragen-en-akkoordrondes` b, `grilling` o |
| ACT-02.15 | Ontwerpbehoefte bepalen en brieven opstellen | AGT-02 | CAP-24 | `paginalijst-en-paginabrieven` b |
| ACT-02.13 | Wens: use cases en brieven toetsen | AGT-03 | CAP-04 | `architect-use-case-review` b, `vragen-en-akkoordrondes` b (PRP-085: vaste sessie met lopend verslag) |
| ACT-02.16 | Pagina's en nieuwe patronen ontwerpen | ROL-01 | CAP-25 | n.v.t. (mens) |
| ACT-02.56 | Brieven en ontwerp van wens afstemmen | AGT-02 | CAP-24 | `paginalijst-en-paginabrieven` b |
| ACT-02.5 | Wens opdelen in slices en sliceplan bijwerken | AGT-03 | CAP-10 | `architect-vertical-slices` b, `architectuurprofielen` b, `planning-and-task-breakdown` o |
| ACT-02.6 | Globaal ontwerp of profiel bijwerken | AGT-03 | CAP-05 t/m 09 | `architect-architecture-choice` b, `architectuurprofielen` b, de skills van het profiel, `documenten-bijwerken` b, `ontwerppagina` b (bij een gewijzigd document met akkoord); bij een nieuwe NFR of afspraak ook `regelbestanden-en-kwaliteitslat` b (CHG-087) en `architect-conventions` b |
| ACT-02.55 | Ontwerpbesluit vastleggen bij wijziging | AGT-03 | CAP-21 | `documentation-and-adrs` o |
| ACT-02.7 | Ontwerp per slice opstellen | AGT-03 | CAP-07, 08, 26, 27 | `architect-implementation-plan` b (CHG-087; PRP-082 doorgevoerd, CHG-078), skills van het profiel, `ontwerppagina` b (als het meegaat in GOV-18, bij een voorwaarde); bij een nieuwe NFR of afspraak ook `regelbestanden-en-kwaliteitslat` b (CHG-087) en `architect-conventions` b |
| ACT-02.8 | Bouwcontract opstellen | AGT-03 | CAP-11, 39 | `architect-api-contracts` b (PRP-079 en PRP-074 doorgevoerd, CHG-078), `ontwerppagina` b, `api-and-interface-design` o, `deprecation-and-migration` o, `doubt-driven-development` o |
| ACT-02.58 | Leesbare versie opnieuw maken | AGT-03 | CAP-11 | `architect-api-contracts` b |
| ACT-02.57 | Conventiebestand, kwaliteitslat en regelbestanden opstellen (slice 1) | AGT-03 | CAP-22 | `regelbestanden-en-kwaliteitslat` b (CHG-087; PRP-084, nieuw in fase 3, CHG-078), `architect-conventions` b (PRP-074 en PRP-084 doorgevoerd, CHG-078), `constraint-driven-development` o, `context-engineering` o |
| ACT-02.9 | Implementatieplan opstellen | AGT-03 | CAP-12, 21 | `architect-implementation-plan` b (CHG-087: splitsing per scherm, aanpak per werkpakket; PRP-082 doorgevoerd, CHG-078), `planning-and-task-breakdown` o, `documentation-and-adrs` o |
| ACT-02.63 | Testplan deel A opstellen | AGT-31 | CAP-35 | `testplan-economy` d (CHG-087) |
| ACT-02.68 | Slice-spec samenstellen | AGT-03 | CAP-12 | `slice-spec` b (CHG-087) |
| ACT-02.64 | Plan-werkmap vastleggen (commit) | AGT-08 | CAP-13 | `regie` b (CHG-087) |
| ACT-02.53 | Vaste controles uitvoeren | AGT-08 | CAP-14 | `backlog-regie` b |
| ACT-02.69 | Spec-PR openen | AGT-08 | CAP-13, 15 | `regie` b (CHG-087) |
| ACT-02.59 | Jira-project vragen en vastleggen | AGT-08 | CAP-13, 36 | `backlog-regie` b, `jira-taakstroom` d (Inspect door AGT-32; CHG-088) |
| ACT-02.60 | Epic en slice-taken in Jira maken | AGT-32 | CAP-13 | `jira-taakstroom` d (Create; CHG-087) |
| ACT-02.61 | Epic en slice-taken teruglezen | AGT-08 | CAP-14 | `backlog-regie` b |
| ACT-02.17 | Uitbreidingslijst en stand bijwerken | AGT-08 | CAP-20, 37 | `backlog-regie` b |
| ACT-02.67 | Plan-werkmap opruimen | AGT-08 | CAP-13 | `regie` b, `backlog-regie` b (CHG-087) |

Vervallen met CHG-087 (naslag, niet meegeteld): ACT-02.11 Backlog-items maken uit de werkpakketten (CAP-13), ACT-02.54 Backlog gereed controleren (CAP-14); beide `backlog-regie`.

## PRC-03 akkoord-poort van de project owner (14 stappen)

| ACT | Naam | Uitvoerder | CAP | Skills |
| --- | --- | --- | --- | --- |
| ACT-03.1 | Document ter goedkeuring indienen | maker | CAP-15 | `vragen-en-akkoordrondes` b; bij AGT-08 `regie` b |
| ACT-03.5 | Controle laten uitvoeren | AGT-08 | CAP-01, 23, 37 | `regie` b |
| ACT-03.6 | Controle uitvoeren | controleur | CAP-35 | AGT-09: `requirements-validation` b (CHG-076); AGT-10: `ontwerp-controle` b (CHG-088, u van CHG-082 t/m CHG-088; PRP-074, nieuw in fase 2, CHG-078; bij GOV-18 met de rij eenvoudscheck, CHG-087). Tot CHG-087 bij GOV-18 AGT-03: `architect-implementation-plan` |
| ACT-03.7 | Bevindingen verwerken | maker | CAP-15 | `vragen-en-akkoordrondes` b, `documenten-bijwerken` b |
| ACT-03.8 | Vragen aan de project owner stellen | AGT-08 | CAP-36 | `regie` b |
| ACT-03.2 | Document beoordelen en besluiten | ROL-01 | CAP-16 | n.v.t. (mens) |
| ACT-03.4 | Vraag of opmerking van Carlo beantwoorden | maker | CAP-15 | `vragen-en-akkoordrondes` b |
| ACT-03.9 | Antwoorden letterlijk teruggeven | AGT-08 | CAP-36 | `regie` b |
| ACT-03.3 | Antwoorden verwerken | maker | CAP-15 | `documenten-bijwerken` b, `vragen-en-akkoordrondes` b |
| ACT-03.12 | Verwerking laten nacontroleren | AGT-08 | CAP-01 | `regie` b (PRP-081) |
| ACT-03.14 | Verwerking nacontroleren | controleur | CAP-35 | als ACT-03.6: `requirements-validation` b; `ontwerp-controle` b (CHG-088) (PRP-081 doorgevoerd, CHG-076 en CHG-078); `architect-implementation-plan` niet meer bij GOV-18 (CHG-087) |
| ACT-03.13 | Goedkeuring vastleggen | maker | CAP-15, 37 | `vragen-en-akkoordrondes` b; de stand: `regie` b |
| ACT-03.10 | Vastgelopen controle voorleggen | AGT-08 | CAP-18 | `regie` b (PRP-081) |
| ACT-03.11 | Besluit over de controle doorgeven | AGT-08 | CAP-18, 23 | `regie` b |

## PRC-04 vragenloop en grill-sessie (14 stappen)

| ACT | Naam | Uitvoerder | CAP | Skills |
| --- | --- | --- | --- | --- |
| ACT-04.1 | Ontvanger van de vraag bepalen | vrager | CAP-17 | `vragen-en-akkoordrondes` b |
| ACT-04.2 | Vragen stellen, grill-ronde | vrager | CAP-17 | `vragen-en-akkoordrondes` b, `grilling` o |
| ACT-04.57 | Vragen doorgeven aan de ontvanger | AGT-08 | CAP-01, 36 | `regie` b (PRP-085: vraag aan Carlo uit een lopende sessie) |
| ACT-04.3 | Vragen beantwoorden | ontvanger | CAP-17 | `requirements-clarification` u (CHG-083), `architect-clarification` b, `vragen-en-akkoordrondes` b (PRP-085: productkeuze in de sessie direct aan Carlo); n.v.t. bij ROL-01 |
| ACT-04.4 | Wijzigingsverzoek opstellen (tot 1.0.26 "of productvraag"; B-50, ASM-123) | eigenaar van het goedgekeurde document (ontvanger of vrager) | CAP-17, 21 | `requirements-clarification` u (CHG-083), `architect-clarification` b, `documenten-bijwerken` b; bij Atlas ook `documentation-and-adrs` o, `api-and-interface-design` o, `deprecation-and-migration` o |
| ACT-04.58 | Antwoorden letterlijk teruggeven aan de vrager | AGT-08 | CAP-01 | `regie` b (PRP-085: stand per ronde) |
| ACT-04.5 | Antwoorden beoordelen | vrager | CAP-17 | `vragen-en-akkoordrondes` b (PRP-085: lopend contextverslag) |
| ACT-04.51 | Rondes zonder voortgang tellen | vrager | CAP-23 | `vragen-en-akkoordrondes` b (PRP-081) |
| ACT-04.6 | Volgende ronde stellen | vrager | CAP-17 | `vragen-en-akkoordrondes` b |
| ACT-04.52 | Vastgelopen vraag escaleren | vrager | CAP-18, 23 | `vragen-en-akkoordrondes` b |
| ACT-04.53 | Vraag-escalatie met opties voorleggen | AGT-08 | CAP-18 | `regie` b |
| ACT-04.54 | Escalatiebesluit doorgeven | AGT-08 | CAP-18 | `regie` b |
| ACT-04.55 | Contextverslag opstellen | vrager | CAP-17 | `vragen-en-akkoordrondes` b (PRP-085: lopend contextverslag) |
| ACT-04.56 | Contextverslag bevestigen of aanvullen | ontvanger | CAP-17 | `vragen-en-akkoordrondes` b |

## PRC-05 afkeuring en herziening (6 stappen)

| ACT | Naam | Uitvoerder | CAP | Skills |
| --- | --- | --- | --- | --- |
| ACT-05.1 | Afkeuringen tellen | maker | CAP-23 | `vragen-en-akkoordrondes` b (PRP-081) |
| ACT-05.2 | Commentaar verwerken en document herzien | maker | CAP-15 | `documenten-bijwerken` b, `vragen-en-akkoordrondes` b |
| ACT-05.3 | Escalatie melden aan de hoofdsessie | maker | CAP-18 | `vragen-en-akkoordrondes` b |
| ACT-05.4 | Afkeuring-escalatie met opties voorleggen | AGT-08 | CAP-18 | `regie` b (PRP-072) |
| ACT-05.5 | Besluit over vastgelopen document nemen | ROL-01 | CAP-16 | n.v.t. (mens) |
| ACT-05.6 | Besluit uitvoeren | AGT-08 | CAP-18 | `regie` b (PRP-072) |

## PRC-06 blokkade afhandelen (5 stappen)

| ACT | Naam | Uitvoerder | CAP | Skills |
| --- | --- | --- | --- | --- |
| ACT-06.1 | Blokkade vastleggen en melden | agent | CAP-19 | geen skill: instructie in de agentdefinitie (Eindbericht, status geblokkeerd); of dat volstaat: OPEN-46 |
| ACT-06.4 | Blokkade oplossen of eigenaar toewijzen | AGT-08 | CAP-19, 37 | `regie` b (PRP-072) |
| ACT-06.6 | Geblokkeerde agent hervatten | AGT-08 | CAP-01 | `regie` b |
| ACT-06.5 | Blokkade escaleren | AGT-08 | CAP-18 | `regie` b |
| ACT-06.7 | Escalatiebesluit uitvoeren | AGT-08 | CAP-18 | `regie` b |

## PRC-07 melding bij openen (1 stap; 4 tot CHG-082)

| ACT | Naam | Uitvoerder | CAP | Skills |
| --- | --- | --- | --- | --- |
| ACT-07.4 | Melding bij openen uitvoeren (tot CHG-082: Dagstart uitvoeren) | AGT-08 | CAP-20, 37 | `backlog-regie` b (ASM-105; CHG-087); het lezen van een epic door AGT-32 met `jira-taakstroom` d |

Vervallen met B-59 (naslag, niet meegeteld): ACT-07.1 Weekmoment uitvoeren (CAP-20, 37), ACT-07.2 Cron-taak controleren en zo nodig opnieuw aanzetten (CAP-38), ACT-07.3 Gemist weekmoment melden (CAP-20); alle drie `backlog-regie`.

## Samenvatting

- **89 stappen** (85 tot CHG-087; 88 tot CHG-082; 85 tot CHG-081): 7 van Carlo (n.v.t.), 1 zonder skill met een open vraag (ACT-06.1, OPEN-46), 81 met minstens één skill.
- **Van die 81 (CHG-088):** 2 stappen hebben een skill met status u: `requirements-clarification` (CHG-083) bij ACT-04.3 en 04.4. `ontwerp-controle` staat op b (CHG-088; tot dan ook ACT-03.6 en 03.14 met u, samen 4 stappen). `backlog-regie`, `architect-implementation-plan` en `regelbestanden-en-kwaliteitslat` staan op b (doorgevoerd in dev-loop CHG-219..224). ACT-01.2, 02.59, 02.60, 02.63 en 07.4 gebruiken een skill uit de plugin devloop (d).
- **Tot CHG-087** (naslag): van 77 stappen hadden er 19 een skill met status u (17 tot CHG-083):
  - `backlog-regie` (uitbreiden sinds CHG-081, B-58; doorvoeren samen met de dev-loop) bij ACT-01.2, 01.29, 02.1, 02.11, 02.17, 02.53, 02.54, 02.59, 02.60, 02.61 en 07.4;
  - `architect-implementation-plan` (CHG-082, B-59) bij ACT-02.7, 02.9, 03.6 en 03.14;
  - `regelbestanden-en-kwaliteitslat` (CHG-082) bij ACT-02.6, 02.7 en 02.57;
  - `ontwerp-controle` (CHG-082) bij ACT-03.6 en 03.14;
  - `requirements-clarification` (CHG-083) bij ACT-04.3 en 04.4.
  Samen zijn dat 19 verschillende stappen. Alle andere skills uit de plugins socrates en atlas hebben status b na fase 1 t/m 4 (CHG-076, CHG-077, CHG-078). Geen stap heeft een skill met n. Een deel van de stappen gebruikt ook een skill met status onbekend (o, OPEN-33).
- **Tot CHG-078** (naslag): 35 stappen zonder skill die uitgebreid of gemaakt moest worden, 27 met minstens één uit te breiden skill, 15 met een nieuwe skill (`backlog-regie` bij 10 stappen, `ontwerp-controle` bij ACT-03.6 en ACT-03.14, `regelbestanden-en-kwaliteitslat` bij ACT-02.57, 02.6 en 02.7).
