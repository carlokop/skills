# PRC-37 – Parallelle taakstroom per feature
Status: **Vervallen vóór de doorvoer (CHG-219, akkoord 2026-12-21, B-210): vervangen door [PRC-39](PRC-39-slice-build.md).** Was Goedgekeurd (2026-12-17, Carlo; voorstel CHG-214, geldt vanaf de doorvoer) · Versie: 0.10

**Let op:** deze beschrijving toont de indeling van vóór CHG-215; CHG-215 v0.9 (goedgekeurd 2026-12-17) verplaatst bij de doorvoer het klaarzetten naar PRC-30 en limiet en hervatten naar PRC-25 (zie [voorstel-chg-215.md](../voorstel-chg-215.md) §9.0).

**Legenda:** PRC proces · ACT activiteit · XP beslispunt in dit proces (eigen reeks, botst niet met X van PRC-30..36) · GOV akkoordmoment van Carlo (ROL-01) · ROL rol · AGT agent · ASM aanname · OPEN open vraag · VR vraag in Jira op het epic · AGT-08 hoofdsessie · AGT-32 backlog-manager · AGT-33 poll-subagent: vervalt in Loop 2 (vraag 51: ja) · AGT-22 taakplanner · AGT-30 Neo (AGT-20 Neo-licht, AGT-21 Neo-diep) · AGT-31 Trace · AGT-03 Atlas · N = instelling bouwers, M = instelling testers (ASM-238) · taakworktree = `.worktrees/<epic>-<taak>` · integratieworktree = losgekoppelde worktree `.worktrees/<epic>-integratie` · featureworktree = tijdelijke `.worktrees/<epic>-feature` (alleen ACT-34.10 tot einde ACT-34.3) · poortblok = vaste reeks poorten per worktree · limiet-poort = werkmiddel dat de start van agents toestaat of weigert bij de tokenlimiet (ASM-250). Vraag n = vraag n in [voorstel-chg-214.md](../voorstel-chg-214.md) §7. Bron: voorstel v0.10 (met de antwoorden van Carlo van 2026-12-16, ook op vragen 52 en 53); toetsen Atlas en controles socrates-licht tot en met v0.9; wens limiet-poort van Carlo (2026-12-16). Visueel: [eindontwerp-voorstel-chg-214.html](../eindontwerp-voorstel-chg-214.html) (loopt achter). Geldt pas na akkoord.

## Doel en uitkomst
Onafhankelijke taken van één feature tegelijk gebouwd, getest, gereviewd en gemerged, met hoogstens N bouwers en M testers over alle features, zonder tegen de tokenlimiet aan te lopen en zonder dataverlies. Alleen de taak die op Carlo wacht en de taken die daarop wachten staan stil, behalve bij een storing die de hele loop raakt. Uitkomst: alle taken gemerged en de featurebranch groen; of stilstand met vragenoverzicht en melding (PRC-38); of pauze tot de reset van de limiet.

## Trigger, start- en eindconditie
Start: feature op In Progress met featurebranch (ACT-30.7); hervatten via ACT-30.5, dat begint met ACT-37.16 (in een nieuwe sessie na ACT-25.1; in dezelfde sessie na `autoContinueAtUsageLimit` of de geplande taak van ACT-37.14; compactie is geen hervatten); een nieuwe hersteltaak (ACT-33.7, ACT-34.4) of antwoordtaak (ACT-38.4); een vrijgegeven taak (ACT-38.5). ACT-37.3 start opnieuw na elke gebeurtenis die een bouwplek, taak of poortblok vrijmaakt: ACT-37.5, 37.6, 37.7, 37.12, 33.13, 37.10, einde ACT-34.3, ACT-34.9, het einde van een agent. ACT-37.13 start opnieuw na ACT-37.5, het einde van ACT-32.4, XP11 "nee" en een gestopte Trace.
Eind per taak: gemerged met groene integratiegates; geparkeerd; wachtend buiten de baan; of gestopt. Eind van het proces (XP17): einde slice, stilstand, of pauze (ACT-37.14).

## Eigenaar, rollen en systemen
Eigenaar ROL-01, beheer ROL-02 (ook van het werkmiddel limiet-poort). Rollen: ROL-02 (AGT-08), ROL-04 (AGT-03), ROL-20 (AGT-22), ROL-27 (AGT-30, 20, 21), ROL-28 (AGT-31), ROL-29 (AGT-34, via PRC-33), ROL-30 (AGT-32), ROL-01 (GOV-48; GOV-37 alleen bij een storing die de hele loop raakt; de rest via PRC-38). Systemen: Jira, git (hoofdworktree op de basisbranch, alleen voor AGT-08 en `.devloop/`; taak-, integratie- en featureworktrees), GitHub, de statusLine van de loop-sessie (`~/.config/devloop/limiet.json`).

## Input en output
Input: taken van het epic met Jira-koppelingen, plan-uittreksel, verwachte bestanden; stand van de limiet. Output: per taak commits, taak-PR, reviewuitkomst, merge; integratie-uitslag per merge; labels (ASM-244); VR's en geparkeerde taken voor PRC-38.

## Relatie met andere processen
Gestart door PRC-30. Voert per taak activiteiten van PRC-31, PRC-32 en PRC-33 (deelproces) uit; frontendtaken via PRC-36. Vragen via PRC-27. Integratieherstel via ACT-34.4. Geparkeerde taken naar PRC-38. Eind: PRC-34 en PRC-38. Pauze en hervatten via PRC-25 (ACT-25.7, ACT-25.1). Een tweede feature (PRC-35) draait in dezelfde loop-sessie en deelt N en M. ADR-008 besluit 4.3 blijft: taak-merge alleen als de featurebranch nergens uitgecheckt staat.

