/* Renders site/timeline-lanes.js and site/detection-matrix.js against a stub DOM and prints the record ids each
   view makes reachable. Driven by tests/test_coverage_timeline_parity.py:  node parity_harness.js <input.json> */
const fs = require("fs"), vm = require("vm"), path = require("path");
const input = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const site = path.join(__dirname, "..", "site");
const els = {};
const el = id => ({ id, hidden: false, innerHTML: "", value: "", before(x) { els["#" + x.id] = x; }, addEventListener() {}, scrollIntoView() {} });
["#timeline", "#tlHist", "#timelineList", "#tlMore", "#detection", "#detBody"].forEach(s => (els[s] = el(s.slice(1))));
const ctx = {
  document: { getElementById: () => null, createElement: () => el(""), head: { appendChild() {} } },
  $: s => els[s] || null, state: { graph: input.graph }, SP: { dm: input.matrix },
  esc: v => String(v ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c])),
  t: (k, o) => k + (o ? JSON.stringify(o) : ""), nf: n => String(n), typeLabel: x => x, patchHash() {}, afterRender() {}, renderTimeline() {},
  openNode() {}, stat: (v, k) => `${v} ${k}`, spark: () => "<svg></svg>", caseTx: o => o.en, fetch: () => new Promise(() => {}),
  location: { hash: "" }, URLSearchParams, Math, JSON, String, Number, Map, Set, Object, Array, console,
};
ctx.nodeById = id => input.graph.nodes.find(n => n.id === id);
vm.createContext(ctx);
for (const f of ["timeline-lanes.js", "detection-matrix.js"]) vm.runInContext(fs.readFileSync(path.join(site, f), "utf8"), ctx, { filename: f });
const ids = html => [...html.matchAll(/data-id="([^"]+)"/g)].map(m => m[1]);
const out = { lanes: {}, matrix: [] };
/* timeline: every campaign, incident and vulnerability, dated the way app.js dates them */
const nodeDate = n => String(n.data.reported || n.data.first_seen || n.data.date || n.data.published || "");
const items = input.graph.nodes.filter(n => ["campaign", "incident", "vulnerability"].includes(n.type)).map(n => ({ n, date: nodeDate(n) || "undated" }));
for (const by of ["actor", "case"]) {
  vm.runInContext(`TLL.by=${JSON.stringify(by)};TLL.cases=${JSON.stringify(input.cases)};TLL.all=true;TLL.from="";TLL.to="";TLL.view="lanes";`, ctx);
  ctx.renderTimelineLanes(items);
  /* widen the window to the whole period, as the "whole period" zoom does */
  vm.runInContext(`TLL.from=TLL.span[0];TLL.to=TLL.span[TLL.span.length-1]`, ctx);
  ctx.renderTimelineLanes(items);
  const html = els["#tlLanes"].innerHTML, cards = html.split('<div class="tll-cards">')[1] || "";
  out.lanes[by] = { cards: [...new Set(ids(cards))], undated: [...new Set(ids(html.split('<div class="tll-grid">')[0]))],
                    cells: [...html.matchAll(/data-tlc="([^"]+)"/g)].length, items: items.length };
}
/* detection matrix: open every cell, collect the detections it lists */
ctx.renderDetMatrix();
const grid = els["#dmBox"].innerHTML, cells = [...grid.matchAll(/data-dm="([^"]+)"/g)].map(m => m[1]);
const seen = new Set(ids(grid).filter(x => x.startsWith("DET-")));
for (const c of cells) {
  const [tq, s] = c.split("|");
  vm.runInContext(`DM.sel={t:${JSON.stringify(tq)},c:${JSON.stringify(s)}}`, ctx);
  ctx.renderDetMatrix();
  ids(els["#dmBox"].innerHTML).filter(x => x.startsWith("DET-")).forEach(x => seen.add(x));
}
out.matrix = [...seen];
out.cells = cells.length;
out.listHidden = els["#detBody"].hidden;
process.stdout.write(JSON.stringify(out));
