# ADR-011: Slice-branch en slice-PR

**Status:** geaccepteerd op doorlopende go (2026-12-26, Carlo, B-225; evaluatie achteraf); voorgesteld op 2026-12-21 door Atlas, op de go van Carlo voor de doorvoer van deel CHG-219 stap 3 en deel CHG-220 stap 7 (`organisatie/doorvoerlijst.md`). Legt besluiten vast die Carlo al nam: CHG-219 (B-210, vraag 6, 11, 26, 33, 34) en CHG-220 (B-211, vraag 49, die CHG-219 vraag 23 vervangt, en vraag 50; B-213, vraag 79). Rust op `organisatie/processen/PRC-39-slice-build.md` 1.3 en `register.yaml` 0.17. Vervangt [ADR-008](ADR-008-branch-en-pr-model.md) deels (zie "Wat het vervangt"). ADR-009 is niet gebruikt: het nummer was gereserveerd voor CHG-214 (taakworktrees, "niet hergebruiken") en is met PRC-37 vervallen. Besluit 2 gewijzigd (2026-12-22, Atlas) volgens CHG-224 (B-218; `organisatie/voorstel-chg-224.md` v1.0, register 0.21). Sinds CHG-226 heet de branch `slice/<slice-id>`, de spec `docs/slices/<slice-id>.md` en de werkmap `.worktrees/<key>-feature`; een conflict lost sinds CHG-221 Neo-diep op.

**Context:** CHG-219 vervangt de taakstroom (PRC-30..38) door één workflow-run per slice (PRC-39): geen taken, taak-PR's, featurebranch of taak-merge meer, maar één slice-PR per slice (besluit 5 van Carlo; vraag 6). CHG-220 gaat uit van meerdere developers met planning in Jira; een mens merget, nooit een agent, zonder harde eisen (vraag 49, letterlijk: "er zijn geen harde eisen wie mag mergen. ik wil niet dat agents dit doen. dit doe ik of een andere developer. geen harde eisen van twee reviewers").

**Verhouding tot ADR-007:** deze ADR legt alleen het branch- en PR-model vast. Welke reviews de slice-PR krijgt en in welke volgorde, staat in [ADR-007](ADR-007-cloud-sentinel.md) (aanvulling 2026-12-21).

## Besluit
"Main" is de basisbranch van het project.

1. **Eenheid.** Per slice één branch `slice/<slice-id>` en één slice-PR naar main. Geen taakbranches, taak-PR's, featurebranch of feature-PR (PRC-39; vraag 6).
2. **Spec-PR** (gewijzigd 2026-12-22 volgens CHG-224, B-218 vraag 129, 149-152; PRP-280, 289-292). Elke doorloop van Loop 1 schrijft in een eigen plan-werkmap op een planbranch; de hoofdsessie maakt de werkmap, commit en ruimt op (`worktree-lifecycle`; ACT-02.66, 02.64, 02.67). Vóór de bouw staat de spec `docs/slices/<slice-id>.md` op main via een spec-PR van de planbranch naar main met alle documenten die de doorloop maakte of wijzigde: spec, bouwcontract, ontwerp per slice, implementatieplan, sliceplan, analyse, richting en regelbestanden; nooit `.devloop/`, geen code. Geen aparte plan-PR (CHG-219 vraag 2). De PR-tekst scheidt "ter akkoord", "al goedgekeurd, met datum" en "ter informatie". Een conflict met main: main in de planbranch met `--no-ff`, nooit rebase. De hoofdsessie (AGT-08) opent hem (CHG-219 vraag 11; CHG-220 vraag 79); Carlo, in een team de product owner (ROL-01), merget hem (GOV-31; vraag 50). Die merge is het akkoord op bouwcontract en spec samen. Een latere specwijziging gaat via een nieuwe spec-PR (ACT-39.19).
   - **Revisie van het contract:** de inhoudshash van het OpenAPI-bestand (`git hash-object <pad>` tegen `git rev-parse <ref>:<pad>`), geen commit-hash (vraag 149; PRP-289).
   - **Alleen merge commits:** per klantrepo staat op GitHub alleen "Allow merge commits" aan (instelling door Carlo), zodat de hoofdsessie een gemergde planbranch herkent (`git merge-base --is-ancestor`). Een merge-methode is geen branch protection; besluit 6 blijft gelden (vraag 152; PRP-292).
   - **Buiten git:** de uitbreidingslijst en de stand van de keten staan in `<root>/.devloop/`, alleen door de hoofdsessie geschreven, nooit in een PR (vraag 150; PRP-290).
   - **Keuze "niets":** staan er na een doorloop al goedgekeurde documenten in de plan-werkmap, dan opent de hoofdsessie een PR met alleen die documenten (PR-tekst "al goedgekeurd, met datum"); de gebruiker merget hem. Zonder goedgekeurde documenten ruimt ze de werkmap op zonder planbranch (vraag 151; PRP-291).
