#!/usr/bin/env node
// check_guide.mjs: fail when the walkthrough (index.html) and the placement guide disagree on any item.
//
//   node check_guide.mjs --guide <guide.html | https://...> [--walk <index.html | https://...>]
//
// The guide is the claude.ai artifact "Electric Forest placement guide" (https://claude.ai/artifact/NMSCaHFBy5No3wG6SmxgRH).
// claude.ai serves it inside a signed frame, so save its HTML first (the claude-artifacts read_artifact tool returns it)
// and pass the file. --walk defaults to index.html next to this script; pass https://bryaneddy5.github.io/electric-forest/
// to check the live site.
//
// Compared for every item: number, label, item text, room, spot text and status (key and wording).
// Also checked: every item still in the setup has a dot (id:N) in the 3D scene, and every item has a wall view (ITEMVIEW).
// Exit 0 and "PASS" when they agree; exit 1 with one line per difference.
import fs from 'fs';
import path from 'path';
import vm from 'vm';
import { fileURLToPath } from 'url';

const here = path.dirname(fileURLToPath(import.meta.url));
const arg = n => { const i = process.argv.indexOf(n); return i > 0 ? process.argv[i + 1] : null; };
const guideSrc = arg('--guide'), walkSrc = arg('--walk') || path.join(here, 'index.html');
if (!guideSrc) { console.error('usage: node check_guide.mjs --guide <guide.html|url> [--walk <index.html|url>]'); process.exit(2); }
const load = async s => {
  if (!/^https?:/.test(s)) return fs.readFileSync(s, 'utf8');
  const r = await fetch(s);
  if (!r.ok) throw new Error(`${s}: HTTP ${r.status}`);
  return r.text();
};
// evaluate a JS literal from a page in an empty sandbox with a time limit (no require, process or network)
const literal = src => vm.runInNewContext('(' + src + ')', Object.create(null), { timeout: 1000 });

// items with no fixed spot in the room, so no dot in the 3D scene
const NO_DOT = { 20: 'spares with no fixed spot' };
const OUT_OF_SETUP = new Set(['ret', 'retd']);

function guideItems(html) {
  const a = html.indexOf('const I=['), b = html.indexOf('].map(', a);
  if (a < 0 || b < 0) throw new Error('guide: no "const I=[...].map(" item list found');
  const rows = literal(html.slice(a + 8, b + 1));
  const sm = html.match(/const S=(\{[^\n]*\});/);
  if (!sm) throw new Error('guide: no status map "const S={...}" found');
  return { rows: rows.map(r => r.slice(0, 6)), S: literal(sm[1]) };
}
function walkItems(html) {
  const g = html.match(/^var GUIDE=(.*);$/m), s = html.match(/^var GST=(.*);$/m);
  if (!g || !s) throw new Error('walkthrough: no "var GUIDE=" or "var GST=" line found');
  // a dot drawn on the map; label-only entries (only:true) name a group drawn by other dots, so they don't count
  const dots = new Set([...html.matchAll(/dots\.push\(\{([^}]*?)\}\)/g)].filter(m => !/\bonly:true\b/.test(m[1])).map(m => (m[1].match(/\bid:(\d+)/) || [])[1]).filter(Boolean).map(Number));
  for (const m of html.matchAll(/\bid:i\?(\d+):(\d+)/g)) { dots.add(+m[1]); dots.add(+m[2]); }
  const iv = html.match(/ITEMVIEW=(\{[^}]*\})/);
  return { rows: JSON.parse(g[1]), S: JSON.parse(s[1]), dots, views: iv ? literal(iv[1]) : {} };
}

const G = guideItems(await load(guideSrc)), W = walkItems(await load(walkSrc));
const errs = [], F = ['number', 'label', 'item', 'room', 'spot', 'status'];
if (G.rows.length !== W.rows.length) errs.push(`item count: guide ${G.rows.length}, walkthrough ${W.rows.length}`);
// the walkthrough looks an item up as GUIDE[n-1], so its list must run 1, 2, 3 ... in order
W.rows.forEach((r, i) => { if (r[0] !== i + 1) errs.push(`walkthrough GUIDE row ${i + 1} is item #${r[0]}: the list must be in number order with no gaps`); });
const byN = rows => new Map(rows.map(r => [r[0], r]));
const gm = byN(G.rows), wm = byN(W.rows);
for (const [n, g] of gm) {
  const w = wm.get(n);
  if (!w) { errs.push(`#${n} ${g[1]}: missing from the walkthrough`); continue; }
  F.forEach((f, i) => { if (g[i] !== w[i]) errs.push(`#${n} ${g[1]}: ${f} differs\n    guide:       ${JSON.stringify(g[i])}\n    walkthrough: ${JSON.stringify(w[i])}`); });
  const gs = JSON.stringify(G.S[g[5]]), ws = JSON.stringify(W.S[w[5]]);
  if (gs !== ws) errs.push(`#${n} ${g[1]}: status wording differs: guide ${gs}, walkthrough ${ws}`);
  if (!OUT_OF_SETUP.has(g[5]) && !NO_DOT[n] && !W.dots.has(n)) errs.push(`#${n} ${g[1]}: no dot (id:${n}) in the 3D scene`);
  if (!W.views[n]) errs.push(`#${n} ${g[1]}: no wall view in ITEMVIEW`);
}
for (const n of wm.keys()) if (!gm.has(n)) errs.push(`#${n} ${wm.get(n)[1]}: in the walkthrough but not in the guide`);

for (const r of G.rows) {
  const w = wm.get(r[0]) || [];
  const ok = F.every((f, i) => r[i] === w[i]);
  const place = OUT_OF_SETUP.has(r[5]) ? 'not in setup' : NO_DOT[r[0]] ? NO_DOT[r[0]] : W.dots.has(r[0]) ? 'dot in 3D' : 'NO DOT';
  console.log(`${ok ? 'ok  ' : 'DIFF'} ${String(r[0]).padStart(2)} ${r[1].padEnd(15)} ${r[3].padEnd(8)} ${(G.S[r[5]] || [r[5]])[0].padEnd(19)} ${place}`);
}
if (errs.length) { console.log('\nFAIL: ' + errs.length + ' difference(s)\n' + errs.join('\n')); process.exit(1); }
console.log(`\nPASS: ${G.rows.length} items match (number, label, item, room, spot, status)`);
