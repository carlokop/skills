// Droogtest van de besturing: nepagents, geen netwerk. Gebruik: node test-slice-build.mjs
import { readFileSync } from 'node:fs'
import assert from 'node:assert/strict'
const src = readFileSync(new URL('./slice-build.js', import.meta.url), 'utf8').replace('export const meta', 'const meta')
const run = (args, fake) => {
  const calls = []
  const agent = async (p, o) => { calls.push(o.label); return fake(o.label, calls) }
  const parallel = (ts) => Promise.all(ts.map((t) => t()))
  return new Function('args', 'agent', 'parallel', 'phase', 'log', `return (async()=>{${src}})()`)(args, agent, parallel, () => {}, () => {}).then((r) => ({ r, calls }))
}
const A = { slice: 'SL-1', repo: 'o/r', werkmap: '/w', basis: 'abc1234' }
const ok = (l, c) => l.startsWith('neo-fix') ? { ok: true, commits: ['f'], gates_snel: 'groen', productvraag: '', opmerking: '' } : ({
  'preflight': { ok: true, reden: '', spec_sha: 's', regels_schatting: 500, stack: 'nextjs', gates: ['test=npm test'], acs: ['AC-01.1 t/m AC-01.2 (groep zoals de preflight die levert)'], werkpakketten: [{ id: 'WP1', titel: 't', ui: false }], productvragen: [] },
  'trace-rood': { ok: true, ran_red: true, red_sha: 'r', bestanden: ['a.test.ts'], per_ac: [{ ac: 'AC-01.1', test: 'a' }, { ac: 'AC-01.2', test: 'b' }], opmerking: '' },
  'neo-WP1': { ok: true, commits: ['c'], gates_snel: 'groen', productvraag: '', opmerking: '' },
  'gates': { uitslag: 'GROEN', fouten: [], logmap: '' },
  'gate-proef': { uitslag: 'GROEN', fouten: [], logmap: '' },
  'guard': { ok: true, afgezwakt: [] },
  'ac-verificatie': { per_ac: [{ ac: 'AC-01.1', uitslag: 'PASS', bewijs: 'x' }, { ac: 'AC-01.2', uitslag: 'PASS', bewijs: 'x' }] },
  'slice-pr': { ok: true, nummer: 7, head: 'h1', regels: 500, parts: 2, reden: '' },
  'review-code': { verdict: 'approved', head: 'h1', review_url: '', bevindingen: [{ prioriteit: 'P3', titel: 't', bestand: 'f', regel: 1 }], vragen: [] },
  'review-security': { verdict: 'approved', head: 'h1', review_url: '', bevindingen: [], vragen: [] },
  'ci': { ci: 'groen', details: '' },
}[l])

let { r, calls } = await run(A, ok)
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.open_p2_p3.length, 1); assert.equal(r.fixrondes, 0)

// afzwakken: twee fixrondes, daarna geblokkeerd
;({ r } = await run(A, (l, c) => (l === 'guard' ? { ok: false, afgezwakt: [{ wat: 'skip', waar: 'a.test.ts' }] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /2 fixrondes/)

// ONZEKER telt als FAIL
;({ r } = await run(A, (l, c) => (l === 'ac-verificatie' ? { per_ac: [{ ac: 'AC-01.1', uitslag: 'ONZEKER', bewijs: '' }, { ac: 'AC-01.2', uitslag: 'PASS', bewijs: '' }] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD')

// incomplete: geen fix, wel melding
;({ r, calls } = await run(A, (l, c) => (l === 'review-security' ? { verdict: 'incomplete', head: 'h1', review_url: '', bevindingen: [], vragen: [] } : ok(l, c))))
assert.equal(r.status, 'REVIEW_ONVOLLEDIG'); assert.ok(!calls.some((x) => x.startsWith('neo-fix')))

// changes: één fix, daarna approved
let n = 0
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' && n++ === 0 ? { verdict: 'changes', head: 'h1', review_url: '', bevindingen: [{ prioriteit: 'P1', titel: 'x', bestand: 'f', regel: 1 }], vragen: [] } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1)

// productvraag stopt de run; rode tests zonder dekking blokkeren
;({ r } = await run(A, (l, c) => (l === 'neo-WP1' ? { ok: false, commits: [], gates_snel: '', productvraag: 'welke kleur?', opmerking: '' } : ok(l, c))))
assert.equal(r.status, 'WACHT_OP_CARLO')
;({ r } = await run(A, (l, c) => (l === 'trace-rood' ? { ...ok(l), per_ac: [] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'rood')
// gate-proef INFRA: stop vóór rood en bouw; geen enkele Opus- of bouwagent draait
;({ r, calls } = await run(A, (l, c) => (l === 'gate-proef' ? { uitslag: 'INFRA', fouten: ['allowlist'], logmap: '' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'gate-proef'); assert.ok(!calls.includes('trace-rood') && !calls.includes('ac-verificatie'))

// gates INFRA in de controle: direct stoppen, AC-verificatie draait niet
;({ r, calls } = await run(A, (l, c) => (l === 'gates' ? { uitslag: 'INFRA', fouten: ['.devloop ontbreekt'], logmap: '' } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.equal(r.stap, 'gates'); assert.ok(!calls.includes('ac-verificatie'))

// time-out: één herhaling, daarna groen
let m = 0
;({ r, calls } = await run(A, (l, c) => (l === 'gates' && m++ === 0 ? { uitslag: 'INFRA', fouten: ['time-out'], logmap: '' } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(calls.filter((x) => x === 'ac-verificatie').length, 1)

// gates ROOD: AC-verificatie slaat over tot de fix is gedaan
let k = 0
;({ r, calls } = await run(A, (l, c) => (l === 'gates' && k++ === 0 ? { uitslag: 'ROOD', fouten: ['lint'], logmap: '' } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1); assert.equal(calls.filter((x) => x === 'ac-verificatie').length, 1)
// P1 bij verdict approved: toch een fixronde, daarna door
let p = 0
;({ r, calls } = await run(A, (l, c) => (l === 'review-code' && p++ === 0 ? { verdict: 'approved', head: 'h1', review_url: '', bevindingen: [{ prioriteit: 'P1', titel: 'x', bestand: 'f', regel: 1 }], vragen: [] } : ok(l, c))))
assert.equal(r.status, 'KLAAR_VOOR_CARLO'); assert.equal(r.fixrondes, 1); assert.ok(calls.some((x) => x.startsWith('neo-fix')))

// P1 blijft na twee fixrondes: geblokkeerd, niet klaar
;({ r } = await run(A, (l, c) => (l === 'review-code' ? { verdict: 'approved', head: 'h1', review_url: '', bevindingen: [{ prioriteit: 'P1', titel: 'x', bestand: 'f', regel: 1 }], vragen: [] } : ok(l, c))))
assert.equal(r.status, 'GEBLOKKEERD'); assert.match(r.reden, /2 fixrondes/)
console.log('slice-build droogtest: ok')
