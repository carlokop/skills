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
  'trace-rood': { ok: true, ran_red: true, red_sha: RS, bestanden: ['a.test.ts'], per_ac: [{ ac: 'AC-01.1', test: 'a' }, { ac: 'AC-01.2', test: 'b' }], opmerking: '' },
  'neo-WP1': { ok: true, commits: ['c'], gates_uitslag: 'groen', productvraag: '', opmerking: '', diep_nodig: false, diep_reden: '' },
  'gates': { uitslag: 'GROEN', fouten: [], logmap: '' },
  'gate-proef': { uitslag: 'GROEN', fouten: [], logmap: '' },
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
;({ r } = await run(A, (l, c) => (l === 'guard' ? { fout: '', aantal_feiten: 1, feiten: [{ id: 'F1', oordeel: 'afgezwakt', soort: 'herstelbaar', wat: 'skip', waar: 'a.test.ts', bron: '' }], extra: [] } : ok(l, c))))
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
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' ? REVOK('code', { verdict: 'changes', bevindingen: [{ prioriteit: 'P2', titel: 'x', bestand: 'f', regel: 1 }] }) : ok(l, c))))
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
;({ r, calls } = await run({ ...A, vervolg: { start: 'bouw', red_sha: RS, bestanden: ['a.test.ts'] } }, ok))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.ok(!calls.includes('gate-proef') && !calls.includes('trace-rood') && calls.includes('neo-WP1'))
;({ r, calls } = await run({ ...A, vervolg: { start: 'review', red_sha: RS, bestanden: ['a.test.ts'] } }, ok))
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
;({ r } = await run({ ...A, vervolg: { start: 'bouw', vanaf_wp: 'WP9', red_sha: RS, bestanden: ['a.test.ts'] } }, ok))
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
;({ r, calls } = await run({ ...A, vervolg: { start: 'bouw', vanaf_wp: 'WP2', red_sha: RS, bestanden: ['a.test.ts'] } }, (l, c) => (l === 'preflight' ? { ...ok(l), werkpakketten: WP3 } : l.startsWith('neo-WP') ? ok('neo-WP1') : ok(l, c))))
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
;({ prompts } = await run({ ...A, vervolg: { start: 'review', red_sha: RS, bestanden: ['a.test.ts'] } }, ok)); assert.match(prompts.preflight, /tabel Pakketten/)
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
let d = await delen(3000); assert.equal(d.r.status, 'KLAAR_VOOR_CARLO'); assert.equal(d.r.parts, 10); assert.deepEqual(d.v, ['', ''])
d = await delen(3001); assert.equal(d.r.parts, 11); assert.deepEqual(d.v, [' parts=11', ' parts=11'])
d = await delen(0); assert.equal(d.r.parts, 1)
// too_big: het aantal uit de marker, nooit lager dan het eerder gevraagde; securityreview vraagt meteen hetzelfde
d = await delen(500, { verdict: 'too_big', parts: 15 }); assert.equal(d.r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(d.v, ['', ' parts=15', ' parts=15'])
d = await delen(6000, { verdict: 'too_big', parts: 12 }); assert.deepEqual(d.v, [' parts=20', ' parts=20', ' parts=20'])
// een herhaling na een tijdelijke fout houdt het gevraagde aantal
d = await delen(6000, { verdict: 'incomplete', fout_soort: 'timeout' }); assert.deepEqual(d.v, [' parts=20', ' parts=20', ' parts=20'])
d = await delen(undefined); assert.equal(d.r.status, 'GEBLOKKEERD'); assert.equal(d.r.stap, 'pr')
// ---- sneller C: doorbouwen met rood van een later werkpakket
const PER = [{ ac: 'AC-01.1', test: 'a', groen_na: 'WP1' }, { ac: 'AC-01.2', test: 'b', groen_na: 'WP3' }]
const BW = (x = {}) => ({ ok: true, commits: ['c'], gates_uitslag: '', productvraag: '', opmerking: '', diep_nodig: false, diep_reden: '', rood: [], ...x })
const LATER = { ac: 'AC-01.2', test: 'b', oorzaak: 'later_wp' }, EIGEN = { ac: 'AC-01.2', test: 'b', oorzaak: 'eigen' }
const bouwRun = (perWp, extra = {}, per = PER) => run({ ...A, ...extra }, (l, c) => l === 'preflight' ? { ...ok(l), werkpakketten: WP3 } : l === 'trace-rood' ? { ...ok(l), per_ac: per } : l.startsWith('neo-WP') ? BW(perWp[l.slice(4)]) : ok(l, c))
const VOL = { ok: false, rood: [LATER] }
;({ r, calls, prompts } = await bouwRun({ WP1: VOL, WP2: VOL }))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.open_punten.map((x) => [x.wp, x.bevestigd]), [['WP1', true], ['WP2', true]]); assert.ok(calls.includes('gates') && calls.includes('guard'))
assert.deepEqual(r.rood_stand, { red_sha: RS, bestanden: ['a.test.ts'], per_ac: PER }); assert.ok(prompts['trace-rood'].includes('WP1, WP2, WP3'))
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
const VB = { start: 'bouw', vanaf_wp: 'WP2', red_sha: RS, bestanden: ['a.test.ts'] }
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
const guardMet = (g, extra = {}) => { let i = 0; return run({ ...A, ...extra }, (l, c) => l === 'guard' ? (Array.isArray(g) ? g[Math.min(i++, g.length - 1)] : g) : ok(l, c)) }
const telt = (calls, l) => calls.filter((x) => x === l).length
;({ r, calls } = await guardMet(G([F(1), F(2)]))); assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.deepEqual(r.aanvaarde_afwijkingen, [])
// onvolledig: ontbrekend, dubbel of verkeerd id, verkeerd aantal, fout van het hulpmiddel, geen resultaat -> één nieuwe poging, dan geblokkeerd zonder Neo-diep of AC
for (const g of [G([F(1)], { aantal_feiten: 2 }), G([F(1), F(1)]), G([F(2)]), G([], { aantal_feiten: 3 }), G([], { fout: '--red is geen commit' }), null]) {
  ;({ r, calls } = await guardMet(g)); assert.equal(r.status, 'GEBLOKKEERD'); assert.match(JSON.stringify(r.open), /afzwakcontrole onvolledig/)
  assert.equal(telt(calls, 'guard'), 2); assert.ok(!calls.some((x) => x.startsWith('neo-fix') || x.startsWith('ac-')))
}
;({ r } = await guardMet([G([], { aantal_feiten: 1 }), G([F(1)])])); assert.equal(r.status, 'KLAAR_VOOR_CARLO')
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
// aanvaard: alleen met spec §9/§11 of een letterlijk citaat uit een antwoord van Carlo
const ZOD = 'package.json: zod 4.1.0 toegevoegd, aanvaard door Carlo', AV = (bron) => G([F(1, { oordeel: 'aanvaard', wat: 'zod', waar: 'package.json', bron })])
const ANTW = { vervolg: { antwoorden: [{ vraag: 'mag de drempel omlaag naar 60?', antwoord: ZOD }] } }
for (const bron of ['spec §11: zod 4.1.0', 'antwoord: "zod 4.1.0  toegevoegd, aanvaard door Carlo"']) {
  ;({ r } = await guardMet(AV(bron), ANTW)); assert.equal(r.status, 'KLAAR_VOOR_CARLO', bron); assert.deepEqual(r.aanvaarde_afwijkingen, [{ wat: 'zod', waar: 'package.json', bron }])
}
for (const bron of ['', 'commitbericht van Neo', 'spec §3: zod', 'spec §1', 'antwoord: ', 'antwoord: zod', 'antwoord: mag de drempel omlaag naar 60', 'antwoord: vitest mag naar versie 5']) {
  ;({ r } = await guardMet(AV(bron), ANTW)); assert.equal(r.status, 'WACHT_OP_CARLO', bron); assert.deepEqual(r.aanvaarde_afwijkingen, [])
}
// een vast bestand kan niet met 'geen' worden afgedaan
;({ r } = await guardMet(G([F(1, { waar: 'a.test.ts:12' })]))); assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /2 fixrondes/)
// de opdracht: volledig pad, sha, basis en bestandsnaam tussen aanhalingstekens; bin alleen met een geldig pad
;({ prompts } = await run({ ...A, bin: '/proef/bin', vervolg: { start: 'controle', red_sha: RS, bestanden: ['test/een vaste.test.ts', 'b.test.ts'] } }, ok))
assert.ok(prompts.guard.includes(`python3 -I /proef/bin/afzwak-feiten.py --worktree /w --red ${RS} --basis "$(git merge-base origin/master HEAD)" --vast 'test/een vaste.test.ts' --vast 'b.test.ts' > /h/.devloop/F2-afzwak.json`))
assert.ok(prompts.preflight.includes('/proef/bin/afzwak-feiten.py')); assert.ok(prompts.gates.includes('~/.config/devloop/bin/gate-runner.py'))
;({ prompts } = await run(A, ok)); assert.ok(prompts.guard.includes('~/.config/devloop/bin/afzwak-feiten.py'))
await geblokt({ ...A, bin: '/x; id' }, 'bin')
// ---- sneller H: minder dubbel testen (opdrachttekst)
;({ r, prompts } = await run(A, ok))
assert.ok(/gerichte tests/.test(prompts['neo-WP1']) && /elke snelle gate uit de allowlist één keer/.test(prompts['neo-WP1']) && prompts['neo-WP1'].includes('met WP1 in de kolom WP') && prompts['neo-WP1'].includes('mktemp'))
assert.ok(/Draai geen tests, build of e2e/.test(prompts['slice-pr']) && prompts['slice-pr'].includes('{"ac":"AC-01.1","uitslag":"PASS","bewijs":"x","test":"a"}'))
;({ prompts } = await run({ ...A, vervolg: { start: 'review', red_sha: RS, bestanden: ['a.test.ts'] } }, ok)); assert.match(prompts['slice-pr'], /niet opnieuw gedraaid, zie CI/)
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
console.log('slice-build droogtest: ok')