## Werkregels
1. **Eén schrijver (ASM-242)** voor Jira, git-refs, het worktree-register en het poortblokregister. Alleen AGT-08 start AGT-32, altijd op de voorgrond, nooit twee tegelijk. Alleen die ene AGT-32 draait `taak-merge` en `worktree-lifecycle`, behalve `worktree-lifecycle installeer` (wijzigt geen refs of registers; AGT-08, op de achtergrond, vraag 50). Labels met losse acties als de Jira-koppeling dat kan, anders lezen en schrijven in één opdracht. Elke schrijfreeks is idempotent en loopt in een vaste volgorde. AGT-08 deelt VR- en BES-nummers uit; na een herstart herstelt ACT-25.1 de teller uit Jira en `.devloop/besluiten.md` (hoogste nummer + 1).
2. **Eén loop-sessie per Jira-project (ASM-243, uitgangspunt).**
3. **Tellers uit Jira.** Bouwplekken in gebruik = taken (en epics, ACT-34.2) met `in-bouw`; testplekken in gebruik = taken en epics met `in-test` (ook ACT-34.3 en ACT-36.6). ACT-37.3 en ACT-37.13 lezen ze na elke gebeurtenis opnieuw.
4. **Achtergrond.** Bouwers, Traces, de gate-runner (ACT-31.6, ACT-37.11, ACT-37.15), de installatie (`worktree-lifecycle installeer`, ASM-248, vraag 50) en de review-poll (door AGT-08, vraag 51) draaien op de achtergrond; AGT-08 plant intussen verder. Achtergrondagents krijgen de Jira-key in hun beschrijving; gate-runner, installatie en review-poll schrijven een lopend-merkteken per Jira-key met pid en hartslag, de review-poll met zijn verzoek-id (ASM-252), zodat ACT-30.5 regel 1 na een hervatting geen tweede poll start. Een merkteken telt pas als dood als het pid weg is of de hartslag langer dan een grens boven 1800 s uitblijft. De gate-runner schrijft niets in Jira; zijn uitslag gaat via AGT-32. Eigen logmap per run: `.devloop/<epic>/<taak>/gates-r<n>/` en `.devloop/<epic>/_integratie/<sha>/`.
5. **Mappen en commando's.** `.devloop/` alleen in de hoofdworktree. De hoofdworktree staat op de basisbranch, nooit op een featurebranch; ACT-25.1 en ACT-30.5 controleren dat (anders melden zoals bij ASM-230). AGT-08 doet geen `cd` en geen `git -C`: hij gebruikt werkmiddelen (schone-werkmapcontrole in de gate-runner, alleen-lezen opdracht van worktree-lifecycle voor ACT-35.8, `git merge-base` vanuit de hoofdworktree). Subagents gebruiken `cd <absoluut pad> && ...`.
6. **Volgorde in alle rijen** (bouw, test, review): (1) `herstel-voorrang`, (2) meeste wachtende opvolgers, (3) bij de bouw de Jira-volgorde, bij test en review het moment van binnenkomst (ASM-241, vraag 23). Alleen vrije taken worden gerangschikt; een taak die niet vrij is, houdt geen plek vast.
7. **Labels: wie zet, wie haalt weg** (ASM-244): zie de tabel in voorstel §4.1.
8. **Limiet-poort (ASM-250..253), één regel voor elke agentstart.** Elke start van een agent (bouwer, Trace, taakplanner bij ACT-31.3 en ACT-38.3, herplannen bij ACT-31.10, Atlas bij ACT-37.2 en ACT-32.5, Socrates of Atlas in PRC-27) gaat door de hook op `Agent|SendMessage|Workflow`. De hook herkent AGT-32 aan `devloop:backlog-manager` plus de marker `[devloop:schrijver]` in de beschrijving. AGT-08 herkent het soort weigering aan de code in de reden. `LIMIET-HARD` → ACT-37.14. `LIMIET-ZACHT` → de stap wacht op het einde van een niet-uitgezonderde agent en gaat daarna terug via ACT-37.3 (bouw), ACT-37.13 (test) of de wachtende stap; dat is geen stilstand, want er loopt een agent. `SESSIELOCK` → melden en stoppen (werkregel 11). Geen code (hook-fout of time-out) → als zacht, één nieuwe poging na een minuut, de tweede keer melden en stilstand. ACT-37.3 en ACT-37.13 vragen de stand vooraf op (alleen lezen) om onnodige weigeringen te vermijden. AGT-08 omzeilt een weigering nooit. Uitgezonderd en niet geteld voor "één agent tegelijk": AGT-32 (voorgrond, hoogstens 1; in hard alleen voor het afmaken van schrijfreeksen en het vastleggen van de pauze). De review-poll is geen agent (vraag 51). In hard plaatst ACT-37.9 geen nieuw reviewverzoek.
9. **Berichten, geen vraagdialoog.** GOV-48, het vragenoverzicht en meldingen zijn berichten in de sessie; ze blokkeren de sessie niet. Carlo antwoordt wanneer hij er is.
10. **Onafgemaakt werk.** Vindt ACT-37.4 of ACT-32.1 een vuile werkmap van deze taak, dan krijgt de agent in de opdracht: "de werkmap bevat onafgemaakt werk van deze taak; begin met `git status` en `git diff HEAD`".
11. **Sessielock (§2a punt 2).** Zolang deze sessie de lock niet heeft, weigert de hook elke agentstart met `SESSIELOCK`. ACT-25.1 neemt de lock met `limiet-poort sessie` (pid van het claude-proces); die opdracht zet daarna de teller van agents op nul. Leeft er al een loop-sessie voor dit project, dan krijgt deze sessie de lock niet, weigert de poort alles met `SESSIELOCK` en volgt een melding.
12. **Geen tweede bouwer.** ACT-37.3 en ACT-37.4 starten nooit een bouwer in een worktree waar volgens `stand` een agent of proces (gates, installatie, review-poll) van die Jira-key loopt.

## Onderbreking en dataverlies
Gaat niet verloren: opgeslagen en gecommitte bestanden, gepushte branches, de stand in Jira. Kan verloren gaan: de redenering van een lopende agent (de bouwer commit per TDD-stap, dus hoogstens één stap), en een half afgemaakte reeks acties. Afgevangen:
- label `review-bezig` zonder verzoek (label eerst, dan het GitHub-commentaar): loopt af na 180 min (ACT-33.18);
- taak-merge met verzette lokale ref maar mislukte push: XP15 "push mislukt" pusht opnieuw zonder nieuwe merge;
- Jira-schrijfopdracht van AGT-32 half af: de reeks is idempotent (lezen, vergelijken, verschil schrijven, marker) en wordt bij de hervatting afgemaakt;
- Trace onderbroken: niet-gecommitte tests blijven in de werkmap; de volgende Trace krijgt werkregel 10;
- een agent die tijdens de pauze klaar is: ACT-37.16 verwerkt eerst zijn wachtende melding en uitkomst, en trekt pas daarna de labels gelijk;
- `in-bouw` of `in-test` zonder lopende agent: ACT-37.16 haalt ze weg, alleen als er volgens `stand` geen agent of proces van die Jira-key loopt én geen onverwerkte uitkomst is; `in-eindcontrole` alleen als er daarnaast geen open GOV-49 is (uit Jira, ASM-244) en geen `review-bezig` op het epic of de feature-PR staat (een cloudreview staat niet in `stand`), zodat een epic dat op GOV-49 of een review wacht niet opnieuw door PRC-34 gaat; bij een onbekende key, een onleesbare `stand` of twijfel wist hij niets en meldt hij het; taken die nog In Progress staan krijgen `herstel-voorrang`; de onderbroken bouwronde telt niet als ronde;
- een agent die stopt zonder SubagentStop: telt als dood pas na de instelbare grens zonder activiteit en als hij niet meer in `background_tasks` staat (ASM-252); ACT-37.8 draait ACT-37.16 opnieuw vóór het stilstand vaststelt; is zo'n agent het laatste lopende item, dan plant ACT-37.16 één eenmalige controletaak (CronCreate) op "laatste activiteit + grens", en geen nieuwe zolang er een gepland staat, zodat er geen stille stilstand ontstaat;
- dubbel hervatten (`autoContinueAtUsageLimit` en de geplande taak): de tweede hervatting ziet de lopende agents en processen van de eerste en laat hun labels staan; de geplande taak doet niets als `gepauzeerd` al weg is. Zo komt er geen tweede bouwer in dezelfde worktree (werkregel 12).

