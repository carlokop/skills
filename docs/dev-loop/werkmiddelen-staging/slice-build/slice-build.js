export const meta = {
  name: 'slice-build',
  description: 'Bouwt één hele slice uit docs/slices/SL-n.md: rode tests, bouw per werkpakket, controles, slice-PR, code- en securityreview in delen, CI',
  whenToUse: 'Na een gemergede spec-PR. args: {slice:"SL-1", repo:"owner/naam", werkmap:"/pad/hoofdworktree", basis:"<sha>", allowlist:"~/.config/devloop/allowlist-<project>.json"}',
  phases: [
    { title: 'Preflight', detail: 'spec op origin/main, schone hoofdworktree, branch slice/SL-n' },
    { title: 'Gate-proef', detail: 'gates één keer op de basis vóór de bouw; INFRA of rood stopt hier' },
    { title: 'Rood', detail: 'Trace schrijft per AC een falende test; de tests liggen daarna vast' },
    { title: 'Bouw', detail: 'Neo per werkpakket, Impeccable bij UI' },
    { title: 'Controle', detail: 'gates + gitleaks, afzwakcontrole, AC-verificatie; hoogstens 2 fixrondes' },
    { title: 'Review', detail: 'slice-PR, code- en securityreview in delen, CI' },
  ],
}
// shortcut: één slice tegelijk in de hoofdworktree (gate-runner en review-poll eisen die of een registreerde taakworktree); parallelle slices vragen worktrees.
const MAX_FIX = 2
const { slice, repo, werkmap, basis } = args
const allowlist = args.allowlist || '~/.config/devloop/allowlist-test-devloop.json'
if (!slice || !repo || !werkmap || !basis) return { status: 'GEBLOKKEERD', reden: 'args slice, repo, werkmap en basis zijn verplicht' }
const spec = `docs/slices/${slice}.md`
const branch = `slice/${slice}`
const WERK = `Werkmap: ${werkmap} (de hoofdworktree; werk alleen daar, op branch ${branch}). Specificatie: ${spec}.`
const S = (props, required) => ({ type: 'object', properties: props, required: required || Object.keys(props) })
const str = { type: 'string' }, bool = { type: 'boolean' }, arr = (i) => ({ type: 'array', items: i })

const PRE = S({
  ok: bool, reden: str, spec_sha: str, regels_schatting: { type: 'number' }, stack: str, gates: arr(str),
  acs: arr(str), werkpakketten: arr(S({ id: str, titel: str, ui: bool })), productvragen: arr(str),
})
const RED = S({ ok: bool, ran_red: bool, red_sha: str, bestanden: arr(str), per_ac: arr(S({ ac: str, test: str })), opmerking: str })
const BOUW = S({ ok: bool, commits: arr(str), gates_snel: str, productvraag: str, opmerking: str })
const GATES = S({ uitslag: { enum: ['GROEN', 'ROOD', 'INFRA'] }, fouten: arr(str), logmap: str })
const GUARD = S({ ok: bool, afgezwakt: arr(S({ wat: str, waar: str })) })
const AC = S({ per_ac: arr(S({ ac: str, uitslag: { enum: ['PASS', 'FAIL', 'ONZEKER'] }, bewijs: str })) })
const PRS = S({ ok: bool, nummer: { type: 'number' }, head: str, regels: { type: 'number' }, parts: { type: 'number' }, reden: str })
const REV = S({
  verdict: { enum: ['approved', 'changes', 'incomplete', 'too_big', 'fout'] }, head: str, review_url: str,
  bevindingen: arr(S({ prioriteit: { enum: ['P0', 'P1', 'P2', 'P3'] }, titel: str, bestand: str, regel: { type: 'number' } })), vragen: arr(str),
})
const CI = S({ ci: { enum: ['groen', 'rood', 'geen'] }, details: str })

