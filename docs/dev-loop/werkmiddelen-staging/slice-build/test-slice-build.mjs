// Droogtest van de besturing: nepagents, geen netwerk. Gebruik: node test-slice-build.mjs
import { readFileSync } from 'node:fs'
import assert from 'node:assert/strict'
const src = readFileSync(new URL('./slice-build.js', import.meta.url), 'utf8').replace('export const meta', 'const meta')
const run = (args, fake) => {
  const calls = []
  const types = {}, prompts = {}
  const agent = async (p, o) => { calls.push(o.label); types[o.label] = o.agentType; prompts[o.label] = p; const x = await fake(o.label, calls, p)
    // Een nepreview zonder telling krijgt de telling die bij zijn bevindingen hoort.
    return x && x.bevindingen && o.label.startsWith('review-') ? { verwacht: x.bevindingen.length, verwacht_hoog: x.bevindingen.filter((b) => /P0|P1/.test(b.prioriteit)).length, ...x } : x }
  const parallel = (ts) => Promise.all(ts.map((t) => t()))
  return new Function('args', 'agent', 'parallel', 'phase', 'log', `return (async()=>{${src}})()`)(args, agent, parallel, () => {}, () => {}).then((r) => ({ r, calls, types, prompts }))
}
const HEAD = 'a'.repeat(40), RS = 'abc1235'
const A = { slice: 'F2', key: 'FC-6', basisbranch: 'master', repo: 'o/r', werkmap: '/w', hoofdworktree: '/h', basis: 'abc1234',
  gates: ['suite=npm test', 'secret_scan=gitleaks git --redact --no-banner .'], gates_snel: ['suite=npm test'] }
const ok = (l, c) => l.startsWith('neo-fix') ? { ok: true, commits: ['f'], gates_uitslag: 'groen', productvraag: '', opmerking: '', diep_nodig: false, diep_reden: '' } : ({
  'preflight': { ok: true, reden: '', spec_sha: 's', regels_schatting: 5000, stack: 'nextjs', acs: ['AC-01.1 t/m AC-01.2 (groep zoals de preflight die levert)'], werkpakketten: [{ id: 'WP1', titel: 't', ui: false, aanpak: 'standaard' }], productvragen: [] },
  'trace-rood': { ok: true, ran_red: true, red_sha: RS, bestanden: ['tests/unit/a.test.ts'], per_ac: [{ ac: 'AC-01.1', test: 'a' }, { ac: 'AC-01.2', test: 'b' }], opmerking: '' },
  'neo-WP1': { ok: true, commits: ['c'], gates_uitslag: 'groen', productvraag: '', opmerking: '', diep_nodig: false, diep_reden: '' },
  'gates': { uitslag: 'GROEN', fouten: [], logmap: '' },
  'gate-proef': { uitslag: 'GROEN', fouten: [], logmap: '' },
  'rood-paden': { ontbreekt: [] },
  'feiten': { fout: '', aantal_feiten: 0, feiten: [] },
  'guard': { fout: '', aantal_feiten: 0, feiten: [], extra: [] },
  'basis': { gemerged: false, conflict: false },
  'ac-rest': { per_ac: [{ ac: 'AC-01.1', uitslag: 'PASS', bewijs: 'x' }, { ac: 'AC-01.2', uitslag: 'PASS', bewijs: 'x' }] },
  'slice-pr': { ok: true, nummer: 7, head: HEAD, regels: 500, parts: 2, reden: '' },
  'review-code': { verdict: 'approved', head: HEAD, review_url: '', bevindingen: [{ prioriteit: 'P3', titel: 't', bestand: 'f', regel: 1 }], vragen: [] },
  'review-security': { verdict: 'approved', head: HEAD, review_url: '', bevindingen: [], vragen: [] },
  'ci': { ci: 'groen', details: '' },
  'ci-herhaling': { ci: 'groen', details: '' },
}[l])

let { r, calls } = await run(A, ok)
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.open_p2_p3.length, 1); assert.equal(r.fixrondes, 0)

