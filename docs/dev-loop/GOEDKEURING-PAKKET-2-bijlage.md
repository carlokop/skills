# Bijlage bij GOEDKEURING-PAKKET-2 (versie 1.17)

Alles hier is detail bij [GOEDKEURING-PAKKET-2.md](GOEDKEURING-PAKKET-2.md). Carlo koos bij vraag 11 (2026-12-10) voor "advies bij alles volgen"; hieronder staat dat ingevuld.  Codes (P2-n, C1 t/m C5, U1 t/m U7) zijn verwijzingen uit de andere documenten van pakket 2. "Advies" is wat ik zou doen; kruis alleen iets aan als je afwijkt.

## A. Welke vraag hoort bij welke code

| Vraag | Code in de andere documenten | Waar uitgewerkt |
|---|---|---|
| 1 Sentinel | besluit 34, PRP-223, PRP-224 | 02 §5.1, 08 §1 |
| 2 Trace | OPEN-219 (kleinste wijziging) | 02 §5.4 |
| 3 Atlas, Neo, Neo-licht, Neo-diep | OPEN-219 (alternatief) | 02 §5.2, §5.3 |
| 4 skills van Socrates en Atlas | besluit 33 | 05 §3 |
| 5 slot of controle achteraf | C1 | 02 §3.1, §3.2 |
| 6 Atlas alleen lezen | C2 | 02 §5.2, 04 §5 r.81 |
| 7 mergen, geheimen, Impeccable | C3 (met P2-31 voor geheimen) | 02 §3.3 |
| 8 de hook (met aanvulling 1.2) | C4 | 02 §3.2 |
| 9 Sentinels tests, installeren, secret-scan en dekking | C5 | 02 §2 regel 6, §3.3 |
| 10 externe skills | OPEN-206 | 05 §4 |
| 11 de rest | P2-1 t/m P2-31, U1 t/m U7 | deze bijlage |
| 12a, 12b hoofdsessie loggen; instructiebestanden verbieden | herstel na review (HERSTEL-NA-REVIEW P2-4, P2-5) | 02 §3.1, §3.2; onderdeel H |
| 13 Trace en Bash | spec-vraag in HERSTEL-NA-REVIEW | 02 §3.3; onderdeel H |
| 14 plek van script en regels; `--allow-rapport` | HERSTEL-NA-REVIEW (open ontwerpvraag 1, P1-a) | 02 §3.1, §3.2; onderdeel H |

## B. Details bij de vragen 1 t/m 9

**Vraag 1 (Sentinel).** Wat verandert: in `sentinel.md` de tools (r.6, `Write` erbij), r.3 en r.24 (eigen rapportbestand, ook in `_feature/`) en r.41 (de CI-regel gelijk aan sentinel-review r.128); in de skill `sentinel-review` r.9 en r.137-138 en de vaste velden bovenaan het rapport (`task_id` of `feature`, `type`, `besluit`, `bereik`, `hoogste_ernst`, `ci`, `ontwerpvragen`, `specvragen`, `niet_uitgevoerde_controles`). Volledige tekst: 02 §5.1. "Alleen de ene regel" betekent: nu alleen r.41 doorvoeren en `Write` niet. Wie de proeven beoordeelt: de aanroeper draait de weigertests van 09 §4.2, rapporteert de uitslag per test aan jou, en jij geeft pas dan het tweede akkoord; slaagt een test niet, dan blijft `Write` uit. Risico: Sentinel heeft ook Bash; schrijven via Bash blijft zonder afgesloten omgeving mogelijk (vraag 5).

**Vraag 2 (Trace).** r.22 aanvullen met het eigen testrapport op het pad van de loop; 04 §5 krijgt een uitzondering voor het testrapport. Trace heeft alle tools; "alleen testmappen en eigen rapport" is zonder afgesloten omgeving een afspraak. De hook legt de testmappen bij de start van de feature vast.

