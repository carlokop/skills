# ADR-008: Branch- en PR-model van Loop 2

> **Deels vervangen door [ADR-011](ADR-011-slice-branch-en-slice-pr.md) (2026-12-21, CHG-219 en CHG-220).** Geldig blijven alleen: geen rebase en geen force; main mergen met `--no-ff`; uit besluit 7 de regels voor pushen (alleen een gewone push, nooit force, nooit een refspec naar een andere branch, nooit naar main), "de loop gebruikt `gh pr merge` niet" en "tegen force-push alleen lokale weigerregels, geen GitHub-regel"; nieuw werk gaat als wens naar Loop 1. Al het andere hieronder (taak- en featurebranches, taak- en feature-PR's, `taak-merge`, hersteltaken, de hoofdworktree als werkmap, "alleen Carlo merget", hoogstens twee features) geldt niet meer; zie ADR-011, "Wat het vervangt in ADR-008".

**Status:** geaccepteerd (2026-12-14, Carlo; nacontrole atlas-licht). Vervangt [ADR-002](ADR-002-parallelle-eenheid.md) en [ADR-003](ADR-003-start-draft-pr.md). Rust op CHG-208 (besluit B-200, voorstel v0.4 §4.2, register v0.8, `organisatie/processen/PRC-30..35`). Geheugencheck gewijzigd door CHG-213 (2026-12-15).

**Context:** CHG-208 vervangt "één feature = één worktree buiten de repo = één branch = één draft-PR" (ADR-002) door taakbranches in de hoofdworktree, een taak-PR per taak en één feature-PR (wensen 2, 6, 10 en 11; vr. 10 = A, vr. 12, 34-37). ADR-003 (draft-PR na de eerste taak, rebase met `--force-with-lease` vóór ready) botst met "geen rebase en geen force-push na de eerste push" (`pr-lifecycle` r.17).

**Verhouding tot ADR-007:** deze ADR legt alleen het branch- en PR-model vast. Welke review een taak- en feature-PR krijgt, staat in [ADR-007](ADR-007-cloud-sentinel.md).

## Besluit
"Main" is hieronder de basisbranch van het project (pilot: zie Open).

1. **Eenheid.** Een feature is één epic. Per feature één featurebranch en één feature-PR naar main; per taak één taakbranch en één taak-PR naar de featurebranch. Namen en toegestane patronen bepaalt het project; de push-hook van een project kan andere patronen weigeren (pilot: `task/<nummer>-<naam>`, A7, `09-pilot-en-bediening.md` r.279, patroon `^task/[0-9]+-[a-z0-9-]+$`, r.283). Ook de featurebranch moet binnen dat patroon vallen (open punt voor de pilot).
2. **Featurebranch bij het oppakken.** AGT-32 maakt hem van main en pusht hem; naam en basis-sha komen in het epic (ACT-30.7, ASM-229). Plan en regels worden uit die basis gelezen.
3. **Werkmap.** Neo en Trace werken na elkaar in de hoofdworktree, op de uitgecheckte taakbranch; Carlo werkt daar niet tegelijk (vr. 12). Niet-gecommitte wijzigingen die niet van de loop zijn, stoppen de loop (`git status --porcelain`; genegeerde bestanden tellen niet; ASM-230).
4. **Vijf merge-regels** (voorstel §4.2):
   1. Taken gaan altijd met een merge-commit (`--no-ff`) in de featurebranch, nooit squash of rebase.
   2. Een afhankelijke taak takt af van de branch van zijn voorganger. Zijn reviewverzoek volgt pas als de voorganger in de featurebranch zit en de featurebranch in de taakbranch is gemerged; daarna draait de gate-runner opnieuw (ACT-32.8, ASM-225).
   3. Een geslaagde taak gaat zonder checkout in de featurebranch met het werkmiddel `taak-merge` (`git merge-tree --write-tree`, `commit-tree`, `update-ref`, push met een refspec naar dezelfde branchnaam, zie punt 7; git ≥ 2.38). Alleen als de featurebranch in geen enkele worktree uitgecheckt staat (`git worktree list --porcelain`); anders GOV-37. Bij een conflict stopt het en lost de bouwer van de taak het op (ACT-33.12; Neo bij een taak van Neo-licht; besluit Carlo 2026-12-15, CHG-211).
   4. Vóór de feature-PR merget AGT-32 main in de uitgecheckte featurebranch (`git merge --no-ff`) en draait de featuretest opnieuw (ACT-34.10).
   5. De basis-sha bij het oppakken staat in het epic (besluit 2).
5. **Featurebranch in een taakbranch (ACT-32.8).** Een gewone `git merge --no-ff` met de taakbranch uitgecheckt, nooit `update-ref` op een uitgecheckte branch: dat laat index en werkmap staan en draait de merge stil terug bij de volgende commit (FND-273). Conflict: merge afbreken, ACT-33.12 (de bouwer van de taak; Neo bij een taak van Neo-licht), geen testronde. Gates rood: ACT-32.3 (terug naar In Progress), telt als testronde.
6. **Hersteltaken (ASM-223).** Vóór de merge van de taak: op de branch en de PR van de oorspronkelijke taak. Na de merge of op featureniveau: een eigen branch van de featurebranch met een eigen PR naar de featurebranch (ACT-34.4).
7. **Pushen.** Alleen een gewone push van taak- en featurebranches. Nooit force, nooit een refspec naar een andere branch, nooit naar main (verduidelijkt door Carlo, 2026-12-15: een expliciete refspec naar dezelfde branchnaam, `refs/heads/<b>:refs/heads/<b>`, mag en is verplicht in `taak-merge`, omdat die een lokale `remote.*.push`-instelling omzeilt); mergen naar main doet alleen Carlo (GOV-42). De loop gebruikt `gh pr merge` niet; GitHub zet een taak-PR op "merged" zodra zijn commits gepusht in de featurebranch staan (ASM-218, aanname). Tegen force-push op taak- en featurebranches gelden alleen de lokale weigerregels; er komt geen GitHub-regel (bewuste keuze van Carlo, 2026-12-14). Risico: de lokale weigerregels zijn te omzeilen (`09-pilot-en-bediening.md` r.81).
8. **Feature-PR.** AGT-32 opent hem na de featuretest en de plantoets van Atlas, met de Feature Brief, niet als draft (ACT-34.6); daarna review (zie "Verhouding tot ADR-007"), CI en Klaar voor merge (G-11). Een wijzigingsverzoek van Carlo wordt een hersteltaak (ACT-34.4). Gaat main verder terwijl de PR wacht, dan kijkt AGT-32 bij elke run van PRC-30 of de PR nog te mergen is; een conflict wordt een hersteltaak (ACT-30.5, ACT-34.4). Na de merge ruimt AGT-32 taak- en featurebranches op (ACT-34.9).
9. **Volgende feature terwijl er één wacht (vr. 34).** Wacht een feature-PR op Carlo, dan mag de loop in de hoofdworktree de volgende feature oppakken als die niet van de wachtende afhangt. De onafhankelijkheid wordt getoetst zoals in PRC-35 (ASM-226: Jira-koppelingen en verwachte bestanden, Atlas bij twijfel).
10. **Tweede feature tegelijk (PRC-35).** Alleen op verzoek van Carlo, na een geslaagde proef, hoogstens twee tegelijk (vr. 35-37), en na de onafhankelijkheidstoets van PRC-35 (ASM-226). De worktree staat in `.worktrees/<epic>` (in `.gitignore`) en start op de eerste taakbranch, niet op de featurebranch (ACT-35.4, regel 3), met eigen `.env`, poorten en testdatabase. Vóór de start een geheugencheck, in de vorm die de proef bepaalt (ASM-228, OPEN-231). De hoofdsessie blijft in de hoofdworktree en geeft agents het absolute pad. Na elke stap controleert ze per map de branch, de nieuwe commits en `git status` (vr. 37), want niets dwingt de juiste map af (OPEN-229).

## Wat vervalt
- **Uit ADR-002:**
  - één worktree per feature buiten de repo (wens 2);
  - "begin met 1 feature, daarna 2" en "opschalen alleen op gemeten pieken": vervangen door besluit 10 (op verzoek van Carlo, na een proef, hoogstens twee; vr. 35-37);
  - "onafhankelijke stappen (tester ∥ reviewers) en meerdere instanties van dezelfde agent mogen parallel": vervalt, want in één hoofdworktree werken Neo en Trace na elkaar (vr. 12), en de review loopt buiten de sessie (ADR-007); alleen de review van een taak-PR loopt naast het testen van de volgende taak;
  - de strengere regel "geen voorspelde bestands- of migratieoverlap": vervangen door de toets van ASM-226;
  - de OOM-waarschuwing als regel in de ADR: het geheugenrisico vóór een tweede feature dekt de geheugencheck vóór een tweede feature (ASM-228, OPEN-231).
- **Uit ADR-003:**
  - de draft-PR na de eerste goedgekeurde taak, rebase met `--force-with-lease` vóór ready, "terug naar draft" na een wijzigingsverzoek: vervangen door besluit 7 en 8;
  - de gelabelde rework-taak: wordt een hersteltaak in Jira (besluit 6, ACT-34.4).
  - **Blijft als regel:** een hersteltaak na een wijzigingsverzoek blijft binnen de scope van de feature; nieuw werk is geen hersteltaak maar gaat als wens naar Loop 1 (Socrates en Atlas, met het akkoord van Carlo). `backlog/proposals/` vervalt, want het backlog staat in Jira (CHG-081).

## Gevolgen
- \+ Een afhankelijke taak heeft de code van zijn voorganger; in de featurebranch komt alleen gereviewde code; conflicten komen per taak.
- \+ Elke taak-PR toont alleen die taak.
- − Meer merge-stappen en een nieuw werkmiddel (`taak-merge`).
- − Een lange keten wacht per review op de vorige taak.
- − Wisselen van branch in één map kost hercompileren; bouwen en testen lopen na elkaar.
- − Testrunners en globs kunnen `.worktrees/` meenemen (FND-272); per stack nagaan.

## Alternatieven
- **Featurebranch pas aan het eind (wens 10 letterlijk, vr. 10 = C):** afgewezen. Afhankelijke taken stapelen toch, code wordt dubbel gereviewd, open taak-PR's naar main kunnen per ongeluk gemerged worden en alle conflicten komen aan het eind.
- **Alles mergen aan het eind met een vroege featurebranch (B):** geschrapt. Met regel 2 kan een afhankelijke taak dan nooit gereviewd worden.
- **Eén worktree per feature buiten de repo (ADR-002):** vervalt door wens 2.

## Open
- OPEN-229 (proef parallel werken).
- ASM-218 en ASM-219 (verifiëren in de pilot, V8). Spanning in ASM-219: het account van de loop moet pushen en voor Sentinel collaborator zijn (ADR-007), maar mag geen merge-rechten hebben; of GitHub dat zo kan scheiden, is niet nagelopen.
- Pilot: past de featurebranch in het branchpatroon van de push-hook (besluit 1)?
- Pilot: de basisbranch en het PR-doel zijn `slice_1`, `master` blijft de basis van CI en branch protection (`09-pilot-en-bediening.md` r.279). "Main" in dit besluit is dan `slice_1`; welke CI en welke branch protection dan voor de feature-PR gelden, nalopen in de pilot.
