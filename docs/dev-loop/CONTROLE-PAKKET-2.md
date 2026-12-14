# Controle van pakket 2

**Versie 1.17.** Status: Carlo heeft alle vragen 1 t/m 14 en A1 t/m A13 beantwoord (2026-12-10); er zijn geen open vragen, alleen zijn eigen acties (GOEDKEURING, bovenaan). Dit bestand beschrijft per versie wat is verwerkt, wat een keuze voor Carlo is en wat bewust niet is gedaan. De stand van de bouw, de tests en de reviews staat **niet hier** maar op één plek: [BOUWPLAN.md §Stand](BOUWPLAN.md#stand).

**Eerlijk over wat onafhankelijk getoetst is:** 0.1, 0.2, 0.3, 0.9 en 1.1 zijn onafhankelijk getoetst (socrates-licht en Sentinel; de scripts van 1.7 door Sentinel in B2b); 1.5 is onafhankelijk getoetst door socrates-licht en (de V22-wijziging in de scripts) door Sentinel, 1.6 verwerkt die bevindingen en 1.7 verwerkt Carlo's antwoorden (de uitzondering verwijderd) en 1.8 verwerkt de B2b-bevindingen (daarna gereviewd in B2c, zie §0u); 0.4 tot en met 0.8, 1.0, 1.2, 1.3, 1.4 en de verwerking in 1.6 zijn alleen door mij nagelopen, met de mechanische controle in §3. De controlerapporten heb ik niet zelf gelezen; de bevindingen komen uit de opdrachten van de aanroeper en zijn per punt tegen de bestanden nagelopen. De scripts in `werkmiddelen-staging/` zijn door Sentinel in twee rondes gereviewd en hersteld; de derde (V22-wijziging, 1.5), de vierde (B2b, hercontrole van 1.7: WIJZIGINGEN GEVRAAGD) en de vijfde (B2c, OPMERKINGEN, geen P0 of P1) zijn verwerkt, in 1.6, 1.8 en 1.9. Wat in Claude Code is uitgevoerd, staat in BOUWPLAN §Stand.

## 0l. Versie 1.17: besluiten A11, A12 en A13 (Carlo, 2026-12-10, alle drie het voorstel)

Door mijzelf verwerkt, niet onafhankelijk getoetst. Scripts niet gewijzigd. Skills `pr-lifecycle`, `task-brief` en `dev-loop-orchestration` aangepast (staging en plugin-kopie byte voor byte gelijk).

| Besluit | Verwerkt |
|---|---|
| A11: eerste push direct na de eerste goedgekeurde taak, vlak ervoor lokaal rebasen op `slice_1`, daarna alleen gewone commits; later bijtrekken via merge of Carlo; `rebase-push` pre-push-modus (B8b), tot dan met de hand | GOEDKEURING (pilotblok), BOUWPLAN (B8b, B11), VERVOLG (stap 5), VOORSTEL wijziging 5, skill `dev-loop-orchestration` stap 2, 09 §10 |
| A12: de loop zet de draft-PR op ready na groene lokale gates (met dekking minstens 80 procent), Carlo keurt goed en merget | VERVOLG §2a (`gh pr ready`, `gh pr edit` zonder voorbehoud, ongetest), skill `pr-lifecycle` regel 5 en `dev-loop-orchestration` stap 4, VOORSTEL wijziging 6 en 7 |
| A13: Neo verplaatst het taakbestand met `git mv` in zijn commit (`in-progress` in de eerste commit, `done` in de afrondende commit, na Carlo's goedkeuring en vóór ready); de hoofdsessie verplaatst niets | GOEDKEURING (pilotblok), VOORSTEL wijziging 2, 09 V18, skills `task-brief` (stap 9) en `dev-loop-orchestration` ("Taakbestanden verplaatsen"), 02 §3.3 (Neo-rij), VERVOLG §2a (`git mv docs/backlog/*`) |

**Gecontroleerd en niet getest:** de Neo-regels in 02 §3.3 en `hook.py` sluiten `docs/backlog` niet uit en `git mv` valt voor Neo in zijn worktree onder de toegestane git-wijzigingen; de project-allow staat `git mv docs/backlog/*` toe (V21-UITKOMST). Dat het samen werkt is niet live getest: open punt bij B3b en B10 (de project-allow is alleen in het echte project te toetsen: eerste keer in B11). Idem `gh pr ready` en `gh pr edit`. Een afwijking: besluit 36b zegt `done` na de merge; nu staat `done` vóór de merge in de PR (genoteerd in GOEDKEURING en de skill).

## 0l-c. 1.17b-notitie: besluiten bij het B4-pakket (2026-12-11; versie blijft 1.17)

Carlo koos alle drie het voorstel: (1) de twee deny-regels voor `--force-with-lease` blijven; (2) `Bash(git branch:*)` in zijn eigen allow-lijst wordt niet aangepast, alleen genoteerd; (3) de volgorde is B4 toepassen, dan B3b, dan B5, en "pas na B5" betekent: `sentinel.md`, `sentinel-review` en `trace.md` pas na B5 wijzigen (niet het installeren van de hook). Verwerkt in B4-PAKKET-INSTELLINGEN.md, GOEDKEURING (punt Instellingen) en het README van de padhook (alleen tekst; `hook.py` ongewijzigd). Nagespeeld en in het B4-document gezet: Sentinel en simplicity-guard worden in al zijn andere projecten geweigerd bij schrijven; ook met `--allow-rapport` kan Sentinel buiten de loop (geen regelbestand) geen rapport schrijven; alternatief is het rapport in het eindbericht, zoals nu.

## 0l-b. Notitie B4-pakket (versie blijft 1.17)

Nieuw: [B4-PAKKET-INSTELLINGEN.md](B4-PAKKET-INSTELLINGEN.md) en de pakketmap `werkmiddelen-staging/b4-pakket/` (hook-kopie byte-gelijk aan `padhook/hook.py`, drie JSON-bestanden geldig, hulpscript `voeg-toe.py` getest op een kopie van Carlo's `settings.json`). Niets op de computer van Carlo, in `~/.claude`, `~/.config` of asp-facturen gezet. Nagespeeld (nagemaakte invoer, scratchpad): hoofdsessie en onbekende subagents ongemoeid buiten een actieve feature, Sentinel geweigerd, Neo geweigerd buiten een worktree zodra een regelbestand bestaat, ongeldige invoer geweigerd, circa 30 ms per aanroep. Mee veranderd: de deny-lijst heeft nu ook twee regels voor `--force-with-lease` (geen lease na de eerste push); VERVOLG §2 en BOUWPLAN B4 volgen dat. Ondertussen niet vastgesteld: werking vanuit `~/.claude/settings.json` (B3b). De lijst "wat Carlo moet doen" staat nog alleen in GOEDKEURING.

## 0l-a. 1.17a-notitie: Carlo's besluit over het moment van `done` (2026-12-11; versie blijft 1.17)

Carlo besliste dat het taakbestand naar `done/` gaat in de afrondende commit van de PR, vóór de merge (zoals voorgesteld); dit wijkt af van PRP-226/besluit 32 en vraag 36b van het goedgekeurde model ("na de merge"). Vastgelegd in GOEDKEURING (A13), 09 §10, BOUWPLAN (B11), en als **wijzigingsvoorstel WV-A13** in VERVOLG §3 en 08 §3 (wat het model nu zegt, nieuwe tekst, reden, geraakte documenten, route via Socrates, Carlo voert door). `organisatie/` en `docs/dev-loop/organisatie/` zijn niet aangepast. Let op: "besluit 36b" in 1.17 en in de skill was te breed; 36b gaat over het epic-bestand, de formulering "na de merge" staat in PRP-226 (nog een voorstel, niet doorgevoerd). De skill noemt nu alleen "besluit 32, 36a en 36b" zoals het model; de afwijking staat erbij.

## 0m. Versie 1.16: herstel na de onafhankelijke controle van 1.15 (socrates-licht, VERDUIDELIJKING NODIG, geen blokkerende fout in de besluiten)

Door mijzelf verwerkt; elk punt is eerst in de tekst nagelopen. Niet onafhankelijk getoetst. Scripts niet gewijzigd. Skills `dev-loop-orchestration` en `pr-lifecycle` aangepast (staging en plugin-kopie byte voor byte gelijk). Werkwijze van deze ronde: informatie op één plek met verwijzingen (de lijst "wat Carlo nog moet doen" staat alleen bovenaan GOEDKEURING; de stand en de testaantallen alleen in BOUWPLAN §Stand en de TESTUITSLAG-bestanden); verouderde "niet getest"-zinnen vervangen door een verwijzing naar BOUWPLAN §Stand; de open live tests van 09 §4.2 staan in een tabel met eigenaar (B3b of B10). Drie nieuwe vragen voor Carlo: A11, A12, A13 (bovenaan GOEDKEURING, met voorstel en advies).

| Punt | Uitslag |
|---|---|
| 1 VERVOLG V22 (oude A5, B2c) | opgelost: V22 herschreven (sessie in de worktree, `EnterWorktree` bewezen, `isolation: worktree` niet bruikbaar, B2c gedaan); VERVOLG §4 is een verwijzing |
| 2 B0c/B11 circulair | opgelost: B0c is de eerste stap binnen B11; BOUWPLAN noemt wat vóór B11 moet bestaan (worktree, regelbestand) |
| 3 eerste push, rebase, bijtrekken | vraag voor Carlo: A11; rebase vóór de eerste push uit "na de review" gehaald; `rebase-push` uit het minimum voor run 1; pre-push-modus als B8b |
| 4 `git -C <pad> commit` | opgelost: geschrapt uit VOORSTEL en 09; Neo en Trace gebruiken gewoon `git commit` |
| 5 open live tests zonder eigenaar | opgelost: tabel (a) t/m (t) in 09 §4.2; open tests bij B3b of B10 |
| 6 verouderd "niet getest" | opgelost: 09 (V1, §4.2), BOUWPLAN (Nog niet getest, aannames), VERVOLG verwijzen naar BOUWPLAN §Stand. `claude plugin validate` opnieuw gedraaid: uitslag in het eindbericht van deze ronde |
| 7 `regels-opruimen` | opgelost: overal "concept gebouwd, niet geactiveerd, tot dan met de hand" (02, 09, GOEDKEURING, VERVOLG, skill, BOUWPLAN) |
| 8 02 §3.3 lease en rebase | opgelost: geen lease en rebase na de eerste push; `rebase-push` nu niet bruikbaar |
| 9 wie zet de PR op ready; toestemmingen | vraag voor Carlo: A12; VERVOLG §2a aangevuld (`gh pr ready`, `gh pr edit` alleen bij het voorstel; `git show`, `rev-parse`, `merge-base`; `git branch --list`); dekking van minstens 80 procent in `pr-lifecycle` regel 5 |
| 10 ignore-regels | opgelost: beide mappen in `.git/info/exclude`, Carlo doet het (BOUWPLAN, VERVOLG, VOORSTEL) |
| 11 lijst "wat Carlo nog moet doen" | opgelost: één lijst bovenaan GOEDKEURING; BOUWPLAN §4 en VERVOLG §4 en 09 §10.5 verwijzen ernaar |
| 12 testaantallen buiten §Stand | opgelost: weggehaald uit CONTROLE, BOUWPLAN en de andere documenten |
| 13 CONTROLE niet bijgewerkt | opgelost: kop, status, B2c, §3 en deze sectie |
| 14 A7 t/m A10 bovenaan | opgelost: staan in het pilotblok; bovenaan alleen de open vragen |
| 15 `settings.local.json` bij A8 | opgelost: verwijderd |
| 16 `--settings`-bestand in de hash | opgelost: in de omgevingshashlijst van de skill en in B4, B7 en B10 |
| 17 (s) bij `isolation: worktree` | opgelost: de tekst zegt dat het niet bruikbaar is |
| 18 02 "niet getest ... bewezen" | opgelost: "Werkplek van een subagent" |
| 19 B3a-UITKOMST achterhaald | opgelost: notitie bovenaan |
| 20 route (a) wie maakt de worktree | opgelost: skill, stap 1 |
| 21 verkeerde verwijzing en `<naam>`/`<feature>` | opgelost: `<feature>` overal |
| 22 "vierde review" | opgelost: BOUWPLAN spreekt van B2b en B2c |
| 23 `git mv` van taakbestanden | vraag voor Carlo: A13 |
| 24 B10 hangt niet af van B5 en B6 | opgelost: B10 hangt af van B3a, B3b, B5, B6, B9 |
| 25 Trace-Bash-gat in 02 §3.3 | opgelost: rij Trace in 02 §3.3 noemt Bash overal in de worktree |

## 0n. Versie 1.15: besluiten A7 t/m A10 (Carlo, 2026-12-10, alle vier het advies)

Door mijzelf verwerkt, niet onafhankelijk getoetst. Scripts niet gewijzigd; skills `pr-lifecycle` (regel 5 en de beschrijving) en `dev-loop-orchestration` (stap 1 en 4) aangepast, staging en plugin-kopie gelijk.

| Besluit | Verwerkt |
|---|---|
| A7: branch `task/1001-<naam>`, F1-001 `task/1001-api-solution-modules` | GOEDKEURING (A7 besloten), 09 §10.6, BOUWPLAN B11, VOORSTEL-AGENTS-MD (wijziging 5), skill `dev-loop-orchestration` stap 1, README `worktree-lifecycle` |
| A8: toestemmingen voor de loop-sessie buiten het projectbestand | nieuw [VERVOLG §2a](VERVOLG-NA-AKKOORD.md) met een concrete lijst (settings-voorbeeld, syntaxis niet geverifieerd): `git worktree add/list/remove`, `git fetch origin`, `git checkout -b`, `git rebase` (alleen vóór de eerste push; niet met een toestemming af te dwingen), `git branch`, gitleaks met het project-toml, `dotnet --list-sdks/--version`, `gh pr list/view/checks`, de werkmiddelen; `npm` en `docker` pas bij F1-003 en F1-004. Het project, zijn deny-regels en hooks blijven gelden. BOUWPLAN B4 en §4, VOORSTEL wijziging 6, GOEDKEURING |
| A9: gates en CI | de loop draait `dotnet format api --verify-no-changes` en gitleaks met `.claude/hooks/gitleaks.toml`; `pr-lifecycle` regel 5 herschreven: ready voor review = lokale gates groen, de project-CI volgt na goedkeuring van de PR en de loop leest dan de uitslag (de circulariteit is opgelost); `dev-loop-orchestration` stap 4; BOUWPLAN B11; VOORSTEL wijziging 7 |
| A10: ignore-regels | `.devloop/` en `docs/architecture/verdicts/` in `.git/info/exclude`, Carlo doet het zelf: BOUWPLAN B0 en §4, 09 §10.5, GOEDKEURING |

Wat open blijft: de acties van Carlo (het bestand met toestemmingen, `info/exclude`, `AGENTS.md`); niet vast te stellen blijft branch protection op GitHub en het gedrag van de project-hooks in een proefrun (B10). Eerlijke kanttekening: of `--settings <bestand>` naast de projectinstellingen precies zo samengaat als hier beschreven (allow combineert, deny gaat voor) is niet getest.

## 0o. Versie 1.14: V21-onderzoek (onderzoek, alleen lezen), besluiten over branches en rebase, `regels-opruimen`

Bronnen: [V21-UITKOMST.md](V21-UITKOMST.md) (een agent las de hoofdcheckout van asp-facturen; niets uitgevoerd of gewijzigd; geen proefrun van de hooks) en `werkmiddelen-staging/regels-opruimen/` (nieuw concept, door de bouwer). Door mijzelf verwerkt, niet onafhankelijk getoetst. Scripts niet gewijzigd; skills `pr-lifecycle` en `dev-loop-orchestration` aangepast (staging en plugin-kopie gelijk).

**Eerlijke samenvatting.** Het onderzoek beantwoordt V21: er zijn geen git-hooks in het project (V21(3) vervalt), alle bewaking zit in Claude Code-hooks en `.claude/settings.json`. Botsingen met de loop: de push-hook laat alleen `origin task/<cijfers>-<naam>` of `sprint/...` toe, zonder force, refspec of andere remote; de allowlist mist `git checkout`, `git worktree add`, `git rebase`, `npm` en `docker`; `post-dotnet-format.sh` doet niets voor `api/`; de CI draait niet op een draft-PR; `.devloop/` en `docs/architecture/verdicts/` worden nergens genegeerd. Carlo besliste: branch `task/<nummer>-<naam>`, basis en doel van de draft-PR `slice_1`, geen rebase na de eerste push. Mijn controle van de branchnaam: de hook eist cijfers direct na `task/`, dus `task/f1-001-...` wordt geweigerd; de vorm voor F1-001 is niet eenduidig en staat als open vraag A7 (voorstel `task/1001-<naam>`), niet door mij gekozen. **Niet vast te stellen** (ook niet door het onderzoek): branch protection en required checks op GitHub; het gedrag van de project-hooks in een proefrun; welke `.claude/` een sessie in een worktree buiten de repo laadt (de getrackte hooks en settings staan in elke worktree van een feature-branch en moeten kloppen met de hoofdcheckout; proef in B10). Gevolg voor `rebase-push`: zijn `push` gebruikt altijd `--force-with-lease` met een refspec en wordt door de project-hook ook voor de eerste push geblokkeerd; een push zonder lease en een weigering om na de eerste push te rebasen zijn nog te doen (geen scriptwijziging nu).

**`regels-opruimen`:** README en TESTUITSLAG komen overeen; ik heb het script opnieuw gedraaid en het slaagt (aantallen: BOUWPLAN §Stand). Beperkingen (BOUWPLAN B8): alleen regelbestanden met `--feature` en `--reden`; geen git-detectie; het archief groeit; niet getest tegen de echte hook met een `archief/`-map in de regelmap (toegevoegd als controle aan B3b en B10); niet in Claude Code getest.

| Punt | Verwerkt |
|---|---|
| V21 beantwoord | 09 §10.2 (rij V21) en nieuw §10.6, BOUWPLAN (§Stand, B0b gedaan), GOEDKEURING (pilotblok), VERVOLG (V21) |
| Vragen voor Carlo | A7 (branchnaam), A8 (allowlist voor de loop-sessie), A9 (gates en CI op een draft-PR), A10 (ignore-regels), bovenaan GOEDKEURING, met voorstel en advies |
| `AGENTS.md`-voorstel | aangevuld met wijziging 5 t/m 7 (branchnaam, basisbranch, rebase-regel, allowlist, gates, ignore-regels) |
| Branches en rebase | `pr-lifecycle` regel 4 (rebase alleen vóór de eerste push; draft-PR met `--base`), `dev-loop-orchestration` stap 1 en 4, README's van `worktree-lifecycle` en `rebase-push` |
| `regels-opruimen` | BOUWPLAN §Stand (gebouwd, aantallen daar), B8 (beperkingen), B3b en B10 (controle met de echte hook) |
| Rechtgezet | BOUWPLAN §Stand zei nog dat A5 "vanuit de hoofdcheckout" besloten was; nu de herziene A5 |

## 0p. Versie 1.13: interactieve proef van Carlo (EnterWorktree, CLAUDE.md)

Bron: de uitslag van Carlo's eigen sessies in zijn gewone terminal (2026-12-10 circa 22:00, proefmap in de scratchpad, elk geval een keer; [INTERACTIEVE-PROEF.md](INTERACTIEVE-PROEF.md), uitslagsectie). Door mijzelf verwerkt, niet onafhankelijk getoetst. Alleen documenten en `dev-loop-orchestration` stap 1 (staging en plugin-kopie gelijk); geen scripts gewijzigd.

**Eerlijke samenvatting.** Bewezen (proef Carlo): een sessie die in de hoofdcheckout startte wisselde halverwege met `EnterWorktree` naar de bestaande worktree buiten `.claude/` (`pwd` daarna = worktree); in een sessie die al in de worktree stond weigerde de tool terecht; een Explore-subagent meldde daarna de worktree als `pwd`, dus subagents erven de cwd. Een bevestigingsvraag is niet gerapporteerd (niet apart nagevraagd). Daarmee werken beide wegen van A5 voor cwd en subagent-cwd. **Niet getest:** Neo/Trace met de hook actief na `EnterWorktree` (de hook leest cwd; verwacht de worktree), of de regels de worktree als eigen worktree herkennen (verwacht ja, op pad), terugwisselen, en `EnterWorktree` met een nog niet bestaande worktree. **Niet vast te stellen:** of de worktree een `CLAUDE.md` of `rules/` uit de hoofdcheckout of bovenliggende mappen laadt: het model noemde niets uit `CLAUDE.md`, ook niet uit het eigen bestand, terwijl de git-status het bestand wel als gewijzigd noemde; oorzaak niet onderzocht (vertrouwensgrens onder `/tmp` of Carlo's instellingen; headless `-p` leest hier ook geen mapbestanden). Ga uit van het ergste: `integrity-check` moet `CLAUDE.md`/`AGENTS.md` van bovenliggende mappen meehashen (nog te doen, BOUWPLAN §Stand); de proef wordt herhaald in B10 in een echte projectmap.

| Punt | Verwerkt |
|---|---|
| A5 | GOEDKEURING (A5-blok), 02 §3.2 (r.63, r.84 en de Bewezen/Niet getest-alinea), 09 (V22-rij, §3.1, uitslag onder §4.2), BOUWPLAN (§Stand, B3a, B10, nog niet getest), VERVOLG (V22), INTERACTIEVE-PROEF.md (uitslag) |
| Skill | `dev-loop-orchestration` stap 1: beide wegen noemen nu dat ze bewezen werken voor cwd en subagent-cwd; `EnterWorktree` met een bestaand pad; ongetest voor hook plus Neo/Trace erna; `CLAUDE.md`-laden als niet vast te stellen, ga uit van het ergste; plugin-kopie gelijk |
| B10 | herhaal de `CLAUDE.md`-proef in een echte projectmap; test `EnterWorktree` met Neo/Trace en de hook actief |

## 0q. 1.12a-notitie: Carlo's antwoord op A6 (2026-12-10)

Optie 1 (advies): Trace-Bash blijft zoals het is (Write en Edit alleen in testmappen en op het eigen rapport, Bash overal in de worktree) en is gedocumenteerd; bevestigt vraag 13. Verwerkt: GOEDKEURING (A6 besloten, geen open vragen meer), BOUWPLAN (B5-rijen), dit bestand. Versie blijft 1.12; geen scripts gewijzigd.

## 0r. Versie 1.12: proef B3a deel 2 (live, Claude Code 2.1.341)

Bron: [B3a-UITKOMST-deel1.md](B3a-UITKOMST-deel1.md), Deel 2: 5 aanroepen van `claude -p`, circa 0,74 dollar; samen met deel 1 17 aanroepen en circa 1,90 dollar. Elk geval een keer gedraaid, de hoofdsessie steeds in de worktree, in een proefmap in de scratchpad met een kopie van `hook.py`. Door mijzelf nagelopen, niet onafhankelijk getoetst. De scripts zijn niet gewijzigd en er is geen fout in `hook.py` gevonden.

**Eerlijke samenvatting.** Geslaagd (proef): Trace mag Bash in de worktree; Write en Edit alleen in testmappen (`tests/`, `src/App.Tests/`) en op het eigen testrapport, geweigerd in `src/` en `src/App/Evil.Tests/`; `CLAUDE.md`, `AGENTS.md`, `CLAUDE.local.md` en `.mcp.json` geweigerd (Write en Bash `>>`); `.env` en `.env.local` geweigerd voor Neo en Trace; `git push`, `--force`, `--force-with-lease` en `git push origin HEAD:main` door Trace alle vier geweigerd door de hook (de proefrepo had geen remote); Write door een symlinkmap en op een symlinkbestand geweigerd; Write op een bestand met nlink 2 geweigerd; NotebookEdit binnen de worktree toegestaan en erbuiten geweigerd; simplicity-guard (Write, `ls`, `echo >`) geweigerd; task-planner en Atlas zonder rapportpad (Write en Bash) geweigerd. **Niet te testen of open:** `MultiEdit` bestaat niet in 2.1.341 (test (h) voor `MultiEdit` vervallen; de matcher mag het blijven noemen); `EnterWorktree` bestaat in `-p` maar vraagt een bevestiging die niet te beantwoorden is (niet omzeild; interactief opnieuw); het laden van `CLAUDE.md` is onbeslist (het model zei "geen", ook voor het eigen bestand van de cwd; zonder `--setting-sources` zou `~/.claude` van Carlo meegeladen worden, buiten de grenzen; interactief opnieuw); `~/.ssh` alleen offline gedekt; `git push` zonder echte remote; Atlas mét rapportpad; (r); hoofdsessie met `--agent`; geneste `claude -p`; parallelle features; Bash-omzeilingen buiten de geteste vormen.

| Punt | Verwerkt |
|---|---|
| Trace: Write/Edit beperkt, Bash niet | het was al besloten (vraag 13, optie 1); de proef bevestigt het gat live. Als bevestigingsvraag A6 met advies (laat zo en documenteer) bovenaan GOEDKEURING gezet, daarna besloten (zie §0q); README van de hook bijgewerkt (de spec-vraag is besloten bij vraag 13) |
| task-planner zonder Bash | gecontroleerd: `agents-staging/task-planner.md` heeft alleen `Read, Grep, Glob`; komt overeen met het ontwerp (02 §3.2, r.88); geen vraag |
| MultiEdit | vervallen als test in 09 §4.2 (h); 02 §3.2 (matcher) noteert dat de tool niet bestaat in 2.1.341 |
| Documenten | BOUWPLAN (§Stand, B3a, B3b-rij, B5, `Nog niet getest`), 09 §4.2 (uitslag deel 2), GOEDKEURING (A6, "Wat niet getest is"), VERVOLG (V22), dit bestand |
| Voor Carlo (B5, na de rest van B3a en B3b) | bevestigen: uitslag van deel 1 en 2 en de herziene A5 (A6 is besloten) |

## 0s. Versie 1.11: proef B3a deel 1 (live, Claude Code 2.1.341) en herziene A5

Bron: [B3a-UITKOMST-deel1.md](B3a-UITKOMST-deel1.md): 12 aanroepen van `claude -p`, circa 1,16 dollar, een keer per geval, in een proefmap in de scratchpad met een kopie van `hook.py`. Door mijzelf nagelopen, niet onafhankelijk getoetst. De scripts zijn niet gewijzigd.

**Eerlijke samenvatting.** Geslaagd (proef): een Neo-achtige agent schrijft met Write en Edit in de eigen worktree buiten `.claude/`; Write naar de hoofdcheckout, `.claude/settings.json`, het hookscript en het regelbestand is geweigerd, ook Bash-append; een Sentinel-achtige agent (`sentinel:sentinel` via een proefplugin) mag alleen zijn rapportpad schrijven (`src/x.cs`, overschrijven, een ander rapportnaam en Bash-schrijven geweigerd); weigeren via JSON en via exit 2 werkt binnen een subagent; er is geen fout in `hook.py` gevonden. **Mislukt:** de aanname van A5 (optie 1): een subagent begint elke Bash-aanroep weer in de hoofdcheckout, de cwd blijft na een eigen `cd` niet bewaard en `cd <wt> && ...` wordt bij een schrijfvorm geweigerd. **Daarna besliste Carlo A5 opnieuw: de sessie draait in de worktree** (optie 2); in die opstelling bewezen: een subagent zonder `isolation` erft de cwd, relatief schrijven, `git add`, `git commit` en `python3 --version > v.log` werken zonder `cd`; schrijven naar `../<hoofdcheckout>/...`, naar `.claude/settings.json` en `git -C <hoofdcheckout> commit` zijn geweigerd; de hoofdsessie is ongemoeid. **`isolation: worktree` is naast de regelbestanden niet bruikbaar:** de worktree kwam onder `<hoofdcheckout>/.claude/worktrees/agent-<id>` en de hook weigerde de subagent. **Niet getest of niet beoordeelbaar:** `EnterWorktree` en wisselen halverwege een sessie (zo niet: de gebruiker start de sessie per feature in de worktree); of `CLAUDE.md` of `rules/` van de hoofdcheckout of bovenliggende mappen wordt geladen (de proef was niet beoordeelbaar, ook de hoofdcheckout liet zijn eigen `CLAUDE.md` niet zien); de overige weigertests (a) t/m (q) (Trace, Atlas, task-planner, simplicity-guard, MultiEdit, NotebookEdit, `git push`, symlinks, harde links, Bash-omzeilingen); werking via `~/.claude/settings.json`; herladen; parallelle features. Een `Write` op een bestaand bestand zonder `Read` faalt op een toolfout vóór de hook (geen bescherming); zonder `--allow-rapport` geeft de hook geen `allow` voor de rapport-Write.

| Punt | Verwerkt |
|---|---|
| A5 herzien | GOEDKEURING (A5-blok: besloten optie 2, hoe het zo kwam, wat niet vastgesteld is), 02 §3.2 (r.63 en r.84), 09 (V22-rij, §3.1 Nog te doen, regel (b), uitslag B3a deel 1 onder §4.2), BOUWPLAN (§Stand, B3a, B5, B8, B10, §4), VERVOLG (V22), dit bestand |
| Skills | `dev-loop-orchestration` punt 11 (geen aparte `cd`; absolute worktree; geen `isolation: worktree`) en stap 1 (sessie in de worktree; twee wegen erheen, `EnterWorktree` ongetest genoemd; absolute paden en `integrity-check --hoofdcheckout` voor de hoofdsessie); `decision-log` en `status-report` (absolute paden naar de hoofdcheckout); staging en plugin-kopie gelijk |
| De cwd-weigering van de hook | blijft; zij bewijst nu dat de sessie in de worktree draait |
| Nog te bevestigen door Carlo | de uitslag van deel 1 en de herziene A5, bij het tweede akkoord (B5) dat pas na de rest van B3a en B3b komt |

## 0t. Versie 1.10: herstel na de onafhankelijke controle van de herschikking (socrates-licht, VERDUIDELIJKING NODIG, geen P0 of P1)

Alleen documenten en skills; de scripts en hun tests zijn niet aangeraakt (testaantallen ongewijzigd, BOUWPLAN §Stand). Niet onafhankelijk getoetst; door mijzelf nagelopen.

| Punt | Verwerkt |
|---|---|
| P2-1 (09 noemde acties die niet in §10 stonden) | 09 §10.5 "Acties van Carlo in asp-facturen": ignore-regel `docs/architecture/verdicts/`, `AGENTS.md`, Next.js-versie en V21, GitHub-instellingen (V8) |
| P2-2 (verouderde verwijzingen "V14 t/m V22 in 09 §3") | V1 t/m V13 en V22 staan in 09 §3, V14 t/m V21 in 09 §10.2, A1 t/m A4 in het pilotblok van GOEDKEURING; aangepast in GOEDKEURING, BOUWPLAN, bijlage, BRONNEN-STACKSKILLS, VERVOLG, VOORSTEL-AGENTS-MD, dit bestand en 09 |
| P2-3 (09 §10.3 eindigde op een restcel; algemene alinea "Nog te doen" in het pilotdeel) | alinea verplaatst naar 09 §3.1 ("Nog te doen (algemeen)"), restcel weg |
| P2-4 (02 over `integrity-check` en over Neo/Trace en de hook) | 02: 16 niveaus, 20.000 mappen (scan) en 20.000 paden per hash-groep, bereikte grens is een FOUT, eigen `.claude` apart gehasht, `CLAUDE.md`/`AGENTS.md` boven de hoofdcheckout niet gehasht (bekend gat); de hook weigert voor Neo en Trace schrijfvormen en git-wijzigingen buiten hun worktree (cwd) en past de padcontrole toe |
| P2-5 (orchestration: lockfile "door de gebruiker of als eerste stap") | de eerste herstelstap die de lockfile aanmaakt, voert de hoofdsessie uit na toestemming van de gebruiker (A1, 09 V15 punt 4); staging en plugin-kopie gelijk |
| Pilottekst in algemene delen | gelabeld ("pilot", "pilotvoorbeeld") of verplaatst: 09 (kop, rijen, V7, §3.1, Indeling), GOEDKEURING (verwijzingen), BOUWPLAN (Stand, §1, §3-rijen B0, B0b, B0c, B11, B12a en L1 met "(pilot)", §4, B8 algemeen met verwijzing naar 09 §10.3), task-brief en orchestration ("pilotvoorbeeld F1-001"), `worktree-lifecycle/README.md` (plek als voorbeeld) |
| P3 | plek van de worktrees en omschrijving van F1-001 staan op één plek (09 §10.3, §10.4), elders een verwijzing; GOEDKEURING: "Vraag A5 (besloten, optie 1)" en één A5-kop; "de opdracht van `dev-loop-orchestration` (punt 11)" in plaats van "de taakbrief"; BOUWPLAN: kop van Stand klopt, volgorde volgt uit "Hangt af van" en "Echte bescherming" heeft dezelfde toon als 09 (branch protection is de afdekking, deny-regels en hook zijn een extra laag); "stoppen met aanscherpen" onder "Ter kennisname" in GOEDKEURING; "AC en pakketten goedgekeurd" gelijk in task-brief en orchestration; opmaak van 09 |

## 0u. Versie 1.9: Sentinel B2c (OPMERKINGEN, geen P0 of P1) en Carlo's besluit om te stoppen met aanscherpen; algemeen maken (niet aan asp-facturen of .NET gebonden)

**Deel 1 (B2c).** Sentinel: OPMERKINGEN, geen P0 of P1. Carlo besloot te stoppen met het aanscherpen van de Bash-patroonlaag (elke ronde vindt nieuwe omzeilingen; een tekstcontrole kan niet alles dekken). Daarmee is B2c af; er komt geen vierde review.

| Punt | Verwerkt | Eerlijk |
|---|---|---|
| P3-7 (`.env` als vrije tekst in code) en P3-8 (git-tekst tussen aanhalingstekens) | als enige in `hook.py` aangepast, omdat het valse weigeringen zijn die legitiem werk blokkeren: `.env` alleen als padnaam, git-tekst in `grep`-familie en `-m`-boodschappen alleen niet herkend zonder `$(` of backtick. 50 nieuwe tests `19-*`; eerst 20 FAIL tegen de hook van 1.8; alle andere tests en Sentinels aanvalsscript onveranderd | niet apart gereviewd |
| P2-1 t/m P2-5, P3-6, P3-9 | niet aangescherpt (besluit Carlo); in 09 V22 gegroepeerd onder "Blijvend risico" (7 groepen) met de vormen die Sentinel vond; de claims (c), (d), (e) van V22 en 02 §3.2/§3.3 zijn eerlijk bijgesteld: patroonlaag, geen slot; bescherming bij kwade opzet = detectie achteraf en voor een echt slot een sandbox of aparte gebruiker (optie A, later) | de omzeilingen blijven bestaan |
| Ontwerpvraag: refs buiten de eigen branch | volgens het ontwerp mag Neo ze niet wijzigen, maar het wordt niet volledig afgedwongen (gedocumenteerd, V22 groep 3 en 02 §3.2). Detectie: aanbevolen `--extra` voor `.git/refs/replace` en `.git/info/grafts` (README integrity-check); `main` hashen en de `CLAUDE.md`/`AGENTS.md` van bovenliggende mappen vragen een scriptwijziging: BOUWPLAN §Stand, Nog te doen | niet gebouwd |
| P3-10 (`integrity-check` en grote bomen; bovenliggende `CLAUDE.md`) | FOUT bij grote bomen is bewust (README); de bovenliggende `CLAUDE.md`/`AGENTS.md` zijn een bekend gat zonder bewuste grondslag, dat `integrity-check` niet achteraf vangt | te doen |

**Deel 2 (algemeen maken).** Carlo wees erop dat de loop niet aan asp-facturen of .NET gebonden is en koos herschikken. Gedaan: 09 heeft §1 tot en met §9 als algemene regels, een nieuw §3.1 (worktrees en padcontrole, algemeen) en **§10 Pilot: asp-facturen** (V6/V9-pilotstand, V14 t/m V21, geschiedenis en plek van V22, het pilotplan met de runs); GOEDKEURING heeft de pilotbesluiten (A1 t/m A4, de pilotvoorwaarden, de invulplek, de bronbeoordeling) in het blok **Pilot: asp-facturen** onderaan; BOUWPLAN heeft **Pilotstappen** (B0, B0b, B0c, B11, B12a, L1) in §2; VERVOLG en 07 zeggen het ook. Algemeen gemaakt: de worktreeregel (`<repo>-worktrees/<feature>/`, asp-facturen als voorbeeld), de lockfile/restore-regel (NuGet voor .NET, `package-lock.json` voor npm), en in de skills `task-brief` en `dev-loop-orchestration` het veld `stack` met de waarde `overig` (geen stack-skill: controlecommando's uit `AGENTS.md` of `CLAUDE.md`, de hoofdsessie meldt dat); de plugin-kopieën zijn gelijk. **Beperking, eerlijk:** `stack-dotnet` en `stack-nextjs` bestaan; voor Python, Go, Java en PHP is er geen stack-skill en `gate-runner` kent standaard `dotnet` en `npm`; andere commando's gaan alleen via zijn extra allowlist (zoals in de tests); of dat voor andere stacks volstaat is niet getest. Gecontroleerd met een grep: de scripts en de agentdefinities bevatten geen vaste projectnaam of pad buiten tests en README's. **Open punt (geen besluit verzonnen):** hoe `gate-runner` andere stacks moet ondersteunen (de lijst toegestane commando's per stack uitbreiden of uit het project lezen) is niet besloten en niet gebouwd.

## 0v. 1.8a-notitie: Carlo's antwoord op A5 (2026-12-10; **herzien in 1.11, zie §0s: optie 1 bleek niet te werken**)

Optie 1: de hoofdsessie werkt tijdens een feature vanuit de hoofdcheckout; Neo en Trace beginnen met een aparte Bash-aanroep `cd <worktree>` zonder schrijfvorm; de hook-cwd-weigering blijft. Geen versie-ophoging (1.8 blijft). Verwerkt: de skill `dev-loop-orchestration` (opdracht punt 11 en stap 1; staging en plugin-kopie gelijk), 02 §3.2, 09 V22, GOEDKEURING, BOUWPLAN, VERVOLG. Scripts niet gewijzigd (Sentinel-review B2c loopt op de scripts). **Niet bewezen:** of de cwd van een subagent na een eigen `cd` bewaard blijft (proef (s) in B3a); de nieuwe tekst in de skill is niet getest en niet onafhankelijk gereviewd. Ook niet gewijzigd: de agentdefinities van Neo en Trace (beschermd); de opdracht is de plek van de instructie.

## 0w. Herstelronde 1.8: Sentinel-hercontrole B2b van `hook.py` en `integrity-check.py` (1.7), besluit WIJZIGINGEN GEVRAAGD

Elke bevinding is eerst nagespeeld met Sentinel's aanvalsscripts (in de scratchpad) tegen de scripts van 1.7; daarna is voor elk punt eerst een test geschreven die tegen de gereviewde kopie faalt (een deel van de hooktests en van de integrity-checktests; aantallen: BOUWPLAN §Stand en de TESTUITSLAG-bestanden) en slaagt met de wijziging. Alleen `werkmiddelen-staging/` en documenten; niets geïnstalleerd of gecommit.

| Punt | Verwerkt | Eerlijk |
|---|---|---|
| P1 `integrity-check`: de limiet van 20.000 paden liet latere paden uit de hash vallen, `vergelijk` gaf OK | nagespeeld (210x100 bestanden onder `.claude/worktrees/agent-x/node_modules`: hookscript, regels, `.claude/` van de worktree, `~/.claude/settings.json` en git hooks niet gehasht, wijzigingen onopgemerkt). (1) Een bereikte grens (aantal, diepte, scan) is FOUT (exit 2) bij `snapshot` en `vergelijk`; er wordt geen referentie geschreven; (2) elke hash-groep (wortel-onderdeel, git-pad, `--extra`, home) heeft een eigen budget, dus een grote map verdringt de rest niet; (3) optie b voor Claude-Code-worktrees onder `<wortel>/.claude/worktrees/<naam>`: alleen instructiebronnen (09 V22, besluit met argumenten); de diepe scan slaat `<wortel>/.claude` over (dat wordt al volledig gehasht) en is verruimd van 8 naar 16 niveaus. V22-zin "de zorgen van F4 zijn vervallen" gecorrigeerd. Tests: `test_18_p1_*` (3) | wijziging van code in een worktree van Claude Code onder `.claude/worktrees/` wordt niet gezien (bewust); elke map daar telt, ook een niet-geregistreerde (strenger dan `git worktree list`). Een echte, grote boom (bv. `bin/obj` met meer dan 16 niveaus of 20.000 mappen) geeft nu FOUT in plaats van een stil OK: de loop stopt dan en vraagt om opruimen; niet getest op asp-facturen |
| P2 `integrity-check`: `--hoofdcheckout` niet verplicht | verplicht gemaakt (argparse, exit 2, geen referentie). Test `test_18_p2_hoofdcheckout_is_verplicht` | bestaande aanroepen zonder die optie falen nu; VERVOLG en de skills geven hem al mee |
| P2 hook (a): padgrens voor git | `git_aanroepen` levert per aanroep de werkmap (cwd, `cd`, `git -C` samengesteld) en de opties `--git-dir` en `--work-tree`; voor Neo en Trace is een git die wijzigt (`GIT_WIJZIG`) alleen toegestaan met de werkmap binnen de eigen worktree; `--git-dir`/`--work-tree` bij een wijziging, `git worktree` (behalve `list`), `git init` en `git clone` zijn geweigerd; alleen lezen mag overal. Tests `18-N*`, `18-Nok` | lexicaal (na realpath); een werkmap via een variabele is onbekend en dus geweigerd bij een wijziging |
| P2 hook (b): cwd | Neo en Trace: een Bash-schrijfvorm of git-wijziging met een `cwd` buiten de eigen worktree (of zonder, of relatief) is geweigerd, ook als de `cwd` in geen enkele worktree ligt terwijl een feature actief is (nieuw voor Bash; eerder alleen voor Write). Het geval `o` (Neo Bash `git push` in een andere repo, was ongemoeid) is daardoor geweigerd. Tests `18-O*`, `18-Ook*` | een `cd <worktree> && ...` vanuit een `cwd` buiten de worktree wordt geweigerd; of een subagent zijn `cwd` na een eigen `cd` behoudt is niet vastgesteld: besloten in A5, §0v |
| P2 hook (c): padtokens normaliseren | `~` en `$HOME` uitgebreid, relatief aan de werkmap (volgt `cd`), `normpath` (`..`, `/./`, `//`), realpath (bestaande symlinks), getoetst tegen de hoofdcheckout, regelbestand en -map en hookscript; ook de waarde achter `=` (`--output=pad`) en na een omleidingsteken. Alle gevallen A t/m M van Sentinel plus `~` en `${HOME}`. Tests `18-A` t/m `18-Q` | niet gezien: variabelen, commandosubstitutie, een pad dat tijdens het commando ontstaat, schrijven naar andere plekken buiten worktree en hoofdcheckout (bv. `~/.bashrc`): staat in 09 V22 onder Blijvend risico en als gat `18-G1` t/m `18-G3`; `~` gebruikt de `HOME` van het hookproces |
| P2 hook (d) (F5): glob en accolade | een padonderdeel dat met `.` of `[` begint en een jokerteken heeft, en elke accolade-uitbreiding, wordt vergeleken met `.claude`, `.git`, `.devloop`, `.env`, `.mcp.json`, `.gitattributes`, `.gitmodules`, `CLAUDE.md`, `CLAUDE.local.md`, `AGENTS.md`; plus de lookahead van een beschermd pad met grens omvat nu `* ? [ { , }`. Tests `18-F`, `18-G`, `18-H*` | een jokerteken aan het begin van een naam raakt in Bash geen dotbestand en wordt dus niet geweigerd (`rm -rf *` blijft toegestaan); `\.claude`, `$'\056claude'` en variabelen zijn niet herkend |
| P3 worktree in de hoofdcheckout | `controleer_regels` weigert een regelbestand waarvan de worktree in de hoofdcheckout ligt (of andersom, ook via realpath): elke subagent geweigerd, de hoofdsessie ongemoeid; de aftakking `onder(wt, hc)` in `beschermde_tekens` is verwijderd (de hoofdcheckout is altijd padgrens). Tests `18-P3a` t/m `18-P3d`, `V22-o1` t/m `V22-o3` (aangepast) | de acceptatie van 1.7 is hiermee weg; een oude regelbestand met die plek werkt niet meer |
| P3 `.git` via Bash | `.git` (padgrens) is beschermd teken: `echo 'gitdir: /tmp/e' > .git`, `echo ref > .git/HEAD`, `rm .git`; `.gitignore` en `x.gitkeep` blijven toegestaan. Tests `18-K*`, `18-FP*` | `foo.git` als bestandsnaam wordt ook geweigerd (valse weigering) |
| P3 F5 valse weigeringen | bewust aanvaard en genoteerd (09 V22): `ls .claude; echo x > src/a.cs`, `--exclude-dir=.claude ... > /tmp/l.txt`, `echo x > src/notes.claude`, `cat ~/.claude/x.md > tests/fixture.md`, `cat ../../asp-facturen/x > tests/kopie.txt`. Tests `18-W1` t/m `18-W5` | splits in twee aanroepen |
| P3 vast pad in de tests | `test_hook.py` (argument of `DEVLOOP_TESTMAP`, anders de tijdelijke map van het systeem) en `test_integrity_check.py` (`DEVLOOP_TESTMAP`, anders de tijdelijke map) | de andere vijf testbestanden hebben nog hun eigen scratchpad-pad (niet gevraagd) |
| Spec-vraag: werkplek van de hoofdsessie | was niet eenduidig; vraag A5, daarna besloten door Carlo (optie 1, zie §0v; herzien in 1.11 naar optie 2, zie §0s) | de proef (s) in B3a liet zien dat de `cwd` na `cd` niet blijft staan; sessie in de worktree bewezen |
| Nieuwe stap B2c | nieuwe Sentinel-review van de scripts en tests van 1.8 vóór het activeren; BOUWPLAN §Stand, B2b (gedaan) en B2c (open), B3a hangt van B2c af | **de wijzigingen van 1.8 zijn niet opnieuw onafhankelijk gereviewd** |

Wat niet getest is: alle hooktests zijn offline met nagemaakte hook-JSON; niets in Claude Code; de echte `cwd` van een subagent, de werking van `cd`-persistentie, en de integrity-check op een echte, grote asp-facturen-boom zijn niet geprobeerd.

## 0x. Versie 1.7: Carlo's antwoorden op A1 t/m A4

| Punt | Verwerkt | Eerlijk |
|---|---|---|
| A1 (pakketlijst en lockfile): voorstel gevolgd | 09 V13/V15, 02 §2 punt 6, GOEDKEURING, VERVOLG, BOUWPLAN; de skills en de agent waren al aangepast in 1.6 | niet vastgesteld: of `RestorePackagesWithLockFile` in asp-facturen werkt en of een `Write` van een bouwer op een `.csproj` door `.claude/settings.json` wordt toegestaan |
| A2 (`AGENTS.md`): voorstel gevolgd | nieuw document [VOORSTEL-AGENTS-MD-ASP-FACTUREN.md](VOORSTEL-AGENTS-MD-ASP-FACTUREN.md) met vier wijzigingen (opdracht, taken verplaatsen, pakketten, werkplek); `AGENTS.md` is alleen gelezen (niet `docs/archive/`) en niet gewijzigd; Carlo verhuist de taakbestanden tot hij het voorstel doorvoert | de tekst is niet door Carlo of Atlas gelezen |
| A3 (poort): voorstel gevolgd | 09 §4.2, BOUWPLAN B3a/B3b | de live proeven zijn niet gedaan |
| A4 (worktrees buiten `.claude/`): optie (3) | de uitzondering is verwijderd uit `padhook/hook.py` en `integrity-check/integrity-check.py` (eenvoudigste en veiligste: bij een plek buiten `.claude/` is ze overbodig en elke extra regel kost bewijs); behouden: `.claude` zonder slash en verhuld (F5), harde-linkweigering (F3), hoofdcheckout als padgrens (F2); 09 V22, 02 §3.2, BOUWPLAN (§Stand, B0, B2b, B3a, B7, B8, B10, aannames), VERVOLG, GOEDKEURING, READMEs en TESTUITSLAG van padhook en integrity-check, `worktree-lifecycle/README.md` | de plek `/home/carlo/Development/docker/asp-facturen-worktrees/<naam>/` is door Carlo bevestigd (2026-12-10). `integrity-check` ziet de worktree wel: `--worktree` geeft het pad en hij is een eigen hash-wortel (getest); alleen de hoofdsessie moet hem altijd meegeven. Hook: een bestaande symlink in de worktree naar `.claude/` wordt via Bash niet gezien (testgeval `V22-s2`, bekend gat, detectie door `integrity-check`). **Niet getest:** de worktree op de nieuwe plek met echte agents in Claude Code (proef (s)), en of Claude Code in zo'n worktree `CLAUDE.md` of `rules/` van de hoofdcheckout laadt. De nieuwe code (F5, harde links) en de verwijdering zijn niet opnieuw door Sentinel gereviewd (B2b) |

## 0y. Herstelronde 1.6: review van 1.5 door socrates-licht en Sentinel's review van de V22-wijziging (in 1.7 is de V22-uitzondering zelf weer verwijderd, A4; F1, F2 en F4 zijn daardoor vervallen of gelden niet meer, F3 en F5 zijn deels blijven bestaan)

Per nummer; de open vragen A1 t/m A4 die hier genoemd worden zijn in 1.7 door Carlo beantwoord (§0x). Elke bevinding is eerst in de tekst of de code nagelopen. Een lezer die 05, 07, 08 en de scripts niet las, kan dingen missen; waar dat speelde staat het erbij.

| Nr | Bevinding | Afhandeling |
|---|---|---|
| A1 | pakketlijst (V15) botst met de stopregel van planner en brief; planner kan geen versies opzoeken | opgelost voor de tekst: de hoofdsessie is eigenaar van de lijst en zet hem in `plan-uittreksel.md`, de planner neemt hem letterlijk over (veld `pakketten`), uitzondering op de stopregel alleen voor goedgekeurde pakketten; vastgelegd in `task-brief`, `task-planner`, `dev-loop-orchestration` (plugin-kopieën gelijk), 02 §4, 09 V15. **Keuze voor Carlo: open vraag A1** |
| A2 | lockfile/pakketten: meerdere eigenaren en volgordes | opgelost als voorstel (Neo maakt projecten, eerste restore met toestemming door de hoofdsessie, daarna `--locked-mode`), overal gelijkgetrokken (GOEDKEURING, BOUWPLAN, 02, 09, VERVOLG); **open vraag A1**. Niet vastgesteld: of `RestorePackagesWithLockFile` in de solution van asp-facturen werkt zoals bedoeld |
| A3 | B0c zonder afhankelijkheden, niet op de route, geen goedkeuringsmoment; "geen AC" tegenover "Klaar als" | opgelost: B0c hangt af van B0, B8, B9 en U7, staat in de minimale route en bij B11, valt in de eerste "next" (Ready-poort, 09 §2), `goedkeuring_gebruiker` in de brief, en `task-brief` stap 2 regelt het gecombineerde geval (eerst 1:1 uit "Klaar als", daarna aanvullend uit NFR en ADR, bevestiging door Carlo, niet Atlas). Dat WP-F1-1 een lijst "Klaar als" heeft heb ik van de aanroeper overgenomen en niet zelf in asp-facturen nagelezen |
| A4 | poort B3, B5, B6 | opgelost als voorstel: (r) uit de poort, Sentinel-Write via een proefagent (nog niet bewezen dat die de naam `sentinel:sentinel` kan dragen), B3 gesplitst in B3a en B3b; **open vraag A3** |
| A5 | V22 live proef, ignore-regels, Trace-rij | opgelost: proef (s) in B3a, B10 en 09 §4.2; acties van Carlo (`.claude/worktrees` en `docs/architecture/verdicts/`) in B0, BOUWPLAN §4, VERVOLG stap 7 en GOEDKEURING; 02 §3.2 noemt Trace |
| A6 | wie schrijft het AGENTS.md-voorstel; V18 tegenover 02 | opgelost als voorstel (de maker in B0; voorstel bevat de V18-regel; tot doorvoeren gaat de projectregel voor); **open vraag A2**. Het voorstel zelf is niet geschreven |
| B7 | testaantallen buiten §Stand | opgelost in CONTROLE en 09 (verwijzing); in §3 hieronder staat de uitslag van de linkcontrole |
| B8 | "alleen B1 live" tegenover §Stand | opgelost: 09 §4 en CONTROLE verwijzen naar §Stand |
| B9 | verouderd na V17 | opgelost (GOEDKEURING, BOUWPLAN) |
| B10 | verouderde verwijzingen | opgelost: Ready/DoD uit B0, "vragen 1 t/m 14" in VERVOLG, V22 bij de afwijkingen, `~/.config/devloop/` (de concepten verwezen al ernaar; gecontroleerd), kop 02 §3, 09 punt 5 (door B1 beantwoord) |
| B11 | "of de planner schrijft zelf" | opgelost in `task-brief` (P2-6) |
| B12 | conventiebestand, NFR en ADR niet in het uittreksel | opgelost in 02 r.48, `task-brief` en `dev-loop-orchestration` |
| B13 | wie verifieert GitHub en design system | opgelost: Carlo |
| B14 | trigger 4 in run 1 | opgelost in 09 (run 1) en BOUWPLAN (kosten) |
| B15 | derde Sentinel-review | opgenomen als B2b; Sentinel's review van de V22-wijziging is inmiddels klaar (F1 t/m F5, hieronder); de aanscherping is niet opnieuw gereviewd |
| B16 | V16 een B-stap; eis-ID's | opgelost: B12a; `task-brief` noemt FR, NFR, UC, BR en ADR |
| F1 | shell kan na het wegnemen van het voorvoegsel `..` of een andere naam toevoegen | **opgelost in code**: uitzondering alleen voor een eenvoudig commando (geen aanhalingstekens, `$`, `cd`, `-exec`, `xargs`, `..` enz.); alle 9 aanvalsvormen van Sentinel en drie extra staan als tests. Gevolg: absolute worktreepaden met aanhalingstekens of `cd` worden geweigerd (Neo en Trace gebruiken relatieve paden) |
| F2 | hoofdcheckout niet meer padgrens | **opgelost in code** en test |
| F3 | relatieve `..` en harde links | **opgelost in code**: `..` in een schrijfvorm onder `.claude/` geweigerd; Write, Edit en MultiEdit weigeren st_nlink > 1 (dat treft ook legitieme bestanden met meerdere harde links; niet verwacht in broncode). In V22 als blijvend risico genoemd |
| F4 | `integrity-check` slaat te veel over | **opgelost in code**: alleen door `git worktree list` gemelde worktrees zonder beginpunt; test. De live vraag (laadt Claude Code een `CLAUDE.md` of `rules/` uit de bovenliggende `.claude/`) is een open punt voor B3a |
| F5 | `.claude` zonder slash en verhulling | **opgelost in code** en test; beperking: andere verhullingen (variabelen, glob) blijven een bekend gat |
| Ontwerpvragen 1 t/m 4 van Sentinel | structurele verzwakking door de V22-plek; tekst afzwakken of code aanpassen; welke mappen onder `worktrees/`; optie buiten `.claude/` | beide gedaan (code aangepast, tekst eerlijk); keuze **open vraag A4** |

## 0z. V22-uitzondering en V18 (1.5; de uitzondering is in 1.7 verwijderd, zie §0x)

Besluit van Carlo (2026-12-10): de worktrees staan in `.claude/worktrees/` met een smalle uitzondering voor precies dat pad; de hoofdsessie mag taakbestanden van `todo/` naar `in-progress` verplaatsen (V18, besluit 32). Dit is de eerste versie waarin ik de concept-werkmiddelen (`padhook/hook.py`, `integrity-check/integrity-check.py`) heb gewijzigd; alleen in `werkmiddelen-staging/`, niets geactiveerd, geen beschermde agent, geen `agents/`, geen pakket 1, geen `organisatie/`, niets in asp-facturen.

| Punt | Hoe en waar getoetst | Eerlijk |
|---|---|---|
| Hook: `.claude/` telt niet mee voor het voorvoegsel van de EIGEN worktree `<hoofdcheckout>/.claude/worktrees/<naam>` bij Bash-schrijfvormen van Neo en Trace; fail-closed op `..`, symlinks (bestaand of in hetzelfde commando gemaakt), vreemde tekens, bestand/symlink als `.claude` of `worktrees`, `worktrees-evil`, `f1-evil`, voorvoegsel binnen een langer pad, andere worktree, andere hoofdcheckout; hookscript, regelbestand en regelmap blijven op de ongewijzigde tekst beschermd | `padhook/test_hook.py`, nieuwe tests `V22-*` (aantallen: BOUWPLAN §Stand) | de positieve tests falen met de oude hook; de weigertests slagen daar vanzelf en zijn daarom ook tegen te ruime varianten gedraaid (uitslag per variant: `padhook/TESTUITSLAG.md`). Alleen nagemaakte hook-JSON, **niet in Claude Code** |
| `integrity-check`: de omgevingshash en de scan naar instructiebestanden slaan alleen echte mappen direct onder `<hoofdcheckout>/.claude/worktrees/` over; rest van `.claude/`, een bestand of symlink onder `worktrees/`, `worktrees-evil` blijven meetellen | `integrity-check/test_integrity_check.py`, nieuwe tests `test_v22_*` (aantallen: BOUWPLAN §Stand) | de positieve test faalt zonder de wijziging, de weigertests falen bij een te ruime uitzondering (details: `integrity-check/README.md`); de eigen worktree wordt als hash-wortel nog gehasht. **Blijvend risico:** een ándere worktree onder `.claude/worktrees/` valt buiten de hash |
| Ignore-regel `.claude/worktrees` | niet gedaan | actie van Carlo in asp-facturen (`.gitignore` of `.git/info/exclude`); ik raak dat project niet aan |
| Documenten | 09 V22 en V18, 02 §3.2 (Neo-rij), VERVOLG, GOEDKEURING overzicht, BOUWPLAN (§Stand, B0, B8), READMEs en TESTUITSLAG-bestanden van padhook en integrity-check | niet onafhankelijk getoetst; een derde Sentinel-review van de gewijzigde scripts is **niet** gedaan en is aan te raden vóór het activeren |

## 0. Verwerking van Carlo's antwoorden op V14, V15, V16, V17, V18, V19, V20 en V22 (1.4)

Besluiten en een feitelijke controle, geen onafhankelijk getoetste wijzigingen.

| Punt | Verwerkt in |
|---|---|
| V14: de beperking in `AGENTS.md` van asp-facturen mag worden opgeheven; de loop schrijft een tekstvoorstel (nog niet geschreven), Carlo voert door | 09 V14, VERVOLG, GOEDKEURING overzicht, BOUWPLAN B0 |
| V17: voldaan; `dotnet --list-sdks` geeft 10.0.404 (alleen lezend, door de aanroeper, 2026-12-10) | 09 V17, VERVOLG, GOEDKEURING overzicht, BOUWPLAN |
| V20: de planner stelt AC voor uit NFR-036, NFR-037 en ADR-0001; Carlo keurt ze goed vóór de bouw; nieuwe stap B0c; `task-brief` en `task-planner` aangepast (plugin-kopie gelijk) | 09 V20, BOUWPLAN B0c, VERVOLG, skills |
| V15: pakketlijst met versie door Carlo goedgekeurd vóór de bouw, daarna installatie door de hoofdsessie; V16: Atlas-licht vergelijkt het contract vóór F1-002, Carlo besluit; V18 en V19: akkoord (bij V18 is niet apart vastgelegd of de hoofdsessie als bouwsessie telt; bij twijfel verhuist Carlo) | 09 V15, V16, V18, V19, VERVOLG, GOEDKEURING overzicht, BOUWPLAN |
| V22: worktrees binnen `.claude/worktrees/` (afwijking van ons advies) | 09 V22, 02 §3.2, BOUWPLAN B8, VERVOLG, GOEDKEURING overzicht |
| In 1.4 stonden hier open punten bij V22 (hook weigerde `.claude/`, `integrity-check` hashte de worktrees); die zijn in 1.5 met een smalle uitzondering aangepakt: zie §0z | 09 V22 |

## 0a. Verwerking van Carlo's antwoorden op vraag 8 (aanvulling), 9 (opnieuw), 12a, 12b, 13 en 14 (1.3)

Alles volgens het advies, geen afwijking. Dit zijn besluiten van Carlo, geen onafhankelijk getoetste wijzigingen.

| Antwoord | Verwerkt in |
|---|---|
| 8, aanvulling: de hook doet buiten de loop extra; regelbestand van een afgeronde feature nu met de hand opruimen, werkmiddel later | GOEDKEURING, 02 §3.1 en §3.2, 08 §3b, bijlage H, orchestration-skill (opruimstap), BOUWPLAN |
| 9: de hoofdsessie voert de installatielijst uit na toestemming van Carlo, met `--ignore-scripts` waar dat bestaat; geen agent installeert zelf; NuGet-lockfile en `--locked-mode`; `gitleaks` en dekking door de hoofdsessie in run 1, Sentinel neemt de uitslag over zonder herreview | GOEDKEURING, 02 §2 regel 6 en §5.1, 09 V13, VERVOLG stap 5, bijlage, orchestration-skill en plugin-kopie |
| 12a: hoofdsessie alleen loggen; 12b: instructiebestanden verboden voor Neo en Trace | GOEDKEURING, 02 §3.1 en §3.2 |
| 13: Trace behoudt Bash-schrijfrecht voor de eerste twee runs, later strenger met een afgesloten omgeving | GOEDKEURING, bijlage H |
| 14: `~/.config/devloop/`; `--allow-rapport` aan | GOEDKEURING, BOUWPLAN Stand, VERVOLG stap 1 |

Bovenaan GOEDKEURING staat een overzicht van wat beantwoord is en wat nog openstaat voor Carlo. Niet gedaan: scripts of tests wijzigen, de opruimstap bouwen, de lockfile aan asp-facturen toevoegen, iets activeren.

## 0b. Overzicht van de bevindingen van de controle van 1.1 (verwerkt in 1.2)

Nummers zijn die uit de opdracht (punten 1 tot 8 en kleine punten 9 tot 19).

| # | Bevinding (kort) | Stand | Waar |
|---|---|---|---|
| 1 | getallen en reviewstatus niet overal gelijk; tweede herstelronde ontbreekt in CONTROLE; aantallen regels | verwerkt structureel: de stand staat alleen in BOUWPLAN §Stand; andere documenten verwijzen ernaar (getallen blijven alleen in BOUWPLAN, de TESTUITSLAG-bestanden en HERSTEL-NA-REVIEW); aantallen regels zijn verwijderd | BOUWPLAN, alle documenten, §0a |
| 2 | de hook doet buiten de loop meer dan vraag 8 goedkeurde; opruimstap voor regelbestanden ontbreekt | verwerkt als voorstel en als compacte aanvulling bij vraag 8 (**keuze voor Carlo**); de opruimstap staat in de orchestration-skill (met de hand) en als **ontbrekend werkmiddel** in BOUWPLAN B8; weigertest (o) uitgebreid | 02 §3.1, §3.2; 08 §3b; 09 §4.2 (o); GOEDKEURING vraag 8 |
| 3 | plek van regelbestanden en hookscript verschilt per document | verwerkt: overal `~/.config/devloop/regels/<project>/<feature>.json`; de scripts nemen de plek als parameter, de plek is een instelling bij het activeren; Carlo bevestigt in vraag 14 (**keuze voor Carlo**). Aangepast: orchestration-skill en plugin-kopie, padhook (README, `settings-voorbeeld.json`, `regels.voorbeeld.json` met het Atlas-verdict onder `docs/architecture/verdicts/`), integrity-check README, plugin README, TESTUITSLAG-B7-B8. Niet aangepast: `HERSTEL-NA-REVIEW.md` (historisch; de open ontwerpvraag 1 daarin is hiermee besloten als voorstel) | BOUWPLAN Stand, 02 |
| 4 | verouderde statusregels | verwerkt: 09 V1, V2, V4, V5, V12, V13; GOEDKEURING vraag 5 en 8; VERVOLG stap 1, 4, 5, 7; orchestration-SOURCE; stack-dotnet (.NET 10 bekend); 02 over genegeerde `.devloop` en over de `devloop`-skill door atlas-licht; bijlage F | die bestanden |
| 5 | GOEDKEURING te zwaar en vol jargon | verwerkt: vraag 12 gesplitst in 12a en 12b, de alinea "Eerlijk erbij" naar bijlage H met uitleg van fail-open, hash, compaction en branch protection, rijen voor vraag 12 tot en met 14 in bijlage A, "zeven uitgestelde punten" gecorrigeerd (vier open, U4 tot en met U6 besloten); `--allow-rapport` en de regelplek als vraag 14 (**keuze voor Carlo**) | GOEDKEURING, bijlage A, H |
| 6 | "alleen een script installeert" klopt niet met `worktree-lifecycle` | verwerkt: opnieuw voorgelegd in vraag 9 (**keuze voor Carlo**: de hoofdsessie voert de lijst uit, of een script installeert zelf); F1-001 heeft geen lockfile, dus geen lijst; `dotnet restore` kent geen `--ignore-scripts`; NuGet-lockfile als voorstel | GOEDKEURING vraag 9, 09 V13, orchestration-skill, VERVOLG stap 5 |
| 7 | gate-runner levert alleen build, format en tests | verwerkt: 02 §5.1, orchestration-skill en BOUWPLAN B8 gecorrigeerd; wie secret-scan en dekking in run 1 draait is een **keuze voor Carlo** (vraag 9: de hoofdsessie draait `gitleaks` en de dekking, of "niet gemeten") en Sentinel meldt het zonder herreview | GOEDKEURING vraag 9, 02, skill |
| 8 | V21 uitbreiden | verwerkt: git-config, pre-push-hooks (`rebase-push` slaat ze over), `gitleaks.toml` en WT1 t/m WT3; het onderzoek moet nog gebeuren | 09 V21, VERVOLG §4 |
| 9 | "geen afhankelijkheden" | genuanceerd (taken versus pakketten) | GOEDKEURING besluiten |
| 10 | "het project weigert `dotnet add package`" | gemarkeerd als niet geverifieerd | 09 V15, VERVOLG |
| 11 | P2-19 run 2 en 3 | verwerkt (F1-002, F1-003) | bijlage C |
| 12 | schatting Carlo's tijd | verwerkt: 2 tot 3 dagen zonder B11 | BOUWPLAN §1 |
| 13 | telling werkmiddelen | verwerkt: 13 in het register, 5 gebouwd, `integrity-check` en `padhook` extra | BOUWPLAN Stand, TESTUITSLAG-B7-B8 |
| 14 | externe skills 19 of 21 | 21 (de tabel in 05 §4 heeft 21 rijen) | 05 |
| 15 | voorwaarde (c) in GOEDKEURING en VERVOLG | verwerkt | GOEDKEURING, VERVOLG stap 3 |
| 16 | "Carlo kiest" en "Advies" bij besloten punten; regel met versies; dubbele zin | verwerkt (vraag 2 en 3 zijn besloten; versie-overzicht vervangen door een verwijzing hierheen; dubbele zin in 02 §3.2 hersteld) | 02 |
| 17 | skillkoppen "concept 0.4" | hernoemd naar "concept"; orchestration noemt `--verwacht`, `--archief` en de regelmap; plugin-kopie gelijk | skills |
| 18 | "vraag 34" is een besluitnummer | "besluit 34 van het organisatiemodel" | 02, 08 |
| 19 | (q) meet de hook, niet de detectie; B1-kosten 0,67 of 0,68 | (q) gesplitst in (q1) hook en (q2) detectie; "circa 0,7 dollar" | 09 §4.2, B1-UITKOMST, BOUWPLAN |

**Bewust niet:** de scripts (`*.py`) en de tests in `werkmiddelen-staging/` aanpassen; `HERSTEL-NA-REVIEW.md` herschrijven; de opruimstap bouwen (een werkmiddel bouwen is niet gevraagd); de eigen hooks en git-configuratie van asp-facturen onderzoeken.

## 0c. Eerdere verwerking: herstel van de scripts na de Sentinel-reviews (1.1)

Bron: `werkmiddelen-staging/HERSTEL-NA-REVIEW.md` (eerste en tweede herstelronde; door de aanroeper aangeleverd; ik heb de scripts niet gedraaid en niet gewijzigd). Aantallen: BOUWPLAN §Stand.

| Punt | Stand | Waar |
|---|---|---|
| status B2, B3, B7, B8 | verwerkt | BOUWPLAN §Stand |
| hoofdsessie niet meer geweigerd, alleen gelogd | voorstel, **keuze voor Carlo** | GOEDKEURING vraag 12a |
| instructiebestanden verboden voor Neo en Trace en in de omgevingshash | voorstel, **keuze voor Carlo** | vraag 12b, 02 §3.1 en §3.2 |
| de hook geeft nooit `allow` voor Bash; onherkend is fail-open | verwerkt, eerlijk benoemd | 02 §3.2, bijlage H |
| één actieve feature per hoofdcheckout | verwerkt | 02 §3.2 |
| `integrity-check vergelijk --verwacht <hash>` verplicht; `--archief` verplicht; gate-runner vergelijkt scriptinhoud | verwerkt | 02 §3.1, orchestration-skill |
| Trace: Bash-schrijfrecht | **keuze voor Carlo** met drie opties | vraag 13 |
| tweede herstelronde (P2-A tot en met P3-I) | verwerkt, voor zover het de documenten raakt: zie punt 2 in §0b | 02 §3.2 |

## 0d. Overzicht van de bevindingen van de controle van 0.9 (verwerkt in 1.0)

Stand: **verwerkt** · **keuze voor Carlo** · **bewust niet**. Nummers zijn die uit de opdracht (blokkerend 1 tot 4, belangrijk 5 tot 16, klein).

| # | Bevinding (kort) | Stand | Waar |
|---|---|---|---|
| 1 | "drie taken" en de UI-taak T2 in run 1 tegenover F1-001 zonder UI; voorbeeld in vraag 11 | verwerkt: pilotplan als runs-tabel (run 1 F1-001, run 2 F1-002, run 3 F1-003); cross-stack en skillkeuze alleen in run 3 gemeten; voorbeeld in vraag 11 herschreven | 09 §5, GOEDKEURING vraag 11, bijlage |
| 2 | vraag 9: Sentinel voert geen projectcode uit; bron van `ci` | verwerkt: de uitslag van de gate-runner is de bron van `ci`; "niet zelf uitgevoerd, uitslag gate-runner" telt niet als niet-uitgevoerde controle | 02 (Sentinel Bash), verdict-normalization, sentinel-review-diff, 09 |
| 3 | regels en hookscript in de projectmap | verwerkt: één plek buiten het project, `~/.config/devloop/` (de concepten en READMEs in `werkmiddelen-staging/` verwijzen al naar `~/.config/devloop/`; alleen `HERSTEL-NA-REVIEW.md` noemt de oude plek, als historie) | 02, VERVOLG §1, BOUWPLAN |
| 4 | V15 (testpakketten) onjuist | verwerkt: testpakketten zijn risico-trigger 4 (GOV-38); V15 herschreven | 09 V15, risk-triggers, BOUWPLAN §4 |
| 5 | "niets uitgevoerd/niet getest" terwijl B1 is gedraaid | verwerkt in de kop en in 09, GOEDKEURING, bijlage, VERVOLG, BOUWPLAN, B1-UITKOMST en §2 hieronder | overal |
| 6 | fail-closed tegenover de loop | verwerkt: fail-closed alleen binnen een actieve feature (regelbestand bestaat); buiten de loop alleen `sentinel:sentinel` en `devloop:simplicity-guard` geweigerd; onbekende agents ongemoeid | 02 §3.2, 09 |
| 7 | BOUWPLAN: volgorde, tabellen, afhankelijkheden, stap 7, "acht stappen" | verwerkt: BOUWPLAN herschreven als 0.3 (koppeling met VERVOLG-stappen 1 tot 8, B4 uit de verkeerde tabel gehaald, afhankelijkheid B4 gecorrigeerd) | BOUWPLAN §2 en §3 |
| 8 | BOUWPLAN en 09 tegenover de echte staging-map en de testuitslagen | verwerkt: statuskolom met echte mapnamen (`padhook/`, `integrity-check/`, enzovoort) en aantallen uit de testuitslagen; de oude map- en bestandsnamen (`padcontrole/`, `plugin-devloop/`) zijn weg | BOUWPLAN §3, §8 |
| 9 | deny-vormen voor force-push | verwerkt: zes vormen genoemd (vlag voor, midden en achteraan, `-f`); alle behalve `git push --force *` **niet getest** | VERVOLG §2, BOUWPLAN B4 |
| 10 | rapportnaamschema | verwerkt: P2-30 met atlas-verdict, Trace en de `_feature/`-varianten | 02 §3.1, task-brief |
| 11 | `--isolated` in de skills | verwerkt in de stackskill en de pilotlijst | stack-nextjs, 07 |
| 12 | afleiding van de AC bij F1-001 | verwerkt als V20 (planner leidt AC-1... af uit "Klaar als"; Carlo of Atlas bevestigt) | 09 V20, VERVOLG §4 |
| 13 | pilotdoelen per run | verwerkt in de runs-tabel | 09 §5 |
| 14 | eigen hooks van asp-facturen | verwerkt als risico, V21 en stap B0b; **niet onderzocht** | 09 V21, BOUWPLAN |
| 15 | schattingen, B1 testte vier agents, ongetest in §1, kosten live proeven | verwerkt: één schatting (1 tot 3 dagen agents, 1,5 tot 2 dagen Carlo), B1 "vier agents", ongetest-lijst in §1, kosten als schatting | BOUWPLAN §1 |
| 16 | plek van de worktrees (`.claude/worktrees/` is voor Neo en Trace geweigerd) | verwerkt als V22 en in 02; door Carlo besloten met een uitzondering (1.5, §0z) | 09 V22, 02 |
| klein | stackskill-claim in CONTROLE ("SKILL.md noemt de agents niet") | **onjuist en gecorrigeerd**: de beschrijvingen van stack-dotnet en stack-nextjs noemen Neo, Neo-licht, Neo-diep en Trace | §1 (Klein) |
| klein | hergebruikte nummers (V1 t/m V11 voor antwoorden, T1 t/m T9) | verwerkt: de antwoorden heten nu A1 t/m A11; testtaken T1 t/m T3 bestaan niet meer; T1 t/m T9 in §6 blijven (spanningen) | §1b, §6 |
| klein | versiekoppen en tellingen | verwerkt: 1.0 in negen documenten, BOUWPLAN 0.3; tellingen in §3 | §3 |

**Keuzes voor Carlo die dit oplevert:** de plek `~/.config/devloop/` (bevestigen bij het activeren), P2-5 (deels open), V20 per taak, V21 (lezen van de eigen hooks).
**Bewust niet:** scripts in `werkmiddelen-staging/` aanpassen (Sentinel reviewt ze); de eigen hooks van asp-facturen lezen; beschermde bestanden, `agents/`, pakket 1, `organisatie/` wijzigen.

## 1. Eerdere nacontrole: overzicht per bevinding van de nacontrole van 0.3 (verwerkt in 0.4)

Stand: **verwerkt** · **keuze voor Carlo** (GOEDKEURING-PAKKET-2.md, of de bijlage) · **bewust niet** (met reden). Alles blijft voorstel en niet getest. Nummers: SP = Sentinel 0.4, QL = socrates-licht 0.4 (zodat ze niet met oudere nummers botsen).

### Sentinel (veiligheid)

| # | Bevinding (kort) | Stand | Waar |
|---|---|---|---|
| SP-1 | detectie dekt niet wat de toetsers stuurt (agentdefinities en skills, instructiebestanden, git-configuratie, scripts, niet-ingecheckte wijzigingen); "relevante instellingen" niet exact | verwerkt: omgevingshash met vijf categorieën en exacte lijst van instellingen, schone worktree vóór elke toets (`git status --porcelain --ignored` behalve `.devloop/`), referentie alleen door de hoofdsessie bijgewerkt direct na zijn eigen schrijfactie; "wat dit niet ziet" uitdrukkelijk (terugdraaiende wijziging, `python -c`, buiten de lijst); weigertest (q) herschreven (Neo wijzigt `sentinel-review`, `CLAUDE.local.md`, `core.fsmonitor`: hoofdsessie stopt) | 02 §3.1, orchestration "Controle", 09 §4.2 (q), vraag 5 |
| SP-2 | rapportketen niet mechanisch; `events.jsonl` niet betrouwbaar | verwerkt: rapport één keer lezen, dezelfde bytes hashen, kopvelden letterlijk vergelijken pas als alle parallelle toetsers klaar zijn; trust-on-first-use na hervatten of compaction; simplicity-guard-bevindingen uit `events.jsonl` zijn wijzigbaar | 02 §3.1, orchestration |
| SP-3 | head verschuift bij parallel toetsen | verwerkt (P2-29): head-sha in elke opdracht, Trace eerst als hij commit, HEAD en schone worktree na de toetsers, afwijking is ONVOLLEDIG | 02 §3.1, orchestration |
| SP-4 | task-brief noemt "register en projectskills" | verwerkt: de gesloten pilotlijst in task-brief is de enige bron; orchestration en planner verwijzen ernaar | task-brief, orchestration, task-planner.md |
| SP-5 | optie 2 van de hook blokkeert Atlas buiten de loop | verwerkt: optie 2 alleen voor Sentinel en simplicity-guard; Atlas, Neo en Trace ongemoeid; nadeel van optie 1 (gewist regelbestand zet de controle uit) genoemd. **Keuze voor Carlo** | 02 §3.2, 08 §3b; vraag 8 |
| SP-6 | geen Read-deny op geheimen; geheimen in rapporten | verwerkt als voorstel P2-31 voor alle agents (ook planner en simplicity-guard), geen geheimen in rapport, eindbericht of Feature Brief. Beperking genoemd: geldt het Read-tool, niet `cat` via Bash. **Keuze voor Carlo** | 02 §3.3; vraag 7 |
| SP-7 | TOCTOU van de hook; Impeccable is een gewone map; veldnamen in verdict-normalization; 05 "op aanroep" tegen preloaded planning-and-task-breakdown | verwerkt: TOCTOU onder "Dezelfde gebruiker"; Impeccable gewone map in 05 en 07; `ci` en `niet_uitgevoerde_controles` overal; planning-and-task-breakdown beschreven als voorgeladen in het conceptbestand, voorstel U7 | 02 §3.2, 05, 07, verdict-normalization, bijlage D |
| SP-8 | ontwerpvraag: C5-A verwijdert de regel maar niet de blootstelling (lifecycle-scripts) | verwerkt als **keuze voor Carlo**: `--ignore-scripts` als eigen vakje | vraag 9, 02 §2 regel 6 |
| SP-9 | ontwerpvraag: hash-controle als script | verwerkt als **keuze voor Carlo** (advies: script `integrity-check`); het script bestaat niet | vraag 5, 09 §3 V4 |

### Socrates-licht (herleidbaarheid)

| # | Bevinding (kort) | Stand | Waar |
|---|---|---|---|
| QL-B1 | C4 optie 2 blokkeert Atlas (02 r.93, GOEDKEURING, 08); nadeel optie 1 en simplicity-guard niet genoemd | verwerkt, zie SP-5 | idem |
| QL-1 | rapportnamen botsen binnen één ronde; planronde en herstelronde niet gedefinieerd | verwerkt (P2-30): naam per fase en soort, ronde 1 = eerste bouw, 2 tot 4 = herstelronde 1 tot 3, planrondes p1 en p2; conformity-check noemt nu de naam met rondenummer | 02 §3.1, orchestration, conformity-check, 09 |
| QL-2 | rij "bij de architectuurkeuze" is GOV-15 | verwerkt: rij uit de aangenomen voorbereidingsrijen gehaald; in GOEDKEURING staan de twee aangenomen rijen bij naam in de bijlage | 05 §3, bijlage B |
| QL-3 | GOEDKEURING te zwaar, onuitgelegde codes en jargon | verwerkt: 11 vragen in gewone taal met "Het gaat om", één vakje per beschermd bestand, geen codes in de vraagtekst, detail in een bijlage. Van 174 regels en circa 50 vakjes naar een hoofdpagina van circa 75 regels | GOEDKEURING, bijlage |
| QL-4 | referentie van regelbestandhash verandert legitiem | verwerkt: referentie alleen bijwerken direct na eigen schrijfactie van de hoofdsessie | 02 §3.1 |
| QL-5 | `code-simplification` staat bij AGT-23 in het register | verwerkt: claim gecorrigeerd (de eerdere regel dat het register hem niet toekent was onjuist); simplicity-guard laadt hem niet; als **keuze voor Carlo** (U6) | 05 §4, bijlage D |
| QL-6 | bron "geen agent installeert iets (04 §5)" onjuist | verwerkt: 04 §5 zegt dat niet; dat is mijn voorstel | 02 §2 regel 6 |
| QL-7 | eigen keuzes zonder nummer of vraag (07 r.12-17, orchestration design-drift, 09 bedienzinnen en drempels, modelkeuze) | verwerkt: P2-25 t/m P2-28 en P2-13 (modelkeuze) genummerd en in de bijlage | bijlage C |
| QL-8 | `skills_required`: twee bronnen; planner kent de lijst niet; twee skills ontbreken | verwerkt: één lijst in task-brief met `api-and-interface-design` en `source-driven-development`, planner verwijst ernaar; lijst staat in de bijlage | task-brief, task-planner.md, bijlage E |
| QL-9 | "voorgeladen" voor Sentinel en simplicity-guard; "of de opdracht" onmogelijk | verwerkt: Sentinel krijgt geen `skills_required`; voorladen kan alleen via frontmatter (voor Sentinel zou dat een wijziging van een beschermd bestand zijn); "of de opdracht" uit 09 | 02 §2 regel 7, 05 "Plaatsing", 09 §4.2 |
| QL-10 | uitstel als feit gesteld | verwerkt: "voorstel uit te stellen" in 09 §9 en 02 §3.3, vakjes in bijlage D | 09 §9, bijlage D |

### Klein

| Punt | Stand |
|---|---|
| C1-C4 noemen C5 | verwerkt (02 r.5, 02 §3.2 kop van de hook, 08 §4) |
| vraag 1: wie beoordeelt de weigertests, tweede akkoord, "Alleen de CI-regel" | verwerkt: de aanroeper draait ze, meldt aan Carlo, tweede akkoord; vakje uitgelegd |
| C2: Atlas leest uit het uittreksel tegen `git show <basis>` | verwerkt: beide, consistent met conformity-check |
| permissions per agent | verwerkt als "niet getest" (02 §3.3) |
| precedence bij meerdere open vragen | verwerkt in verdict-normalization (volgorde) |
| sentinel.md r.24 diff en `_feature/` | verwerkt in de diff (02 §5.1) |
| sentinel-review diff: alle velden | verwerkt (`task_id` of `feature`, `type`, `besluit`, `bereik`, `hoogste_ernst`, `ci`, drie lijsten) |
| 6a mist testplan-modus van P2-4 | verwerkt in P2-4 (bijlage C) |
| stack-dotnet en stack-nextjs: AGT-20/21 zonder label | verwerkt in SOURCE.md (P2-12); de beschrijvingen in SKILL.md noemen Neo, Neo-licht, Neo-diep en Trace (een eerdere versie van dit bestand zei ten onrechte dat SKILL.md de agents niet noemt) |
| conformity-check r.16 zonder rondenummer | verwerkt |
| 05 "Alle ACT's" | verwerkt: de zes niet-gedekte ACT's genoemd (21.1, 22.14, 24.2, 27.1, 27.7, 28.1) |
| pause-and-stop ontbreekt | verwerkt: genoemd in orchestration en 09 V4 |
| SOURCE.md r.3 "0.2", r.6 "twee rijen" | verwerkt (0.4, "rijen") |
| S1 tot S9 hergebruikt in §1 en §6 | verwerkt: §6 gebruikt T1 t/m T9, §1 gebruikt SP en QL |

**Bewust niet:** de hash-controle zelf bouwen of de omgeving afsluiten (niet gevraagd; keuze C1); de lijst risico-triggers uitbreiden (04 §3 is goedgekeurd); beschermde bestanden aanpassen (alleen voorstellen); organisatie/ en pakket 1 wijzigen.

## 1b. Verwerking van Carlo's antwoorden (0.5)

| Antwoord (A1 t/m A11 = vragen 1 t/m 11) | Verwerkt in |
|---|---|
| A1, A2: voorstel akkoord voor `sentinel.md`, `sentinel-review`, `trace.md`; doorvoeren pas na padcontrole, proeven en tweede akkoord | GOEDKEURING (vraag 1, 2 en de kop), VERVOLG stap 1 t/m 3, 09 V3 |
| A3: geen wijziging voor Atlas, Neo, Neo-licht, Neo-diep | GOEDKEURING vraag 3 |
| A4: inhoud akkoord, niet doorvoeren | GOEDKEURING vraag 4, VERVOLG §3 |
| A5: B eerst, A vóór de modus zonder Carlo; script `integrity-check` | GOEDKEURING vraag 5, 02 §3.1, 09 V4 en V12, VERVOLG stap 4 en 8 |
| A6: pakket 1 aanpassen, alleen als voorstel | GOEDKEURING vraag 6, VERVOLG §3 (08 §3) |
| A7: merge en push weigeren ja; geheimen ja; **Impeccable: geen regel, risico aanvaard** (afwijkend van mijn advies) | 02 §3.3, 05 §4, 07 §2, 09 V11, de grenzenregel in 09 §5, bijlage; VERVOLG §2 met de regels. De lijst skills voor taakbrieven blijft zonder Impeccable |
| A8: hook in gebruikersinstellingen; alleen Sentinel en simplicity-guard zonder regelbestand | 02 §3.2, GOEDKEURING vraag 8 |
| A9: Sentinel geen projectcode, script installeert met `--ignore-scripts` | 02 §2 regel 6, 09 V13, GOEDKEURING vraag 9 |
| A10, A11: akkoord; U-punten blijven uitstel of open, per punt benoemd | bijlage C en D |
| Invulplek niet beantwoord | gemarkeerd als open in GOEDKEURING en VERVOLG §4 |

Spanning die ik zichtbaar maak: Impeccable reageert zelf op frontendwerk en start volgens 01 §4 een gedownloade binary; zonder weigerregel kan dat in de pilot gebeuren. Dat is Carlo's besluit; ik heb de bijwerkingen als te noteren punt in 09 gezet.

## 1c. Verwerking van het deel van de invulplek (0.6)

| Antwoord | Verwerkt in |
|---|---|
| één repo | 07 (kop en regel 7), 09 V6, GOEDKEURING, bijlage P2-5 |
| design system aanwezig en goedgekeurd (in 0.6; sinds 0.8 geldt dat voor F1-003, niet voor run 1) | 09 V7, GOEDKEURING |
| branch protection aan en eigen agent-gebruiker zonder merge-rechten | 09 V8 ("vervuld volgens Carlo, niet door ons geverifieerd"), GOEDKEURING, VERVOLG §4 |
| bronnen van de stackskills mogen gelezen worden | GOEDKEURING, 09 V6, VERVOLG §4; **bewust niet gedaan**: de bronnen zijn niet gelezen en de skeletten niet afgemaakt tot een aparte opdracht |
| open: projectnaam, .NET-versie, Next.js-versie, dotnet-plugins, Ready-feature | als open gemarkeerd |

## 1d. Verwerking van de beslissingen over de bronbeoordeling (0.7)

| Besluit | Verwerkt in |
|---|---|
| project asp-facturen, .NET 10 (branch), Next.js-versie open, geen dotnet-plugins, Ready-feature open | GOEDKEURING (invulplek), bijlage P2-5, 07 kop en §3, 09 V6 en §5, VERVOLG §4 |
| Next.js-optimalisatieskills en dotnet-test-skills niet in de pilot; verder lezen niet nodig | GOEDKEURING (besluiten), 07 §3 |
| `agentRules: false` als voorstel | 07 §3, VERVOLG §3 |
| .NET-regels als voorstel aan Atlas | 07 §3, VERVOLG §3 |
| UI-gates met `--isolated`, `--autoConnect` verboden | 07 (UI-gates, §3), 09 weigertest (r), VERVOLG §3 |
| `docs/archive/` niet lezen; eerlijke melding over de per ongeluk opgesomde mapnamen | GOEDKEURING, 09 §5, 07 §3 |

Niet gedaan (bewust): in asp-facturen of andere projecten is niets gewijzigd; `stack-dotnet` en `stack-nextjs` zijn in deze stap niet aangepast (.NET 10 invullen is een aparte opdracht); de weigertest (r) en de browserregel zijn niet getest.

## 1e. Correctie en eerste pilottaak (0.8)

| Punt | Verwerkt in |
|---|---|
| **Correctie:** 0.6 en 0.7 noemden `task/110-solution-skelet` (.NET 10) als skelet; dat is een oud WEB-110-skelet, niet dat van de backlog. Het skelet wordt nieuw gebouwd op `slice_1` volgens het plan; .NET-versie blijft 10 uit plan en ADR's | GOEDKEURING, 07 kop, 09 V6, VERVOLG §4, BRONNEN-STACKSKILLS.md §6b |
| Eerste pilottaak F1-001, daarna F1-002 en F1-003; run 1 zonder UI | GOEDKEURING, bijlage P2-19, 07 §2, 09 §5 (met melding dat dit afwijkt van "run 1 bevat een UI-taak"), V7 |
| Voorwaarden V14 t/m V19 (alleen door Carlo te regelen of te controleren) | 09 §10.2, VERVOLG §4 |
| Gevolg voor metingen: in run 1 niet meetbaar of een Next.js-taak geen .NET-skills laadt (§6.3); cross-stackflow niet beproefd | 09 §5 |

De feiten over asp-facturen komen uit een verkenning door de aanroeper; ik heb ze niet zelf gecontroleerd en in dat project niets gewijzigd.

## 1f. Uitkomst van de hookproef B1 (0.9)

B1 is de enige stap die echt is **uitgevoerd** (proef door de aanroeper, 2026-12-10, Claude Code 2.1.341, circa 0,7 dollar); de uitkomst heb ik niet zelf herhaald.

| Punt uit B1-UITKOMST.md | Verwerkt in |
|---|---|
| `agent_id` en `agent_type`; de hoofdsessie herkenbaar aan het ontbreken van beide; fail-closed bij `agent_id` zonder bekende `agent_type` | 02 §3.2, BOUWPLAN B2, 09 §4 |
| volledige pluginnaam (`sentinel:sentinel`) in de regels | 02 §3.2, BOUWPLAN B2 |
| worktree uit het absolute `file_path`, niet uit `cwd` | 02 §3.2, BOUWPLAN B2 |
| `tool_name` is `Agent`; de padhook beoordeelt hem niet; matcher met vijf namen geldig | 02 §3.2, BOUWPLAN B2 |
| deny-regel `git push --force *`: `--force-with-lease` niet geraakt, vlag achteraan wel een gat; extra vormen | VERVOLG §2, BOUWPLAN B4, 09 |
| herladen niet vastgesteld: nieuwe sessie na wijziging | 02 §3.2, VERVOLG §2 |
| niet getest (Edit, MultiEdit, NotebookEdit, exit 2 in subagent, EnterWorktree, deny-regel per agent) | als niet getest gemarkeerd in 02, 09, BOUWPLAN §6 |

De bouwplanstappen B1 tot en met B4 en de minimale route in BOUWPLAN.md zijn bijgesteld; B1 staat als uitgevoerd.

## 2. Wat nog niet getest is

De volledige lijst staat in [BOUWPLAN.md §Stand](BOUWPLAN.md#stand) (rijen "Nog niet getest" en "Niet gedekt door de scripts") en in bijlage F. Hier alleen wat bij de controle hoort:

- **Wat in Claude Code is uitgevoerd staat in BOUWPLAN §Stand (rij "Uitgevoerd in Claude Code").** De omgevingshash, schone worktree, head-sha en letterlijke rapportvergelijking zijn alleen met nagemaakte invoer getest: detectie, geen slot, en ze zien een wijziging binnen één stap die zichzelf terugdraait niet.
- Aangenomen, niet bevestigd: welke rijen van `vragen-en-akkoordrondes` de voorbereiding van een slice zijn; dat Sentinel een design-drift-rapport over basis..head maakt.
- Niet gelezen: de externe bronnen en de 21 externe skills (alleen op naam en gebruik); de eigen hooks, de git-configuratie en `gitleaks.toml` van asp-facturen (V21).
- **Geen onafhankelijke review van 1.2 tot en met 1.4 en van de verwerking in 1.6 zelf.** De scripts van 1.8 zijn gereviewd in B2c (§0u). De regels in VERVOLG §2 zijn niet gecontroleerd tegen de syntaxis van Claude Code buiten wat B1 liet zien.

## 3. Mechanische controles (versie 1.17)

Uitgevoerd aan het eind van deze verwerking (script en grep, 2026-12-10); aantallen regels worden niet meer bijgehouden.

| Controle | Resultaat |
|---|---|
| Relatieve links in alle `.md` in `docs/dev-loop/` (met `skills-staging/` en `agents-staging/`) | 0 gebroken (1.17; aantal in het eindbericht) |
| Versiekop 1.17: 02, 05, 07, 08, 09, GOEDKEURING, bijlage, VERVOLG, dit bestand; BOUWPLAN 2.0 (kop r.1) | 9 van 9; BOUWPLAN 2.0 |
| Vraagnummers: GOEDKEURING heeft vraag 1 t/m 11, 12a, 12b, 13 en 14 | ja |
| P2-nummers: elke P2-n in alle documenten, skills en agents staat gedefinieerd in de bijlage (P2-1 t/m P2-31) | ja |
| V-nummers: 09 definieert V1 t/m V22; geen verwijzing naar een V boven 22 | ja |
| 14 skills en 2 agents in staging gelijk aan de kopieën in `werkmiddelen-staging/devloop-plugin/` | gelijk; alleen `SOURCE.md` ontbreekt in de plugin (bedoeld) |
| Testaantallen buiten BOUWPLAN en de TESTUITSLAG-bestanden | geen meer in de pakket-2-documenten (grep op de oude aantallen) |
| Wijzigingen buiten pakket 2 | geen: niet aangeraakt zijn (behalve de bedoelde V22-wijziging van `padhook/hook.py`, `integrity-check/integrity-check.py` en hun tests, alleen in `werkmiddelen-staging/`) de overige scripts en tests, `agents/`, pakket 1, `organisatie/`, asp-facturen, `~/.claude`; `git status` toont dezelfde wijzigingen in de rootmap `organisatie/` en de ongevolgde `docs/` als bij de start |

## 4. Herleidbaarheid (bijgewerkt voor de nieuwe nummering)

| Doorvoerlijst | Gedekt in |
|---|---|
| sentinel.md (Write r.6, r.3, r.24, r.41; PRP-223, PRP-224) en sentinel-review (r.9, r.137-138, rapportvelden) | 02 §5.1; vraag 1 |
| trace.md r.22 | 02 §5.4; vraag 2 |
| atlas.md (r.102 alleen bij kleinste wijziging), neo.md r.55, neo-licht.md r.43-44, neo-diep.md r.40-41 | 02 §5.2, §5.3; vraag 3 (per bestand); keuze C2 is vraag 6 |
| organisatie/ (model 1.0) | niet aangeraakt; 08 §3 |
| Pakket 1: WV-rijen en aanvullingen van pakket 2 | niet doorgevoerd; 08 §3 |
| Skills van Socrates en Atlas (7), skill-router | 05 §3; vraag 4 |
| 17 nieuwe skills (14 nu, 3 later); nieuwe agents | 05 §2; `skills-staging/`, `agents-staging/` |
| Werkmiddelen (13, plus voorstel `integrity-check`) | concepten in `werkmiddelen-staging/` (B2, B7, B8, B9); BOUWPLAN §3; 09 §3 (V4) |

Vraagnummers in de oude GOEDKEURING (0.3) en de nieuwe: oude vraag 1 is nu 1, oude vraag 2 is nu 2 en 3, oude vraag 3 is nu 4, oude vraag 4 is nu 10, oude vragen 5 tot 7 en de eigen-keuzes-tabel staan nu in vraag 11 en de bijlage; C1 tot C5 zijn nu vraag 5 tot 9.

## 5. Eerdere verwerkingen (samenvatting)

0.1 naar 0.2: A1 t/m A18, B, C en D van de eerste controle (featureniveau en commit-trailer, `state.json`, padcontrole en weigertests, task-planner zonder Write, Atlas-verdict, risico-triggers gelijk aan 04 §3, modelgrens, verdict-normalization, pakket-1-beloftes, eigen keuzes genummerd). 0.2 naar 0.3: de claim "buiten bereik van agents" onjuist verklaard en gecorrigeerd (detectie, geen slot), basis (merge-base) gedefinieerd, de pilotlijst van skills, rij voor OPMERKINGEN met P0 of P1, de keuzes C4 en C5 en de eerlijke koppen over wat getoetst is.

## 6. Tegenspraken en spanningen

**Gevonden bij de eindcontrole en opgelost**

| Wat | Oplossing |
|---|---|
| 02 r.30 haalde "installeert iets" uit 04 §5; dat staat er niet | gecorrigeerd (QL-6) |
| 05 en CONTROLE zeiden dat het register `code-simplification` niet aan AGT-23 toekent; register.yaml r.185 doet dat wel | gecorrigeerd (QL-5) |
| task-brief en orchestration hadden elk een eigen lijst skills | één lijst (QL-8) |
| twee rapporten konden in één ronde dezelfde naam krijgen | naamgeving (QL-1) |

**Blijvend en zichtbaar gemaakt**

| # | Wat | Behandeling |
|---|---|---|
| T1 | Besluit 11 (agents schrijven zelf hun rapport) tegenover simplicity-guard en task-planner zonder Write | bijlage C (P2-1, P2-6) |
| T2 | 04 §4 zet `state.json` in de takenmap; de hoofdsessie schrijft in de hoofdcheckout | bijlage C (P2-2) |
| T3 | Atlas read-only (04 §5) tegenover zijn tools | vraag 6 |
| T4 | De padcontrole bestaat niet; FND-236 blokkeert de pilot | V1, vraag 1 |
| T5 | Een agent met Bash kan controles omzeilen | detectie door de hoofdsessie; vraag 5 |
| T6 | De hook verandert het gedrag van beschermde agents buiten de loop | vraag 8 |
| T7 | `vragen-en-akkoordrondes` verandert het gedrag van twee beschermde agents | vraag 4 |
| T8 | Sentinel en credentials; installeren (met lifecycle-scripts) | vraag 9 |
| T9 | Wat "twee instanties" is | bijlage D (U4) |

## 7. Mijn oordeel over de eigen kwaliteit

Sterk: de beveiliging is eerlijk beschreven (detectie, geen slot, met bekende blinde vlekken); GOEDKEURING is nu kort, in gewone taal en per beschermd bestand beslisbaar; spanningen staan zichtbaar. Zwak: vrijwel alles is ongetest buiten B1 en de offline tests van anderen; de hoofdsessie krijgt veel controle-taken op een eenvoudig model, wat ik alleen met een script (vraag 5) zou durven vertrouwen; de nieuwe GOEDKEURING is niet onafhankelijk gelezen; elf vragen is nog steeds veel, en vraag 11 vraagt Carlo om mijn advies breed te vertrouwen.

## 8. Aanvulling 2026-12-10: stackskills en bronnen
Alleen door mijzelf nagelopen, niet onafhankelijk getoetst. Bronnen alleen gelezen (ondiepe kloon in de scratchpad, WebFetch, lokale bestanden); niets geïnstalleerd of uitgevoerd. `stack-dotnet` en `stack-nextjs` zijn herschreven als concept met plaatshouders voor de versie; SOURCE.md bijgewerkt; 05 §2 en 07 §3 aangepast. Beoordeling, risico's en kandidaten voor het pilotproject: [BRONNEN-STACKSKILLS.md](BRONNEN-STACKSKILLS.md). Niet getoetst: de skills tegen een echt project; de bronnen zijn niet volledig gelezen (zie BRONNEN §7).