**Vraag 3.** Atlas: het verdict komt onder `docs/architecture/verdicts/` in de werkmap. Daarvoor nodig: die map in de ignore-regels van de klantrepo (anders is de werkmap "vuil" en kan niet worden opgeruimd), de map meenemen bij het archiveren, en het pad in 04 §4; niemand commit het verdict; bouwers en Trace mogen er niet in schrijven. Kleinste wijziging: één regel in `atlas.md` r.102. Neo r.55, Neo-licht r.43-44, Neo-diep r.40-41. Neo-diep heeft geen "twee pogingen, dan stoppen"-regel; de loop escaleert daarom direct als hij stopt.

**Vraag 4.** Details in 05 §3. De tabel "voorbereiding van een slice": ik neem de rijen "bij analyse van een wens" en "bij use cases van een wens" als voorbereiding; "bij de architectuurkeuze" is het akkoord op de richting en blijft in de sessie (besluit 33). Dat is een aanname die Socrates of jij moet bevestigen. De overige skills: `backlog-regie`, `regie`, `requirements-clarification` (Socrates); `regelbestanden-en-kwaliteitslat`, `architect-implementation-plan` (Atlas); de koppeling aan `skill-router` is niet getest.

**Vraag 5 (C1).** Detectie in de hoofdsessie, volledig in 02 §3.1: omgevingshash (agentdefinities en skills van de toetsers, instructiebestanden in de werkmap, git-configuratie en hooks, het hookscript met regels en werkmiddelen, relevante instellingen), schone werkmap vóór elke toets, vaste head-sha per opdracht, wachten tot alle parallelle toetsers klaar zijn, rapport één keer lezen en kopvelden letterlijk vergelijken. Blinde vlekken: wijziging binnen één stap die zichzelf terugdraait; schrijven via `python -c` naar iets buiten de lijst; `events.jsonl` is na hervatten of compaction niet betrouwbaar als referentie; bevindingen van simplicity-guard uit `events.jsonl` zijn wijzigbaar. Het script heet `integrity-check` (werkmiddel); zonder script geldt de controle als gedrag van de hoofdsessie en is hij fout-gevoeliger (09 §3, V4).

**Vraag 6 (C2).** 04 §5 r.81 noemt Atlas read-only, afgedwongen met `tools:`; zijn definitie heeft Write, Edit en Bash. Atlas leest het plan uit de basis (`git show <basis>:<pad>`) of uit het uittreksel, niet uit de werkmap.

**Vraag 7 (C3).** Weigerregels: `gh pr merge`, `git push` naar `main` of `master`, `git push --force`; **B1 (2026-12-10) toonde** dat `git push --force *` (met spatie) `--force-with-lease` niet raakt, maar ook `git push origin x --force` (vlag achteraan) niet weigert; daarom staan er extra vormen in VERVOLG §2, die zelf nog niet getest zijn. Voor Impeccable is op Carlo's besluit geen regel gekozen (risico aanvaard). Omzeilbaar via `git push origin HEAD:main` en `gh api`; echte afdekking is de GitHub-instelling (niet geverifieerd). Impeccable is een gewone map in `~/.claude/skills/` (geen symlink). Lezen van geheimen weigeren geldt voor het Read-tool; `cat` via Bash blijft mogelijk (P2-31).

**Vraag 8 (C4).** Zonder regelbestand weigeren voor Sentinel en simplicity-guard (optie 2) heeft als nadeel dat Sentinel buiten de loop niet kan schrijven; de andere optie (alleen met regelbestand) laat een gewist regelbestand de controle uitzetten. De hook controleert op het moment van de aanroep (een symlink kan daarna wisselen); B1 (2026-12-10) heeft vastgesteld dat de hook de agentnaam (`agent_type`) en de werkmap krijgt en voor een plugin-subagent werkt; niet getest: Edit, MultiEdit, NotebookEdit, exit 2 in een subagent, herladen tijdens een sessie en de werking via `~/.claude/settings.json` zelf.

