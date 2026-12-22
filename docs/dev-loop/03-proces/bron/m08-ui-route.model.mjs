// UI-route (R13): alleen bij ui_impact minor of major; binnen het design system van Carlo. Regels: 07-design-en-stacks (pakket 2), G-09.
export default {
  id: 'm08-ui-route', title: 'UI-route: ontwerp goedkeuren vóór bouwen', laneH: 140,
  pools: [{ id: 'P_ui', name: 'UI-route', lanes: [
    { id: 'LN_orch', name: 'Orchestratie en task-planner' }, { id: 'LN_ui', name: 'ui-designer' }, { id: 'LN_carlo', name: 'Carlo' }, { id: 'LN_dev', name: 'developer' }, { id: 'LN_dr', name: 'design-reviewer' }] }],
  nodes: [
    { id: 'S', t: 'start', n: 'Taak met ui_impact minor of major', lane: 'LN_orch', c: 0 },
    { id: 'X_ds', t: 'xor', n: 'Design system goedgekeurd?', lane: 'LN_orch', c: 1 },
    { id: 'E_blok', t: 'endEsc', n: 'Blocked: design system ontbreekt', lane: 'LN_orch', c: 1, dy: 55, lp: 'r', doc: 'Hervatten zodra Carlo het design system goedkeurt (de orchestratie pakt de taak dan opnieuw op). Verzoek staat al bij de planning in de Decision Inbox. Carlo maakt het design system zelf.' },
    { id: 'T_br', t: 'script', n: 'Design brief schrijven', lane: 'LN_orch', c: 2 },
    { id: 'T_ont', t: 'task', n: 'Ontwerp maken binnen het design system', lane: 'LN_ui', c: 3, doc: 'Wijzigt het design system nooit; alleen een voorstel.' },
    { id: 'X_maj', t: 'xor', n: 'major?', lane: 'LN_ui', c: 4 },
    { id: 'T_goed', t: 'user', n: 'Ontwerp goedkeuren (screenshots per viewport)', lane: 'LN_carlo', c: 5, doc: 'Gate G-09. Hoogstens 3 rondes, daarna escalatie. Vraagt een a11y-blocker van de design-reviewer een ontwerpwijziging, dan gaat het terug naar het ontwerp, niet naar de bouw.' },
    { id: 'X_ok', t: 'xor', n: 'Akkoord?', lane: 'LN_carlo', c: 6 },
    { id: 'T_bouw', t: 'task', n: 'Bouwen volgens goedgekeurd ontwerp', lane: 'LN_dev', c: 7 },
    { id: 'T_gate', t: 'service', n: 'UI-gates: a11y, 3 viewports, console, budget', lane: 'LN_orch', c: 8 },
    { id: 'T_dr', t: 'task', n: 'Design review en screenshots voor en na', lane: 'LN_dr', c: 9 },
    { id: 'X_dr', t: 'xor', n: 'Verdict?', lane: 'LN_dr', c: 10 },
    { id: 'E_ok', t: 'end', n: 'Terug naar taakcyclus', lane: 'LN_dr', c: 11 },
  ],
  flows: [
    { f: 'S', t: 'X_ds' }, { f: 'X_ds', t: 'E_blok', n: 'nee' }, { f: 'X_ds', t: 'T_br', n: 'ja' }, { f: 'T_br', t: 'T_ont', n: 'design brief' }, { f: 'T_ont', t: 'X_maj' },
    { f: 'X_maj', t: 'T_goed', n: 'ja' }, { f: 'X_maj', t: 'T_bouw', n: 'minor: voor en na in Feature Brief' }, { f: 'T_goed', t: 'X_ok' },
    { f: 'X_ok', t: 'T_bouw', n: 'ja' }, { f: 'X_ok', t: 'T_ont', n: 'nee, hoogstens 3 rondes' },
    { f: 'T_bouw', t: 'T_gate' }, { f: 'T_gate', t: 'T_dr' }, { f: 'T_dr', t: 'X_dr' }, { f: 'X_dr', t: 'E_ok', n: 'APPROVE' }, { f: 'X_dr', t: 'T_bouw', n: 'REQUEST_CHANGES (L3)' },
  ],
};