## Activiteiten
Rijen uit PRC-31..36 staan erbij omdat ze in de baan lopen; ze veranderen alleen zoals in voorstel §4.2.

| ID | Activiteit | Rol of agent | Input | Resultaat | Vervolg |
| --- | --- | --- | --- | --- | --- |
| ACT-37.16 | Labels na een onderbreking gelijktrekken | AGT-08 (`limiet-poort stand`); AGT-32 | wachtende meldingen en uitkomsten; Jira-labels `in-bouw`, `in-test`, `in-eindcontrole`, `gepauzeerd` op taken en epics; lopende agents en processen per Jira-key; lokale en gepushte featurebranch | (1) uitkomsten verwerkt; (2) `in-bouw` en `in-test` weg alleen bij een key zonder lopende agent of proces en zonder onverwerkte uitkomst; `herstel-voorrang` op die taken als ze In Progress staan (onderbroken ronde telt niet); `in-eindcontrole` alleen weg bij een epic zonder lopende agent of proces van die Jira-key, zonder onverwerkte uitkomst, zonder open GOV-49 (uit Jira, ASM-244) en zonder `review-bezig` op het epic of de feature-PR; (3) bij onbekende key, onleesbare `stand` of twijfel: niets gewist, melding; (4) `gepauzeerd` weg als de poort niet hard is; (5) lokale featurebranch voor op origin: `git push -u origin <featurebranch>`; (6) is een agent zonder SubagentStop het laatste lopende item: één eenmalige controletaak op "laatste activiteit + grens", geen nieuwe zolang er een gepland staat | ACT-30.5 (regels 1-4 elk, dan 6; 5 en 7 als ze passen) |
| ACT-37.15 | Basis van de featurebranch toetsen | AGT-32 (worktree-lifecycle: integratieworktree maken, bestand met overschrijvingen); AGT-08 (`worktree-lifecycle installeer` en gate-runner, achtergrond) | featurebranch na ACT-30.7 | uitslag op de schone featurebranch, in Jira op het epic (vraag 39) | XP0 |
| ACT-37.1 | Taakgraaf bepalen | AGT-08; AGT-32 (koppelingen en labels) | taken van het epic (epic uit de Jira-parent), koppelingen, plan-uittreksel, verwachte bestanden; oordeel van Atlas | voorgangers; Jira-koppeling voor een extra afhankelijkheid of volgorde; `wacht-op-voorganger` gezet of weggehaald (ook als het nieuwe plan geen voorganger meer heeft) | XP1 |
| ACT-37.2 | Overlap tussen taken beoordelen | AGT-03 | twijfel of kring; plansecties | onafhankelijk, extra afhankelijkheid, volgorde, of planwijziging | XP2 |
| ACT-37.3 | Plek en volgende taak kiezen | AGT-08 | Jira (`in-bouw`, wachtlabels), N, vrije poortblokken, stand van de limiet-poort | de eerste vrije taak volgens werkregel 6, of geen | XP3 |
| ACT-37.4 | Taakworktree en taakbranch maken | AGT-32 (worktree-lifecycle); AGT-08 (`worktree-lifecycle installeer`, achtergrond) | gekozen taak; featurebranch | `.worktrees/<epic>-<taak>` (`al_aanwezig` alleen als de geregistreerde worktree op de verwachte branch staat); database uit de Jira-key; laagste vrije poortblok uit `.devloop/poortblokken.json`, met een controle of de poorten vrij zijn; bestand met overschrijvingen (poorten, database-URL) (ASM-254); daarna installatie per lockfile door AGT-08 (ASM-248); naam en startpunt-sha in Jira; `in-bouw`. Herstel: bestaande worktree en branch (ASM-223); vuile werkmap: werkregel 10; nooit als een agent of proces van die key loopt (werkregel 12) | XP19 (na de uitslag van de installatie) |
| ACT-31.3 | Taakbrief schrijven (PRC-31) | AGT-22 | Jira-taak, commentaar, plan; bevinding of besluit | `task-brief-r<n>.md` | XP5 |
| ACT-31.11 | Goedgekeurde pakketten installeren (PRC-31) | AGT-08 (`worktree-lifecycle installeer`, achtergrond, geen `cd`) | lijst `pakketten` | precies die pakketten, `--ignore-scripts`, lockfile | XP5 |
| ACT-31.5 | Bouwen met TDD en committen (PRC-31) | AGT-30/20/21 | taakbrief of besluit; absoluut pad | commit per TDD-stap, niet gepusht | XP7 |
| ACT-33.12 | Mergeconflict oplossen (PRC-33, in de baan) | bouwer van de taak | conflict, taakworktree | `git merge` van de featurebranch in de taakworktree (nooit update-ref), opgelost, commit; daarna installeert AGT-08 opnieuw per lockfile (`worktree-lifecycle installeer`) | ACT-31.6 |
| ACT-31.10 | Herplannen met andere variant (PRC-31) | AGT-08 | stop, crash of time-out | Neo-licht → Neo → Neo-diep | XP8 |
| ACT-31.6 | Gate-runner draaien (PRC-31) | AGT-08 (gate-runner, achtergrond) | taakworktree; optie "eis schone werkmap"; allowlistnaam uit het pad (bovenliggende map `.worktrees`: de map daarboven, anders de mapnaam); `--basis` = `git merge-base <taakbranch> <featurebranch>` vanuit de hoofdworktree | groen, rood, vuile werkmap, storing, exit 2 of secret-scan-vondst | XP9 |
| ACT-31.7 | Status Tests zetten (PRC-31) | AGT-32 | eindbericht, gates | Tests | ACT-37.5 |
| ACT-37.5 | Bouwplek vrijgeven | AGT-08; AGT-32 | status Tests | `in-bouw` weg; taakworktree blijft | XP10 |
| ACT-37.13 | Volgende test kiezen | AGT-08 | taken in Tests zonder `in-test`; `in-test` in het project; M; stand limiet-poort | de eerste vrije taak volgens werkregel 6, of geen | XP6 |
| ACT-32.1 | Taak in Tests ophalen (PRC-32, in de baan) | AGT-32 | gekozen taak | `in-test`; taakworktree gecontroleerd (branch); vuil: werkregel 10; absoluut pad aan Trace | ACT-32.2 |
| ACT-32.2 | Tests schrijven, draaien en committen (PRC-32) | AGT-31 | taakbrief, taakworktree | testcommits; PASS, FAIL, SKIP of NIET GETEST | XP11 |
| ACT-37.6 | Taak voor herstel met voorrang zetten | AGT-32 | rode test, code terug, mergeconflict, niet akkoord bij GOV-48, vrijgave met bouwstap | In Progress, `herstel-voorrang`, `review-geslaagd` weg, commentaar met reden, ronde en startstap | ACT-37.3 |
| ACT-32.7 | In Review zetten (PRC-32) | AGT-32 | geslaagde tests | In Review | ACT-32.4 |
| ACT-32.4 | Taak aan het plan toetsen (PRC-32) | AGT-31 | taakbrief, plan, diff | conform of afwijking; aan het einde `in-test` weg | XP12 |
| ACT-32.5 | Afwijking beoordelen (PRC-32) | AGT-03 | bevindingen, plan | aanvaardbaar, code terug, of grote afwijking | XP13 |
| ACT-32.6 | Pushen en taak-PR openen (PRC-32) | AGT-32 | taak klaar | push, taak-PR | ACT-37.9 |
| ACT-37.9 | Volgende reviewverzoek kiezen | AGT-08 | taken In Review zonder review voor hun head, securityreviews, verzoeken na een besluit, en na `too_big` van de feature-PR een verzoek met `parts=<n>` (ASM-255) | de eerste taak volgens werkregel 6; één opdracht aan AGT-32: X15, eerst `review-bezig`, dan het GitHub-commentaar (ACT-33.15). Opnieuw na elke ACT-33.17. Niet in stand hard van de limiet-poort | PRC-33 |
| PRC-33 | Review afhandelen (ACT-33.1 tot ACT-33.19) | AGT-32, AGT-08 (review-poll op de achtergrond, vraag 51), AGT-34 (bij meer dan 400 regels in delen; feature-PR hoogstens 12 delen, ASM-255), AGT-22, AGT-03 | taak-PR | `review-geslaagd`, hersteltaak, reden om te parkeren, vastzittend verzoek (review-poll in de modus `--vastzittend`, interval 1800 s, ACT-33.18), of storing | XP14 |
| ACT-33.10 | Taak in de featurebranch mergen (PRC-33) | AGT-32 (taak-merge) | taakbranch; featurebranch nergens uitgecheckt; integratiegates van de vorige merge hebben een uitslag | merge-tree, commit-tree, update-ref met de oude waarde, push met refspec naar dezelfde branch | XP15 |
| ACT-37.10 | Taakworktree opruimen | AGT-32 (worktree-lifecycle) | gemergde taak | worktree (zonder `--force`), database, poortblok en lokale taakbranch vrij; `herstel-voorrang` weg | ACT-37.11 |
| ACT-37.11 | Gates op de featurebranch draaien | AGT-32 (integratieworktree op de nieuwe sha); AGT-08 (`worktree-lifecycle installeer` en gate-runner, achtergrond, `--basis` = de nieuwe featurebranch-sha) | nieuwe featurebranch-sha | groen, rood, storing of exit 2; uitslag via AGT-32 in Jira | XP16 |
| ACT-34.4 | Hersteltaak in Jira zetten (PRC-34, ook hier) | AGT-32 | rode integratiegates zonder open hersteltaak met deze bron | "Herstel feature n", `Bron: integratiegates`, `herstel-voorrang`, op Carlo, `devloop` | ACT-37.1; ACT-37.8 |
| ACT-33.13 | Wachtende opvolgers vrijgeven (PRC-33) | AGT-32 | groene integratiegates | `wacht-op-voorganger` weg bij taken waarvan alle voorgangers gemerged zijn | ACT-37.8; ACT-37.3 |
| ACT-37.12 | Taak laten wachten buiten de baan | AGT-32; AGT-08 (bericht) | frontendtaak na geslaagde design review; of taak past niet in één sessie (C2) | `wacht-op-akkoord` en GOV-48 als bericht in de sessie (opnieuw na een herstart, ACT-30.5); of `geblokkeerd` "terug naar Atlas"; `in-bouw` weg | ACT-37.3; ACT-37.8 |
| ACT-36.7 | Akkoord op het scherm verwerken (PRC-36, hernoemd) | AGT-32 | akkoord GOV-48 | `wacht-op-akkoord` weg; de backendtaak start na de merge van de frontendtaak (uitgangspunt) | ACT-31.7 |
| ACT-37.7 | Taak parkeren | AGT-32 | een reden uit voorstel §4.4 | `geparkeerd` op taak of epic, `geblokkeerd`, `wacht-op-akkoord` en `in-bouw` weg, reden en keuzes; opvolgers houden `wacht-op-voorganger` | ACT-37.8; ACT-37.3 |
| ACT-37.14 | Pauzeren voor de limiet en hervatten | AGT-08; AGT-32 (label `gepauzeerd` en commentaar "gepauzeerd tot T" op elk actief epic; in hard toegestaan voor alleen dit en het afmaken van schrijfreeksen) | weigering met `LIMIET-HARD` en `resets_at` (bij twee hoge limieten de laatste reset) | geen nieuwe agents en geen nieuw reviewverzoek; lopende agents maken hun werk af (vraag 48); bericht aan Carlo in de sessie; bij een 5-uurslimiet of een weeklimiet met reset binnen 24 uur: eenmalige geplande taak (CronCreate, lokale tijd, niet duurzaam) op `resets_at` + 1 minuut met de opdracht "hervat de loop als `gepauzeerd` er nog staat", daarna inactief; bij een weeklimiet met reset na meer dan 24 uur: melden en pauzeren (vraag 45). Idempotent: bericht en geplande taak één keer zolang `gepauzeerd` staat | XP21 |
| ACT-37.8 | Voltooiing van de slice vaststellen | AGT-08 | Jira; vóór stilstand eerst ACT-37.16 opnieuw; bij twee features ook ACT-35.8 (nacontrole, alleen lezen) | stand van de feature | XP17 |