**Vraag 9 (C5).** Zonder keuze krijgt Sentinel structureel "niet uitgevoerd" en is bij elke taak een herreview en jouw beslissing nodig (GOV-37). Besloten (2026-12-10, opnieuw): geen agent installeert zelf; de hoofdsessie voert de lijst commando's van `worktree-lifecycle` uit na toestemming van Carlo, met `--ignore-scripts` waar dat bestaat; F1-001 krijgt eerst een NuGet-lockfile en herstelt met `--locked-mode`; `gitleaks` en de dekking draait de hoofdsessie in run 1 als aparte stap. Dat een agent niets installeert staat niet in 04 §5 maar is een voorstel van dit pakket.

## C. Eigen keuzes van dit pakket (vraag 11)

Alle regels zijn voorstellen van mij, geen besluit; niets is getest. Alle vakjes zijn ingevuld volgens vraag 11 (advies gevolgd, 2026-12-10); wat dat voor de P2-keuzes betekent: ze gelden als akkoord.

| Nr | Wat | Waar | Vakje |
|---|---|---|---|
| P2-1 | simplicity-guard alleen lezen, antwoordt in eindbericht (alternatief: `Write` met padcontrole) | 02 §5.7 | ☒ Ja ☐ Anders: …… |
| P2-2 | `.devloop/` gesplitst: rapporten in de werkmap, regiebestanden in de hoofdcheckout (alleen de hoofdsessie schrijft daar); buiten versiebeheer | 02 §3.1 | ☒ Ja ☐ Anders: …… |
| P2-3 | nieuwe plugin `devloop` voor de nieuwe agents en skills | 02 §6 | ☒ Ja ☐ Anders: …… |
| P2-4 | SCHRAPPEN blokkeert een taak; VEREENVOUDIGEN en RECHTVAARDIGEN zijn opmerking; in het testplan wijst SCHRAPPEN af | verdict-normalization | ☒ Ja ☐ Anders: …… |
| P2-5 | pilotproject, versies, repo: invullen | 07, 09 | **deels open**: project asp-facturen (één repo), .NET 10 volgens het plan, geen dotnet-plugins, design system aanwezig, GitHub-instellingen (niet geverifieerd), leesrecht en de eerste pilottaak F1-001 zijn beantwoord; alleen de Next.js-versie is open (pas relevant voor F1-003) |
| P2-6 | task-planner zonder Write; brief als eindbericht, letterlijk bewaard als `task-brief.md` (wijkt voor deze agent af van besluit 11) | 02 §5.7 | ☒ Ja ☐ Anders: …… |
| P2-7 | de planner wijzigt het taakbestand niet | task-brief | ☒ Ja ☐ Anders: …… |
| P2-8 | controle door de hoofdsessie (hash per rapport, vergelijking met eindbericht, omgevingshash) | 02 §3.1 | ☒ Ja ☐ Anders: …… |
| P2-9 | `docs/besluiten.md` door de hoofdsessie zonder commit; ontdekt werk als voorstel in `docs/backlog/proposals/` | decision-log | ☒ Ja ☐ Anders: …… |
| P2-10 | begeleid-automatisch pas na run 2 | 09 §1 | ☒ Ja ☐ Anders: …… |
| P2-11 | herhaalde review na ONVOLLEDIG telt niet als herstelronde | verdict-normalization | ☒ Ja ☐ Anders: …… |
| P2-12 | `verification-before-completion` en de stackskills ook voor Neo-licht en Neo-diep (register: alleen Neo en Trace) | 05 §2 | ☒ Ja ☐ Anders: …… |
| P2-13 | modelgrens en modelvoorstel voor task-planner (Sonnet, medium) en simplicity-guard (Sonnet, high); lager model voor een beschermde toetser is jouw besluit | 09 §7 | ☒ Ja ☐ Anders: …… |
| P2-14 | per ronde een eigen rapportbestand (uitgewerkt in P2-30) | 02 §3.1 | ☒ Ja ☐ Anders: …… |
| P2-15 | `plan-uittreksel.md` door de hoofdsessie voor de planner; Atlas leest het plan uit de basis (merge-base met de default branch) | 02 §3.1, §5.2, §5.7 | ☒ Ja ☐ Anders: …… |
| P2-16 | archiveren van `.devloop/<feature>/` vóór het opruimen van de werkmap | 02 §3.1 | ☒ Ja ☐ Anders: …… |
| P2-17 | de hoofdsessie valideert de velden van de brief met lijsten toegestane waarden (skills: de pilotlijst in onderdeel E) | task-brief | ☒ Ja ☐ Anders: …… |
| P2-18 | lijsten per agent van schrijfpaden en commando's, en de afbakening van de hook buiten de loop | 02 §3.2, §3.3 | ☒ Ja ☐ Anders: …… |
| P2-19 | opbouw van de runs: run 1 = F1-001 (alleen backend), run 2 = F1-002 (foutformaat en health), run 3 = F1-003 (app met design system, de enige UI-taak) | 09 §5 | ☒ Ja ☐ Anders: …… |
| P2-20 | na elke "next" maximaal 10 regels | dev-loop-orchestration | ☒ Ja ☐ Anders: …… |
| P2-21 | `STATUS.md` maximaal 25 regels | status-report | ☒ Ja ☐ Anders: …… |
| P2-22 | testplan maximaal 2 rondes, daarna jouw beslissing (GOV-37) | dev-loop-orchestration | ☒ Ja ☐ Anders: …… |
| P2-23 | vertaling van Sentinel-"opmerkingen"-gevallen en het veld `hoogste_ernst` (P0 of P1 niet geverifieerd: niet beslist; bij beveiligingsrisico beslis jij, GOV-47); volgorde bij meerdere open punten | verdict-normalization | ☒ Ja ☐ Anders: …… |
| P2-24 | `onderengineering: ja` geeft herstelronde | verdict-normalization | ☒ Ja ☐ Anders: …… |
| P2-25 | volgorde en vorm van een feature met beide stacks: één stack per taak, eerst backend met contracttests, dan frontend; integratiecontrole via de feature-test met een mock; één werkmap per feature | 07 §1 | ☒ Ja ☐ Anders: …… |
| P2-26 | design-drift (afwijking van het ontwerp) ook over de hele feature, naast de stapsgewijze feature-review | dev-loop-orchestration | ☒ Ja ☐ Anders: …… |
| P2-27 | de bedienzinnen ("start feature", "next", "status", "besluit", "pauze", "stop", "ga door") | 09 §2 | ☒ Ja ☐ Anders: …… |
| P2-28 | de drempels bij de meetpunten (ongeveer 20 en 15 procent) | 09 §6 | ☒ Ja ☐ Anders: …… |
| P2-29 | parallelle toetsing: Trace eerst als hij commit, vaste head-sha per opdracht, controle van HEAD en schone werkmap daarna; afwijking is ONVOLLEDIG | 02 §3.1 | ☒ Ja ☐ Anders: …… |
| P2-30 | naamgeving van rapporten per fase en soort, en wat een planronde en een herstelronde is | 02 §3.1 | ☒ Ja ☐ Anders: …… |
| P2-31 | geheimen (`.env*`, `~/.ssh`, `~/.config/gh`) niet lezen en niet in rapporten of PR-tekst, voor alle agents | 02 §3.3 | ☒ Ja ☐ Anders: …… |

