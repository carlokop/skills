// L0: van idee tot merge en release, in bedrijfstaal. Regels: 04-gates, G-01, G-02, G-12, G-13.
export default {
  id: 'm01-bedrijfsproces', title: 'L0 Bedrijfsproces',
  pools: [{ id: 'P_l0', name: 'Ontwikkelproces', lanes: [
    { id: 'LN_plan', name: 'Analyse en planning' }, { id: 'LN_bouw', name: 'Bouwen' }, { id: 'LN_carlo', name: 'Carlo' }, { id: 'LN_rel', name: 'Release' }] }],
  nodes: [
    { id: 'S_wens', t: 'start', n: 'Wens of project', lane: 'LN_plan', c: 0, dy: -28 },
    { id: 'S_drempel', t: 'startMsg', n: 'Nieuw slice-plan besloten (m06)', lane: 'LN_plan', c: 0, dy: 34, doc: 'Pas nadat Carlo in de backlog-bewaking koos voor een nieuw slice-plan (G-14). De bewaking start Loop 1 nooit zelf.' },
    { id: 'T_loop1', t: 'call', n: 'Analyseren, plannen en slices maken (Loop 1)', lane: 'LN_plan', c: 1, doc: 'Ongewijzigd, behalve het triggermechanisme (loop1-wijzigingsvoorstel.md).' },
    { id: 'T_eenv', t: 'task', n: 'Plan op eenvoud toetsen', lane: 'LN_plan', c: 2, doc: 'Plan-eenvoudscheck (06 par. 7), door een andere agent dan de opsteller.' },
    { id: 'T_slices', t: 'user', n: 'Slice-plan en eenvoudscheck goedkeuren', lane: 'LN_carlo', c: 3, doc: 'Items gaan van Draft naar Ready. G-01.' },
    { id: 'T_poort', t: 'user', n: 'Development starten?', lane: 'LN_carlo', c: 4, doc: 'Startpoort G-02. Zonder go start niets.' },
    { id: 'S_zelf', t: 'startMsg', n: 'Carlo start zelf', lane: 'LN_carlo', c: 5, dy: -38, lp: 't', doc: 'Expliciet commando voor een of meer features.' },
    { id: 'X_go', t: 'xor', n: 'Go?', lane: 'LN_bouw', c: 5, dy: -20 },
    { id: 'E_wacht', t: 'end', n: 'Later of eerst aanpassen: alles blijft Ready, niets start', lane: 'LN_bouw', c: 4, dy: -20 },
    { id: 'T_bouw', t: 'call', n: 'Features bouwen (L1, per feature een worktree)', lane: 'LN_bouw', c: 6 },
    { id: 'B_esc', t: 'bEsc', n: 'Escalatie', on: 'T_bouw', bx: -30, doc: 'Planafwijking, derde herstelronde, ontwerp afkeuren: Decision Inbox.' },
    { id: 'T_besluit', t: 'user', n: 'Besluit nemen (Decision Inbox)', lane: 'LN_carlo', c: 6, dy: 8 },
    { id: 'T_pr', t: 'user', n: 'Pull request beoordelen en mergen', lane: 'LN_carlo', c: 7, doc: 'Alleen Carlo merget. G-12.' },
    { id: 'X_pr', t: 'xor', n: 'Akkoord?', lane: 'LN_carlo', c: 8 },
    { id: 'T_rel', t: 'call', n: 'Releasen naar eigen server (release-handoff, m09)', lane: 'LN_rel', c: 8, doc: 'Uitkomsten: release klaar, teruggedraaid of no-go (naar Decision Inbox), zie m09.' },
    { id: 'E_live', t: 'end', n: 'Release klaar of afgehandeld via inbox', lane: 'LN_rel', c: 9 },
  ],
  flows: [
    { f: 'S_wens', t: 'T_loop1' }, { f: 'S_drempel', t: 'T_loop1' }, { f: 'T_loop1', t: 'T_eenv' }, { f: 'T_eenv', t: 'T_slices' }, { f: 'T_slices', t: 'T_poort' },
    { f: 'T_slices', t: 'T_loop1', n: 'aanpassen' },
    { f: 'T_poort', t: 'X_go' }, { f: 'S_zelf', t: 'X_go' },
    { f: 'X_go', t: 'T_bouw', n: 'ja' }, { f: 'X_go', t: 'E_wacht', n: 'later, eerst aanpassen' },
    { f: 'T_bouw', t: 'T_pr', n: 'PR ready' }, { f: 'B_esc', t: 'T_besluit' }, { f: 'T_besluit', t: 'T_bouw', n: 'doorgaan' }, { f: 'T_besluit', t: 'T_loop1', n: 'planwijziging' },
    { f: 'T_pr', t: 'X_pr' }, { f: 'X_pr', t: 'T_rel', n: 'gemerged' }, { f: 'X_pr', t: 'T_bouw', n: 'wijzigingen' },
    { f: 'T_rel', t: 'E_live' },
  ],
};