3. **Branch en werkmap.** De hoofdsessie haalt `origin` één keer op (ACT-39.1), maakt de lokale branch `slice/<slice-id>` op de basis en een eigen slice-werkmap `.worktrees/<key>-feature` met poortblok, env-bestand en installatie (werkmiddel `worktree-lifecycle`; ACT-39.3). Elke slice-run werkt in zijn eigen werkmap, ook de eerste; de hoofdworktree blijft op main (vraag 26). De preflight van slice-build maakt niets aan en fetcht niet.
4. **Main in de slice-branch.** Vóór de eerste review, als `origin/main` voorbij de basis is: `git merge --no-ff origin/main` in de slice-branch (AGT-35 `basis`; ACT-39.22, XS17; vraag 33). Een conflict lost Neo-diep op en telt als fixronde. Na een goedgekeurde review wordt main alleen nog gemerged bij een conflict met main (GOV-42 → vervolgrun vanaf `basis`; vraag 34). Nooit rebase.
5. **Pushen en de slice-PR.** AGT-35 `slice-pr` pusht `slice/<slice-id>` met een gewone push en maakt of werkt de slice-PR naar main bij, met een AC-tabel, de aannames en de open vragen, zonder reviewuitkomsten (ACT-39.13). Nooit force, nooit een refspec naar een andere branch, nooit naar main.
6. **Mergen.** Een mens merget de slice-PR: Carlo of een andere developer (ROL-01 of ROL-32), nooit een agent (GOV-42, ACT-39.20; vraag 49).
   - **Geen harde eisen op GitHub:** geen branch protection, geen eis van een tweede goedkeurder of van wie mergt. De merger kijkt zelf naar de uitkomst van Sentinel en de CI. slice-build meldt een slice pas als klaar voor merge als beide reviews op dezelfde head geen P0/P1 hebben en de CI groen is (XS14); dat is de melding, geen technische eis aan de merge.
   - **"Nooit een agent" rust op afspraak en op de lokale weigerregel op `gh pr merge`, niet op GitHub-rechten.** Zonder branch protection kan elk account met schrijfrechten mergen (OPEN-254, FND-276; ASM-219).
7. **Falen en stoppen.** Bij elk falen blijft de slice-PR open. Alleen "stoppen" (GOV-37) sluit hem (PRC-39, uitzonderingen).
8. **Opruimen.** Na de merge of na stoppen ruimt de hoofdsessie de werkmap op (`worktree-lifecycle opruim`, met `--archief` als `.devloop/` in de werkmap staat) en verwijdert ze de lokale branch apart (ACT-39.21).
9. **Meer slices tegelijk.** Onafhankelijke slices mogen tegelijk, elk met een eigen werkmap en slice-PR, ook bij verschillende developers op eigen machines. Per machine gelden het maximum aantal slices (ASM-278), de geheugenregel en de gate-lock (ASM-279). Onafhankelijkheid toetst de hoofdsessie tegen alle slices die in Jira In Progress of In Review staan; bij twijfel beoordeelt Atlas (XS4, ACT-39.2).