// ---- Preflight
phase('Preflight')
const pre = await agent(`${WERK}
Preflight, alleen controleren en voorbereiden:
1. \`git fetch origin\`; staat ${spec} op origin/main (\`git cat-file -e origin/main:${spec}\`)? Lees de spec uit origin/main en geef spec_sha (\`git rev-parse origin/main:${spec}\`).
2. Is de hoofdworktree schoon (\`git status --porcelain\`, .devloop telt niet mee) en bestaat ${branch} nog niet? Maak ${branch} aan vanaf ${basis} en check hem uit. Basis ${basis} moet een voorganger van origin/main zijn.
3. Lees de spec: AC-id's (bijv. AC-3.2), werkpakketten in bouwvolgorde (id, titel, ui=true als het scherm of component bouwt), de stack, de schatting van regels, en open productvragen (sectie Aannames/Open vragen die nog een antwoord van Carlo nodig hebben).
4. gates: de commando's als "label=commando" die op deze stack bestaan (lint, typecheck, test, build; alleen scripts uit package.json op de basis) plus "secrets=gitleaks dir . --redact --no-banner" als gitleaks bestaat. Verifieer dat ze bestaan; zet niets nieuws op.
5. ok=false met reden als iets niet klopt: spec niet op main, werkmap vuil, schatting boven 2000 regels, productvragen open.
Voer geen code uit buiten deze controles.`, { model: 'haiku', schema: PRE, label: 'preflight' })
if (!pre || !pre.ok) return { status: 'GEBLOKKEERD', stap: 'preflight', pre }
if (pre.productvragen.length) return { status: 'WACHT_OP_CARLO', vragen: pre.productvragen }
// De preflight levert soms groepen ("AC-01.1 t/m AC-01.12 (..)") in plaats van losse id's: breid ze uit tot één id per AC.
const expand = (lijst) => {
  const ids = new Set()
  for (const t of lijst) {
    for (const m of t.matchAll(/AC-(\d+)\.(\d+)\s*t\/m\s*AC-\1\.(\d+)/g)) for (let i = +m[2]; i <= +m[3]; i++) ids.add(`AC-${m[1]}.${i}`)
    for (const m of t.matchAll(/AC-\d+\.\d+/g)) ids.add(m[0])
  }
  return [...ids]
}
const ACS = expand(pre.acs)
if (!ACS.length) return { status: 'GEBLOKKEERD', stap: 'preflight', reden: 'geen AC-id\'s herkend in pre.acs', pre }

// ---- Gate-proef: de gates één keer op de basis, vóór de dure rondes. Omgevingsfouten (INFRA) komen zo goedkoop boven; de basis moet groen zijn.
const SECRET_GATE = 'secret_scan=gitleaks git --redact --no-banner .'
const gateArgs = pre.gates.map((g) => (/^secret/.test(g) ? SECRET_GATE : g)).map((g) => `--gate '${g}'`).join(' ')
const gatesAgent = (label) => agent(`${WERK}
Maak eerst de map ${werkmap}/.devloop aan als die ontbreekt (mkdir -p; hij staat in .gitignore, gate-runner eist hem). Draai daarna de volledige gates met gate-runner (alleen dit werkmiddel, geen eigen commando's): \`python3 -I ~/.config/devloop/bin/gate-runner.py run --worktree ${werkmap} --key ${slice} --basis ${basis} --log-dir ${werkmap}/.devloop/${slice}-gates --allowlist ${allowlist} --eis-schoon ${gateArgs}\`.
Vertaal de uitslag: GROEN, ROOD (met de falende gates en de eerste foutregels in fouten) of INFRA (time-out, programma niet gevonden, geweigerd: geen herstelronde). Verzin niets: alleen wat het script meldt.`, { model: 'haiku', schema: GATES, label })
phase('Gate-proef')
const proef = await gatesAgent('gate-proef')
if (!proef || proef.uitslag !== 'GROEN') return { status: 'GEBLOKKEERD', stap: 'gate-proef', reden: 'gates niet groen op de basis vóór de bouw (omgeving of basis)', proef }