// afzwakken: twee fixrondes, daarna geblokkeerd
;({ r } = await run(A, (l, c) => (l === 'feiten' ? { fout: '', aantal_feiten: 1, feiten: [{ id: 'F1', soort: 'skip_of_only', bestand: 'tests/unit/b.test.ts', pakket: '' }] } : l === 'guard' ? { fout: '', aantal_feiten: 1, feiten: [{ id: 'F1', oordeel: 'afgezwakt', soort: 'herstelbaar', wat: 'skip', waar: 'a.test.ts', bron: '' }], extra: [] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /2 fixrondes/)

// ONZEKER telt als FAIL
;({ r } = await run(A, (l, c) => (l.startsWith('ac-') ? { per_ac: [{ ac: 'AC-01.1', uitslag: 'ONZEKER', bewijs: '' }, { ac: 'AC-01.2', uitslag: 'PASS', bewijs: '' }] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD')

// incomplete: geen fix, wel melding
;({ r, calls } = await run(A, (l, c) => (l === 'review-security' ? { verdict: 'incomplete', head: HEAD, review_url: '', bevindingen: [], vragen: [] } : ok(l, c))))
assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.ok(!calls.some((x) => x.startsWith('neo-fix')))

// changes: één fix, daarna approved
let n = 0
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' && n++ === 0 ? { verdict: 'changes', head: HEAD, review_url: '', bevindingen: [{ prioriteit: 'P1', titel: 'x', bestand: 'f', regel: 1 }], vragen: [] } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1)

// productvraag stopt de run; rode tests zonder dekking blokkeren
;({ r } = await run(A, (l, c) => (l === 'neo-WP1' ? { ok: false, commits: [], gates_uitslag: '', productvraag: 'welke kleur?', opmerking: '' } : ok(l, c))))
assert.equal(r.status, 'WACHT_OP_CARLO')
;({ r } = await run(A, (l, c) => (l === 'trace-rood' ? { ...ok(l), per_ac: [] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'rood')
// gate-proef INFRA: stop vóór rood en bouw; geen enkele Opus- of bouwagent draait
;({ r, calls } = await run(A, (l, c) => (l === 'gate-proef' ? { uitslag: 'INFRA', fouten: ['allowlist'], logmap: '' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'gate-proef'); assert.ok(!calls.includes('trace-rood') && !calls.some((x) => x.startsWith('ac-')))

// gates INFRA in de controle: direct stoppen, AC-verificatie draait niet
;({ r, calls } = await run(A, (l, c) => (l === 'gates' ? { uitslag: 'INFRA', fouten: ['.devloop ontbreekt'], logmap: '' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'gates'); assert.ok(!calls.some((x) => x.startsWith('ac-')))

// time-out: één herhaling, daarna groen
let m = 0
;({ r, calls } = await run(A, (l, c) => (l === 'gates' && m++ === 0 ? { uitslag: 'INFRA', fouten: ['time-out'], logmap: '' } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(calls.filter((x) => x.startsWith('ac-')).length, 1)

// gates ROOD: AC-verificatie slaat over tot de fix is gedaan
let k = 0
;({ r, calls } = await run(A, (l, c) => (l === 'gates' && k++ === 0 ? { uitslag: 'ROOD', fouten: ['lint'], logmap: '' } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1); assert.equal(calls.filter((x) => x.startsWith('ac-')).length, 1)
// P1 bij verdict approved: toch een fixronde, daarna door
let p = 0
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' && p++ === 0 ? { verdict: 'approved', head: HEAD, review_url: '', bevindingen: [{ prioriteit: 'P1', titel: 'x', bestand: 'f', regel: 1 }], vragen: [] } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1); assert.ok(calls.some((x) => x.startsWith('neo-fix')))

// P1 blijft na twee fixrondes: geblokkeerd, niet klaar
;({ r } = await run(A, (l, c) => (l === 'review-code' ? { verdict: 'approved', head: HEAD, review_url: '', bevindingen: [{ prioriteit: 'P1', titel: 'x', bestand: 'f', regel: 1 }], vragen: [] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /2 fixrondes/)

const REVOK = (t, extra = {}) => ({ verdict: 'approved', head: HEAD, review_url: '', bevindingen: [], vragen: [], verzoek_tijd: 't', parts: 0, melding: '', fout_soort: 'geen', ...extra })
// volgorde: CI vóór de reviews, codereview vóór securityreview, nooit parallel
;({ r, calls } = await run(A, ok))
assert.ok(calls.indexOf('ci') < calls.indexOf('review-code') && calls.indexOf('review-code') < calls.indexOf('review-security'))
// geen 2000-regelstop (schatting 5000 loopt door) en wp_aantal in het resultaat; meer dan 10 werkpakketten blokkeert
assert.equal(r.wp_aantal, 1)
const wp11 = Array.from({ length: 11 }, (_, i) => ({ id: `WP${i}`, titel: 't', ui: false, aanpak: 'standaard' }))
;({ r } = await run(A, (l, c) => (l === 'preflight' ? { ...ok(l), werkpakketten: wp11 } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'preflight')
// code changes: securityreview draait niet
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' ? REVOK('code', { verdict: 'changes', bevindingen: [{ prioriteit: 'P1', titel: 'x', bestand: 'f', regel: 1 }] }) : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.ok(!calls.includes('review-security'))
// rode CI: fixronde binnen MAX_FIX, reviews pas daarna; geen reviews zolang CI rood is
let q = 0
;({ r, calls } = await run(A, (l, c) => ((l === 'ci' || l === 'ci-herhaling') && q++ < 2 ? { ci: 'rood', details: 'lint' } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1); assert.ok(calls.indexOf('neo-fix-ci') < calls.indexOf('review-code'))
q = 0
const ciRes = await run(A, (l, c) => ((l === 'ci' || l === 'ci-herhaling') && q++ < 2 ? { ci: 'rood', details: 'lint' } : ok(l, c)))
assert.equal(ciRes.types['neo-fix-ci'], 'neo:neo-diep')
// flaky check: één herhaling groen, geen fixronde, flaky gemeld
q = 0
;({ r } = await run(A, (l, c) => (l === 'ci' && q++ === 0 ? { ci: 'rood', details: 'e2e' } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 0); assert.deepEqual(r.flaky, ['e2e'])
// hangende CI na herstart: geblokkeerd, geen review
;({ r, calls } = await run(A, (l, c) => (l.startsWith('ci') ? { ci: 'hangt', details: '' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'ci'); assert.ok(!calls.includes('review-code'))
// fouten van Sentinel: timeout -> één nieuw verzoek; twee keer -> ESCALATIE; limit -> geen escalatie; refusal/closed -> direct ESCALATIE
q = 0
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' && q++ === 0 ? REVOK('code', { verdict: 'incomplete', fout_soort: 'timeout' }) : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(calls.filter((x) => x === 'review-code').length, 2)
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' ? REVOK('code', { verdict: 'incomplete', fout_soort: 'restart' }) : ok(l, c))))
assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(calls.filter((x) => x === 'review-code').length, 2)
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' ? REVOK('code', { verdict: 'incomplete', fout_soort: 'limit' }) : ok(l, c))))
assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(calls.filter((x) => x === 'review-code').length, 1)
for (const soort of ['refusal', 'closed']) {
  ;({ r, calls } = await run(A, (l, c) => (l === 'review-code' ? REVOK('code', { verdict: 'fout', fout_soort: soort, melding: 'nee' }) : ok(l, c))))
  assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(r.reden, soort); assert.equal(calls.filter((x) => x === 'review-code').length, 1)
}
// too_big: één nieuw verzoek; tweede too_big -> ESCALATIE met melding
q = 0
;({ r } = await run(A, (l, c) => (l === 'review-code' && q++ === 0 ? REVOK('code', { verdict: 'too_big', parts: 8 }) : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO')
;({ r } = await run(A, (l, c) => (l === 'review-code' ? REVOK('code', { verdict: 'too_big', parts: 8, melding: 'te groot' }) : ok(l, c))))
assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(r.melding, 'te groot')
// internal -> één nieuw verzoek; tijd_op en infra -> direct ESCALATIE; too_big met 15 delen -> ook één nieuw verzoek (geen maximum, B-212)
q = 0
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' && q++ === 0 ? REVOK('code', { verdict: 'fout', fout_soort: 'internal' }) : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(calls.filter((x) => x === 'review-code').length, 2)
for (const soort of ['tijd_op', 'infra']) {
  ;({ r, calls } = await run(A, (l, c) => (l === 'review-code' ? REVOK('code', { verdict: 'fout', fout_soort: soort }) : ok(l, c))))
  assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(calls.filter((x) => x === 'review-code').length, 1)
}
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' ? REVOK('code', { verdict: 'too_big', parts: 15 }) : ok(l, c))))
assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(calls.filter((x) => x === 'review-code').length, 2)
// zonder hoofdworktree: GEBLOKKEERD
;({ r } = await run({ ...A, hoofdworktree: undefined }, ok))
assert.equal(r.status, 'GEBLOKKEERD')
// AC-groepen: hoogstens 3 tegelijk, één samengevoegde lijst, ONZEKER in een groep blokkeert
let actief = 0, piek = 0
const grp = Array.from({ length: 7 }, (_, i) => ({ naam: `g${i}`, acs: i === 0 ? ['AC-01.1', 'AC-01.2'] : [] }))
;({ r, calls } = await run(A, async (l, c) => {
  if (l === 'preflight') return { ...ok(l), ac_groepen: grp.map((g, i) => ({ naam: g.naam, acs: i === 0 ? ['AC-01.1'] : i === 1 ? ['AC-01.2'] : [`AC-09.${i}`] })), acs: ['AC-01.1', 'AC-01.2', ...[2,3,4,5,6].map((i) => `AC-09.${i}`)] }
  if (l === 'trace-rood') return { ...ok(l), per_ac: ['AC-01.1', 'AC-01.2', ...[2,3,4,5,6].map((i) => `AC-09.${i}`)].map((ac) => ({ ac, test: 't' })) }
  if (l.startsWith('ac-')) { actief++; piek = Math.max(piek, actief); await new Promise((res) => setTimeout(res, 5)); actief--; const n = l.slice(3); return { per_ac: n === 'g0' ? [{ ac: 'AC-01.1', uitslag: 'PASS', bewijs: '' }] : n === 'g1' ? [{ ac: 'AC-01.2', uitslag: 'PASS', bewijs: '' }] : [{ ac: `AC-09.${n.slice(1)}`, uitslag: 'PASS', bewijs: '' }] } }
  return ok(l, c)
}))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.ok(piek >= 2 && piek <= 3, `piek ${piek}`); assert.equal(calls.filter((x) => x.startsWith('ac-')).length, 7)
// vervolg vanaf bouw: geen gate-proef en geen rode tests; vanaf review: geen controle, wel PR
;({ r, calls } = await run({ ...A, vervolg: { start: 'bouw', red_sha: RS, bestanden: ['tests/unit/a.test.ts'] } }, ok))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.ok(!calls.includes('gate-proef') && !calls.includes('trace-rood') && calls.includes('neo-WP1'))
;({ r, calls } = await run({ ...A, vervolg: { start: 'review', red_sha: RS, bestanden: ['tests/unit/a.test.ts'] } }, ok))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.ok(!calls.includes('guard') && !calls.includes('neo-WP1') && calls.includes('slice-pr'))
// CHG-221: aanpak en Neo-diep
const WP2 = (aanpak) => (l, c) => (l === 'preflight' ? { ...ok(l), werkpakketten: [{ id: 'WP1', titel: 't', ui: false, aanpak }] } : ok(l, c))
let types
;({ r, calls, types } = await run(A, ok))
assert.equal(types['neo-WP1'], 'neo:neo'); assert.deepEqual(r.meting.werkpakketten, [{ id: 'WP1', aanpak: 'standaard', bouwers: ['Neo'], commits: ['c'] }])
// oordeel -> neo-diep
;({ r, calls, types } = await run(A, (l, c) => (l === 'neo-diep-WP1' ? ok('neo-WP1') : WP2('oordeel')(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(types['neo-diep-WP1'], 'neo:neo-diep'); assert.ok(!calls.includes('neo-WP1')); assert.deepEqual(r.meting.werkpakketten[0].bouwers, ['Neo-diep'])
// fixronde -> neo-diep
n = 0
;({ r, types } = await run(A, (l, c) => (l === 'review-code' && n++ === 0 ? { verdict: 'changes', head: HEAD, review_url: '', bevindingen: [{ prioriteit: 'P1', titel: 'x', bestand: 'f', regel: 1 }], vragen: [] } : ok(l, c))))
assert.equal(types['neo-fix-review'], 'neo:neo-diep'); assert.deepEqual(r.meting.fixrondes[0].bevindingen.map((x) => x.bestand), ['f'])
// vangnet: diep_nodig bij standaard -> één herstart met neo-diep, vóór productvraag
n = 0
;({ r, calls, types } = await run(A, (l, c) => (l === 'neo-WP1' ? { ok: false, commits: [], gates_uitslag: '', productvraag: 'x?', opmerking: '', diep_nodig: true, diep_reden: 'rls' } : ok(l === 'neo-diep-herstart-WP1' ? 'neo-WP1' : l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(types['neo-diep-herstart-WP1'], 'neo:neo-diep'); assert.equal(calls.filter((x) => x.startsWith('neo-diep')).length, 1); assert.deepEqual(r.meting.werkpakketten[0].bouwers, ['Neo', 'Neo-diep'])
// geen tweede herstart: Neo-diep zet zelf diep_nodig -> geblokkeerd
;({ r, calls } = await run(A, (l, c) => (l === 'neo-WP1' || l === 'neo-diep-herstart-WP1' ? { ok: false, commits: [], gates_uitslag: '', productvraag: '', opmerking: '', diep_nodig: true, diep_reden: 'rls' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(calls.filter((x) => x.startsWith('neo-diep')).length, 1)
// aanpak ontbreekt of ongeldig -> geblokkeerd, met meting
for (const a of ['', 'anders']) { ;({ r } = await run(A, WP2(a))); assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'preflight'); assert.deepEqual(r.meting.werkpakketten, []) }
// onbekende vanaf_wp -> geblokkeerd
;({ r } = await run({ ...A, vervolg: { start: 'bouw', vanaf_wp: 'WP9', red_sha: RS, bestanden: ['tests/unit/a.test.ts'] } }, ok))
assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /vanaf_wp/)
// agentType van de fixrondes controle en basis
k = 0
const ctlRes = await run(A, (l, c) => (l === 'gates' && k++ === 0 ? { uitslag: 'ROOD', fouten: ['lint'], logmap: '' } : ok(l, c)))
assert.equal(ctlRes.types['neo-fix-controle'], 'neo:neo-diep')
k = 0
const basRes = await run(A, (l, c) => (l === 'basis' && k++ === 0 ? { gemerged: false, conflict: true } : ok(l, c)))
assert.equal(basRes.types['neo-fix-basis'], 'neo:neo-diep')
// vanaf_wp geldig: alleen dat werkpakket en volgende worden gebouwd
const WP3 = [1, 2, 3].map((i) => ({ id: `WP${i}`, titel: 't', ui: false, aanpak: 'standaard' }))
;({ r, calls } = await run({ ...A, vervolg: { start: 'bouw', vanaf_wp: 'WP2', red_sha: RS, bestanden: ['tests/unit/a.test.ts'] } }, (l, c) => (l === 'preflight' ? { ...ok(l), werkpakketten: WP3 } : l.startsWith('neo-WP') ? ok('neo-WP1') : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(calls.filter((x) => x.startsWith('neo-WP')), ['neo-WP2', 'neo-WP3'])
// XS8: Neo-diep meldt zelf diep_nodig, ook met ok=true -> GEBLOKKEERD op bouw, geen tweede herstart
;({ r, calls } = await run(A, (l, c) => (l === 'neo-WP1' ? { ok: false, commits: [], gates_uitslag: '', productvraag: '', opmerking: '', diep_nodig: true, diep_reden: 'rls' } : l === 'neo-diep-herstart-WP1' ? { ok: true, commits: ['d'], gates_uitslag: 'groen', productvraag: '', opmerking: '', diep_nodig: true, diep_reden: 'nog meer' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'bouw WP1'); assert.equal(calls.filter((x) => x.startsWith('neo-diep')).length, 1)
// oordeel-werkpakket: Neo meldt niets, maar diep_nodig van Neo-diep zelf blokkeert; geen herstart
;({ r, calls } = await run(A, (l, c) => (l === 'neo-diep-WP1' ? { ok: true, commits: ['d'], gates_uitslag: 'groen', productvraag: '', opmerking: '', diep_nodig: true, diep_reden: 'x' } : WP2('oordeel')(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'bouw WP1'); assert.deepEqual(calls.filter((x) => x.startsWith('neo-')), ['neo-diep-WP1'])
// CHG-226: verplichte args met patroon; fout = GEBLOKKEERD in de preflight, vóór elke agent
const geblokt = async (args, wat) => {
  const { r, calls } = await run(args, ok)
  assert.equal(r.status, 'GEBLOKKEERD', wat); assert.equal(r.stap, 'preflight', wat); assert.deepEqual(calls, [], wat)
}
const zonder = (k) => { const a = { ...A }; delete a[k]; return a }
// basisbranch: verplicht, patroon van worktree-lifecycle (geldige_naam), geen standaardwaarde
await geblokt(zonder('basisbranch'), 'basisbranch ontbreekt')
for (const b of ['main;rm', 'a..b', 'x/', 'x.lock', 'x.', '-x', 'a b', 'x'.repeat(101)]) await geblokt({ ...A, basisbranch: b }, `basisbranch ${b}`)
;({ r } = await run({ ...A, basisbranch: 'release/2.0' }, ok)); assert.equal(r.status, 'KLAAR_VOOR_CARLO')
// slice: SLICE-patroon van worktree-lifecycle
for (const s of ['F2', '4a', '1']) { ;({ r } = await run({ ...A, slice: s }, ok)); assert.equal(r.status, 'KLAAR_VOOR_CARLO', `slice ${s}`) }
await geblokt(zonder('slice'), 'slice ontbreekt')
for (const s of ['../x', 'a b', 'a..b', '-x', 'x'.repeat(41)]) await geblokt({ ...A, slice: s }, `slice ${s}`)
// key: Jira-sleutel, volledige match, hoogstens 32 tekens
await geblokt(zonder('key'), 'key ontbreekt')
const key33 = 'A'.repeat(31) + '-1'
assert.equal(key33.length, 33)
for (const k of ['F2', 'SL-F2', 'fc-6', 'FC-6 ', 'FC-6\n', key33]) await geblokt({ ...A, key: k }, `key ${JSON.stringify(k)}`)
;({ r } = await run({ ...A, key: 'A'.repeat(30) + '-1' }, ok)); assert.equal(r.status, 'KLAAR_VOOR_CARLO')
// gates en gates_snel: verplicht en niet leeg; een gate is label=commando zonder enkel aanhalingsteken (shell-quoting in de prompt)
for (const k of ['gates', 'gates_snel']) { await geblokt(zonder(k), `${k} ontbreekt`); await geblokt({ ...A, [k]: [] }, `${k} leeg`) }
for (const g of ["suite=npm test'; rm -rf /'", 'zonder-label', '=npm test', 'a b=npm test']) await geblokt({ ...A, gates: [g] }, `gate ${g}`)
// gates uit de args letterlijk in de gate-runner-opdracht; geen eigen secrets-gate; key, basisbranch en slice-id op hun plek
let prompts
;({ r, prompts } = await run(A, ok))
assert.equal(r.status, 'KLAAR_VOOR_CARLO')
for (const l of ['gate-proef', 'gates']) {
  assert.ok(prompts[l].includes("--key FC-6 --basis abc1234 --log-dir /h/.devloop/F2-gates"), l)
  assert.ok(prompts[l].includes("--eis-schoon --gate 'suite=npm test' --gate 'secret_scan=gitleaks git --redact --no-banner .'`"), l)
}
assert.ok(!Object.values(prompts).some((p) => /origin\/main|tegen main/.test(p)), 'geen vaste main meer in de opdrachten')
assert.ok(prompts.preflight.includes('git cat-file -e origin/master:docs/slices/F2.md'))
assert.ok(!/gates?:|gitleaks/.test(prompts.preflight), 'preflight kiest geen gates')
assert.ok(prompts.basis.includes('git merge --no-ff origin/master'))
assert.ok(/Exit 0: de branch heeft origin\/master al, merge niets/.test(prompts.basis) && /Exit 1: origin\/master is voorbij/.test(prompts.basis), 'merge-controle: exit 0 = niets doen, exit 1 = mergen')
assert.ok(prompts['slice-pr'].includes('tegen master') && prompts['slice-pr'].includes('git diff --numstat origin/master...HEAD'))
assert.ok(prompts['review-code'].includes('--key FC-6 ') && prompts['review-security'].includes('--key FC-6 '))
assert.ok(prompts['neo-WP1'].includes('suite=npm test') && !prompts['neo-WP1'].includes('gitleaks'), 'Neo draait gates_snel')
assert.ok(prompts['trace-rood'].includes('"test(F2): rode tests per AC"') && prompts['neo-WP1'].includes('slice/F2'))
k = 0
;({ prompts } = await run(A, (l, c) => (l === 'gates' && k++ === 0 ? { uitslag: 'ROOD', fouten: ['lint'], logmap: '' } : ok(l, c))))
assert.ok(prompts['neo-fix-controle'].includes('suite=npm test') && !prompts['neo-fix-controle'].includes('gitleaks'), 'fixronde draait gates_snel')
// ---- sneller A: args als tekst, alle argfouten en alle preflight-problemen in één keer
;({ r } = await run(JSON.stringify(A), ok)); assert.equal(r.status, 'KLAAR_VOOR_CARLO')
for (const t of ['{kapot', '"tekst"', '[]', 'null', '']) await geblokt(t, `args-tekst ${t}`)
await geblokt(undefined, 'args ontbreekt')
;({ r } = await run({ ...A, slice: '../x', key: 'x', repo: 'o/r; rm', werkmap: '/w $(id)', basis: undefined }, ok))
assert.equal(r.meldingen.length, 5); for (const w of [/slice/, /key/, /repo/, /werkmap/, /basis ontbreekt/]) assert.match(r.reden, w)
for (const [k, v] of [['basis', 'abc; id'], ['hoofdworktree', '/h/../x'], ['werkmap', 'relatief'], ['allowlist', '/a`id`']]) await geblokt({ ...A, [k]: v }, k)
for (const v of [{ start: 'boww' }, { antwoorden: 'ja' }, { start: 'bouw' }, { start: 'bouw', red_sha: 'x;id', bestanden: ['a'] }, { start: 'bouw', red_sha: RS, bestanden: ["a'b"] }, { start: 'bouw', red_sha: RS, bestanden: ['../a'] }, { start: 'bouw', red_sha: RS, bestanden: ['-x'] }]) await geblokt({ ...A, vervolg: v }, JSON.stringify(v))
;({ r } = await run({ ...A, vervolg: { start: 'bouw', red_sha: RS, bestanden: ['app/[id]/een test.ts'] } }, ok)); assert.equal(r.status, 'KLAAR_VOOR_CARLO')
// problemen van de agent en van het script samen, met de open vragen erbij; geen gate-proef
;({ r, calls } = await run(A, (l, c) => (l === 'preflight' ? { ...ok(l), ok: false, reden: 'x', meldingen: ['werkmap vuil', 'pakket zod 4.1.0 ontbreekt'], werkpakketten: [{ id: 'WP1', titel: 't', ui: false, aanpak: '' }], productvragen: ['welke kleur?'] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'preflight'); assert.equal(r.meldingen.length, 3); assert.deepEqual(r.vragen, ['welke kleur?']); assert.deepEqual(calls, ['preflight'])
// een melding blokkeert ook als het model ok=true zegt; geen resultaat blokkeert
;({ r } = await run(A, (l, c) => (l === 'preflight' ? { ...ok(l), meldingen: ['werkmap vuil'] } : ok(l, c)))); assert.equal(r.status, 'GEBLOKKEERD')
;({ r } = await run(A, (l, c) => (l === 'preflight' ? null : ok(l, c)))); assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'preflight')
// alleen open vragen: wachten; oude spec zonder §11: bouwbaar, met een regel in meldingen
;({ r } = await run(A, (l, c) => (l === 'preflight' ? { ...ok(l), productvragen: ['v?'] } : ok(l, c)))); assert.equal(r.status, 'WACHT_OP_CARLO')
;({ r } = await run(A, (l, c) => (l === 'preflight' ? { ...ok(l), vooraf: false } : ok(l, c)))); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.match(r.meldingen[0], /11\. Vóór de start/)
// antwoorden bij de eerste run, zonder start: de hele run draait en de antwoorden staan in de opdrachten; de pakketcontrole ook bij een vervolg
;({ r, calls, prompts } = await run({ ...A, vervolg: { antwoorden: [{ vraag: 'kleur?', antwoord: 'blauw' }] } }, ok))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.ok(calls.includes('gate-proef') && calls.includes('trace-rood')); assert.ok(prompts.preflight.includes('blauw') && prompts['neo-WP1'].includes('blauw'))
;({ prompts } = await run({ ...A, vervolg: { start: 'review', red_sha: RS, bestanden: ['tests/unit/a.test.ts'] } }, ok)); assert.match(prompts.preflight, /tabel Pakketten/)
// waarden van een model die in een shellopdracht komen
for (const x of [{ red_sha: 'x;id' }, { bestanden: ["a'b"] }, { bestanden: [] }]) { ;({ r } = await run(A, (l, c) => (l === 'trace-rood' ? { ...ok(l), ...x } : ok(l, c)))); assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'rood') }
for (const x of [{ head: 'abc1234' }, { nummer: 0 }]) { ;({ r } = await run(A, (l, c) => (l === 'slice-pr' ? { ...ok(l), ...x } : ok(l, c)))); assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'pr') }
// ---- sneller B: delen uit regels, parts= in het eerste verzoek boven 10, geen maximum
const VERZOEK = (p) => /@ck-sentinel (?:code|security) review([^']*)'/.exec(p)[1]
const delen = async (regels, eerste) => {
  const v = []; let i = 0
  const x = await run(A, (l, c, p) => { if (l.startsWith('review-')) v.push(VERZOEK(p)); return l === 'slice-pr' ? { ...ok(l), regels } : l === 'review-code' && eerste && i++ === 0 ? REVOK('code', eerste) : ok(l, c) })
  return { ...x, v }
}
let d = await delen(2500); assert.equal(d.r.status, 'KLAAR_VOOR_CARLO'); assert.equal(d.r.parts, 10); assert.deepEqual(d.v, ['', ''])
d = await delen(2501); assert.equal(d.r.parts, 11); assert.deepEqual(d.v, [' parts=11', ' parts=11'])
d = await delen(0); assert.equal(d.r.parts, 1)
// too_big: het aantal uit de marker, nooit lager dan het eerder gevraagde; securityreview vraagt meteen hetzelfde
d = await delen(500, { verdict: 'too_big', parts: 15 }); assert.equal(d.r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(d.v, ['', ' parts=15', ' parts=15'])
d = await delen(6000, { verdict: 'too_big', parts: 12 }); assert.deepEqual(d.v, [' parts=24', ' parts=24', ' parts=24'])
// een herhaling na een tijdelijke fout houdt het gevraagde aantal
d = await delen(6000, { verdict: 'incomplete', fout_soort: 'timeout' }); assert.deepEqual(d.v, [' parts=24', ' parts=24', ' parts=24'])
d = await delen(undefined); assert.equal(d.r.status, 'GEBLOKKEERD'); assert.equal(d.r.stap, 'pr')
// ---- sneller C: doorbouwen met rood van een later werkpakket
const PER = [{ ac: 'AC-01.1', test: 'a', groen_na: 'WP1' }, { ac: 'AC-01.2', test: 'b', groen_na: 'WP3' }]
const BW = (x = {}) => ({ ok: true, commits: ['c'], gates_uitslag: '', productvraag: '', opmerking: '', diep_nodig: false, diep_reden: '', rood: [], ...x })
const LATER = { ac: 'AC-01.2', test: 'b', oorzaak: 'later_wp' }, EIGEN = { ac: 'AC-01.2', test: 'b', oorzaak: 'eigen' }
const bouwRun = (perWp, extra = {}, per = PER) => run({ ...A, ...extra }, (l, c) => l === 'preflight' ? { ...ok(l), werkpakketten: WP3 } : l === 'trace-rood' ? { ...ok(l), per_ac: per } : l.startsWith('neo-WP') ? BW(perWp[l.slice(4)]) : ok(l, c))
const VOL = { ok: false, rood: [LATER] }
;({ r, calls, prompts } = await bouwRun({ WP1: VOL, WP2: VOL }))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.open_punten.map((x) => [x.wp, x.bevestigd]), [['WP1', true], ['WP2', true]]); assert.ok(calls.includes('gates') && calls.includes('guard'))
assert.deepEqual(r.rood_stand, { red_sha: RS, bestanden: ['tests/unit/a.test.ts'], per_ac: PER }); assert.ok(prompts['trace-rood'].includes('WP1, WP2, WP3'))
const stopt = async (stap, perWp, extra, per) => { const x = await bouwRun(perWp, extra, per); assert.equal(x.r.status, 'GEBLOKKEERD', JSON.stringify(perWp)); assert.equal(x.r.stap, `bouw ${stap}`); assert.ok(x.r.rood_stand); return x }
await stopt('WP3', { WP3: VOL })                                                    // na het laatste werkpakket is er geen later
await stopt('WP1', { WP1: { ok: false, rood: [{ ...LATER, ac: 'AC-01.1' }] } })      // groen_na is dit werkpakket zelf
await stopt('WP1', { WP1: { ok: false, rood: [LATER, { ...LATER, ac: 'AC-09.9' }] } }) // onbekend AC: elk punt moet bevestigd zijn
await stopt('WP1', { WP1: { ok: false, rood: [] } })                                 // niet klaar zonder uitleg
await stopt('WP1', { WP1: { ...VOL, commits: [] } })                                 // niets gecommit
await stopt('WP1', { WP1: { ok: false, rood: [LATER, EIGEN] } })
await stopt('WP1', { WP1: { ok: true, rood: [EIGEN] } })                             // eigen rood blokkeert ook bij ok=true
await stopt('WP1', { WP1: VOL }, {}, [PER[0], { ...PER[1], groen_na: 'WP9' }])       // groen_na is geen werkpakket
await stopt('WP1', { WP1: VOL }, {}, [...PER, { ac: 'AC-01.2', test: 'c', groen_na: 'WP1' }]) // twee tests bij een AC: beide moeten later zijn
;({ r } = await bouwRun({ WP1: { ...VOL, productvraag: 'x?' } })); assert.equal(r.status, 'WACHT_OP_CARLO'); assert.ok(r.rood_stand)
// ok=true met een onbevestigde later_wp gaat door, zichtbaar in open_punten
;({ r } = await bouwRun({ WP3: { ok: true, rood: [LATER] } })); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.open_punten, [{ wp: 'WP3', ...LATER, bevestigd: false }])
// vervolg: rood_stand gaat heen en terug; zonder per_ac geen doorbouwen
const VB = { start: 'bouw', vanaf_wp: 'WP2', red_sha: RS, bestanden: ['tests/unit/a.test.ts'] }
;({ r } = await bouwRun({ WP2: VOL }, { vervolg: { ...VB, per_ac: PER } })); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.rood_stand.per_ac, PER)
await stopt('WP2', { WP2: VOL }, { vervolg: VB })
await geblokt({ ...A, vervolg: { ...VB, per_ac: 'x' } }, 'per_ac geen lijst')
// vóór de stap Rood geen rood_stand
;({ r } = await run(A, (l, c) => (l === 'gate-proef' ? { uitslag: 'ROOD', fouten: [], logmap: '' } : ok(l, c)))); assert.equal(r.rood_stand, undefined)
// ---- sneller E: alle bevindingen van de marker
const B = (n, prioriteit = 'P2') => Array.from({ length: n }, (_, i) => ({ prioriteit, titel: `${prioriteit}${i}`, bestand: 'f', regel: i }))
const URL_ = 'https://github.com/o/r/pull/7#pullrequestreview-991'
const bevRun = (rev, lees) => run(A, (l, c) => l === 'review-security' ? REVOK('s', { review_url: URL_, ...rev }) : l === 'bevindingen-security' ? lees : ok(l, c))
;({ r, calls, prompts } = await run(A, ok)); assert.ok(!calls.some((x) => x.startsWith('bevindingen-'))); assert.deepEqual(r.bevindingen_onvolledig, [])
assert.ok(/verwacht_hoog = critical\+high/.test(prompts['review-code']) && prompts['review-code'].includes('CRITICAL = P0'))
;({ r, calls, prompts } = await bevRun({ verwacht: 38, verwacht_hoog: 0, bevindingen: B(3) }, { bevindingen: B(38) }))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.open_p2_p3.filter((x) => x.review === 'security').length, 38); assert.deepEqual(r.bevindingen_onvolledig, [])
assert.ok(prompts['bevindingen-security'].includes('pulls/7/reviews/991 ') && prompts['bevindingen-security'].includes('pull_request_review_id == 991)'))
for (const lees of [{ bevindingen: B(2) }, null]) {
  ;({ r } = await bevRun({ verwacht: 38, verwacht_hoog: 0, bevindingen: B(3) }, lees))
  assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.bevindingen_onvolledig, ['security: 3 van 38'])
}
// ontbrekende P1: nooit door, ook niet bij approved en ook niet als het totaal klopt
for (const x of [{ verwacht: 4, verwacht_hoog: 1, bevindingen: B(3) }, { verwacht: 3, verwacht_hoog: 1, bevindingen: B(3) }]) {
  ;({ r, calls } = await bevRun(x, { bevindingen: B(3) }))
  assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(r.reden, 'bevindingen_onvolledig'); assert.equal(r.type, 'security'); assert.equal(calls.filter((c) => c === 'bevindingen-security').length, 1)
}
// de leesagent vindt de P1 alsnog: fixronde; een kortere lijst van de leesagent gooit een gevonden P1 niet weg
q = 0
;({ r, calls } = await run(A, (l, c) => l === 'review-security' && q++ === 0 ? REVOK('s', { verwacht: 2, verwacht_hoog: 1, bevindingen: B(1) }) : l === 'bevindingen-security' ? { bevindingen: [...B(1), ...B(1, 'P1')] } : ok(l, c)))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1); assert.deepEqual(r.bevindingen_onvolledig, [])
;({ r } = await bevRun({ verwacht: 9, verwacht_hoog: 1, bevindingen: B(1, 'P1') }, { bevindingen: B(5) })); assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /2 fixrondes/)
// geen telling in de marker: lezen en melden
;({ r } = await bevRun({ verwacht: -1, verwacht_hoog: -1, bevindingen: B(2) }, { bevindingen: B(2) })); assert.deepEqual(r.bevindingen_onvolledig, ['security: 2 van onbekend'])
// ---- sneller G: de guard oordeelt per feit, het script beslist
const F = (n, x = {}) => ({ id: `F${n}`, oordeel: 'geen', soort: 'mens', wat: 'w', waar: 'src/x.ts', bron: '', ...x })
const G = (feiten, x = {}) => ({ fout: '', aantal_feiten: feiten.length, feiten, extra: [], ...x })
// De lijst van de feiten-agent: `lijst`, of anders wat bij de oordelen van de guard hoort (per poging, `bestand` uit waar).
const L = (feiten, x = {}) => ({ fout: '', aantal_feiten: feiten.length, feiten: feiten.map((f, i) => ({ id: `F${i + 1}`, soort: 'check_gewijzigd', bestand: 'src/x.ts', pakket: '', ...f })), ...x })
const guardMet = (g, extra = {}, lijst, spec_akkoord = []) => { let i = 0; const nu = () => (Array.isArray(g) ? g[Math.min(i, g.length - 1)] : g); return run({ ...A, ...extra }, (l, c) => {
  if (l === 'preflight') return { ...ok(l), spec_akkoord }
  if (l === 'feiten') return lijst || L((nu()?.feiten || []).map((f) => ({ bestand: f.waar })))
  if (l === 'guard') { const x = nu(); i++; return x }
  return ok(l, c)
}) }
const telt = (calls, l) => calls.filter((x) => x === l).length
;({ r, calls } = await guardMet(G([F(1), F(2)]))); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.aanvaarde_afwijkingen, [])
// onvolledig: ontbrekend, dubbel, onbekend of verkeerd id, verkeerd aantal, fout van het hulpmiddel, geen resultaat -> één nieuwe poging, dan geblokkeerd zonder Neo-diep of AC
for (const g of [G([F(1)], { aantal_feiten: 2 }), G([F(1), F(1)]), G([F(1), F(3)]), G([F(1), F(2), F(3)]), G([], { aantal_feiten: 2 }), G([], { fout: 'niet leesbaar' }), null]) {
  ;({ r, calls } = await guardMet(g, {}, L([{}, {}]))); assert.equal(r.status, 'GEBLOKKEERD'); assert.match(JSON.stringify(r.open), /afzwakcontrole onvolledig/)
  assert.equal(telt(calls, 'guard'), 2); assert.ok(!calls.some((x) => x.startsWith('neo-fix') || x.startsWith('ac-')))
}
for (const l of [L([], { fout: '--red is geen commit' }), L([{}], { aantal_feiten: 2 }), L([{ id: 'F2' }])]) {
  ;({ r, calls } = await guardMet(G([F(1)]), {}, l)); assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(telt(calls, 'feiten'), 2); assert.equal(telt(calls, 'guard'), 0)
}
;({ r } = await guardMet([G([]), G([F(1)])], {}, L([{}]))); assert.equal(r.status, 'KLAAR_VOOR_CARLO')
// herstelbaar -> fixronde; mens -> direct naar Carlo met alle punten, zonder Neo-diep
const HER = { oordeel: 'afgezwakt', soort: 'herstelbaar', wat: 'skip' }, MENS = { oordeel: 'afgezwakt', soort: 'mens', wat: 'pakket zod', waar: 'package.json' }
;({ r, calls } = await guardMet([G([F(1, HER)]), G([])])); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1)
;({ r, calls } = await guardMet(G([F(1, MENS)], { extra: [{ ...MENS, wat: 'drempel' }] })))
assert.equal(r.status, 'WACHT_OP_CARLO'); assert.equal(r.vragen.length, 2); assert.equal(r.afwijkingen.length, 2); assert.ok(!calls.some((x) => x.startsWith('neo-fix'))); assert.ok(r.rood_stand)
// gemengd: eerst de fixronde (zonder de mens-punten in de opdracht), daarna Carlo
;({ r, calls, prompts } = await guardMet([G([F(1, HER), F(2, MENS)]), G([F(1, MENS)])]))
assert.equal(r.status, 'WACHT_OP_CARLO'); assert.equal(telt(calls, 'neo-fix-controle'), 1); assert.ok(!prompts['neo-fix-controle'].includes('pakket zod'))
// extra telt ook mee
;({ r } = await guardMet([G([], { extra: [{ ...HER, waar: 'x', bron: '' }] }), G([])])); assert.equal(r.fixrondes, 1)
// de opdracht: volledig pad, sha, basis en bestandsnaam tussen aanhalingstekens; bin alleen met een geldig pad
;({ prompts } = await run({ ...A, bin: '/proef/bin', vervolg: { start: 'controle', red_sha: RS, bestanden: ['test/een vaste.test.ts', 'b.test.ts'] } }, ok))
assert.ok(prompts.feiten.includes(`python3 -I /proef/bin/afzwak-feiten.py --worktree /w --red ${RS} --basis "$(git merge-base origin/master HEAD)" --vast 'test/een vaste.test.ts' --vast 'b.test.ts' > /h/.devloop/F2-afzwak.json`))
assert.ok(prompts.preflight.includes('/proef/bin/afzwak-feiten.py')); assert.ok(prompts.gates.includes('~/.config/devloop/bin/gate-runner.py'))
;({ prompts } = await run(A, ok)); assert.ok(prompts.feiten.includes('~/.config/devloop/bin/afzwak-feiten.py') && prompts.guard.includes('/h/.devloop/F2-afzwak.json'))
await geblokt({ ...A, bin: '/x; id' }, 'bin')
// ---- sneller H: minder dubbel testen (opdrachttekst)
;({ r, prompts } = await run(A, ok))
assert.ok(/gerichte tests/.test(prompts['neo-WP1']) && /elke snelle gate uit de allowlist één keer/.test(prompts['neo-WP1']) && prompts['neo-WP1'].includes('met WP1 in de kolom WP') && prompts['neo-WP1'].includes('mktemp'))
assert.ok(/Draai geen tests, build of e2e/.test(prompts['slice-pr']) && prompts['slice-pr'].includes('{"ac":"AC-01.1","test":"a","uitslag":"PASS"}'))
;({ prompts } = await run({ ...A, vervolg: { start: 'review', red_sha: RS, bestanden: ['tests/unit/a.test.ts'] } }, ok)); assert.match(prompts['slice-pr'], /niet opnieuw gedraaid, zie CI/)
k = 0
;({ prompts } = await run(A, (l, c) => (l === 'gates' && k++ === 0 ? { uitslag: 'ROOD', fouten: ['lint'], logmap: '' } : ok(l, c)))); assert.match(prompts['neo-fix-controle'], /niets in de repo gewijzigd, draai dan geen gates/)
// ---- sneller I: wachten in stukken van 590 s, niet_gestart zonder herhaling
;({ r, prompts } = await run(A, ok))
assert.ok(prompts.ci.includes('`timeout 590 gh pr checks 7 --repo o/r --watch`') && prompts['review-code'].includes('`timeout 590 python3 -I ~/.config/devloop/bin/review-poll.py poll'))
for (const l of ['ci', 'review-code', 'review-security']) assert.ok(/Exit 124/.test(prompts[l]) && /600000 ms/.test(prompts[l]) && /geen sleep, pgrep, Monitor of achtergrondtaak/.test(prompts[l]), l)
;({ r, calls } = await run(A, (l, c) => (l === 'ci' ? { ci: 'niet_gestart', details: 'recent account payments have failed' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'ci'); assert.match(r.reden, /payments/); assert.ok(!calls.includes('ci-herhaling') && !calls.some((x) => x.startsWith('neo-fix') || x.startsWith('review-')))
;({ r, calls } = await run(A, (l, c) => (l === 'ci' ? { ci: 'rood', details: 'x' } : l === 'ci-herhaling' ? { ci: 'niet_gestart', details: 'limiet' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /limiet/); assert.ok(!calls.some((x) => x.startsWith('neo-fix')))
// herstart geweigerd door de rechten: gemeld; hangend blokkeert, echt rood gaat naar de fixronde
;({ r } = await run(A, (l, c) => (l.startsWith('ci') ? { ci: 'hangt', details: 'denied', rerun_geweigerd: l === 'ci-herhaling' } : ok(l, c)))); assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.meldingen.join(), /rerun geweigerd/)
q = 0
;({ r } = await run(A, (l, c) => (l.startsWith('ci') && q++ < 2 ? { ci: 'rood', details: 'lint', rerun_geweigerd: l === 'ci-herhaling' } : ok(l, c)))); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1); assert.match(r.meldingen.join(), /rerun geweigerd/)
// ---- herstel na de onafhankelijke controle: elk geval apart, zodat een rode niet de rest verbergt
const rodeGevallen = []
const geval = async (naam, f) => { try { await f() } catch (e) { rodeGevallen.push(`${naam}: ${String(e.message).split('\n')[0]}`) } }
const VR = (start, x = {}) => ({ vervolg: { start, red_sha: RS, bestanden: ['tests/unit/a.test.ts'], ...x } })
const promptsVan = async (extra = {}, fake = ok) => (await run({ ...A, ...extra }, fake)).prompts

await geval('A1/H1 bouwer leest §11, pakketten zijn al gecommit; ook Trace', async () => {
  const p = await promptsVan()
  assert.match(p['neo-WP1'], /§11 vóór de start/); assert.match(p['neo-WP1'], /Pakketten uit §11 zijn goedgekeurd en al door Carlo gecommit/); assert.match(p['neo-WP1'], /gaat voor op de regel over `pakketten`/)
  assert.match(p['trace-rood'], /Pakketten uit §11 van de spec zijn goedgekeurd en al door Carlo gecommit/)
})
await geval('H2 bouwer leest §4 en §10 van het plan, eisen zonder AC en verwijzingen', async () => {
  const p = (await promptsVan())['neo-WP1']
  assert.match(p, /implementatieplan: §4, §10, de inleiding van §7/); assert.match(p, /elke zin in §2 over eisen of tests zonder AC/); assert.match(p, /alles waar jouw delen naar verwijzen/); assert.doesNotMatch(p, /De rest hoef je niet/)
})
await geval('H3/H4 PR krijgt geen bewijs; lege testnaam opzoeken', async () => {
  const p = (await promptsVan(VR('controle')))['slice-pr']
  assert.ok(!p.includes('"bewijs"')); assert.match(p, /niet in de PR-tekst/); assert.match(p, /Is test leeg/)
})
await geval('A4 geen werkpakketten is een probleem', async () => {
  const { r, calls } = await run(A, (l, c) => (l === 'preflight' ? { ...ok(l), werkpakketten: [] } : ok(l, c)))
  assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /geen werkpakketten/); assert.deepEqual(calls, ['preflight'])
})
await geval('args dubbel verpakt; drie lagen niet', async () => {
  assert.equal((await run(JSON.stringify(JSON.stringify(A)), ok)).r.status, 'KLAAR_VOOR_CARLO')
  await geblokt(JSON.stringify(JSON.stringify(JSON.stringify(A))), 'drie lagen')
})
await geval('grenzen 6 zonder_ci alleen true of false', async () => {
  for (const v of ['false', 'true', 1, 0, '']) await geblokt({ ...A, zonder_ci: v }, `zonder_ci ${JSON.stringify(v)}`)
  const uit = await run({ ...A, zonder_ci: true }, ok); assert.equal(uit.r.ci, 'zonder_ci'); assert.ok(!uit.calls.includes('ci'))
  assert.ok((await run({ ...A, zonder_ci: false }, ok)).calls.includes('ci'))
})
await geval('B1 vraag over grootte is geen productvraag; preflight wijzigt niets', async () => {
  const p = (await promptsVan()).preflight
  assert.match(p, /grootte of het splitsen van de slice is nooit een productvraag en nooit een melding/); assert.match(p, /Je wijzigt, installeert, verwijdert en commit niets/); assert.match(p, /spec_akkoord = alle regels van §9 en §11/)
})
await geval('B2 lockfiles precies zoals Sentinel', async () => {
  assert.ok((await promptsVan())['slice-pr'].includes('package-lock.json, pnpm-lock.yaml, yarn.lock, *.min.js, *.min.css en dist/**; al het andere telt mee'))
})
await geval('B3 250 regels per deel', async () => { assert.equal((await delen(2501)).r.parts, 11) })
await geval('B4 gevraagde delen heen en terug via vervolg', async () => {
  const een = await delen(500, { verdict: 'too_big', parts: 16 }); assert.equal(een.r.gevraagde_delen, 16)
  const v = []
  const { r } = await run({ ...A, ...VR('review', { aanvaarde_afwijkingen: [], gevraagde_delen: 16 }) }, (l, c, p) => { if (l.startsWith('review-')) v.push(VERZOEK(p)); return ok(l, c) })
  assert.deepEqual(v, [' parts=16', ' parts=16']); assert.equal(r.gevraagde_delen, 16)
  for (const x of ['16', 1.5, -1, 10000]) await geblokt({ ...A, ...VR('review', { gevraagde_delen: x }) }, `gevraagde_delen ${x}`)
})
await geval('C1 niet af staat in rood; opmerking en gates bij doorbouwen in open_punten', async () => {
  const { r, prompts } = await bouwRun({ WP1: { ...VOL, opmerking: 'NIET AF: auditlog', gates_uitslag: 'typecheck rood' } })
  assert.deepEqual(r.open_punten, [{ wp: 'WP1', ...LATER, bevestigd: true, opmerking: 'NIET AF: auditlog', gates_uitslag: 'typecheck rood' }])
  assert.match(prompts['neo-WP1'], /iets van dit werkpakket niet af, of is een gate rood om iets anders dan een later_wp-test, zet dat dan ook in rood met oorzaak eigen/)
  await stopt('WP1', { WP1: { ok: false, rood: [LATER, { ac: '', test: 'auditlog ontbreekt', oorzaak: 'eigen' }] } })
})
await geval('E1 goedgekeurde review blijft staan na een tweede van dat type', async () => {
  const loop = async (code1, lees) => { let i = 0, j = 0; return (await run(A, (l, c) => l === 'review-code' ? REVOK('c', i++ === 0 ? code1 : {}) : l === 'bevindingen-code' ? lees : l === 'review-security' && j++ === 0 ? REVOK('s', { verdict: 'changes', bevindingen: B(1, 'P1') }) : ok(l, c))).r }
  let r = await loop({ bevindingen: B(5), vragen: ['v?'] }); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.open_p2_p3.length, 5); assert.deepEqual(r.vragen, ['v?'])
  r = await loop({ verwacht: 38, verwacht_hoog: 0, bevindingen: B(3) }, { bevindingen: B(3) }); assert.deepEqual(r.bevindingen_onvolledig, ['code: 3 van 38']); assert.equal(r.open_p2_p3.length, 3)
  // na changes beoordeelt Sentinel alles opnieuw: die lijst en melding vervallen
  r = await loop({ verdict: 'changes', verwacht: 9, verwacht_hoog: 1, bevindingen: [...B(1, 'P1'), ...B(2)] }, null); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.open_p2_p3, []); assert.deepEqual(r.bevindingen_onvolledig, [])
})
await geval('E2 derde kop', async () => { assert.ok((await promptsVan())['review-code'].includes('"### Inline findings"')) })
await geval('E3 lijst van de leesagent die klopt wint van een te lange', async () => {
  const { r } = await bevRun({ verwacht: 4, verwacht_hoog: 0, bevindingen: B(5) }, { bevindingen: B(4) })
  assert.deepEqual(r.bevindingen_onvolledig, []); assert.equal(r.open_p2_p3.filter((x) => x.review === 'security').length, 4)
})
await geval('E4 dubbele bevinding verbergt geen ontbrekende', async () => {
  const { r, calls } = await bevRun({ verwacht: 2, verwacht_hoog: 0, bevindingen: [...B(1), ...B(1)] }, { bevindingen: B(2) })
  assert.ok(calls.includes('bevindingen-security')); assert.equal(r.open_p2_p3.filter((x) => x.review === 'security').length, 2)
})
await geval('E5 changes zonder gelezen P0/P1 stopt zonder fixronde', async () => {
  const { r, calls } = await bevRun({ verdict: 'changes', verwacht: -1, verwacht_hoog: -1, bevindingen: B(2) }, { bevindingen: B(2) })
  assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(r.reden, 'bevindingen_onvolledig'); assert.ok(!calls.some((x) => x.startsWith('neo-fix')))
})
await geval('grenzen 5 telling onbekend en geen leesagent', async () => {
  const { r } = await bevRun({ verwacht: -1, verwacht_hoog: -1, bevindingen: B(2) }, null)
  assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.equal(r.reden, 'bevindingen_onvolledig')
})
await geval('F1/F2/F3 Trace: gedeelde testdata uit §8, bewaking in per_ac en in bestanden', async () => {
  const p = await promptsVan()
  assert.match(p['trace-rood'], /alleen het onderdeel "Gedeelde testdata" in §8/); assert.match(p['trace-rood'], /per_ac met ac "bewaking"/); assert.match(p['trace-rood'], /fixture staan altijd in bestanden, ook als je ze in deze slice niet wijzigt/); assert.match(p['neo-WP1'], /"bewaking" bij de bewakende test/)
})
await geval('F2 bewaking: doorbouwen, en de AC-verificatie en PR-tabel struikelen er niet over', async () => {
  const W = { ac: 'bewaking', test: 'bewaking.test.ts', oorzaak: 'later_wp' }
  let pr
  const { r } = await run(A, (l, c, p) => { if (l === 'slice-pr') pr = p; return l === 'preflight' ? { ...ok(l), werkpakketten: WP3 } : l === 'trace-rood' ? { ...ok(l), per_ac: [...PER, { ac: 'bewaking', test: W.test, groen_na: 'WP2' }] } : l === 'neo-WP1' ? BW({ ok: false, rood: [W] }) : l.startsWith('neo-WP') ? BW() : l === 'ac-rest' ? { per_ac: [...ok(l).per_ac, { ac: 'bewaking', uitslag: 'ONZEKER', bewijs: '' }] } : ok(l, c) })
  assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.open_punten[0].bevestigd, true); assert.ok(!pr.includes('bewaking'))
})
// G: antwoorden in de vaste vorm, regels uit §9 en §11, en de lijst van afzwak-feiten
const VAST = 'tests/unit/a.test.ts', CFG = 'vitest.config.ts'
const ANT = (akkoord, bestand, wijziging, antwoord = 'Ja') => ({ akkoord, bestand, wijziging, antwoord })
const metAntw = (...antwoorden) => ({ vervolg: { antwoorden } })
const AVD = (bron, waar = CFG) => G([F(1, { oordeel: 'aanvaard', wat: 'wijziging', waar, bron })])
const LC = L([{ bestand: CFG }]), LV = L([{ soort: 'vast_verwijderd', bestand: VAST }]), LZ = L([{ soort: 'nieuw_pakket', bestand: 'package.json', pakket: 'zod' }])
const DREMPEL = ANT(true, CFG, 'drempel van 80 naar 60'), ZODJA = ANT(true, 'package.json', 'pakket zod 4.1.0 toevoegen')
const aanvaardt = async (g, extra, lijst, spec) => { const { r } = await guardMet(g, extra, lijst, spec); assert.equal(r.status, 'KLAAR_VOOR_CARLO', JSON.stringify(g)); assert.equal(r.aanvaarde_afwijkingen.length, 1); return r }
const naarCarlo = async (g, extra, lijst, spec) => { const { r, calls } = await guardMet(g, extra, lijst, spec); assert.equal(r.status, 'WACHT_OP_CARLO', JSON.stringify(g)); assert.deepEqual(r.aanvaarde_afwijkingen, []); assert.ok(!calls.some((x) => x.startsWith('neo-fix'))); return r }
const naarFix = async (g, extra, lijst, spec) => { const { r, calls } = await guardMet(g, extra, lijst, spec); assert.equal(r.status, 'GEBLOKKEERD', JSON.stringify(g)); assert.equal(telt(calls, 'neo-fix-controle'), 2); return r }
await geval('G1 spec als bron: citaat en bestand in één regel van §9 of §11', async () => {
  const spec = ['| `vitest.config.ts` | drempel van 80 naar 60 | nieuwe map |', '| WP1 | zod | 4.1.0 | apps/web | - |', '| apps/web/package.json | script test wijzigt | x |', '| WP2 | date-fns-tz | 3.0.0 | . | - |']
  for (const bron of ['spec §9', 'spec §11:', 'spec §11: drempel', 'spec §11 noemt dit niet', 'spec §9: vitest.config.ts mag weg', 'spec §3: drempel van 80 naar 60', 'spec §11: script test wijzigt', '', 'commitbericht van Neo']) await naarCarlo(AVD(bron), {}, LC, spec)
  await naarCarlo(AVD('spec §9: tests/unit/a.test.ts mag weg', VAST), {}, LV, spec)
  await naarCarlo(AVD('spec §11: script test wijzigt', 'package.json'), {}, L([{ bestand: 'package.json' }]), spec)   // ander package.json
  await naarCarlo(AVD('spec §11: date-fns-tz | 3.0.0', 'package.json'), {}, L([{ soort: 'nieuw_pakket', bestand: 'package.json', pakket: 'date-fns' }]), spec)   // ander pakket
  await naarCarlo(G([], { extra: [{ oordeel: 'aanvaard', soort: 'mens', wat: 'w', waar: '', bron: 'spec §11: drempel van 80 naar 60' }] }), {}, L([]), spec)   // geen bestand genoemd
  const r = await aanvaardt(AVD('spec §11: drempel van 80 naar 60'), {}, LC, spec); assert.deepEqual(r.aanvaarde_afwijkingen, [{ wat: 'wijziging', waar: CFG, bestand: CFG, bron: 'spec §11: drempel van 80 naar 60' }])
  await aanvaardt(AVD('spec §9: zod | 4.1.0 | apps/web', 'package.json'), {}, LZ, spec)
})
await geval('G2 antwoord als bron: akkoord, zelfde bestand, citaat uit wijziging', async () => {
  await naarCarlo(AVD('antwoord: aanvaard door Carlo', VAST), metAntw({ vraag: 'x', antwoord: 'package.json: zod 4.1.0 toegevoegd, aanvaard door Carlo' }), LV)
  await naarCarlo(AVD('antwoord: zod 4.1.0 toevoegen'), metAntw(ZODJA), LC)                                   // akkoord voor een ander bestand
  await naarCarlo(AVD('antwoord: drempel van 80 naar 60'), metAntw('vitest.config.ts: drempel van 80 naar 60'), LC) // losse tekst is informatie
  await naarCarlo(AVD('antwoord: drempel van 80 naar 60'), metAntw({ bestand: CFG, wijziging: 'drempel van 80 naar 60', antwoord: 'Ja' }), LC) // zonder akkoord
  await naarCarlo(AVD('antwoord: zeker, dat mag gewoon'), metAntw(ANT(true, CFG, 'drempel van 80 naar 60', 'zeker, dat mag gewoon')), LC) // citaat niet uit wijziging
  await naarCarlo(AVD('antwoord: drempel'), metAntw(DREMPEL), LC)
  await naarCarlo(AVD('antwoord: lodash 4.1.0 toevoegen', 'package.json'), metAntw(ANT(true, 'package.json', 'pakket lodash 4.1.0 toevoegen')), LZ) // ander pakket
  await aanvaardt(AVD('antwoord: "drempel van 80  naar 60"'), metAntw(DREMPEL), LC); await aanvaardt(AVD('antwoord: zod 4.1.0 toevoegen', 'package.json'), metAntw(DREMPEL, ZODJA), LZ)
})
await geval('G10/grenzen 7 geweigerd is herstelbaar, het laatste besluit geldt', async () => {
  const ZODNEE = ANT(false, 'package.json', 'pakket zod 4.1.0 toevoegen', 'Nee'), CFGNEE = { ...DREMPEL, akkoord: false }
  const r = await naarFix(G([F(1, { oordeel: 'afgezwakt', soort: 'mens', waar: 'package.json' })]), metAntw(ZODNEE), LZ); assert.match(JSON.stringify(r.open), /geweigerd door Carlo/)
  await naarFix(AVD('antwoord: drempel van 80 naar 60'), metAntw(CFGNEE), LC); await naarFix(AVD('antwoord: drempel van 80 naar 60'), metAntw(DREMPEL, CFGNEE), LC)
  await aanvaardt(AVD('antwoord: drempel van 80 naar 60'), metAntw(CFGNEE, DREMPEL), LC); await aanvaardt(AVD('antwoord: zod 4.1.0 toevoegen', 'package.json'), metAntw(ZODNEE, ZODJA), LZ)
  assert.match((await promptsVan()).guard, /geweigerd \(een antwoord met akkoord=false\), dan altijd herstelbaar/)
})
await geval('G3/grenzen 1 het script gebruikt soort en bestand uit de lijst, niet waar', async () => {
  await naarFix(G([F(1, { waar: 'a.test.ts:12' })]), {}, LV)                                                    // vast_-soort, alleen de bestandsnaam in waar
  await naarFix(G([F(1, { waar: 'ergens' })]), {}, L([{ soort: 'skip_of_only', bestand: VAST }]))
  const { r, calls } = await guardMet(G([]), {}, LV); assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(telt(calls, 'guard'), 2) // guard meldt 0 feiten, de lijst heeft er 1
  const goed = await guardMet(G([], { extra: [{ oordeel: 'geen', soort: 'mens', wat: 'ongewijzigd', waar: VAST, bron: '' }] }), {}, L([])); assert.equal(goed.r.status, 'KLAAR_VOOR_CARLO'); assert.equal(goed.r.fixrondes, 0) // extra met geen telt niet
})
await geval('G4 de guard leest ook de diff vanaf de basis', async () => { assert.ok((await promptsVan()).guard.includes('git diff "$(git merge-base origin/master HEAD)" HEAD')) })
await geval('G9 paden van Trace: ./ weg en direct gecontroleerd', async () => {
  const uit = await run(A, (l, c) => (l === 'trace-rood' ? { ...ok(l), bestanden: ['./tests/unit/a.test.ts'] } : ok(l, c)))
  assert.deepEqual(uit.r.rood_stand.bestanden, [VAST]); assert.ok(uit.prompts['rood-paden'].includes(`'${VAST}'`)); assert.ok(uit.calls.indexOf('rood-paden') < uit.calls.indexOf('neo-WP1'))
  const weg = await run(A, (l, c) => (l === 'rood-paden' ? { ontbreekt: [VAST] } : ok(l, c)))
  assert.equal(weg.r.status, 'GEBLOKKEERD'); assert.equal(weg.r.stap, 'rood'); assert.match(weg.r.reden, /a\.test\.ts/); assert.ok(!weg.calls.includes('neo-WP1'))
  const leeg = await run(A, (l, c) => (l === 'rood-paden' ? null : ok(l, c))); assert.equal(leeg.r.status, 'KLAAR_VOOR_CARLO'); assert.match(leeg.r.meldingen.join(), /niet gecontroleerd/)
})
await geval('G11/grenzen 3/samenhang 2 aanvaarde afwijkingen via vervolg', async () => {
  const lijst = [{ wat: 'w', waar: CFG, bestand: CFG, bron: 'spec §9: x' }]
  for (const start of ['review', 'basis']) {
    let { r } = await run({ ...A, ...VR(start, { aanvaarde_afwijkingen: lijst, open_p2_p3: [] }) }, ok); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.aanvaarde_afwijkingen, lijst); assert.deepEqual(r.meldingen, [])
    ;({ r } = await run({ ...A, ...VR(start) }, ok)); assert.equal(r.aanvaarde_afwijkingen, undefined); assert.match(r.meldingen.join(), /zonder aanvaarde_afwijkingen/)
  }
  const { r } = await run({ ...A, ...VR('controle', { aanvaarde_afwijkingen: lijst }) }, ok); assert.deepEqual(r.aanvaarde_afwijkingen, []) // de controle draait opnieuw en bepaalt de lijst
  await geblokt({ ...A, ...VR('review', { aanvaarde_afwijkingen: 'geen' }) }, 'aanvaarde_afwijkingen geen lijst')
})
await geval('antwoorden: alleen wie bouwt of herstelt voert uit', async () => {
  let i = 0
  const p = await promptsVan(metAntw(DREMPEL), (l, c) => (l === 'gates' && i++ === 0 ? { uitslag: 'ROOD', fouten: ['lint'], logmap: '' } : ok(l, c)))
  const bouwt = ['trace-rood', 'neo-WP1', 'neo-fix-controle']
  for (const [l, t] of Object.entries(p)) { assert.ok(t.includes('drempel van 80 naar 60'), l); assert.equal(/Voer ze uit voor zover/.test(t), bouwt.includes(l), l); assert.equal(/Alleen ter informatie: voer hier niets van uit, je wijzigt hiervoor geen bestanden/.test(t), !bouwt.includes(l), l) }
})
await geval('samenhang 1/8 hervat noemt de vervolgrun en de vaste vorm', async () => {
  let { r } = await bouwRun({ WP2: { ...VOL, productvraag: 'x?' } }); assert.match(r.hervat, /vervolg\.start bouw, vanaf_wp WP2/); assert.doesNotMatch(r.hervat, /resumeFromRunId/)
  ;({ r } = await guardMet(G([F(1, MENS)]), {}, LZ)); assert.match(r.hervat, /akkoord: true\|false, bestand, wijziging, antwoord/); assert.deepEqual(r.afwijkingen[0], { wat: 'pakket zod', waar: 'package.json', bestand: 'package.json', pakket: 'zod' })
})
await geval('I1 niet_gestart: eerst de CI-run herstarten', async () => {
  const { r } = await run(A, (l, c) => (l === 'ci' ? { ci: 'niet_gestart', details: 'betaling' } : ok(l, c))); assert.match(r.reden, /gh run rerun <run-id>.*pas daarna de vervolgrun vanaf review/)
})
await geval('I2 gh_fout hoogstens 3 keer herhalen', async () => { const p = await promptsVan(); for (const l of ['review-code', 'review-security']) assert.match(p[l], /gh_fout, herhaal dan hetzelfde commando met hetzelfde verzoek-id, hoogstens 3 keer achter elkaar/) })
await geval('I3/grenzen 4 herstart geweigerd bij rode CI: de eerste uitslag telt', async () => {
  for (const ci of ['rood', 'groen', 'hangt', 'niet_gestart']) {
    let i = 0
    const { r, prompts, calls } = await run(A, (l, c) => (l === 'ci' && i++ === 0 ? { ci: 'rood', details: 'TS2322' } : l === 'ci-herhaling' ? { ci, details: 'permission denied', rerun_geweigerd: true } : ok(l, c)))
    assert.equal(r.fixrondes, 1, ci); assert.ok(prompts['neo-fix-ci'].includes('TS2322') && !prompts['neo-fix-ci'].includes('permission denied')); assert.ok(calls.indexOf('neo-fix-ci') < calls.indexOf('review-code'))
  }
  const { r } = await run(A, (l, c) => (l === 'ci' ? { ci: 'hangt', details: '' } : l === 'ci-herhaling' ? { ci: 'groen', details: 'denied', rerun_geweigerd: true } : ok(l, c))); assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'ci')
})
await geval('I5 herhaling zonder resultaat: hangt, geen reviews', async () => {
  const { r, calls } = await run(A, (l, c) => (l === 'ci' ? { ci: 'rood', details: 'x' } : l === 'ci-herhaling' ? null : ok(l, c)))
  assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'ci'); assert.match(r.ci.details, /geen resultaat/); assert.ok(!calls.includes('review-code'))
})
await geval('lege tekst als twee aanhalingstekens is leeg', async () => {
  const { r } = await run(A, (l, c) => { const x = ok(l, c); return ['feiten', 'guard'].includes(l) ? { ...x, fout: '""' } : l === 'neo-WP1' ? { ...x, productvraag: "''" } : x })
  assert.equal(r.status, 'KLAAR_VOOR_CARLO')
  const { r: fout } = await run(A, (l, c) => (l === 'feiten' ? { ...ok(l, c), fout: 'git kapot' } : ok(l, c))); assert.equal(fout.status, 'GEBLOKKEERD')
})
// ---- tweede controle
await geval('kort akkoord telt als het de hele wijziging is', async () => {
  for (const w of ['zod 4.1.0', 'zod@4.1.0']) await aanvaardt(AVD(`antwoord: ${w}`, 'package.json'), metAntw(ANT(true, 'package.json', w)), LZ)
  await aanvaardt(AVD('antwoord: 80 -> 75'), metAntw(ANT(true, CFG, '80 -> 75')), LC)
  await naarCarlo(AVD('antwoord: 80'), metAntw(ANT(true, CFG, '80 -> 75')), LC)
})
await geval('alleen het pad of de pakketnaam is geen bron', async () => {
  await naarCarlo(AVD(`spec §9: ${VAST}`, VAST), {}, LV, [`${VAST} blijft ongewijzigd`])
  await naarCarlo(AVD('spec §9: unit/a.test.ts', VAST), {}, LV, [`${VAST} blijft ongewijzigd`])
  await naarCarlo(AVD(`antwoord: ${CFG}`), metAntw(ANT(true, CFG, `${CFG} drempel van 80 naar 60`)), LC)
})
await geval('nieuw pakket nooit stil door met geen', async () => {
  await naarCarlo(G([F(1, { waar: 'package.json' })]), {}, LZ)
  await naarCarlo(G([F(1, { waar: 'package.json' })]), {}, LZ, ['Pakket zod wordt niet toegevoegd'])
  await naarCarlo(G([F(1, { waar: CFG })]), metAntw({ ...DREMPEL, akkoord: false }), LC) // geweigerd, guard zegt geen
  await naarCarlo(AVD('spec §11: iets anders dat niet klopt', 'package.json'), metAntw(ZODJA), LZ) // akkoord kan over een andere versie gaan
})
await geval('open punten uit goedgekeurde reviews blijven over een vervolgrun', async () => {
  const P = { prioriteit: 'P2', titel: 'p', bestand: 'f', regel: 2 }
  let n = 0
  const een = await run(A, (l, c) => (l === 'review-code' ? { ...ok(l, c), verwacht: n ? 0 : 1, verwacht_hoog: 0, bevindingen: n++ ? [] : [P], vragen: n > 1 ? [] : ['q?'] }
    : l === 'review-security' ? (n > 1 ? { verdict: 'fout', fout_soort: 'limit', head: HEAD, review_url: '', bevindingen: [], vragen: [], melding: '' } : { ...ok(l, c), verdict: 'changes', verwacht: 1, verwacht_hoog: 1, bevindingen: [{ ...P, prioriteit: 'P1' }] }) : ok(l, c)))
  assert.equal(een.r.status, 'REVIEW_ONVOLLEDIG'); assert.deepEqual(een.r.open_p2_p3, [{ ...P, review: 'code' }]); assert.deepEqual(een.r.sentinel_vragen, ['q?'])
  const { open_p2_p3, sentinel_vragen, bevindingen_onvolledig } = een.r
  const leeg = (l, c) => (l.startsWith('review-') ? { ...ok(l, c), verwacht: 0, verwacht_hoog: 0, bevindingen: [] } : ok(l, c))
  const twee = await run({ ...A, ...VR('review', { open_p2_p3, sentinel_vragen, bevindingen_onvolledig, aanvaarde_afwijkingen: [] }) }, leeg)
  assert.equal(twee.r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(twee.r.open_p2_p3, open_p2_p3); assert.deepEqual(twee.r.vragen, ['q?']); assert.deepEqual(twee.r.meldingen, [])
  const zonder = await run({ ...A, ...VR('review', { aanvaarde_afwijkingen: [] }) }, leeg); assert.match(zonder.r.meldingen.join(), /zonder open_p2_p3/)
  await geblokt({ ...A, ...VR('review', { open_p2_p3: 'geen' }) }, 'open_p2_p3 is geen geldige lijst'); await geblokt({ ...A, ...VR('review', { open_p2_p3: [P] }) }, 'open_p2_p3 is geen geldige lijst')
})
await geval('vervolg.herstel gaat eerst naar Neo-diep, daarna de volledige controle', async () => {
  const { r, calls, prompts } = await run({ ...A, ...VR('controle', { herstel: ['src/x.ts:4 foutmelding vertalen'] }) }, ok)
  assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.ok(prompts['neo-fix-opdracht'].includes('foutmelding vertalen')); assert.ok(calls.indexOf('neo-fix-opdracht') < calls.indexOf('gates')); assert.equal(r.fixrondes, 0)
  const stuk = await run({ ...A, ...VR('controle', { herstel: ['x'] }) }, (l, c) => (l === 'neo-fix-opdracht' ? { ...ok(l, c), ok: false } : ok(l, c))); assert.equal(stuk.r.status, 'GEBLOKKEERD'); assert.equal(stuk.r.stap, 'fix opdracht')
  const niet = await run({ ...A, ...VR('controle', { herstel: ['x'] }) }, (l, c) => (l === 'neo-fix-opdracht' ? { ...ok(l, c), commits: [], opmerking: 'f:1 niet gedaan' } : ok(l, c)))
  assert.deepEqual(niet.r.herstel, ['x']); assert.match(niet.r.meldingen.join(), /geen wijziging: f:1 niet gedaan/); assert.deepEqual(r.herstel, [])
  const vraag = await run({ ...A, ...VR('controle', { herstel: ['x', 'y'] }) }, (l, c) => (l === 'neo-fix-opdracht' ? { ...ok(l, c), productvraag: '?' } : ok(l, c))); assert.deepEqual(vraag.r.herstel, ['x', 'y'])
  await geblokt({ ...A, ...VR('review', { herstel: ['x'] }) }, 'start vanaf controle')
})
await geval('elke vraag noemt stap en hervat', async () => {
  const { r } = await run(A, (l, c) => (l === 'gates' ? { uitslag: 'ROOD', fouten: ['x'], logmap: '' } : l === 'neo-fix-controle' ? { ...ok(l, c), productvraag: '3 of 4?' } : ok(l, c)))
  assert.equal(r.status, 'WACHT_OP_CARLO'); assert.equal(r.stap, 'fix controle'); assert.match(r.hervat, /start controle/)
  const pre = await run(A, (l, c) => (l === 'preflight' ? { ...ok(l, c), productvragen: ['welke?'] } : ok(l, c))); assert.equal(pre.r.stap, 'preflight'); assert.ok(pre.r.hervat)
})
await geval('vaste test: akkoord van Carlo is de enige uitzondering; werkmap schoon bij een vraag', async () => {
  const p = await promptsVan({}, (() => { let i = 0; return (l, c) => (l === 'gates' && i++ === 0 ? { uitslag: 'ROOD', fouten: ['x'], logmap: '' } : ok(l, c)) })())
  for (const l of ['neo-WP1', 'neo-fix-controle']) assert.match(p[l], /precies de wijziging uit een antwoord met akkoord=true voor dat bestand/)
  assert.match(p['neo-WP1'], /laat de werkmap schoon achter/)
})
await geval('een weigering blijft gelden na een akkoord op iets anders in hetzelfde bestand', async () => {
  const NEE = { ...DREMPEL, akkoord: false }, ANDERS = ANT(true, CFG, 'reporter json toevoegen'), stil = G([F(1, { waar: CFG })])
  await naarCarlo(stil, metAntw(NEE, ANDERS), LC); await naarCarlo(stil, metAntw(ANDERS, NEE), LC)
  await naarCarlo(AVD('spec §9: drempel van 80 naar 60'), metAntw(NEE), LC, [`${CFG} drempel van 80 naar 60`]) // een oudere specregel wint niet van de weigering
  assert.equal((await guardMet(stil, metAntw(NEE, DREMPEL), LC)).r.status, 'KLAAR_VOOR_CARLO') // later alsnog akkoord op precies die wijziging
  const vast = await naarFix(G([F(1, { waar: VAST })]), metAntw(ANT(false, VAST, 'assertie weghalen')), LV); assert.ok(vast) // vaste test: terugzetten, geen nieuwe vraag
})
await geval('het pad met een tabelstreep is geen bron', async () => {
  for (const b of [`${VAST} |`, `| ${VAST} |`, `\`${VAST}\` |`]) await naarCarlo(AVD(`spec §9: ${b}`, VAST), {}, LV, [`| \`${VAST}\` | blijft ongewijzigd |`, `| ${VAST} | blijft ongewijzigd |`])
})
await geval('pad met regelnummer, of pad en pakketnaam samen, is geen bron', async () => {
  await naarCarlo(AVD(`spec §9: ${CFG}:12`), {}, LC, [`${CFG}:12 blijft zo`])
  await naarCarlo(AVD('spec §9: zod | package.json', 'package.json'), {}, LZ, ['| zod | package.json | niet toevoegen |'])
  assert.match((await promptsVan()).guard, /kies dan altijd aanvaard met dat citaat/)
})
await geval('herstel blijft staan tot alles gedaan is, ook als de run eerder stopt', async () => {
  const V = { ...A, ...VR('controle', { herstel: ['a', 'b'] }) }
  const half = await run(V, (l, c) => (l === 'neo-fix-opdracht' ? { ...ok(l, c), opmerking: 'b: niet gedaan' } : ok(l, c)))
  assert.deepEqual(half.r.herstel, ['a', 'b']); assert.match(half.r.meldingen.join(), /b: niet gedaan/); assert.doesNotMatch(half.r.meldingen.join(), /geen wijziging/); assert.match(half.prompts['neo-fix-opdracht'], /letterlijk in opmerking/)
  const pre = await run(V, (l, c) => (l === 'preflight' ? { ...ok(l, c), productvragen: ['welke?'] } : ok(l, c))); assert.deepEqual(pre.r.herstel, ['a', 'b'])
})
await geval('steeds opnieuw mergen van de basisbranch stopt', async () => {
  let n = 0
  const { r } = await run(A, (l, c) => { if (l === 'basis' && ++n > 20) throw new Error('eindeloos'); return l === 'basis' ? { gemerged: true, conflict: false } : ok(l, c) })
  assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'basis')
})
if (rodeGevallen.length) { console.error(`${rodeGevallen.length} rode gevallen:\n- ${rodeGevallen.join('\n- ')}`); process.exit(1) }
console.log('slice-build droogtest: ok')