## Wat het vervangt in ADR-008
- **Vervalt:**
  - besluit 1 (featurebranch, taakbranch, taak-PR, feature-PR, branchpatroon van de push-hook): vervangen door besluit 1;
  - besluit 2 (featurebranch bij het oppakken door AGT-32, basis-sha in het epic): vervangen door besluit 3;
  - besluit 3 (Neo en Trace in de hoofdworktree): vervangen door besluit 3;
  - besluit 4.1, 4.2, 4.3 en 4.5 (taken in de featurebranch, afhankelijke taken, `taak-merge`, basis-sha in het epic);
  - besluit 4.4 (main in de featurebranch vóór de feature-PR): vervangen door besluit 4;
  - besluit 5 (featurebranch in een taakbranch) en besluit 6 (hersteltaken): de slice herstelt in fixrondes en vervolgruns;
  - besluit 8 (feature-PR door AGT-32 met Feature Brief): vervangen door besluit 5;
  - besluit 9 en 10 (volgende feature terwijl er één wacht; hoogstens twee features tegelijk): vervangen door besluit 9;
  - uit besluit 7: de refspec van `taak-merge`, "mergen naar main doet alleen Carlo" (nu besluit 6) en ASM-218 (taak-PR op "merged").
- **Blijft geldig uit ADR-008:**
  - geen rebase en geen force; main mergen met `--no-ff` (besluit 4.4, in de vorm van besluit 4 hierboven);
  - besluit 7: alleen een gewone push, nooit force, nooit een refspec naar een andere branch, nooit naar main; de loop gebruikt `gh pr merge` niet; tegen force-push gelden alleen de lokale weigerregels, geen GitHub-regel;
  - nieuw werk is geen herstel maar gaat als wens naar Loop 1 ("Wat vervalt", blijft als regel); een specwijziging gaat via een nieuwe spec-PR.

## Gevolgen
- \+ Eén slice-PR per slice: één reviewronde, één merge, geen merge-stappen per taak en geen `taak-merge`.
- \+ Een eigen werkmap per slice: Loop 1 in zijn plan-werkmap en de spec-PR kunnen de run niet breken; meer slices kunnen tegelijk.
- \+ De bouw leest spec, contract en plan op de basis (spec-PR met alle documenten van de doorloop).
- − Zonder de instelling "alleen merge commits" meldt de hoofdsessie na een squash-merge een gemergde planbranch als open (PRP-292).
- − De slice-PR is groter dan een taak-PR; de review gaat in delen (ADR-007).
- − "Nooit een agent" is technisch niet afgedwongen: elk account met schrijfrechten kan mergen (OPEN-254).
- − Elke werkmap heeft een eigen installatie (circa 0,6 GB per werkmap; CHG-219 §7).

## Alternatieven
- **Taakstroom met featurebranch (ADR-008):** vervallen door besluit 5 van Carlo en vraag 6 (CHG-219).
- **Branch protection of een tweede goedkeurder:** afgewezen door Carlo (vraag 49).
- **Eerste slice in de hoofdworktree:** afgewezen (vraag 26); de hoofdworktree blijft op main en Loop 1 werkt in een eigen plan-werkmap.
- **Spec-PR met alleen de spec, aparte docs-PR, alles in de spec, of één planbranch per epic:** afgewezen (vraag 129; OPEN-264): de bouw mist dan contract en plan op de basis, krijgt twee merges en akkoorden, kopieert in plaats van te verwijzen, of slices wachten op elkaar.

## Open
- OPEN-254: welke developers schrijf- en mergerechten op GitHub krijgen; het agent-account mag niet mergen (ASM-219); of GitHub "collaborator, wel pushen, geen merge" kan scheiden, is niet nagelopen (FND-276).
- OPEN-246 (beantwoord, CHG-228: ja in auto mode, `gh run rerun` niet): mogen workflow-agents `git push` en `gh` uitvoeren zonder vraag (ACT-39.13, 39.14, 39.22)?
- OPEN-244: proef met 2 slices tegelijk; daarna het maximum per machine definitief.