## D. Punten die uitstel of een keuze zijn (vraag 11: advies gevolgd)

"Advies volgen" betekent per punt het volgende. De punten blijven uitstel of open; er wordt niets nu uitgewerkt.

| Nr | Punt | Gekozen (advies) | Gevolg van het advies |
|---|---|---|---|
| U1 | Versies pinnen en configuratie lezen van Context7, Playwright en security-guidance, en ongebruikte plugins na twee weken verwijderen (01 r.99 noemde dit "verplicht in pakket 2") | ☒ Uitstellen ☐ Nu doen | blijft **open**: niets te doen tot vlak vóór een installatie van die plugins; de pilot gebruikt ze niet |
| U2 | Een ochtendbericht naast de stille samenvatting bij sessiestart (06 r.78) | ☒ Uitstellen ☐ Nu uitwerken | blijft **open**: in stap-modus volstaat de stille samenvatting; opnieuw vragen bij begeleid-automatisch |
| U3 | Pushmelding bij "PR klaar" (ADR-004) | ☒ Uitstellen ☐ Nu uitwerken | blijft **open** tot begeleid-automatisch; in stap-modus kijk je zelf |
| U4 | "Twee instanties" bij beide stacks | ☒ A: twee bouwer-aanroepen na elkaar vanuit één sessie ☐ B: echt gelijktijdig | **besloten**: A, past bij ADR-002; B zou een tweede sessie vragen en is niet uitgewerkt |
| U5 | Tenant-isolatie en RLS zijn geen risico-trigger in 04 §3, terwijl Neo-diep ze als lastig behandelt | ☒ Laten ☐ Als trigger toevoegen | **besloten**: 04 §3 blijft; zo'n taak krijgt geen aparte beveiligingsaanroep van Sentinel; risico staat in risk-triggers |
| U6 | `code-simplification` voor simplicity-guard: het register wijst hem toe, zijn bestand laadt hem niet | ☒ Niet voorladen ☐ Voorladen | **besloten** voor de pilot: niet voorladen; later bekijken |
| U7 | `planning-and-task-breakdown` voorladen voor de task-planner (extern, niet beoordeeld) | ☒ Laten ☐ Weghalen | blijft **open** tot de skill beoordeeld is: hij staat in het conceptbestand van de planner, dus beoordelen vóór de plugin wordt aangemaakt |