## Beslissingen en goedkeuringen
| ID | Vraag | Uitkomsten | Bij afwijzing |
| --- | --- | --- | --- |
| XP0 | Basis groen? | groen → ACT-37.1; rood of exit 2 → epic naar ACT-37.7, reden "basis rood na installatie"; storing, eerste keer → ACT-37.15 opnieuw; tweede keer → epic naar ACT-37.7 (zoals XP16) | — |
| XP1 | Twijfel over overlap of een kring? | ja → ACT-37.2; nee → ACT-37.3 | — |
| XP2 | Oordeel Atlas | onafhankelijk → ACT-37.3; extra afhankelijkheid of volgorde → ACT-37.1 (koppeling en label); planwijziging → betrokken taken naar ACT-37.7, Loop 1 | — |
| XP3 | Vrije taak, bouwplek (minder dan N `in-bouw`) en poortblok vrij? | ja → XP20; nee → ACT-37.8 | — |
| XP20 | Stand van de limiet-poort | normaal, of zacht zonder andere lopende agent → ACT-37.4; zacht met een lopende agent → wachten op het einde van een agent, dan ACT-37.3 (geen stilstand); hard → ACT-37.14. Dezelfde regel geldt bij elke latere agentstart in de baan (werkregel 8) | — |
| XP19 | Worktree klaar (worktree, database, poortblok, installatie)? | ja → XP4; mislukt, eerste keer → ACT-37.4 opnieuw; tweede keer → ACT-37.7 | — |
| XP4 | Startstap | bouwronde → ACT-31.3; hervatten met een besluit → ACT-31.5; mergeconflict → ACT-33.12; installatie opnieuw → ACT-31.11; ontwerp geleverd → PRC-36 ACT-36.8; niet akkoord bij GOV-48 → PRC-36 ACT-36.4 | — |
| XP5 | Taakbrief bouwbaar? | ja → ACT-31.5; pakketten → ACT-31.11, daarna XP5; frontendtaak → PRC-36 (ACT-36.8 tot 36.6) → PRC-36 X2; open punt → PRC-27; ontwerp ontbreekt of installatie mislukt → ACT-37.7; past niet in één sessie → ACT-37.12 | — |
| PRC-36 X2 | Design review frontendtaak geslaagd? | ja → ACT-37.12; nee, minder dan 3 keer → ACT-36.4; 3 keer → ACT-37.7 | — |
| PRC-36 X4 | Design review backendtaak geslaagd? | ja → ACT-31.7; nee, minder dan 3 keer → ACT-31.5; 3 keer → ACT-37.7 | — |
| XP7 | Bouwer gestopt? | nee → ACT-31.6; vraag → PRC-27 (aanbevolen keuze → ACT-31.5, harde vraag → ACT-37.7); schema, contract of pakket buiten het plan → ACT-37.7 (uitgangspunt §2a punt 3); andere reden → ACT-31.10 | — |
| XP8 | 3 keer herpland, Neo-diep gestopt, of boven de modelgrens? | nee → ACT-31.3; ja → ACT-37.7 | — |
| XP9 | Gates groen? | groen, backendtaak die het scherm raakt → PRC-36 (ACT-36.5, 36.6) → PRC-36 X4; groen → ACT-31.7; vuile werkmap → ACT-31.5 (geen gatesronde); rood, minder dan 3 keer → ACT-31.3; rood 3 keer, exit 2 of secret-scan-vondst → ACT-37.7; storing → ACT-31.10 | — |
| XP10 | Parallel | → ACT-37.3; → ACT-37.13 | — |
| XP6 | Vrije taak in Tests, testplek (minder dan M `in-test`) en stand van de poort? | ja → ACT-32.1; nee → ACT-37.8; zacht met een lopende agent → wachten op het einde van een agent, dan ACT-37.13; hard → ACT-37.14 | — |
| XP11 | Uitkomst test | geslaagd → ACT-32.7; gezakt, minder dan 3 keer → ACT-37.6; gezakt 3 keer → ACT-37.7; Trace gestopt of gecrasht, minder dan 3 keer → ACT-37.13 (`in-test` weg); 3 keer → ACT-37.7 | — |
| XP12 | Conform het plan? | ja → ACT-32.6; nee of twijfel → ACT-32.5 | — |
| XP13 | Besluit Atlas | aanvaardbaar → ACT-32.6; code terug → ACT-37.6; grote afwijking → ACT-37.7 | — |
| XP14 | Uitkomst review | `review-geslaagd` → ACT-33.10; hersteltaak → ACT-37.3; P0 of P1 na 2 rondes, GOV-38-geval, of tweede mislukking of 180 min → ACT-37.7 (vraag 16); `too_big` bij de feature-PR, eerste keer en n hoogstens 12 → ACT-37.9, nieuw verzoek met `parts=<n>`, geen parkering (vraag 34); `too_big` opnieuw na de override (`parts=` staat al in de verzoekregel) of n groter dan 12 → epic naar ACT-37.7 (vragen 16, 53); `too_big` bij een taak-PR → ACT-37.7 (vraag 52), telt niet mee voor "twee mislukte reviews op rij" (vraag 17); een mislukking na de override is meteen de tweede mislukking → ACT-37.7 (ASM-255); dezelfde mislukking bij de eerstvolgende review van een andere PR → GOV-37 (vraag 17); vastzittend verzoek → label blijft, review-poll kijkt elke 30 min (vraag 18); securityreview nodig of verzoek afgesloten → ACT-37.9 | — |
| XP15 | Uitkomst taak-merge | gemerged → ACT-37.10; `al_gemerged` (na een herstart) → ACT-37.10; integratiegates van de vorige merge lopen nog → wachten, opnieuw na de uitslag; conflict, eerste keer → ACT-37.6; tweede keer → ACT-37.7 (vraag 36); uitgecheckt in de featureworktree → wachten; uitgecheckt door iemand anders, of `race` twee keer → GOV-37 (vraag 19); push mislukt, eerste keer → opnieuw pushen zonder nieuwe merge; tweede keer → GOV-37 | — |
| XP16 | Integratiegates groen? | groen → ACT-33.13; rood zonder open hersteltaak voor deze bron → ACT-34.4 (opvolgers wachten); rood met een open hersteltaak → geen nieuwe, wachten; rood terwijl 3 hersteltaken gemaakt zijn → epic naar ACT-37.7 (vraag 38); storing, eerste keer → ACT-37.11; tweede keer of exit 2 → epic naar ACT-37.7 | — |
| XP17 | Stand van de feature | alle taken (zonder herstel- en antwoordtaken) gemerged, integratie groen voor de huidige featurebranch-sha, epic niet geparkeerd en niet in Klaar voor merge of Done → XP18; nog iets loopt zonder Carlo → einde van deze baan; anders, na ACT-37.16, stilstand → PRC-38 met melding | — |
| XP18 | Label `in-eindcontrole` op het epic? | nee → PRC-34 (zet het label) en PRC-38; ja en nieuwe head → PRC-34 maakt de lopende stap af (featuretest, review van de oude head; die uitkomst telt niet, ASM-233) en begint opnieuw bij ACT-34.1; ja, zelfde head, geen lopende agent of proces van die Jira-key (het epic), geen onverwerkte uitkomst, geen open GOV-49 (uit Jira, ASM-244) en geen `review-bezig` op het epic of de feature-PR → PRC-34 opnieuw vanaf ACT-34.1 of vanaf de stap die Jira en GitHub tonen (hervatting na een onderbreking); anders → niets. Dezelfde voorwaarde als in ACT-37.16 voor `in-eindcontrole` | — |
| XP21 | Weeklimiet hard met reset na meer dan 24 uur? | nee → geplande hervatting op `resets_at` + 1 min: ACT-30.5, dat begint met ACT-37.16 (doet niets als `gepauzeerd` al weg is); ja → melden en pauzeren (ACT-25.7) | — |
| GOV-48 | Frontend met mockdata goedkeuren | akkoord → ACT-36.7 | niet akkoord, minder dan 3 keer → ACT-37.6 (startstap ACT-36.4); 3 keer → ACT-37.7 |
| GOV-37 | Escalatie bij een storing die de hele loop raakt | opnieuw → de stap van de storing; pauzeren → ACT-25.7 (vraag 20) | — |