// ---- Rood
phase('Rood')
const red = await agent(`${WERK}
Je bent Trace. Schrijf per acceptatiecriterium uit de spec (${pre.acs.join(', ')}) minstens één falende test, volgens het testplan in de spec. Lees GEEN productiecode van de bouwer (die is er nog niet); gebruik alleen de spec, het contract en bestaande testconventies.
Draai de tests en toon dat ze rood zijn om de juiste reden: gedrag of een module die het contract vastlegt bestaat nog niet. Een fout in de test zelf (syntaxfout, verkeerd pad dat het contract niet noemt) is geen rood: herstel die. Commit alleen testbestanden op ${branch} als "test(${slice}): rode tests per AC" en geef red_sha. Verifieer volgens verification-before-completion: ran_red=true alleen met echte uitvoer. Geen push.`,
  { agentType: 'trace:trace', schema: RED, label: 'trace-rood' })
const gedekt = red && ACS.every((a) => red.per_ac.some((t) => t.ac === a))
if (!red || !red.ok || !red.ran_red || !gedekt) return { status: 'GEBLOKKEERD', stap: 'rood', red, ontbrekend: red ? ACS.filter((a) => !red.per_ac.some((t) => t.ac === a)) : ACS }
const vast = red.bestanden.join(', ')

// ---- Bouw
phase('Bouw')
for (const wp of pre.werkpakketten) {
  const b = await agent(`${WERK}
Je bent Neo. Bouw werkpakket ${wp.id} (${wp.titel}) uit de spec, tests eerst waar de spec dat vraagt. De rode tests van Trace liggen vast en zijn alleen-lezen: ${vast}. Pas ze niet aan en haal geen assertion, skip of drempel weg. Extra tests mag in nieuwe bestanden.
${wp.ui ? 'Dit werkpakket bouwt UI: gebruik Impeccable (verplicht) volgens de paginabrief in de spec.\n' : ''}Stack: ${pre.stack}. Houd je aan de aannames in de spec. Raakt een beslissing een echte productkeuze die niet in de spec staat: bouw niet door, zet haar in productvraag en stop.
Draai vóór de oplevering de snelle gates (lint, typecheck, de tests van dit werkpakket) en commit op ${branch} ("feat(${slice}): ${wp.id} ..."). Geen push.`,
    { agentType: 'neo:neo', schema: BOUW, label: `neo-${wp.id}` })
  if (!b) return { status: 'GEBLOKKEERD', stap: `bouw ${wp.id}`, reden: 'agent gaf geen resultaat' }
  if (b.productvraag) return { status: 'WACHT_OP_CARLO', stap: `bouw ${wp.id}`, vragen: [b.productvraag], hervat: 'antwoord in de spec of aannames, dan resumeFromRunId' }
  if (!b.ok) return { status: 'GEBLOKKEERD', stap: `bouw ${wp.id}`, b }
}

