// L3: herstelronde (rework) met teller, escalatie en infrastructuurfouten buiten de teller. Regels: G-06, G-07.
export default {
  id: 'm04-herstelronde', title: 'L3 Herstelronde', laneH: 120,
  pools: [{ id: 'P_l3', name: 'Herstelronde', lanes: [
    { id: 'LN_orch', name: 'Orchestratie' }, { id: 'LN_dev', name: 'developer' }, { id: 'LN_toets', name: 'testers en reviewers' }, { id: 'LN_carlo', name: 'Carlo' }] }],
  nodes: [
    { id: 'S', t: 'start', n: 'Taak afgekeurd (FAIL, REQUEST_CHANGES)', lane: 'LN_orch', c: 0 },
    { id: 'T_tel', t: 'script', n: 'Ronde tellen (state.json)', lane: 'LN_orch', c: 1, doc: 'Gate G-07. Een crash, time-out of tekort aan geheugen of tokens telt niet mee; na 3 herplanningen van dezelfde stap escalatie.' },
    { id: 'X_max', t: 'xor', n: 'Ronde hoogstens 3?', lane: 'LN_orch', c: 2 },
    { id: 'T_fix', t: 'task', n: 'Bevindingen oplossen (ronde 3: zwaarder model binnen goedgekeurde grens)', lane: 'LN_dev', c: 2 },
    { id: 'B_inf', t: 'bError', n: 'Crash, geheugen of tokens', on: 'T_fix', bx: 44 },
    { id: 'B_tim', t: 'bTimer', n: 'Time-out of budget', on: 'T_fix', bx: -44, doc: 'Standaard 30 minuten per stap en een budget per taak; waarden worden in de pilot gekalibreerd' },
    { id: 'T_her', t: 'script', n: 'Opnieuw inplannen (telt niet mee)', lane: 'LN_toets', c: 4 },
    { id: 'T_gate', t: 'service', n: 'Gate-runner draaien', lane: 'LN_orch', c: 4 },
    { id: 'T_toets', t: 'task', n: 'Opnieuw testen en reviewen (dezelfde toetsers, niet de bouwer)', lane: 'LN_toets', c: 5 },
    { id: 'X_ok', t: 'xor', n: 'Goedgekeurd?', lane: 'LN_toets', c: 6 },
    { id: 'E_ok', t: 'end', n: 'Terug naar taakcyclus', lane: 'LN_toets', c: 7 },
    { id: 'T_sam', t: 'task', n: 'Samenvatting en aanbeveling maken', lane: 'LN_orch', c: 3, doc: 'Wat is geprobeerd, wat faalt, aanbevolen keuze.' },
    { id: 'T_besl', t: 'user', n: 'Escalatie beslissen', lane: 'LN_carlo', c: 3 },
    { id: 'X_besl', t: 'xor', n: 'Besluit?', lane: 'LN_carlo', c: 4 },
    { id: 'E_plan', t: 'endEsc', n: 'Uitgang: planwijziging (Loop 1)', lane: 'LN_carlo', c: 5, dy: -30 },
    { id: 'E_stop', t: 'end', n: 'Uitgang: taak gestopt', lane: 'LN_carlo', c: 5, dy: 34 },
  ],
  flows: [
    { f: 'S', t: 'T_tel' }, { f: 'T_tel', t: 'X_max' }, { f: 'X_max', t: 'T_fix', n: 'ja' }, { f: 'X_max', t: 'T_sam', n: 'nee: ronde 4' },
    { f: 'T_fix', t: 'T_gate', n: 'dev-report.md' }, { f: 'B_inf', t: 'T_her' }, { f: 'B_tim', t: 'T_her' }, { f: 'T_her', t: 'T_fix' },
    { f: 'T_gate', t: 'T_toets' }, { f: 'T_toets', t: 'X_ok' }, { f: 'X_ok', t: 'E_ok', n: 'ja' }, { f: 'X_ok', t: 'T_tel', n: 'nee' },
    { f: 'T_sam', t: 'T_besl', n: 'Decision Inbox' }, { f: 'T_besl', t: 'X_besl' }, { f: 'X_besl', t: 'T_fix', n: 'extra ronde met opdracht (buiten de teller)' }, { f: 'X_besl', t: 'E_plan', n: 'plan wijzigen' }, { f: 'X_besl', t: 'E_stop', n: 'stoppen' },
  ],
};