Stilstand (XP17): elke reden om te wachten telt mee, ook geen vrij poortblok, een weigering van de poort zonder lopende agent, een vastzittend reviewverzoek en een open GOV-37. ACT-37.8 loopt na elke "nee" van XP3 en XP6, dus stilstand blijft nooit stil.

## Uitzonderingen en loops
1. **Overlap.** ACT-37.1 maakt overlap een afhankelijkheid; Atlas bij twijfel. Een conflict bij de merge lost de bouwer op (ACT-33.12, vraag 35); bij het tweede conflict parkeren (vraag 36).
2. **Taken die samen breken.** Integratiegates na elke merge (vraag 37); de volgende merge wacht op de uitslag.
3. **Featureworktree.** Bestaat alleen van ACT-34.10 tot het einde van ACT-34.3; PRC-34 wacht daar op geen merge, dus geen deadlock.
4. **Poortblokken.** Uit een vaste reeks (ASM-254). Een geparkeerde, gestopte of op akkoord wachtende taak houdt zijn poortblok tot ACT-37.10 of ACT-34.9. Geen vrij poortblok: de taak houdt geen bouwplek vast (XP3), en zonder ander werk is het stilstand.
5. **Limiet.** Zacht: hoogstens één agent tegelijk (AGT-32 telt niet). Hard: geen nieuwe agents, lopende agents maken hun werk af, bericht aan Carlo, pauze tot de reset (ACT-37.14). Bij een weeklimiet met reset na meer dan 24 uur: melden en pauzeren. Twee hoge limieten: de strengste stand en de laatste reset. Botsing met `autoContinueAtUsageLimit`: elke hervatting begint met ACT-37.16, dat eerst uitkomsten verwerkt en alleen labels weghaalt van keys zonder lopende agent of proces (ASM-253).
6. **Herstart.** Zie voorstel §4.2 ACT-25.1 en ACT-30.5.
7. **Elke terugloop is begrensd:** gates 3, tests 3, Trace-uitval 3, herplannen 3, reviewrondes 2, mergeconflicten 2, worktree maken 2, push 2, integratieherstel 3 hersteltaken, storing van basis- en integratiegates 2; daarna parkeren (vraag 46 voor de vastgelopen taak) of GOV-37.