// ---- Controle en review in één lus; samen hoogstens MAX_FIX fixrondes
// De secrets-poort staat vast op het commando van de allowlist (`secret_scan`); zie de gate-proef.
const verifieer = async () => {
  phase('Controle')
  const [g, guard] = await parallel([
    () => gatesAgent('gates'),
    () => agent(`${WERK}
Controleer of de bouw tests of checks heeft afgezwakt. Vergelijk ${red.red_sha}..HEAD:
- de vaste tests (${vast}): elke wijziging of verwijdering is afgezwakt (alleen toevoegen in nieuwe bestanden is toegestaan);
- nieuwe skip/only/xit/todo, @ts-ignore, @ts-expect-error, eslint-disable, istanbul ignore, \`|| true\`, lege catch;
- verwijderde of verlaagde assertions, drempels in CONSTRAINTS.md, lint- of tsconfig-regels, vitest/jest-config, CI-bestanden, package.json-scripts;
- nieuwe pakketten die niet in de spec staan.
ok=true alleen als er niets is. Lees niet wat de bouwer beweert; lees de diff.`, { model: 'sonnet', schema: GUARD, label: 'guard' }),
  ])
  // De dure AC-verificatie (Opus) pas als de gates groen zijn en niets is afgezwakt: anders toetst hij code die toch terug moet.
  const ac = g && g.uitslag === 'GROEN' && guard && guard.ok
    ? await agent(`${WERK}
Je bent Trace. Verifieer per AC (${pre.acs.join(', ')}) met bewijs uit een test die je zelf draait of uit code die je leest: PASS, FAIL of ONZEKER. ONZEKER telt als FAIL. Lees de spec en test het gedrag, niet de bedoeling van de bouwer. Gebruik verification-before-completion en conformity-check. Bij UI: controleer de paginabrief en draai de browsercheck als een browser beschikbaar is, anders ONZEKER met de reden.`,
      { agentType: 'trace:trace', schema: AC, label: 'ac-verificatie' })
    : null
  const open = []
  if (!g || g.uitslag === 'INFRA') open.push({ soort: 'infra', detail: g ? g.fouten : 'gates gaf geen resultaat' })
  else if (g.uitslag === 'ROOD') open.push({ soort: 'gates', detail: g.fouten })
  if (!guard || !guard.ok) open.push({ soort: 'afgezwakt', detail: guard ? guard.afgezwakt : 'guard gaf geen resultaat' })
  if (ac) {
    const slecht = ac.per_ac.filter((a) => a.uitslag !== 'PASS')
    if (slecht.length || ACS.some((a) => !ac.per_ac.some((x) => x.ac === a))) open.push({ soort: 'ac', detail: slecht })
  } else if (!open.length) open.push({ soort: 'ac', detail: [{ ac: '*', uitslag: 'ONZEKER', bewijs: 'geen resultaat' }] })
  return open
}
const fix = (open, bron) => agent(`${WERK}
Je bent Neo. Los deze bevindingen (${bron}) op: ${JSON.stringify(open)}. De vaste tests (${vast}) mag je niet wijzigen: een rode test betekent dat de code fout is. Verzwak geen check. Is een bevinding een spec-fout of een productvraag, los hem niet op maar zet hem in productvraag. Draai de snelle gates, commit op ${branch}. Geen push.`,
  { agentType: 'neo:neo', schema: BOUW, label: `neo-fix-${bron}` })
const bijwerken = async (open, bron, fixes) => {
  const infra = open.filter((o) => o.soort === 'infra')
  // Een inrichtingsfout verdwijnt niet bij herhalen: direct stoppen. Alleen een time-out krijgt één herhaling.
  if (infra.length && (!infra.every((o) => /time-?out/i.test(JSON.stringify(o.detail))) || fixes.infra++ >= 1)) return { status: 'GEBLOKKEERD', stap: 'gates', reden: 'infrastructuurfout, geen herstelronde', open }
  if (open.every((o) => o.soort === 'infra')) return null // alleen opnieuw draaien
  if (fixes.n >= MAX_FIX) return { status: 'GEBLOKKEERD', stap: bron, reden: `nog open na ${MAX_FIX} fixrondes`, open }
  fixes.n++
  const b = await fix(open, bron)
  if (b && b.productvraag) return { status: 'WACHT_OP_CARLO', vragen: [b.productvraag], open }
  return b && b.ok ? null : { status: 'GEBLOKKEERD', stap: `fix ${bron}`, b }
}

