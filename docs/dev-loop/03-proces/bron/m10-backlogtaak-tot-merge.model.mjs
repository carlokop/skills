// Loop 2, per taak van het backlog tot de gemergde PR, met de controles en de verantwoordelijken. Regels: G-02, G-04 t/m G-12, A11, A12.
export default {
  id: 'm10-backlogtaak-tot-merge', title: 'Backlogtaak tot gemergde PR', laneH: 118,
  pools: [
    { id: 'P_taak', name: 'Taak (één worktree, één branch, één draft-PR)', lanes: [
      { id: 'LN_hs', name: 'Hoofdsessie (orkestratie)' },
      { id: 'LN_tp', name: 'task-planner' },
      { id: 'LN_tr', name: 'Trace (tester)' },
      { id: 'LN_sg', name: 'simplicity-guard' },
      { id: 'LN_neo', name: 'Neo (bouwer)' },
      { id: 'LN_scr', name: 'Scripts' },
      { id: 'LN_sen', name: 'Sentinel (reviewer)' },
      { id: 'LN_atl', name: 'Atlas (toetser feature)' },
      { id: 'LN_gh', name: 'GitHub en CI' },
    ] },
    { id: 'P_carlo', name: 'Carlo', lanes: null },
  ],
  nodes: [
    // Carlo: go en merge
    { id: 'C_go', t: 'throwMsg', n: 'Go op de startpoort (G-02)', lane: 'P_carlo-lane', c: 0 },
    { id: 'C_w', t: 'catchMsg', n: 'PR klaar', lane: 'P_carlo-lane', c: 28 },
    { id: 'C_rev', t: 'user', n: 'PR beoordelen (code, Feature Brief, verdicts)', lane: 'P_carlo-lane', c: 29, doc: 'G-12. Carlo keurt goed en merget zelf in GitHub. Geen agent heeft merge-rechten.' },
    { id: 'X_mrg', t: 'xor', n: 'Mergen?', lane: 'P_carlo-lane', c: 30 },
    { id: 'E_esc', t: 'endEsc', n: 'Na ronde 3: Carlo kiest (extra ronde, planwijziging of stoppen)', lane: 'P_carlo-lane', c: 13, doc: 'G-07 en model m04. Niemand beslecht dit zelf.' },
    { id: 'E_mrg', t: 'endMsg', n: 'Gemerged in GitHub', lane: 'P_carlo-lane', c: 31 },

    // Hoofdsessie: volgorde, overdracht, PR
    { id: 'H_s', t: 'startMsg', n: 'Taak Ready, go gegeven', lane: 'LN_hs', c: 0 },
    { id: 'T_wt', t: 'task', n: 'Taak op in-progress; worktree en branch maken', lane: 'LN_hs', c: 1, doc: 'Taakbestand van todo naar in-progress in docs/backlog/. Worktree buiten de hoofdcheckout (worktree-lifecycle, V22).' },
    { id: 'T_tb', t: 'task', n: 'Taakbrief letterlijk opslaan als task-brief.md', lane: 'LN_hs', c: 4, doc: 'De hoofdsessie schrijft de brief niet zelf om; zij bewaart het eindbericht van de task-planner.' },
    { id: 'P_and', t: 'and', n: 'Toetsen parallel', lane: 'LN_hs', c: 10 },
    { id: 'J_and', t: 'and', n: 'Alle verdicts binnen', lane: 'LN_hs', c: 12 },
    { id: 'X_ver', t: 'xor', n: 'Verdict?', lane: 'LN_hs', c: 13, doc: 'G-06. Eén BLOCKER of MAJOR geeft REQUEST_CHANGES. Alleen MINOR of NIT geeft APPROVE_WITH_REMARKS; de opmerkingen gaan als carry-over mee. Geen verdict zonder bewijs.' },
    { id: 'XF', t: 'xor', n: 'Eerste goedgekeurde taak?', lane: 'LN_hs', c: 14, doc: 'A11. De eerste push en de draft-PR volgen direct na de eerste goedgekeurde taak.' },
    { id: 'PR0', t: 'task', n: 'Draft-PR openen', lane: 'LN_hs', c: 16, doc: 'Skill pr-lifecycle. De hoofdsessie doet dit; er is geen aparte pr-manager (besluit 14).' },
    { id: 'X_more', t: 'xor', n: 'Nog taken in de feature?', lane: 'LN_hs', c: 17 },
    { id: 'DRF', t: 'task', n: 'Draft-PR op ready; Feature Brief in de PR', lane: 'LN_hs', c: 26, doc: 'G-11 en A12. Alleen als gates, feature-review, Atlas-toets en CI groen zijn.' },
    { id: 'M_pr', t: 'throwMsg', n: 'PR klaar melden aan Carlo', lane: 'LN_hs', c: 27 },
    { id: 'H_rw', t: 'task', n: 'Rework-taak toevoegen (gelabeld, binnen scope)', lane: 'LN_hs', c: 31, doc: 'Hoogstens 3 rondes per feature; daarna escalatie naar Carlo.' },
    { id: 'H_done', t: 'catchMsg', n: 'Gemerged', lane: 'LN_hs', c: 32 },
    { id: 'E_ok', t: 'end', n: 'Taakbestand naar done; worktree opruimen', lane: 'LN_hs', c: 33, doc: 'Opruimen alleen als de worktree schoon is (worktree-lifecycle).' },

    // task-planner
    { id: 'TP_brief', t: 'task', n: 'Taakbrief opstellen en Definition of Ready toetsen', lane: 'LN_tp', c: 2, doc: 'Kiest ook de bouwer (Neo, Neo-licht of Neo-diep) en de skills.' },
    { id: 'X_dor', t: 'xor', n: 'Voldoet aan DoR?', lane: 'LN_tp', c: 3 },
    { id: 'E_dor', t: 'endEsc', n: 'Niet Ready: terug naar backlog-regie (Carlo)', lane: 'LN_tp', c: 4 },

    // Trace
    { id: 'TR_plan', t: 'task', n: 'Testplan per acceptatiecriterium, vóór de code', lane: 'LN_tr', c: 5, doc: 'G-04. Trace schrijft het plan en de testcode; de bouwer schrijft geen testplan.' },
    { id: 'TR_test', t: 'task', n: 'Testrapport per AC met bewijs (PASS of FAIL)', lane: 'LN_tr', c: 11, doc: 'G-06. Geen PASS zonder testnaam, logverwijzing of bestand:regel.' },

    // simplicity-guard
    { id: 'X_tpl', t: 'xor', n: 'Testplan goedgekeurd?', lane: 'LN_sg', c: 6, doc: 'G-04. Hoogstens 2 rondes; daarna de hoofdsessie.' },
    { id: 'SG_code', t: 'task', n: 'Taak en diff toetsen op scope en overengineering', lane: 'LN_sg', c: 11, doc: 'SCHRAPPEN, VEREENVOUDIGEN, RECHTVAARDIGEN of OK. Onaantastbare eisen schrapt hij nooit.' },

    // Neo
    { id: 'NEO_code', t: 'task', n: 'Bouwen: tests eerst, dunne slices, commits in de worktree', lane: 'LN_neo', c: 7, doc: 'Neo reviewt zijn eigen werk niet formeel. Herstel na afkeuring gaat met dezelfde toetsers opnieuw.' },

    // Scripts
    { id: 'GR_run', t: 'service', n: 'Gate-runner: lint, types, build, tests, secret-scan, dekking', lane: 'LN_scr', c: 8, doc: 'G-05. Alleen meten: groen of rood.' },
    { id: 'X_gr', t: 'xor', n: 'Groen?', lane: 'LN_scr', c: 9 },
    { id: 'RB0', t: 'script', n: 'Lokaal rebasen op origin/slice_1; eerste push', lane: 'LN_scr', c: 15, doc: 'A11. Alleen vóór de eerste push; daarna geen rebase en geen force.' },
    { id: 'RB', t: 'script', n: 'Rebase op slice_1 en push (rebase-push)', lane: 'LN_scr', c: 22, doc: 'Pre-push-modus van rebase-push. Pushen met gewone commits, geen force.' },
    { id: 'X_rb', t: 'xor', n: 'Rebase schoon?', lane: 'LN_scr', c: 23 },

    // Sentinel
    { id: 'SEN_rev', t: 'task', n: 'Taakreview: correctheid, security, eisen (P0 tot P3)', lane: 'LN_sen', c: 11, doc: 'G-06. Schrijft alleen het eigen rapport op het pad van de hoofdsessie.' },
    { id: 'SEN_f', t: 'task', n: 'Feature-review over alle taken', lane: 'LN_sen', c: 20, doc: 'G-10. Incrementeel vanaf de laatst goedgekeurde commit; over de hele feature.' },
    { id: 'X_sf', t: 'xor', n: 'Feature goedgekeurd?', lane: 'LN_sen', c: 21, doc: 'Zonder open MINOR of NIT voor APPROVE. Hoogstens 3 herstelrondes.' },

    // Atlas
    { id: 'ATL_f', t: 'task', n: 'Feature toetsen aan plan (altijd op feature-niveau)', lane: 'LN_atl', c: 18, doc: 'G-08. Verdict CONFORM, DEVIATION_MINOR, DEVIATION_MAJOR of PLAN_GAP.' },
    { id: 'X_atl', t: 'xor', n: 'Conform?', lane: 'LN_atl', c: 19 },
    { id: 'E_pw', t: 'endEsc', n: 'Planafwijking: naar Carlo (Decision Inbox)', lane: 'LN_atl', c: 20, doc: 'De loop beslist nooit over het plan. Hervatten via Loop 1.' },

    // GitHub en CI
    { id: 'CI', t: 'service', n: 'CI draait op de branch', lane: 'LN_gh', c: 24, doc: 'G-11. Alleen ready bij groene CI.' },
    { id: 'X_ci', t: 'xor', n: 'CI groen?', lane: 'LN_gh', c: 25 },
  ],
  flows: [
    { f: 'C_go', t: 'H_s', m: true, n: 'go' },
    { f: 'H_s', t: 'T_wt' }, { f: 'T_wt', t: 'TP_brief' }, { f: 'TP_brief', t: 'X_dor' },
    { f: 'X_dor', t: 'E_dor', n: 'nee' }, { f: 'X_dor', t: 'T_tb', n: 'ja' },
    { f: 'T_tb', t: 'TR_plan' }, { f: 'TR_plan', t: 'X_tpl' },
    { f: 'X_tpl', t: 'TR_plan', n: 'afgewezen (hoogstens 2 rondes)' }, { f: 'X_tpl', t: 'NEO_code', n: 'goedgekeurd' },
    { f: 'NEO_code', t: 'GR_run' }, { f: 'GR_run', t: 'X_gr' },
    { f: 'X_gr', t: 'NEO_code', n: 'rood: herstelronde' }, { f: 'X_gr', t: 'P_and', n: 'groen' },
    { f: 'P_and', t: 'TR_test' }, { f: 'P_and', t: 'SG_code' }, { f: 'P_and', t: 'SEN_rev' },
    { f: 'TR_test', t: 'J_and' }, { f: 'SG_code', t: 'J_and' }, { f: 'SEN_rev', t: 'J_and' },
    { f: 'J_and', t: 'X_ver' },
    { f: 'X_ver', t: 'NEO_code', n: 'REQUEST_CHANGES, ronde 1 of 2' },
    { f: 'X_ver', t: 'E_esc', m: true, n: 'ronde 3 afgekeurd' },
    { f: 'X_ver', t: 'XF', n: 'APPROVE of APPROVE_WITH_REMARKS' },
    { f: 'XF', t: 'RB0', n: 'ja' }, { f: 'RB0', t: 'PR0' }, { f: 'PR0', t: 'X_more' }, { f: 'XF', t: 'X_more', n: 'nee' },
    { f: 'X_more', t: 'TP_brief', n: 'ja: volgende taak' }, { f: 'X_more', t: 'ATL_f', n: 'nee' },
    { f: 'ATL_f', t: 'X_atl' },
    { f: 'X_atl', t: 'E_pw', n: 'MAJOR of PLAN_GAP' }, { f: 'X_atl', t: 'SEN_f', n: 'CONFORM of MINOR' },
    { f: 'SEN_f', t: 'X_sf' },
    { f: 'X_sf', t: 'NEO_code', n: 'afgekeurd: herstel' }, { f: 'X_sf', t: 'RB', n: 'goedgekeurd' },
    { f: 'RB', t: 'X_rb' },
    { f: 'X_rb', t: 'NEO_code', n: 'conflict' }, { f: 'X_rb', t: 'CI', n: 'schoon en gepusht' },
    { f: 'CI', t: 'X_ci' },
    { f: 'X_ci', t: 'NEO_code', n: 'rood: herstel' }, { f: 'X_ci', t: 'DRF', n: 'groen' },
    { f: 'DRF', t: 'M_pr' },
    { f: 'M_pr', t: 'C_w', m: true, n: 'notificatie' },
    { f: 'C_w', t: 'C_rev' }, { f: 'C_rev', t: 'X_mrg' },
    { f: 'X_mrg', t: 'E_mrg', n: 'merge in GitHub' },
    { f: 'X_mrg', t: 'H_rw', m: true, n: 'wijzigingen gevraagd' },
    { f: 'H_rw', t: 'TP_brief', n: 'nieuwe taak' },
    { f: 'E_mrg', t: 'H_done', m: true, n: 'gemerged' },
    { f: 'H_done', t: 'E_ok' },
  ],
};