## Tussendiagram
```mermaid
flowchart TB
  subgraph carlo["ROL-01 Carlo"]
    G48{{"GOV-48 Frontend met mockdata goedkeuren (bericht)"}}
    G37{{"GOV-37 Escalatie bij storing van de hele loop"}}
    E38(["PRC-38 Vragenoverzicht"])
  end
  subgraph hs["AGT-08 Hoofdsessie"]
    A16["ACT-37.16 Labels na een onderbreking gelijktrekken"]
    A15["ACT-37.15 Basis van de featurebranch toetsen"]
    XP0{"XP0 basis groen?"}
    A1["ACT-37.1 Taakgraaf bepalen"]
    XP1{"XP1 twijfel over overlap of kring?"}
    A3["ACT-37.3 Plek en volgende taak kiezen"]
    XP3{"XP3 vrije taak, bouwplek en poortblok?"}
    XP20{"XP20 stand limiet-poort"}
    XP5{"XP5 taakbrief bouwbaar?"}
    A3111["ACT-31.11 Goedgekeurde pakketten installeren"]
    R27a["PRC-27 Vragenstroom"]
    R36["PRC-36 frontend (ACT-36.8 tot 36.6)"]
    X362{"PRC-36 X2 design review frontend?"}
    R36b["PRC-36 backend (ACT-36.5, 36.6)"]
    X364{"PRC-36 X4 design review backend?"}
    A3110["ACT-31.10 Herplannen met andere variant"]
    XP8{"XP8 3 keer herpland, Neo-diep gestopt of modelgrens?"}
    A316["ACT-31.6 Gate-runner draaien"]
    XP9{"XP9 gates groen?"}
    A5["ACT-37.5 Bouwplek vrijgeven"]
    XP10{"XP10 +"}
    A13["ACT-37.13 Volgende test kiezen"]
    XP6{"XP6 vrije taak, testplek en stand poort?"}
    A9["ACT-37.9 Volgende reviewverzoek kiezen"]
    R33["PRC-33 Review afhandelen"]
    XP14{"XP14 uitkomst review"}
    A11["ACT-37.11 Gates op de featurebranch draaien"]
    XP16{"XP16 integratiegates groen?"}
    A8["ACT-37.8 Voltooiing van de slice vaststellen"]
    XP17{"XP17 stand van de feature"}
    XP18{"XP18 label in-eindcontrole?"}
    A14["ACT-37.14 Pauzeren voor de limiet en hervatten"]
    XP21{"XP21 weeklimiet met reset na meer dan 24 uur?"}
  end
  subgraph atlas["AGT-03 Atlas"]
    A2["ACT-37.2 Overlap tussen taken beoordelen"]
    XP2{"XP2 oordeel Atlas"}
    A325["ACT-32.5 Afwijking beoordelen"]
    XP13{"XP13 besluit Atlas"}
  end
  subgraph bm["AGT-32 Backlog-manager"]
    A4["ACT-37.4 Taakworktree en taakbranch maken"]
    XP19{"XP19 worktree klaar?"}
    XP4{"XP4 startstap"}
    A317["ACT-31.7 Status Tests zetten"]
    A12["ACT-37.12 Taak laten wachten buiten de baan"]
    A367["ACT-36.7 Akkoord op het scherm verwerken"]
    A321["ACT-32.1 Taak in Tests ophalen"]
    A6["ACT-37.6 Taak voor herstel met voorrang zetten"]
    A327["ACT-32.7 In Review zetten"]
    A326["ACT-32.6 Pushen en taak-PR openen"]
    A3310["ACT-33.10 Taak in de featurebranch mergen"]
    XP15{"XP15 uitkomst taak-merge"}
    A10["ACT-37.10 Taakworktree opruimen"]
    A344["ACT-34.4 Hersteltaak in Jira zetten"]
    A3313["ACT-33.13 Wachtende opvolgers vrijgeven"]
    AP["ACT-37.7 Taak parkeren"]
  end
  subgraph tp["AGT-22 Taakplanner"]
    A313["ACT-31.3 Taakbrief schrijven"]
  end
  subgraph neo["AGT-30 Neo, AGT-20 Neo-licht of AGT-21 Neo-diep"]
    A315["ACT-31.5 Bouwen met TDD en committen"]
    A3312["ACT-33.12 Mergeconflict oplossen"]
    XP7{"XP7 bouwer gestopt?"}
    R27b["PRC-27 Vragenstroom"]
  end
  subgraph trace["AGT-31 Trace"]
    A322["ACT-32.2 Tests schrijven, draaien en committen"]
    XP11{"XP11 uitkomst test"}
    A324["ACT-32.4 Taak aan het plan toetsen"]
    XP12{"XP12 conform het plan?"}
  end
  S1(["Feature In Progress (ACT-30.7)"]) --> A15 --> XP0
  S0(["Hervatten (ACT-30.5): nieuwe sessie, autoContinue of geplande taak"]) --> A16 --> R305(["ACT-30.5 regels 1-7: per taak naar ACT-37.1, 37.3, 37.13, 37.9, 33.10 of 37.11"])
  A8 -.->|"vóór stilstand opnieuw"| A16
  XP0 -.->|"storing, eerste keer"| A15
  S2(["Nieuwe herstel- of antwoordtaak (ACT-33.7, ACT-34.4, ACT-38.4)"]) --> A1
  S3(["Taak vrijgegeven met bouwstap (ACT-38.5)"]) --> A6
  XP0 -->|"groen"| A1
  XP0 -->|"rood, exit 2 of tweede storing: epic"| AP
  A1 --> XP1
  XP1 -->|"ja"| A2 --> XP2
  XP1 -->|"nee"| A3
  XP2 -->|"onafhankelijk"| A3
  XP2 -.->|"afhankelijkheid of volgorde: koppeling en label"| A1
  XP2 -->|"planwijziging"| AP
  A3 --> XP3
  XP3 -->|"nee"| A8
  XP3 -->|"ja"| XP20
  XP20 -->|"normaal, of zacht zonder lopende agent"| A4
  XP20 -.->|"zacht met lopende agent: wachten op einde agent"| A3
  XP20 -->|"hard"| A14
  A4 --> XP19
  XP19 -->|"ja"| XP4
  XP19 -.->|"mislukt, eerste keer"| A4
  XP19 -->|"mislukt, tweede keer"| AP
  XP4 -->|"bouwronde"| A313 --> XP5
  XP4 -->|"hervatten met besluit"| A315
  XP4 -->|"mergeconflict"| A3312 --> A316
  XP4 -->|"installatie opnieuw"| A3111
  XP4 -->|"ontwerp geleverd of niet akkoord"| R36
  XP5 -->|"ja"| A315
  XP5 -->|"pakketten"| A3111 --> XP5
  XP5 -->|"frontendtaak"| R36
  XP5 -->|"open punt"| R27a
  R27a -.->|"aanbevolen keuze"| A313
  R27a -->|"harde vraag"| AP
  XP5 -->|"ontwerp ontbreekt of installatie mislukt"| AP
  XP5 -->|"past niet in één sessie"| A12
  R36 --> X362
  X362 -->|"ja"| A12
  X362 -.->|"nee, minder dan 3 keer"| R36
  X362 -->|"nee, 3 keer"| AP
  A12 -->|"terug naar Atlas"| EL1(["Loop 1: Atlas deelt de taak op (C2)"])
  A12 -->|"wacht op akkoord"| G48
  A12 --> A8
  A12 -.->|"plek vrij"| A3
  G48 -->|"akkoord"| A367 --> A317
  G48 -.->|"niet akkoord, minder dan 3 keer"| A6
  G48 -->|"niet akkoord, 3 keer"| AP
  A315 --> XP7
  XP7 -->|"nee"| A316
  XP7 -->|"vraag"| R27b
  R27b -.->|"aanbevolen keuze"| A315
  R27b -->|"harde vraag"| AP
  XP7 -->|"schema, contract of pakket buiten het plan"| AP
  XP7 -->|"andere reden"| A3110 --> XP8
  XP8 -.->|"nee"| A313
  XP8 -->|"ja"| AP
  A316 --> XP9
  XP9 -->|"groen, backendtaak die het scherm raakt"| R36b --> X364
  X364 -->|"ja"| A317
  X364 -.->|"nee, minder dan 3 keer"| A315
  X364 -->|"nee, 3 keer"| AP
  XP9 -->|"groen"| A317
  XP9 -.->|"vuile werkmap"| A315
  XP9 -.->|"rood, minder dan 3 keer"| A313
  XP9 -->|"rood 3 keer, exit 2 of secret-scan-vondst"| AP
  XP9 -.->|"storing"| A3110
  A317 --> A5 --> XP10
  XP10 -.->|"bouwer vrij"| A3
  XP10 --> A13 --> XP6
  XP6 -->|"nee"| A8
  XP6 -.->|"zacht met lopende agent: wachten op einde agent"| A13
  XP6 -->|"hard"| A14
  XP6 -->|"ja"| A321 --> A322 --> XP11
  XP11 -->|"gezakt, minder dan 3 keer"| A6
  XP11 -->|"gezakt 3 keer of Trace 3 keer uitgevallen"| AP
  XP11 -.->|"Trace uitgevallen, minder dan 3 keer"| A13
  XP11 -->|"geslaagd"| A327 --> A324 --> XP12
  A324 -.->|"testplek vrij"| A13
  XP12 -->|"ja"| A326
  XP12 -->|"nee of twijfel"| A325 --> XP13
  XP13 -->|"aanvaardbaar"| A326
  XP13 -->|"code terug"| A6
  XP13 -->|"grote afwijking"| AP
  A6 -.->|"met voorrang"| A3
  A326 --> A9 --> R33 --> XP14
  XP14 -->|"review-geslaagd"| A3310
  XP14 -.->|"hersteltaak"| A3
  XP14 -.->|"securityreview of verzoek afgesloten (ACT-33.17)"| A9
  XP14 -.->|"vastzittend: review-poll elke 30 min (ACT-33.18)"| R33
  XP14 -->|"P0 of P1, grote afwijking, review mislukt; te groot bij een taak-PR, opnieuw te groot of meer dan 12 delen"| AP
  XP14 -.->|"te groot bij de feature-PR, eerste keer: opnieuw in hoogstens 12 delen (parts=n)"| A9
  XP14 -->|"tweede PR op rij mislukt"| G37
  A3310 --> XP15
  XP15 -->|"gemerged of al_gemerged"| A10 --> A11 --> XP16
  XP15 -.->|"integratiegates lopen nog, of uitgecheckt in de featureworktree: wachten"| A3310
  XP15 -.->|"push mislukt, eerste keer: opnieuw pushen"| A3310
  XP15 -->|"conflict, eerste keer"| A6
  XP15 -->|"conflict, tweede keer"| AP
  XP15 -->|"uitgecheckt door iemand anders, race of push twee keer"| G37
  XP16 -->|"groen"| A3313
  XP16 -->|"rood, geen open hersteltaak"| A344
  XP16 -.->|"rood met open hersteltaak: wachten"| A8
  XP16 -.->|"storing, eerste keer"| A11
  XP16 -->|"grens van 3, tweede storing of exit 2: epic"| AP
  A344 -.->|"nieuwe hersteltaak"| A1
  A344 --> A8
  A3313 -.->|"opvolgers vrij"| A3
  A3313 --> A8
  AP -.->|"plek vrij"| A3
  AP --> A8
  A8 --> XP17
  XP17 -->|"alles gemerged, integratie groen, epic niet Klaar voor merge of Done"| XP18
  XP17 -->|"er loopt nog iets"| EW(["Einde van deze baan; andere banen lopen door"])
  XP17 -->|"stilstand"| E38
  XP18 -->|"nee"| E34(["PRC-34 en PRC-38 tegelijk"])
  XP18 -->|"ja, nieuwe head"| E34b(["PRC-34 maakt de stap af en begint opnieuw bij ACT-34.1"])
  XP18 -->|"ja, zelfde head, niets loopt, geen onverwerkte uitkomst, geen open GOV-49 of review"| E34c(["PRC-34 hervat vanaf ACT-34.1 of de stap uit Jira en GitHub"])
  A14 --> XP21
  XP21 -->|"nee"| EH(["Bericht aan Carlo; gepland hervatten op resets_at + 1 min (ACT-30.5)"])
  XP21 -->|"ja"| EP2(["Melden en pauzeren (ACT-25.7)"])
  G37 -.->|"opnieuw"| A9
  G37 -.->|"opnieuw (merge)"| A3310
  G37 -->|"pauzeren"| EP(["Loop gepauzeerd (ACT-25.7)"])
```