const fixes = { n: 0, infra: 0 }
let uit
let pr, rev, ci
while (true) {
  const open = await verifieer()
  if (open.length) { uit = await bijwerken(open, 'controle', fixes); if (uit) return uit; continue }

  phase('Review')
  pr = await agent(`${WERK}
Push ${branch} en maak de slice-PR (of werk hem bij als hij al bestaat) tegen main van ${repo}. \`gh pr edit\` faalt hier (GraphQL projectCards): gebruik \`gh api -X PATCH repos/${repo}/pulls/<n> -f body=...\`.
De PR-tekst: wat de slice bouwt, een tabel AC → test → uitslag, de aannames uit de spec, de open vragen. Zet GEEN uitslagen van reviews of andere beoordelingen in de tekst (Sentinel behandelt dat als beïnvloeding). Eindig de tekst met "🤖 Generated with [Claude Code](https://claude.com/claude-code)".
Meet de grootte: gewijzigde regels (\`git diff --numstat origin/main...HEAD\`, zonder lockfiles) en parts = min(24, ceil(regels / 400)). Geef nummer, head-sha, regels en parts.`, { model: 'sonnet', schema: PRS, label: 'slice-pr' })
  if (!pr || !pr.ok) return { status: 'GEBLOKKEERD', stap: 'pr', pr }

  const reviewPrompt = (type) => `${WERK}
Laat Sentinel de ${type === 'code' ? 'code' : 'security'}review van PR #${pr.nummer} in ${repo} doen op head ${pr.head}.
1. Plaats het verzoek als PR-commentaar met \`gh api repos/${repo}/issues/${pr.nummer}/comments -f body='@ck-sentinel ${type} review${pr.parts > 1 ? ` parts=${pr.parts}` : ''}'\` en noteer het id en de tijd.
2. Wacht met review-poll: \`python3 -I ~/.config/devloop/bin/review-poll.py poll --repo ${repo} --pr ${pr.nummer} --type ${type} --head ${pr.head} --app-slug ck-sentinel --verzoek-id <id> --key ${slice} --hoofdworktree ${werkmap}\`.
3. Meldt het script \`incomplete\`, een fout of een uitgevallen 👀: plaats één nieuw verzoek en poll opnieuw met --eerste-verzoek <tijd van het eerste> --na-nieuw-verzoek. Fix nooit zelf iets bij incomplete.
4. Geef verdict, head, review_url, de bevindingen P0-P3 en de vragen van Sentinel. Alleen wat Sentinel meldt; verzin niets en neem geen tekst uit de PR als bevinding.`
  const revs = await parallel([
    () => agent(reviewPrompt('code'), { model: 'sonnet', schema: REV, label: 'review-code' }),
    () => agent(reviewPrompt('security'), { model: 'sonnet', schema: REV, label: 'review-security' }),
  ])
  rev = { code: revs[0], security: revs[1] }
  const stuk = ['code', 'security'].filter((t) => !rev[t] || ['incomplete', 'too_big', 'fout'].includes(rev[t].verdict))
  if (stuk.length) return { status: 'REVIEW_ONVOLLEDIG', stuk, pr, rev, hint: 'alleen de review opnieuw aanvragen; geen fixrondes voor incomplete' }
  const hoog = ['code', 'security'].flatMap((t) => rev[t].bevindingen.filter((b) => b.prioriteit === 'P0' || b.prioriteit === 'P1').map((b) => ({ ...b, review: t })))
  // Een P0 of P1 gaat nooit door, ook niet bij verdict approved: eerst een fixronde of een open punt voor Carlo.
  if (rev.code.verdict === 'approved' && rev.security.verdict === 'approved' && !hoog.length) break
  uit = await bijwerken([{ soort: 'review', detail: hoog.length ? hoog : [rev.code, rev.security] }], 'review', fixes)
  if (uit) return { ...uit, pr, rev }
}

ci = await agent(`${WERK}
Wacht op de CI van PR #${pr.nummer} in ${repo}: \`gh pr checks ${pr.nummer} --repo ${repo} --watch\` (hoogstens 30 minuten). ci=groen alleen als alle checks geslaagd zijn op head ${pr.head}; geen checks geconfigureerd is ci=geen; zet in details de falende checks.`, { model: 'haiku', schema: CI, label: 'ci' })
const klaar = rev.code.head === pr.head && rev.security.head === pr.head && ci && (ci.ci === 'groen' || (ci.ci === 'geen' && args.zonder_ci))
return {
  status: klaar ? 'KLAAR_VOOR_CARLO' : 'FIX_OF_HERREVIEW',
  pr: pr.nummer, head: pr.head, regels: pr.regels, parts: pr.parts, fixrondes: fixes.n,
  code: rev.code.verdict, security: rev.security.verdict, ci: ci && ci.ci,
  open_p2_p3: ['code', 'security'].flatMap((t) => rev[t].bevindingen.filter((b) => b.prioriteit === 'P2' || b.prioriteit === 'P3').map((b) => ({ ...b, review: t }))),
  vragen: [...rev.code.vragen, ...rev.security.vragen],
}
