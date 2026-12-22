# Skillsplan van de dev-loop (pakket 2)

**Versie 1.17.** Akkoord van Carlo op de vragen 1 t/m 11 (2026-12-10); vraag 12 tot en met 14 zijn beantwoord (2026-12-10); invulplek deels open (Next.js-versie, pas relevant voor F1-003). Wie wat getoetst heeft staat in [CONTROLE-PAKKET-2.md](CONTROLE-PAKKET-2.md), de stand van de bouw en de tests in [BOUWPLAN.md §Stand](BOUWPLAN.md#stand) (enige plek). Doorvoeren volgt pas na de voorwaarden in [VERVOLG-NA-AKKOORD.md](VERVOLG-NA-AKKOORD.md). Er is niets geactiveerd en geen bestaand agentbestand gewijzigd.
**Grondslag:** register `skills` en `werkmiddelen` ([register.yaml](organisatie/register.yaml)), [capabilities-en-skills.md](organisatie/overzichten/capabilities-en-skills.md), [agent-skillmatrix.md](organisatie/overzichten/agent-skillmatrix.md), [activiteit-skillmatrix.md](organisatie/overzichten/activiteit-skillmatrix.md), [doorvoerlijst.md](organisatie/doorvoerlijst.md) (tabel "Skills"), besluit 7 en 29.
**Legenda:** *nieuw* = SKILL.md in staging, eigen tekst · *skelet* = nieuw maar onvolledig (inhoud van externe bron nog niet overgenomen) · *uitbreiden* = bestaande skill, alleen als voorstel hier · *koppelen* = bestaande skill, geen tekstwijziging · *bestaat* = ongewijzigd · *extern, niet beoordeeld* = OPEN-206; alleen beschreven.
**Werkmiddelen** (scripts: gate-runner, memory-check, worktree-lifecycle, state-and-event-log, admission-queue, pause-and-stop, rebase-push, rework-task, runway-metrics, notify, decision-inbox, ui-gates, later deploy-pipeline) zijn geen skills (besluit 29) en vallen buiten dit pakket; zie 09 §3 voor wat de pilot minstens nodig heeft.

## 1. Samenvatting

| Soort | Aantal | Wat |
|---|---|---|
| Nieuw, uitgewerkt | 12 | dev-loop-orchestration, verdict-normalization, task-brief, risk-triggers, simplicity-review, testplan-economy, verification-before-completion, conformity-check, pr-lifecycle, status-report, question-pack, decision-log |
| Nieuw, concept met versieplaatshouders (bronnen gelezen, zie BRONNEN-STACKSKILLS.md) | 2 | stack-dotnet, stack-nextjs |
| Nieuw, later (niet in de pilot, geen bestand) | 3 | design-brief, design-review, release-readiness |
| Uitbreiden of koppelen (voorstel in §3) | 7 | backlog-regie, regie (waarschijnlijk geen tekstwijziging), vragen-en-akkoordrondes (twee identieke kopieën), regelbestanden-en-kwaliteitslat, requirements-clarification, architect-implementation-plan; en skill-router (koppelen, geen tekstwijziging) |
| Bestaat, ongewijzigd | 8 | secrets-detectie, dependency-audit, rls-isolation-reviewer, design-drift, test-driven-development, architect-clarification, paginalijst-en-paginabrieven, en `kort` waar de agents hem al gebruiken. **sentinel-review is niet ongewijzigd:** voor hem staat een voorstel in 02 §5.1 (vraag 1, beschermd) |
| Extern, niet beoordeeld | 21 | zie §4 (OPEN-206) |

De doorvoerlijst noemt 17 nieuwe skills (14 nu, 3 later); dat klopt hier: 12 + 2 + 3.

## 2. Nieuwe skills

| Skill | Agent(s) | CAP | Activiteiten (raci) | Bestand | Herkomst | Status |
|---|---|---|---|---|---|---|
| dev-loop-orchestration | AGT-08 | 60, 74, 76, 78 | ACT-21.5, 22.5, 22.10, 23.1-23.3, 24.1, 24.3, 24.4, 24.6, 25.1-25.8 | [SKILL](skills-staging/dev-loop-orchestration/SKILL.md) · [SOURCE](skills-staging/dev-loop-orchestration/SOURCE.md) | eigen tekst; inspiratie ECC orch-pipeline, superpowers subagent-driven-development (niet gelezen) | nieuw, concept |
| verdict-normalization | AGT-08 | 60 | ACT-22.10, 24.5 | [SKILL](skills-staging/verdict-normalization/SKILL.md) · [SOURCE](skills-staging/verdict-normalization/SOURCE.md) | eigen tekst (PRP-203) | nieuw, concept; mag deel worden van dev-loop-orchestration |
| task-brief | AGT-22 | 61, 69, 80 | ACT-22.1, 26.3 | [SKILL](skills-staging/task-brief/SKILL.md) · [SOURCE](skills-staging/task-brief/SOURCE.md) | eigen tekst; inspiratie addy planning-and-task-breakdown (niet gelezen) | nieuw, concept |
| risk-triggers | AGT-22, AGT-03, AGT-08 | 69 | ACT-22.1, 27.5 | [SKILL](skills-staging/risk-triggers/SKILL.md) · [SOURCE](skills-staging/risk-triggers/SOURCE.md) | eigen tekst (04 §3) | nieuw, concept; mag deel worden van task-brief |
| simplicity-review | AGT-23 | 62 | ACT-21.2, 22.3, 22.8, 24.5 | [SKILL](skills-staging/simplicity-review/SKILL.md) · [SOURCE](skills-staging/simplicity-review/SOURCE.md) | eigen tekst; inspiratie ponytail en addy code-simplification (niet gelezen) | nieuw, concept |
| testplan-economy | AGT-31 | 83 | ACT-22.2 | [SKILL](skills-staging/testplan-economy/SKILL.md) · [SOURCE](skills-staging/testplan-economy/SOURCE.md) | eigen tekst (04 §4) | nieuw, concept |
| verification-before-completion | AGT-30, 20, 21, 31 | 84 | ACT-22.6, 24.5 | [SKILL](skills-staging/verification-before-completion/SKILL.md) · [SOURCE](skills-staging/verification-before-completion/SOURCE.md) | register zegt "aanpassen" van superpowers/ECC; bron niet gelezen, dus eigen tekst | nieuw, concept; bronvergelijking nog te doen; register noemt AGT-30 en AGT-31, uitbreiding naar AGT-20 en AGT-21 is voorstel P2-12 |
| conformity-check | AGT-03 | 63 | ACT-22.11, 23.4 | [SKILL](skills-staging/conformity-check/SKILL.md) · [SOURCE](skills-staging/conformity-check/SOURCE.md) | eigen tekst (PRP-206) | nieuw, concept |
| pr-lifecycle | AGT-08 | 65 | ACT-22.12, 23.6, 23.7 | [SKILL](skills-staging/pr-lifecycle/SKILL.md) · [SOURCE](skills-staging/pr-lifecycle/SOURCE.md) | eigen tekst; inspiratie mattpocock pr, addy git-workflow (niet gelezen) | nieuw, concept |
| status-report | AGT-08 | 66 | ACT-23.7, 26.4, 26.5 | [SKILL](skills-staging/status-report/SKILL.md) · [SOURCE](skills-staging/status-report/SOURCE.md) | eigen tekst (04 §4) | nieuw, concept |
| question-pack | AGT-08 | 68 | ACT-27.2, 27.3, 27.5 | [SKILL](skills-staging/question-pack/SKILL.md) · [SOURCE](skills-staging/question-pack/SOURCE.md) | eigen tekst; inspiratie mattpocock to-questionnaire (niet gelezen) | nieuw, concept; mag samen met decision-log |
| decision-log | AGT-08 | 68 | ACT-27.6 | [SKILL](skills-staging/decision-log/SKILL.md) · [SOURCE](skills-staging/decision-log/SOURCE.md) | eigen tekst (ADR-006) | nieuw, concept |
| stack-dotnet | AGT-30, 31 (en 20, 21; uitbreiding is voorstel P2-12) | 82 | ACT-22.4, 22.6 | [SKILL](skills-staging/stack-dotnet/SKILL.md) · [SOURCE](skills-staging/stack-dotnet/SOURCE.md) | eigen tekst na lezen van dotnet/skills (MIT, commit 261daba), zie SOURCE | concept; .NET 10 volgens het plan (plaatshouders alleen waar versies verschillen) |
| stack-nextjs | AGT-30, 31 (en 20, 21; uitbreiding is voorstel P2-12) | 82 | ACT-22.4, 22.6, 28.4 | [SKILL](skills-staging/stack-nextjs/SKILL.md) · [SOURCE](skills-staging/stack-nextjs/SOURCE.md) | eigen tekst na lezen van vercel/next.js `skills/` (MIT, commit f5914ad), zie SOURCE | concept; Next.js-versie nog niet bekend (plaatshouders) |
| design-brief | AGT-22 (later) | 70 | geen in de pilot (ACT-28.1 later) | geen | — | nieuw, later; in de pilot is de paginabrief de ontwerpbrief (vraag 22b) |
| design-review | AGT-27 (later) | 71 | geen in de pilot (ACT-28.6 later) | geen | — | nieuw, later; in de pilot toetst Trace (vraag 22c) |
| release-readiness | AGT-28 (later) | 72 | geen in de pilot (ACT-21.8, 29.1 later) | geen | — | nieuw, later; release door Carlo (vraag 24) |

**Over herkomst:** voor geen enkele nieuwe skill is tekst of code van een externe repo overgenomen (ook niet voor de stackskills: eigen tekst, bronnen gelezen op 2026-12-10 met toestemming van Carlo, zie [BRONNEN-STACKSKILLS.md](BRONNEN-STACKSKILLS.md)). In pakket 1 zijn de bronnen grotendeels alleen op kopjes gelezen (01 §1, 00-samenvatting.md "Open en niet geverifieerd") en in pakket 2 zijn ze niet opnieuw geopend. Het register noemt voor een paar skills "aanpassen" of "kopiëren" (verification-before-completion, stack-dotnet, stack-nextjs); dat kan pas na het lezen van de bron, en is daarom hier uitgesteld in plaats van op een samenvatting gebaseerd.

**Plaatsing:** plugin `devloop` (voorstel, 02 §6). Agents met een Skill-tool (Neo, Neo-licht, Neo-diep, Trace, Atlas) laden skills via de opdracht: `skills_required` uit de brief als regel `Skills: ...` én als instructie "laad deze skills" (of `skill-router` stap 1 ze neemt is *niet getest*, §3). Sentinel, de task-planner en simplicity-guard hebben **geen** Skill-tool: hun skills staan vast in hun frontmatter en `skills_required` geldt niet voor hen; een extra skill voor Sentinel vraagt een wijziging van het beschermde `sentinel.md`. De pilotlijst van toegestane skills staat in `task-brief` (één bron). P2-n: tabel in de bijlage van GOEDKEURING-PAKKET-2.

## 3. Uitbreiden: voorstellen voor bestaande skills

Deze skills zitten in de plugins socrates of atlas. De doorvoerlijst zegt: eigenaar Socrates of Atlas, doorgevoerd door de aanroeper, **na** de wijziging van organisatie/ (door Carlo). Hier staat alleen wat er moet veranderen; er is niets gewijzigd. Regelnummers komen uit de doorvoerlijst en zijn nagelopen waar vermeld.

| Skill (plugin) | Voorstel | Raakt | Afhankelijk van | Bestand en regels (nagelopen) |
|---|---|---|---|---|
| backlog-regie (socrates) | (1) weekmoment, inhaalcheck en dagstart vervallen: sectie "Dagstart" (r.41), "Weekmoment" (r.49-59) en de stappen 2 en 3 van het openen (r.35-36) vervangen door de runway (metrics van 06 §1) en één inbox-item bij lage voorraad; stille samenvatting bij sessiestart; (2) nieuwe map `docs/backlog/draft/` en de hoofdsessie verplaatst draft naar todo na het akkoord op het backlog, daarna todo naar in-progress en done, en het epic-bestand naar done (r.17 en r.132 zeggen nu "alleen de gebruiker"); (3) nieuwe regel: rework-taak zonder werkpakket, bron is het wijzigingsverzoek of de review, A is de hoofdsessie (PRP-210) | PRP-225, PRP-226, PRP-210; besluit 4b, 9, 32, 36a, 36b | organisatie/ (CHG door Carlo: PRC-07 enz., FND-238) | agents/socrates/skills/backlog-regie/SKILL.md r.17, r.26, r.35-36, r.41, r.49-59, r.132 |
| regie (socrates) | de doorvoerlijst noemt "regel over doorloop (loop1-wijzigingsvoorstel.md r.29)". **Bevinding:** `regie` bevat het woord doorloop niet; r.10 verwijst alleen naar `backlog-regie` voor het ritme. Er is dan waarschijnlijk geen tekstwijziging nodig; blijft het ritme geheel in `backlog-regie`, dan klopt r.10 nog. Te bevestigen door Carlo of Socrates | PRP-225 | idem | agents/socrates/skills/regie/SKILL.md r.10 |
| vragen-en-akkoordrondes (socrates en atlas, identiek) | nieuwe sectie **Vragen tijdens de voorbereiding van een slice** na "Open vragen voor de gebruiker" (r.39-47), zie het diff-voorstel hieronder. Beide kopieën tegelijk (model 1.0 B-47; nu identiek, gecontroleerd met `diff`). **Raakt twee beschermde agents:** atlas.md r.9 en socrates.md r.9 laden deze skill voor (`skills: kort, vragen-en-akkoordrondes`); hun gedrag verandert dus mee, ook al verandert hun bestand niet. Daarom staat dit voorstel apart op de akkoordpagina | PRP-225; besluit 33 | organisatie/ | agents/socrates/skills/vragen-en-akkoordrondes/SKILL.md en agents/atlas/skills/vragen-en-akkoordrondes/SKILL.md |
| regelbestanden-en-kwaliteitslat (atlas) | r.34: werkregel 1 van AGENTS.md "alleen de gebruiker of zijn bouwsessie verplaatst een taak" wordt: de hoofdsessie van Loop 2 verplaatst taakbestanden (draft naar todo na het backlog-akkoord, todo naar in-progress bij de start, naar done na de merge) en het epic naar done | PRP-226; besluit 32, 36a, 36b | organisatie/ B-55 | agents/atlas/skills/regelbestanden-en-kwaliteitslat/SKILL.md r.34 |
| requirements-clarification (socrates) | nieuwe sectie **A2. Een vraag over een paginabrief** na sectie A (r.16-22), zie het diff-voorstel hieronder; zelfde werkwijze als A, maar het goedgekeurde document is de paginabrief of paginalijst. Socrates-licht beantwoordt niets over paginabrieven (zijn definitie: alleen requirements-clarification en letterlijk uit het document, besluit 5b: Socrates zelf) | PRP-205; besluit 5b | geen | agents/socrates/skills/requirements-clarification/SKILL.md r.16-22 |
| architect-implementation-plan (atlas) | toevoegen: plandekking beoordelen voor de backlog-bewaking (ACT-26.2): welk deel van het plan heeft al taken, welke afhankelijkheden zijn gedekt; naast de bestaande toets van taken tegen werkpakketten (r.196) met een andere trigger | PRP-202 | geen | agents/atlas/skills/architect-implementation-plan/SKILL.md r.193-196 |
| skill-router (neo) | koppelen, geen tekstwijziging: stap 1 leest al een regel `Skills:` in de taak. Voorstel: de hoofdsessie zet `skills_required` uit de brief als die regel in de opdracht. **Niet getest en niet zeker:** geen enkele agentdefinitie roept `skill-router` aan (hij staat niet in neo.md); of Neo hem laadt is onbekend. De opdracht moet de skills dus ook zelf noemen ("laad deze skills"). Staat als "niet getest" in GOEDKEURING-PAKKET-2.md | PRP-202 | task-brief | agents/neo/skills/skill-router/SKILL.md stap 1 |

**Diff-voorstel requirements-clarification** (nieuwe sectie A2, na r.22):
```diff
+## A2. Een vraag over een paginabrief
+1. Lees de vraag en de paginabrief (en de paginalijst) waarnaar ze verwijst, plus de eisen en use cases die de brief noemt.
+2. Staat het antwoord in de goedgekeurde brief: antwoord met de verwijzing (pagina, onderdeel) in je eindbericht.
+3. Staat het er niet of is het tegenstrijdig: beantwoord het niet zelf. Zet het als open vraag voor de gebruiker in je eindbericht, met opties en gevolgen, en stop.
+4. Gaat de vraag over ontwerp of techniek (hoe, niet wat): verwijs naar de systeemarchitect met een verzoek in je eindbericht.
+5. Een wijziging van de brief is een wijzigingsverzoek (sectie B). Socrates-licht beantwoordt vragen over paginabrieven niet.
```

**Diff-voorstel vragen-en-akkoordrondes** (besluit 33; beide kopieën tegelijk). In 0.2 stond alleen een nieuwe sectie; die liet tegenstrijdige regels staan. De skill zegt nu: de grill-momenten lopen via "open vragen in het eindbericht" (tabel, r.26-35), productvragen gaan direct naar de gebruiker (werkwijze 4), de sessie met de gebruiker volgt `grilling` (werkwijze 7) en de aanroeper stelt hoogstens 4 vragen per dialoog (r.17 en r.41). Het "vragenpakket van de loop" is dat van `question-pack`: gebundelde vragen in de Decision Inbox, hoogstens 6 per plan, met "Het gaat om", asynchroon beantwoord. Welke rijen van de tabel "voorbereiding van een slice" zijn, is een aanname die Socrates of Carlo moet bevestigen: ik neem alleen de rijen "bij analyse van een wens" en "bij use cases van een wens" als voorbereiding. De rij "bij de architectuurkeuze" is GOV-15 (akkoord op de richting) en blijft in de sessie (besluit 33, ASM-210); "nieuw project" en de akkoordmomenten ook.
```diff
 tabel "De grill-momenten", kolom Via (r.26-35), de drie rijen hierboven:
-| open vragen in het eindbericht |
+| vragenpakket (asynchroon) voor product- en grill-vragen; het akkoord op het document blijft een vraag in de sessie |
 werkwijze 4, na "Productkeuze":
+  Tijdens de voorbereiding van een slice gaat een productkeuze als vraag in het vragenpakket van de loop, niet als losse vraag aan de gebruiker; de taak die erop wacht blijft staan.
 werkwijze 7, na de eerste zin:
+  Dit geldt voor een sessie die de gebruiker zelf start. Tijdens de voorbereiding van een slice bereid je de vragen voor als vragenpakket (zie hieronder) en stel je ze niet in een sessie.
 r.17 en r.41 ("hoogstens 4 per dialoog"):
+  Dit geldt voor vragen in een sessie (akkoorden); het vragenpakket kent een eigen grens (hoogstens 6 per plan, zie `question-pack`).
 nieuwe sectie na r.47:
+## Vragen tijdens de voorbereiding van een slice (besluit 33)
+De product- en grill-vragen van Socrates en Atlas tijdens het voorbereiden van een slice gaan gebundeld via het vragenpakket (asynchroon, met standaardantwoord alleen bij een technische en omkeerbare keuze), niet als losse vragendialoog.
+De akkoorden op documenten (GOV-06, 10, 17, 18) blijven vragen in de sessie, net als het keuzemoment van de volgende slice of wens (GOV-07), het akkoord op het technisch ontwerp van een klantproject (GOV-11) en op de richting (GOV-15): de bestaande regels hierboven gelden ongewijzigd.
```
(De regels r.13-47 en r.58-73 zijn gelezen; de rij-keuze hierboven is niet bevestigd. De wijziging is pas zinvol na de wijziging van organisatie/.)

Deze skills zijn niet beschermd volgens de doorvoerlijst; ze staan niet in de tabel "Beschermde bestanden". Wijzigen gebeurt toch pas na het akkoord van Carlo op dit pakket én de wijziging van organisatie/, omdat ze samen moeten kloppen.

## 4. Extern en onbekend (OPEN-206): alleen beschreven, niet beoordeeld

Wat ik deed: de lijst uit het register overgenomen, gekeken welke als symlink in `~/.claude/skills/` staan (alleen een `ls`), en het gebruik in de bestaande agentdefinities genoteerd. **Geen enkele van deze skills is gelezen of beoordeeld; er is niets gekopieerd en niets geïnstalleerd.** Het advies per rij is op gebruik gebaseerd, niet op inhoud.

| Skill | Waar genoemd (feit) | Aanwezig bij Carlo (gezien met `ls`) | Gebruikt door | Advies voor de pilot |
|---|---|---|---|---|
| debugging-and-error-recovery | neo.md r.23; neo-diep.md r.21; trace.md r.19 | ja, symlink | AGT-30, 21, 31 | laten staan; Carlo bevestigt werking |
| incremental-implementation | skill-router | ja | AGT-30 | idem |
| git-workflow-and-versioning | neo.md r.42; trace.md r.27 | ja | AGT-30, 31, 08 | idem |
| frontend-ui-engineering | neo.md r.43; trace.md r.19 | ja; ook een lokale `frontend-ui-engineering-fork` in `/home/carlo/Development/skills/skills/` | AGT-30, 31 | idem; welke variant telt is een vraag voor Carlo |
| browser-testing-with-devtools | neo.md r.43; trace.md r.19 | ja | AGT-30, 31, 08 | idem; vraagt de chrome-devtools-MCP (alleen als die er is) |
| performance-optimization | neo.md r.40; trace.md r.19 | ja; ook `performance-optimization-fork` in `/home/carlo/Development/skills/skills/` | AGT-30, 21, 31 | idem |
| api-and-interface-design | neo.md r.38 | ja | AGT-30 | idem (in de pilotlijst van `task-brief`) |
| source-driven-development | neo.md r.39 | ja | AGT-30, 21 | idem (in de pilotlijst van `task-brief`) |
| ci-cd-and-automation | neo.md r.42 | ja | AGT-30 | idem |
| code-simplification | neo.md r.41; neo-diep.md r.30 | ja | AGT-30, 21 en volgens het register ook AGT-23 (register.yaml r.185; activiteit-skillmatrix ACT-21.2). simplicity-guard.md laadt hem bewust niet voor: zijn doel is code verbeteren, de toets staat in `simplicity-review` (bijlage U6) | idem |
| planning-and-task-breakdown | atlas.md r.40, r.43 | ja | AGT-03; task-planner (voorgeladen via zijn frontmatter: een nieuw gebruik dat de bestaande agents niet dekken, bijlage U7) | idem voor Atlas; voor de planner een voorstel |
| code-review-and-quality | sentinel.md r.13 | ja, **symlink; de plugin sentinel levert hem niet mee** | AGT-29 | werkt op deze machine; overdraagbaarheid is OPEN-206 (zie GOEDKEURING-PAKKET-2.md, vraag 10) |
| security-and-hardening | sentinel.md r.14; neo.md r.40 | ja, idem | AGT-29, 30, 21 | idem |
| testplan-en-rapport | register; niet gekoppeld | lokaal in de repo `/home/carlo/Development/skills/skills/testplan-en-rapport` (gezien met `ls`) | niemand | niet koppelen (overlap met trace.md en testplan-economy, FND-206) |
| code-reviewer | register; niet gekoppeld | lokaal in `/home/carlo/Development/skills/skills/code-reviewer` | niemand | niet koppelen (overlap met sentinel-review, FND-206) |
| grilling | 01 §3; register AGT-08 | als `mattpocock-skills:grilling` (plugin actief in de sessie) | AGT-08 | alleen als Carlo zelf een sessie start; plugin gebruiken, geen kopie |
| domain-modeling | 01 §3 | als `mattpocock-skills:domain-modeling` | AGT-08 | idem; basis voor het besluitenlogboek |
| pr | 01 §3 | als `mattpocock-skills:pr` | AGT-08 | idem; pr-lifecycle bevat het PR-sjabloon al in eigen woorden |
| shipping-and-launch | register AGT-28 | ja | later | niet in de pilot (besluit 24a) |
| impeccable | 01 §4; register AGT-26 | ja, een gewone map (geen symlink; staat dus al bij Carlo) | later | **niet overnemen en niet op de pilotlijst, zonder review van de gepinde versie.** Voorwaarden staan in 01 §4: broncode lezen op netwerk, schrijfpaden en telemetrie, eigen build in plaats van gedownloade binary, alleen in een worktree, `DO_NOT_TRACK`, hooks uit. Nu niets gedaan; de UI-route draait in de pilot zonder |
| *(Impeccable, open risico)* | | | | De skill staat al in `~/.claude/skills/` en reageert op frontendwerk (zijn eigen beschrijving noemt "design, redesign, … a frontend"), dus ook op de UI-taak F1-003 van de pilot. **Besluit van Carlo (2026-12-10, vraag 7): geen weigerregel; het risico is aanvaard.** De skill mag dus reageren; de loop noemt hem niet in `skills_required` |
| accessibility-review | register AGT-27 | als `design:accessibility-review` (plugin) | later | niet in de pilot |

*Een Matt Pocock-plugin staat al actief en werkt zichzelf bij (00-samenvatting.md). Regel uit 01 §3: plugin of kopie, nooit beide.* Voor de pilot is de plugin genoeg; kopiëren naar `devloop` gebeurt niet.

Laden van externe skills in een worktree en door een subagent van een andere plugin is niet getest.

## 5. Dekking: activiteit naar skill

Niet in dit pakket gedekt, met reden: ACT-21.1 (Loop 1; `regie` en `backlog-regie` bestaan, voorstel in §3), ACT-22.14 (CI en draft-PR, extern), ACT-24.2 (bevindingen oplossen; `test-driven-development` en `debugging-and-error-recovery` bestaan), ACT-27.1 (zelf beantwoorden; geen eigen skill), ACT-27.7 (interactief grillen; extern `grilling`, alleen op verzoek van de gebruiker) en ACT-28.1 (ontwerpbrief; `paginalijst-en-paginabrieven` bestaat). De overige ACT's met een skill in de activiteit-skillmatrix zijn gedekt: ACT-21.2 (simplicity-review), 21.5 (dev-loop-orchestration), 22.1 (task-brief, risk-triggers), 22.2 (testplan-economy), 22.3 en 22.8 (simplicity-review), 22.4 (test-driven-development, skill-router, stack-*), 22.5 en 24.4 (dev-loop-orchestration + gate-runner), 22.6 (verification-before-completion, stack-*), 22.7 en 22.9 (SENTINEL-SET), 22.10 (verdict-normalization), 22.11 en 23.4 (conformity-check), 22.12, 23.6, 23.7 (pr-lifecycle, status-report), 23.1-23.3 en 24.x en 25.x (dev-loop-orchestration + werkmiddelen), 23.8 (backlog-regie uitbreiden), 26.1 (backlog-regie + runway-metrics), 26.2 (architect-implementation-plan uitbreiden), 26.3 (task-brief), 26.4, 26.5 (status-report), 27.2, 27.3, 27.5 (question-pack), 27.6 (decision-log), 28.4 (stack-nextjs), 28.5, 28.6 (browser-testing-with-devtools, extern). Deze dekking heb ik zelf tegen de activiteit-skillmatrix nagelopen; [CONTROLE-PAKKET-2.md](CONTROLE-PAKKET-2.md) bevat geen aparte controle per activiteit. ACT-21.2 (plan-modus van de simplicity-guard) en ACT-28.5/28.6 (UI-route) staan in `dev-loop-orchestration`.
