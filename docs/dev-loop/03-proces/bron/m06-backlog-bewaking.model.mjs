// Backlog-bewaking (R17): voorraadgestuurd, vervangt weekmoment en dagstart als vragend moment. Regels: 06-backlog-en-vragen.
export default {
  id: 'm06-backlog-bewaking', title: 'Backlog-bewaking', laneH: 150,
  pools: [{ id: 'P_bk', name: 'Backlog-bewaking', lanes: [
    { id: 'LN_scr', name: 'Script' }, { id: 'LN_pl', name: 'atlas en task-planner' }, { id: 'LN_rep', name: 'status-reporter' }, { id: 'LN_carlo', name: 'Carlo' }] }],
  nodes: [
    { id: 'S', t: 'start', n: 'Taak afgerond of Ready-voorraad gewijzigd', lane: 'LN_scr', c: 0 },
    { id: 'T_met', t: 'service', n: 'Metrics berekenen (runway, dekking, afwijkingen)', lane: 'LN_scr', c: 1 },
    { id: 'X_dr', t: 'xor', n: 'Drempel overschreden?', lane: 'LN_scr', c: 2, doc: 'Gate G-14.' },
    { id: 'E_geen', t: 'end', n: 'Niets doen', lane: 'LN_scr', c: 2, dy: -52, lp: 'r' },
    { id: 'X_open', t: 'xor', n: 'Verzoek al open?', lane: 'LN_scr', c: 3 },
    { id: 'E_afk', t: 'end', n: 'Afkoeling: wachten (stijgt de urgentie, dan werkt het script het open item bij)', lane: 'LN_scr', c: 4 },
    { id: 'T_cov', t: 'task', n: 'Plandekking beoordelen', lane: 'LN_pl', c: 4 },
    { id: 'T_dor', t: 'task', n: 'Omvang en Definition of Ready beoordelen', lane: 'LN_pl', c: 5 },
    { id: 'T_br', t: 'task', n: 'Advies bundelen in één Decision Inbox-item', lane: 'LN_rep', c: 6, doc: 'Beslisladder: niets, verfijnen, uitbreiden binnen plan, nieuw slice-plan, pauzeren.' },
    { id: 'X_urg', t: 'xor', n: 'Urgentie rood?', lane: 'LN_rep', c: 7 },
    { id: 'T_push', t: 'service', n: 'Actief melden (buiten rustige uren niet)', lane: 'LN_rep', c: 8 },
    { id: 'T_besl', t: 'user', n: 'Beslissen (niet-blokkerend, met aanbeveling)', lane: 'LN_carlo', c: 8 },
    { id: 'X_bes', t: 'xor', n: 'Besluit?', lane: 'LN_carlo', c: 9 },
    { id: 'E_niets', t: 'end', n: 'Niets, verfijnen of binnen plan uitbreiden', lane: 'LN_carlo', c: 10, dy: -45 },
    { id: 'E_l1', t: 'endMsg', n: 'Nieuw slice-plan: Loop 1 starten', lane: 'LN_carlo', c: 10, dy: 45 },
    { id: 'E_pz', t: 'end', n: 'Loop pauzeren', lane: 'LN_carlo', c: 12, dy: -45 },
    { id: 'W_cond', t: 'catchMsg', n: 'Voorwaarde bereikt', lane: 'LN_carlo', c: 12, dy: 45 },
  ],
  flows: [
    { f: 'S', t: 'T_met' }, { f: 'T_met', t: 'X_dr' }, { f: 'X_dr', t: 'E_geen', n: 'nee' }, { f: 'X_dr', t: 'X_open', n: 'ja' },
    { f: 'X_open', t: 'E_afk', n: 'ja' }, { f: 'X_open', t: 'T_cov', n: 'nee' }, { f: 'T_cov', t: 'T_dor' }, { f: 'T_dor', t: 'T_br' }, { f: 'T_br', t: 'X_urg' },
    { f: 'X_urg', t: 'T_push', n: 'ja' }, { f: 'X_urg', t: 'T_besl', n: 'nee' }, { f: 'T_push', t: 'T_besl' }, { f: 'T_besl', t: 'X_bes' },
    { f: 'X_bes', t: 'E_niets', n: 'niets' }, { f: 'X_bes', t: 'E_l1', n: 'plan' }, { f: 'X_bes', t: 'E_pz', n: 'pauze' }, { f: 'X_bes', t: 'W_cond', n: 'later' }, { f: 'W_cond', t: 'T_met' },
  ],
};
