// Bouwt .bpmn (BPMN 2.0 + BPMNDI) en .svg uit de modelbronnen in deze map.
// Gebruik: node build.mjs [--validate]   (vereist bpmn-moddle voor --validate)
// Modelbron: <naam>.model.mjs met `export default { id, title, pools, nodes, flows }`.
// Alleen lezen en schrijven in 03-proces/; geen netwerk, geen uitvoer van modelinhoud.
import { readdirSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const out = join(here, '..');
const COL_W = 165, X0 = 90, LABEL_W = 30;
const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

const SIZE = {
  task: [124, 64], user: [124, 64], service: [124, 64], script: [124, 64], call: [124, 64],
  start: [36, 36], startMsg: [36, 36], end: [36, 36], endEsc: [36, 36], endMsg: [36, 36], endErr: [36, 36],
  catchMsg: [36, 36], throwMsg: [36, 36], catchTimer: [36, 36], bTimer: [30, 30], bError: [30, 30], bEsc: [30, 30],
  xor: [46, 46], and: [46, 46], or: [46, 46], data: [34, 44], store: [44, 40],
};
const isEvent = t => /^(start|end|catch|throw|b[A-Z])/.test(t);
const isBoundary = t => /^b[A-Z]/.test(t);
const isTask = t => ['task', 'user', 'service', 'script', 'call'].includes(t);
const isGate = t => t === 'xor' || t === 'and' || t === 'or';

function layout(m) {
  const LANE_H = m.laneH ?? 130;
  const lanes = []; let y = 0; const poolBox = {};
  for (const p of m.pools) {
    const ls = p.lanes?.length ? p.lanes : [{ id: p.id + '-lane', name: p.name, implicit: true }];
    const top = y;
    for (const l of ls) { lanes.push({ ...l, pool: p.id, y }); y += LANE_H; }
    poolBox[p.id] = { top, h: y - top };
    y += 28;
  }
  const maxCol = Math.max(...m.nodes.map(n => n.c ?? 0));
  const width = X0 + (maxCol + 1) * COL_W + 20;
  const laneOf = id => lanes.find(l => l.id === id);
  const geo = {};
  for (const n of m.nodes) {
    if (isBoundary(n.t)) continue;
    const lane = laneOf(n.lane); if (!lane) throw new Error(`${m.id}: onbekende lane ${n.lane} bij ${n.id}`);
    const [w, h] = SIZE[n.t]; const cx = X0 + n.c * COL_W + 60 + (n.dx ?? 0); const cy = lane.y + LANE_H / 2 + (n.dy ?? 0);
    geo[n.id] = { x: cx - w / 2, y: cy - h / 2, w, h, cx, cy };
  }
  for (const n of m.nodes.filter(n => isBoundary(n.t))) {
    const host = geo[n.on]; if (!host) throw new Error(`${m.id}: host ${n.on} van ${n.id}`);
    const [w, h] = SIZE[n.t]; const cx = host.cx + (n.bx ?? 0); const cy = host.y + host.h;
    geo[n.id] = { x: cx - w / 2, y: cy - h / 2, w, h, cx, cy, isB: true };
  }
  return { lanes, poolBox, width, geo, height: y - 28, lh: LANE_H };
}

function route(a, b, msg) {
  const A = a, B = b;
  if (msg) {
    const x1 = A.cx, x2 = B.cx; const down = B.cy > A.cy;
    const y1 = down ? A.y + A.h : A.y, y2 = down ? B.y : B.y + B.h; const ym = (y1 + y2) / 2;
    return x1 === x2 ? [[x1, y1], [x2, y2]] : [[x1, y1], [x1, ym], [x2, ym], [x2, y2]];
  }
  if (A.isB) { const toRight = B.cx >= A.cx; return [[A.cx, A.y + A.h], [A.cx, B.cy], [toRight ? B.x : B.x + B.w, B.cy]]; }
  if (Math.abs(A.cy - B.cy) < 2 && B.cx > A.cx) return [[A.x + A.w, A.cy], [B.x, B.cy]];
  if (Math.abs(A.cy - B.cy) < 2 && B.cx < A.cx) return [[A.x, A.cy], [B.x + B.w, B.cy]];
  if (B.cx > A.cx + 1) { // rechts uit, dan verticaal in
    const down = B.cy > A.cy;
    return [[A.x + A.w, A.cy], [B.cx, A.cy], [B.cx, down ? B.y : B.y + B.h]];
  }
  if (Math.abs(B.cx - A.cx) <= 1) { const down = B.cy > A.cy; return [[A.cx, down ? A.y + A.h : A.y], [B.cx, down ? B.y : B.y + B.h]]; }
  // terug: onderlangs
  const yb = Math.max(A.y + A.h, B.y + B.h) + 22;
  return [[A.cx, A.y + A.h], [A.cx, yb], [B.cx + 26, yb], [B.cx + 26, B.y + B.h]];
}

function wrap(text, n = 17) {
  const words = String(text).split(/\s+/); const lines = []; let cur = '';
  for (const w of words) { if ((cur + ' ' + w).trim().length > n && cur) { lines.push(cur); cur = w; } else cur = (cur + ' ' + w).trim(); }
  if (cur) lines.push(cur); return lines;
}

function toXml(m, L) {
  const tag = { task: 'task', user: 'userTask', service: 'serviceTask', script: 'scriptTask', call: 'callActivity', xor: 'exclusiveGateway', and: 'parallelGateway', or: 'inclusiveGateway' };
  const evDef = {
    start: '', startMsg: '<bpmn:messageEventDefinition/>', end: '', endEsc: '<bpmn:escalationEventDefinition/>', endMsg: '<bpmn:messageEventDefinition/>', endErr: '<bpmn:errorEventDefinition/>',
    catchMsg: '<bpmn:messageEventDefinition/>', throwMsg: '<bpmn:messageEventDefinition/>', catchTimer: '<bpmn:timerEventDefinition/>',
    bTimer: '<bpmn:timerEventDefinition/>', bError: '<bpmn:errorEventDefinition/>', bEsc: '<bpmn:escalationEventDefinition/>',
  };
  const evTag = t => t.startsWith('start') ? 'startEvent' : t.startsWith('end') ? 'endEvent' : t === 'throwMsg' ? 'intermediateThrowEvent' : t === 'catchMsg' || t === 'catchTimer' ? 'intermediateCatchEvent' : 'boundaryEvent';
  const inc = {}, outc = {}; const fid = (f, i) => f.id ?? `Flow_${i + 1}`;
  m.flows.forEach((f, i) => { if (f.m || f.a) return; (outc[f.f] ??= []).push(fid(f, i)); (inc[f.t] ??= []).push(fid(f, i)); });
  const nodeById = Object.fromEntries(m.nodes.map(n => [n.id, n]));
  const poolOf = id => { const n = nodeById[id]; const lane = L.lanes.find(l => l.id === n.lane); return lane?.pool; };
  let x = `<?xml version="1.0" encoding="UTF-8"?>\n<bpmn:definitions xmlns:bpmn="http://www.omg.org/spec/BPMN/20100524/MODEL" xmlns:bpmndi="http://www.omg.org/spec/BPMN/20100524/DI" xmlns:dc="http://www.omg.org/spec/DD/20100524/DC" xmlns:di="http://www.omg.org/spec/DD/20100524/DI" id="Defs_${m.id}" targetNamespace="https://carlokop.nl/dev-loop/${m.id}">\n`;
  x += `  <bpmn:collaboration id="Collab_${m.id}">\n`;
  for (const p of m.pools) x += `    <bpmn:participant id="${p.id}" name="${esc(p.name)}" processRef="Proc_${p.id}"/>\n`;
  m.flows.forEach((f, i) => { if (f.m) x += `    <bpmn:messageFlow id="${fid(f, i)}"${f.n ? ` name="${esc(f.n)}"` : ''} sourceRef="${f.f}" targetRef="${f.t}"/>\n`; });
  x += `  </bpmn:collaboration>\n`;
  const flowNodes = m.nodes.filter(n => n.t !== 'data' && n.t !== 'store');
  for (const p of m.pools) {
    x += `  <bpmn:process id="Proc_${p.id}" isExecutable="false">\n`;
    if (p.lanes?.length) {
      x += `    <bpmn:laneSet id="LS_${p.id}">\n`;
      for (const l of p.lanes) { x += `      <bpmn:lane id="${l.id}" name="${esc(l.name)}">\n`; for (const n of flowNodes.filter(n => n.lane === l.id)) x += `        <bpmn:flowNodeRef>${n.id}</bpmn:flowNodeRef>\n`; x += `      </bpmn:lane>\n`; }
      x += `    </bpmn:laneSet>\n`;
    }
    const mine = n => (isBoundary(n.t) ? poolOf(n.on) : poolOf(n.id)) === p.id || (isBoundary(n.t) ? false : false);
    const inPool = n => { const lane = n.lane ?? nodeById[n.on]?.lane; return L.lanes.find(l => l.id === lane)?.pool === p.id; };
    for (const n of m.nodes.filter(inPool)) {
      const doc = n.doc ? `<bpmn:documentation>${esc(n.doc)}</bpmn:documentation>` : '';
      const mi = n.loop ? `<bpmn:multiInstanceLoopCharacteristics isSequential="${n.loop === 'seq'}"/>` : '';
      const io = (inc[n.id] ?? []).map(i => `<bpmn:incoming>${i}</bpmn:incoming>`).join('') + (outc[n.id] ?? []).map(i => `<bpmn:outgoing>${i}</bpmn:outgoing>`).join('');
      if (n.t === 'data') x += `    <bpmn:dataObjectReference id="${n.id}" name="${esc(n.n)}"/>\n`;
      else if (n.t === 'store') x += `    <bpmn:dataStoreReference id="${n.id}" name="${esc(n.n)}"/>\n`;
      else if (isTask(n.t) || isGate(n.t)) x += `    <bpmn:${tag[n.t]} id="${n.id}" name="${esc(n.n)}">${doc}${io}${mi}</bpmn:${tag[n.t]}>\n`;
      else {
        const extra = isBoundary(n.t) ? ` attachedToRef="${n.on}" cancelActivity="${n.cancel === false ? 'false' : 'true'}"` : '';
        x += `    <bpmn:${evTag(n.t)} id="${n.id}"${n.n ? ` name="${esc(n.n)}"` : ''}${extra}>${doc}${io}${evDef[n.t]}</bpmn:${evTag(n.t)}>\n`;
      }
    }
    m.flows.forEach((f, i) => {
      if (f.m) return; if (poolOf(f.f) !== p.id && poolOf(nodeById[f.f].on ?? f.f) !== p.id) return;
      if (f.a) x += `    <bpmn:association id="${fid(f, i)}" sourceRef="${f.f}" targetRef="${f.t}"/>\n`;
      else x += `    <bpmn:sequenceFlow id="${fid(f, i)}"${f.n ? ` name="${esc(f.n)}"` : ''} sourceRef="${f.f}" targetRef="${f.t}"/>\n`;
    });
    x += `  </bpmn:process>\n`;
  }
  x += `  <bpmndi:BPMNDiagram id="Diagram_${m.id}">\n    <bpmndi:BPMNPlane id="Plane_${m.id}" bpmnElement="Collab_${m.id}">\n`;
  for (const p of m.pools) { const b = L.poolBox[p.id]; x += `      <bpmndi:BPMNShape id="${p.id}_di" bpmnElement="${p.id}" isHorizontal="true"><dc:Bounds x="0" y="${b.top}" width="${L.width}" height="${b.h}"/></bpmndi:BPMNShape>\n`; }
  for (const l of L.lanes.filter(l => !l.implicit)) x += `      <bpmndi:BPMNShape id="${l.id}_di" bpmnElement="${l.id}" isHorizontal="true"><dc:Bounds x="${LABEL_W}" y="${l.y}" width="${L.width - LABEL_W}" height="${L.lh}"/></bpmndi:BPMNShape>\n`;
  for (const n of m.nodes) { const g = L.geo[n.id]; x += `      <bpmndi:BPMNShape id="${n.id}_di" bpmnElement="${n.id}"${n.t === 'xor' ? ' isMarkerVisible="true"' : ''}><dc:Bounds x="${g.x}" y="${g.y}" width="${g.w}" height="${g.h}"/></bpmndi:BPMNShape>\n`; }
  m.flows.forEach((f, i) => { const pts = route(L.geo[f.f], L.geo[f.t], f.m); x += `      <bpmndi:BPMNEdge id="${fid(f, i)}_di" bpmnElement="${fid(f, i)}">${pts.map(([a, b]) => `<di:waypoint x="${a}" y="${b}"/>`).join('')}</bpmndi:BPMNEdge>\n`; });
  return x + `    </bpmndi:BPMNPlane>\n  </bpmndi:BPMNDiagram>\n</bpmn:definitions>\n`;
}

function toSvg(m, L) {
  const W = L.width + 20, H = L.height + 40; let s = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="-10 -30 ${W} ${H + 20}" width="${W}" height="${H + 20}" font-family="Helvetica,Arial,sans-serif" font-size="11">\n<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10z" fill="#222"/></marker><marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto"><path d="M0 0L10 5L0 10" fill="none" stroke="#222"/></marker></defs>\n<rect x="-10" y="-30" width="${W}" height="${H + 20}" fill="#fff"/>\n`;
  for (const p of m.pools) { const b = L.poolBox[p.id]; s += `<rect x="0" y="${b.top}" width="${L.width}" height="${b.h}" fill="#fafafa" stroke="#333"/><rect x="0" y="${b.top}" width="${LABEL_W}" height="${b.h}" fill="#e9eef5" stroke="#333"/><text transform="translate(19 ${b.top + b.h / 2}) rotate(-90)" text-anchor="middle" font-weight="bold">${esc(p.name)}</text>\n`; }
  for (const l of L.lanes.filter(l => !l.implicit)) s += `<rect x="${LABEL_W}" y="${l.y}" width="${L.width - LABEL_W}" height="${L.lh}" fill="none" stroke="#999"/><text transform="translate(${LABEL_W + 14} ${l.y + L.lh / 2}) rotate(-90)" text-anchor="middle" fill="#444">${esc(l.name)}</text>\n`;
  const lines = (txt, cx, cy, n) => { const ls = wrap(txt, n); const y0 = cy - (ls.length - 1) * 6.5; return ls.map((t, i) => `<text x="${cx}" y="${y0 + i * 13 + 4}" text-anchor="middle">${esc(t)}</text>`).join(''); };
  const cnt = {}; m.flows.forEach(f => { const k = (cnt[f.f] = (cnt[f.f] ?? 0) + 1) - 1; f.k = k; const pts = route(L.geo[f.f], L.geo[f.t], f.m); const d = pts.map((p, i) => (i ? 'L' : 'M') + p[0] + ' ' + p[1]).join(''); s += `<path d="${d}" fill="none" stroke="#222" ${f.m ? 'stroke-dasharray="6 4" marker-end="url(#o)"' : f.a ? 'stroke-dasharray="2 3" stroke="#777"' : 'marker-end="url(#a)"'}/>`; if (f.n) { const mid = pts[Math.floor(pts.length / 2) - 1]; const nx = (pts[0][0] + pts[1][0]) / 2, ny = (pts[0][1] + pts[1][1]) / 2; s += `<text x="${nx + 3}" y="${ny - 4 + f.k * 12}" font-size="10" fill="#a33">${esc(f.n)}</text>`; } s += '\n'; });
  for (const n of m.nodes) {
    const g = L.geo[n.id]; const t = n.t;
    if (isTask(t)) { const fill = t === 'user' ? '#fff3cd' : t === 'service' ? '#e2f0d9' : t === 'script' ? '#e2f0d9' : '#eaf1fb'; s += `<rect x="${g.x}" y="${g.y}" width="${g.w}" height="${g.h}" rx="8" fill="${fill}" stroke="#222" stroke-width="${t === 'call' ? 3 : 1.4}"/>${lines(n.n, g.cx, g.cy, 18)}`; const mk = { user: 'U', service: 'S', script: 'S' }[t]; if (mk) s += `<text x="${g.x + 8}" y="${g.y + 13}" font-size="9" fill="#555">${mk}</text>`; if (t === 'call') s += `<text x="${g.cx}" y="${g.y + g.h - 4}" text-anchor="middle" font-size="12">${n.loop === 'par' ? '+ ∥' : n.loop === 'seq' ? '+ ≡' : '+'}</text>`; }
    else if (isGate(t)) { s += `<path d="M${g.cx} ${g.y}L${g.x + g.w} ${g.cy}L${g.cx} ${g.y + g.h}L${g.x} ${g.cy}z" fill="#fff" stroke="#222" stroke-width="1.4"/><text x="${g.cx}" y="${g.cy + 6}" text-anchor="middle" font-size="18">${t === 'xor' ? '×' : t === 'and' ? '+' : '○'}</text>`; if (n.n) s += `<text x="${g.cx}" y="${g.y - 5}" text-anchor="middle" font-size="10">${esc(n.n)}</text>`; }
    else if (t === 'data') s += `<path d="M${g.x} ${g.y}h20l14 12v32h-34z" fill="#fff" stroke="#222"/>${lines(n.n, g.cx, g.y + g.h + 12, 16)}`;
    else if (t === 'store') s += `<rect x="${g.x}" y="${g.y}" width="${g.w}" height="${g.h}" rx="10" fill="#fff" stroke="#222"/>${lines(n.n, g.cx, g.y + g.h + 12, 16)}`;
    else { const r = g.w / 2; const thick = t.startsWith('end') ? 4 : 1.6; const dash = isBoundary(t) ? ' stroke-dasharray="3 2"' : ''; const fill = t === 'endEsc' || t === 'bEsc' ? '#fde2e2' : '#fff'; s += `<circle cx="${g.cx}" cy="${g.cy}" r="${r}" fill="${fill}" stroke="#222" stroke-width="${thick}"${dash}/>`; const sym = { startMsg: '✉', endMsg: '✉', catchMsg: '✉', throwMsg: '✉', catchTimer: '◷', bTimer: '◷', bError: 'ϟ', endErr: 'ϟ', endEsc: '▲', bEsc: '▲' }[t]; if (sym) s += `<text x="${g.cx}" y="${g.cy + 4}" text-anchor="middle" font-size="${isBoundary(t) ? 11 : 14}">${sym}</text>`; if (n.n && n.lp === 'r') s += wrap(n.n, 16).map((t, i) => `<text x="${g.cx + r + 6}" y="${g.cy + 4 + i * 13 - (wrap(n.n, 16).length - 1) * 6.5}">${esc(t)}</text>`).join(''); else if (n.n) s += lines(n.n, g.cx, n.lp === 't' ? g.cy - r - 12 - (wrap(n.n, 18).length - 1) * 13 : g.cy + r + 14, 18); }
  }
  return s + '</svg>\n';
}

function toMermaid(m) {
  const shape = n => { const t = n.t; const q = String(n.n || ' ').replace(/"/g, "'"); if (isGate(t)) return `{"${q}"}`; if (isEvent(t)) return `(["${q}"])`; if (t === 'user') return `{{"${q}"}}`; return `["${q}"]`; };
  let o = `### ${m.title}\n\n\`\`\`mermaid\nflowchart LR\n`;
  const lanes = {}; for (const n of m.nodes) if (!isBoundary(n.t)) (lanes[n.lane] ??= []).push(n);
  const all = m.pools.flatMap(p => p.lanes?.length ? p.lanes : [{ id: p.id + '-lane', name: p.name }]);
  for (const l of all) { o += `  subgraph ${l.id.replace(/-/g, '_')}["${l.name}"]\n`; for (const n of lanes[l.id] ?? []) o += `    ${n.id}${shape(n)}\n`; o += '  end\n'; }
  for (const n of m.nodes.filter(n => isBoundary(n.t))) o += `  ${n.id}(["${n.n}"])\n`;
  for (const f of m.flows) o += `  ${f.f} ${f.m ? '-.->' : '-->'}${f.n ? `|${String(f.n).replace(/[|"]/g, '')}|` : ''} ${f.t}\n`;
  return o + '```\n\n';
}
let mmd = '# Mermaid-preview van de BPMN-modellen\n\nAutomatisch gegenereerd door `bron/build.mjs` uit dezelfde bronnen als de `.bpmn`-bestanden. Snelle lezing zonder BPMN-viewer; het `.bpmn`-bestand is leidend.\n\n';
const validate = process.argv.includes('--validate');
let moddle; if (validate) { const mod = await import(process.env.BPMN_MODDLE ?? 'bpmn-moddle'); const BpmnModdle = mod.BpmnModdle ?? mod.default?.BpmnModdle ?? mod.default?.default ?? mod.default; moddle = new BpmnModdle(); }
let fail = 0;
for (const f of readdirSync(here).filter(f => f.endsWith('.model.mjs')).sort()) {
  const m = (await import(pathToFileURL(join(here, f)).href)).default; const L = layout(m);
  const ids = new Set(); for (const n of m.nodes) { if (ids.has(n.id)) throw new Error(`${m.id}: dubbel id ${n.id}`); ids.add(n.id); }
  for (const fl of m.flows) if (!ids.has(fl.f) || !ids.has(fl.t)) throw new Error(`${m.id}: flow ${fl.f}->${fl.t} wijst naar onbekend element`);
  const xml = toXml(m, L); writeFileSync(join(out, `${m.id}.bpmn`), xml); writeFileSync(join(out, `${m.id}.svg`), toSvg(m, L));
  let msg = ''; if (validate) { const r = await moddle.fromXML(xml); msg = r.warnings.length ? ` WAARSCHUWINGEN: ${r.warnings.map(w => w.message).join('; ')}` : ' ok'; if (r.warnings.length) fail++; }
  mmd += toMermaid(m);
  console.log(`${m.id}: ${m.nodes.length} elementen, ${m.flows.length} flows${msg}`);
}
writeFileSync(join(out, 'mermaid-preview.md'), mmd);
process.exit(fail ? 1 : 0);
