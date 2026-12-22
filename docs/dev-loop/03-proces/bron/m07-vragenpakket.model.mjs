// Vragenstroom (R17, R18): asynchroon, gebundeld, met standaardantwoord, nooit blokkerend voor de rest. Regels: 06-backlog-en-vragen.
export default {
  id: 'm07-vragenpakket', title: 'Vragen aan Carlo: gebundeld en asynchroon', laneH: 150,
  pools: [{ id: 'P_vr', name: 'Vragenstroom', lanes: [{ id: 'LN_ag', name: 'Agent' }, { id: 'LN_orch', name: 'Orchestratie, reporter' }, { id: 'LN_carlo', name: 'Carlo' }] }],
  nodes: [
    { id: 'S', t: 'start', n: 'Vraag of onduidelijkheid', lane: 'LN_ag', c: 0 },
    { id: 'T_zelf', t: 'task', n: 'Zelf beantwoorden uit code, docs en logboek', lane: 'LN_ag', c: 1 },
    { id: 'X_rest', t: 'xor', n: 'Nog vragen over?', lane: 'LN_ag', c: 2 },
    { id: 'E_geen', t: 'end', n: 'Doorgaan zonder vraag', lane: 'LN_ag', c: 3 },
    { id: 'T_pak', t: 'task', n: 'Vragenpakket maken: vraag, waarom, standaardantwoord, blokkerend?', lane: 'LN_orch', c: 2 },
    { id: 'T_post', t: 'service', n: 'In Decision Inbox plaatsen (vragenbudget)', lane: 'LN_orch', c: 3, doc: 'Blokkerend: alleen de afhankelijke taak wacht, de rest bouwt door.' },
    { id: 'T_ant', t: 'user', n: 'Pakket beantwoorden of laten staan', lane: 'LN_carlo', c: 4, doc: 'Gate G-15. Reactievenster: standaard 1 werkdag (kalibreren in de pilot). Een later antwoord op een geblokkeerde vraag gaat in het besluitenlogboek en hervat de taak.' },
    { id: 'X_ant', t: 'xor', n: 'Beantwoord?', lane: 'LN_carlo', c: 5 },
    { id: 'X_risk', t: 'xor', n: 'Risicovol of onomkeerbaar? (per vraag)', lane: 'LN_orch', c: 6, doc: 'Beoordeeld per vraag door task-planner of atlas volgens de risico-triggers, niet door de vragende agent. Een later verworpen aanname: werk dat erop rustte wordt herzien (Decision Inbox).' },
    { id: 'E_blok', t: 'endEsc', n: 'Blijft blokkeren, rood melden', lane: 'LN_orch', c: 7, dy: -48 },
    { id: 'T_aan', t: 'task', n: 'Doorgaan op standaardantwoord, markeren als aanname', lane: 'LN_orch', c: 7, dy: 48, doc: 'Alleen bij niet-risicovolle, omkeerbare beslissingen.' },
    { id: 'T_log', t: 'task', n: 'Besluit in besluitenlogboek vastleggen', lane: 'LN_orch', c: 10 },
    { id: 'E_ok', t: 'end', n: 'Niets wordt twee keer gevraagd', lane: 'LN_orch', c: 11 },
    { id: 'S2', t: 'startMsg', n: 'Carlo start zelf een sessie', lane: 'LN_carlo', c: 8, dy: -38 },
    { id: 'C_grill', t: 'call', n: 'Interactief grillen (design system, slice-plan)', lane: 'LN_carlo', c: 9, dy: -38 },
  ],
  flows: [
    { f: 'S', t: 'T_zelf' }, { f: 'T_zelf', t: 'X_rest' }, { f: 'X_rest', t: 'E_geen', n: 'nee' }, { f: 'X_rest', t: 'T_pak', n: 'ja' },
    { f: 'T_pak', t: 'T_post' }, { f: 'T_post', t: 'T_ant' }, { f: 'T_ant', t: 'X_ant' },
    { f: 'X_ant', t: 'T_log', n: 'ja' }, { f: 'X_ant', t: 'X_risk', n: 'nee, geen reactie' },
    { f: 'X_risk', t: 'E_blok', n: 'ja' }, { f: 'X_risk', t: 'T_aan', n: 'nee' }, { f: 'T_aan', t: 'T_log' },
    { f: 'T_log', t: 'E_ok' }, { f: 'S2', t: 'C_grill' }, { f: 'C_grill', t: 'T_log' },
  ],
};