## Aannames en open vragen
- ASM-238 (N en M), 240, 241, 242, 243, 244, 246, 247, 248, 249, 250..254: zie voorstel §4.1.
- ASM-255 (review in delen: feature-PR, vragen 34 en 53; taak-PR parkeren, vraag 52); OPEN-236 (open punt d: bepaling van N, voor Atlas).
- OPEN-232 (proef, vraag 6); OPEN-234 (alle 15 proefpunten voor de limiet-poort, voorstel §4.1; punten 16-17 vervallen); OPEN-235 gesloten (vraag 51).

## Wijzigingshistorie
| Versie | Datum | Wijziging | Door |
| --- | --- | --- | --- |
| 0.1 | 2026-12-16 | Eerste uitwerking bij voorstel CHG-214 v0.2 | Socrates (AGT-02) |
| 0.2 | 2026-12-16 | Toets Atlas en controle socrates-licht (XP-reeks, N, werkregels, platte worktrees, ACT-37.11, 37.12) | Socrates (AGT-02) |
| 0.3 | 2026-12-16 | Nacontrole socrates-licht (M, ACT-37.13, XP18, featureworktree, XP4, XP16, vastzittend verzoek) | Socrates (AGT-02) |
| 0.4 | 2026-12-16 | Tweede toets Atlas, nacontrole socrates-licht op v0.4 en de limiet-poort: ACT-37.14, ACT-37.15, XP0, XP19, XP20, XP21; `in-test`, `in-eindcontrole`, `gepauzeerd`; XP3 en XP6 naar ACT-37.8; XP2 naar ACT-37.1; XP9 vuile werkmap; XP11 Trace-uitval; XP15 wachten op integratie, push mislukt, `al_gemerged`; XP16 open hersteltaak; XP17 gemerged en groen; XP18 met label; PRC-36 X2 en X4 gescheiden; werkregels 1-10; onderbreking en dataverlies | Socrates (AGT-02) |
| 0.5 | 2026-12-16 | Nacontrole socrates-licht en toets Atlas op voorstel v0.5: ACT-37.16 (labels gelijktrekken, eerste stap van elke hervatting; dubbel hervatten veilig); werkregel 8 voor elke agentstart; XP20 en XP6 zacht wachten op einde agent (geen stilstand); ACT-37.14 zonder "committen en stoppen", met bericht en no-op; XP0 één nieuwe poging bij storing; poortblokregister; XP7 schema als uitgangspunt | Socrates (AGT-02) |
| 0.6 | 2026-12-16 | Nacontrole socrates-licht en toets Atlas op voorstel v0.6: ACT-37.16 verwerkt eerst uitkomsten, kijkt naar agents en processen per Jira-key, wist niets bij twijfel, ook epiclabels, vervolg ACT-30.5; ACT-37.8 draait ACT-37.16 vóór stilstand; XP18 hervat PRC-34 na een onderbreking; codes van de weigering; AGT-32 in hard beperkt; geen reviewverzoek in hard; ACT-37.14 idempotent; installatie door AGT-08 via werkmiddel (vraag 50); review-poll door AGT-08 (vraag 51); werkregels 11 (sessielock) en 12 (geen tweede bouwer); ACT-37.7 haalt `wacht-op-akkoord` weg; XP0 exit 2 | Socrates (AGT-02) |
| 0.7 | 2026-12-16 | Nacontrole socrates-licht op voorstel v0.7: `in-eindcontrole` alleen weg zonder open GOV-49 en zonder `review-bezig`, XP18 daarop gelijk; review-poll met merkteken en verzoek-id; wacht-agent alleen bij "nee" op vraag 51 en niet nieuw in hard; melding bij "nee" op vraag 6 telt als weigering; herkenning van AGT-32; controletaak bij een dode laatste agent; ACT-37.10 vervolg bij "nee" op vraag 37 | Socrates (AGT-02) |
| 0.8 | 2026-12-16 | Antwoorden van Carlo: XP14 `too_big` → opnieuw in meer delen, geen parkering (vraag 34, ASM-255); nee-routes van vragen 6, 37, 50 en 51 opgeruimd (AGT-33 vervalt); korte controle socrates-licht op v0.8: XP17 "epic niet in Klaar voor merge of Done", XP18 en ACT-37.16 met dezelfde voorwaarde, "GOV-49 open" uit Jira, sessielock vóór de teller, merktekens met pid en hartslag, controletaak idempotent | Socrates (AGT-02) |
| 0.9 | 2026-12-16 | Vragen 52 en 53 en nacontrole op v0.9: XP14 `too_big` bij de feature-PR één keer opnieuw in hoogstens 12 delen; opnieuw `too_big`, meer dan 12 delen of een taak-PR → ACT-37.7; mislukking na de override is de tweede; ACT-37.9 met `parts=<n>` als input | Socrates (AGT-02) |
| 0.10 | 2026-12-16 | Nacontrole op v0.10: XP14 `too_big` van een taak-PR telt niet voor vraag 17; status Ter goedkeuring | Socrates (AGT-02) |
| 0.10 | 2026-12-17 | Akkoord van Carlo op voorstel CHG-214 v0.11, status Goedgekeurd; regel over de verplaatsing door CHG-215 bovenaan; inhoud verder ongewijzigd | Socrates (AGT-02) |