## E. De lijst skills voor de pilot (enige bron: skill `task-brief`)

`test-driven-development`, `verification-before-completion`, `stack-dotnet`, `stack-nextjs`, `testplan-economy`, `debugging-and-error-recovery`, `incremental-implementation`, `git-workflow-and-versioning`, `frontend-ui-engineering`, `browser-testing-with-devtools`, `performance-optimization`, `security-and-hardening`, `code-simplification`, `api-and-interface-design`, `source-driven-development`. Impeccable staat er bewust niet op. De planner verwijst naar deze lijst; Sentinel krijgt geen `skills_required` (zijn skills staan in zijn eigen bestand).

## F. Wat niet getest is

De stand van de bouw, de tests en de reviews staat in [BOUWPLAN.md §Stand](BOUWPLAN.md#stand); hier alleen de lijst van wat niet getest is.

- Niet getest: dat een subagent in de werkmap van een feature werkt (B1 testte één worktree-agent); Edit, MultiEdit en NotebookEdit live; exit 2 in een subagent; herladen tijdens een sessie; de hook via `~/.claude/settings.json` zelf; of de hoofdsessie op Sonnet de controles uitvoert; dat een weigerregel op een skill werkt; dat `permissions` per agent gelden (vermoedelijk niet; per agent lukt alleen via de hook); of `skills:` met `devloop:<naam>` in een agent van een andere plugin werkt (de skill door atlas-licht geladen: wel getest, zie TESTUITSLAG-B9); dat `skill-router` door een agent wordt aangeroepen; dat genegeerde bestanden een werkmap niet "dirty" maken in Claude Code (`git worktree remove` met een genegeerde `.devloop/` is wel op deze machine getest: `worktree-lifecycle/README.md`); hervatten zonder dubbele actie; het "next"-gedrag; kosten per subagent.
- Niet getest door de hoofdsessie zelf: of hij een wijziging in de omgevingshash echt opmerkt en de letterlijke vergelijking een overschreven rapport vangt (de scripts zijn wel getest). Wel getest in B1: `--force-with-lease` wordt niet geraakt. Offline getest: een Bash-patroon op `>` blokkeert `2>&1` niet.
- Niet gelezen: de externe bronnen (superpowers, ponytail, ECC, addy, Matt Pocock, Impeccable; `dotnet/skills` en `vercel/next.js` zijn wel gelezen, zie BRONNEN-STACKSKILLS.md) en de 21 externe skills; de nieuwe skills zijn daarom eigen tekst.
- Niet gebouwd: het opruimen van het regelbestand van een afgeronde feature, `ui-gates`, `pause-and-stop`, `memory-check`, `admission-queue`, `rework-task`, `runway-metrics`, `notify`, `deploy-pipeline`; de conceptwerkmiddelen zijn niet geactiveerd.
- Niet gedaan: wijzigingen in pakket 1 (voorstellen in 08 §3), in organisatie/ of in de skills van Socrates en Atlas.

## G. Wat openblijft

De blokkades V1 en V2 (hook met Sentinel-akkoord; plek van `.devloop/`) en V3 tot V13 en V22 in [09 §3](09-pilot-en-bediening.md#3-wat-nodig-is-voordat-de-pilot-kan-starten); V14 t/m V21 (alleen het pilotproject) in 09 §10.

## H. Uitleg bij vraag 8 (aanvulling), 9, 12, 13 en 14 (versie 1.3; alle beantwoord op 2026-12-10, volgens het advies)

Woorden: **fail-open** = wat de controle niet herkent, wordt niet tegengehouden; **hash** = een vingerafdruk van bestanden, waarmee de hoofdsessie ziet dat iets veranderde; **compaction** = de sessie vat het gesprek samen en vergeet details; **branch protection** = de GitHub-instelling die direct pushen naar `main` verbiedt.

- **Eerlijk over de hook (vraag 12a en 12b):** de hook geeft nooit toestemming voor een opdrachtregel (Bash); die beslist de gewone toestemmingsstroom van Claude Code. Wat zijn patronen niet herkennen is dus fail-open. Echte bescherming is de branch protection op GitHub (jouw instelling, niet door ons geverifieerd), de weigerregels van vraag 7 en de detectie van vraag 5; de pushweigering van de hook is een extra laag. Niet herkend: een alias die al in de repo-config staat, `$(...)`, `make`, `npm run`, `python script.py`, `gh api`.
- **Eén actieve feature per hoofdcheckout:** parallelle features zijn niet gebouwd (koppeling van `agent_id` aan feature ontbreekt).
- **Verwachte hash:** `integrity-check vergelijk --verwacht <hash>` is verplicht; de hash is zo veilig als de plek waar de hoofdsessie hem bewaart. In een bestand onder dezelfde gebruiker kan een agent met Bash hem ook wijzigen; in het gesprek is hij na compaction weg (dan geldt weer vertrouwen op het eerste moment). Echt afdekken vraagt vraag 5, A.
- **Opruimen:** `worktree-lifecycle opruim` eist `--archief` zodra `.devloop/` bestaat; de `gate-runner` vergelijkt de inhoud van het testscript van npm en pnpm met de basis; `workspaces`, `config`, `node_modules/.bin` en `dotnet`-targets worden niet vergeleken.
- **Aanvulling vraag 8 (akkoord, 2026-12-10):** HERSTEL-NA-REVIEW P2-A en P2-C (regels en hookscript verboden voor elke subagent, maximumlengte 4096). Gevolg: zolang er een regelbestand staat, is Neo in andere projecten buiten zijn werkmap geweigerd. Een opruimstap voor regelbestanden van afgeronde features ontbreekt als werkmiddel; besloten: nu doet de hoofdsessie het met de hand (de orchestration-skill noemt de stap), het werkmiddel komt later (`worktree-lifecycle` of een eigen werkmiddel).
- **Vraag 13:** Bash-schrijfrecht van Trace wijkt bewust af van Sentinel (02 §3.3, 09 §4.2). Besloten: optie 1 voor de eerste twee runs, later strenger met een afgesloten omgeving.
- **Vraag 14:** besloten: plek `~/.config/devloop/` en `--allow-rapport` aan (alleen het exacte rapportpad). Zonder die optie krijgt Sentinel mogelijk bij elke rapport-Write een toestemmingsvraag; of Claude Code dat zonder `allow` doet, is niet vastgesteld.
