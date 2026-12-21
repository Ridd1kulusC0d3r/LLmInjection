#!/usr/bin/env node
/* Browser smoke test of the built Explorer (run locally; CI has no Chromium). Opens every page of every tab at the given
   widths and languages and fails on:
     - console errors and page errors;
     - same-origin requests that fail or return 4xx/5xx (a 404 on a link target such as F-02 shows here);
     - raw i18n keys left visible: text matching ^[a-z]+(\.[a-z0-9_-]+)+$ inside [data-i18n] or any rendered text node;
     - masthead counters that differ from the stats in explorer-summary.json (data/stats.json);
     - horizontal page overflow.

     python3 -m http.server 8765 --directory _site &
     node scripts/site_smoke.js http://localhost:8765/ [--widths 1440,390,2560] [--langs pt,en] [--shots DIR]

   Playwright is required (require('playwright')); it is not a dependency of the repository. */
const { chromium } = require("playwright");

const args = process.argv.slice(2);
const base = (args.find(a => !a.startsWith("--")) || "http://localhost:8765/").replace(/\/?$/, "/");
const opt = (name, dflt) => { const i = args.indexOf("--" + name); return i >= 0 ? args[i + 1] : dflt; };
const widths = opt("widths", "1440,390").split(",").map(Number);
const langs = opt("langs", "pt,en").split(",");
const shots = opt("shots", "");
let NPAGES = 0;
const RAW_KEY = /^[a-z]+(\.[a-z0-9_-]+)+$/;
/* text that legitimately looks like a key: file names, hosts and identifiers shown on purpose */
const ALLOW = /\.(json|xml|md|csv|html|js|yml|yaml|txt|graphml|py|toml)$|^(github\.com|offensive\.agency|arxiv\.org|docs\.[a-z.]+|[a-z0-9-]+\.(com|org|io|ai|net|dev|gov|br))$/;

(async () => {
  const browser = await chromium.launch();
  const failures = [];
  const fail = (ctx, msg) => { failures.push(`${ctx}: ${msg}`); };
  for (const width of widths) {
    for (const lang of langs) {
      const ctxName = `${width}px ${lang}`;
      const context = await browser.newContext({ viewport: { width, height: 900 }, deviceScaleFactor: shots ? 2 : 1 });
      const page = await context.newPage();
      let where = "boot";
      page.on("console", m => { if (m.type() === "error") fail(`${ctxName} ${where}`, "console: " + m.text()); });
      page.on("pageerror", e => fail(`${ctxName} ${where}`, "pageerror: " + e.message));
      page.on("response", r => {
        if (r.url().startsWith(base) && r.status() >= 400) fail(`${ctxName} ${where}`, `HTTP ${r.status()} ${r.url().slice(base.length)}`);
      });
      page.on("requestfailed", r => { if (r.url().startsWith(base)) fail(`${ctxName} ${where}`, `request failed ${r.url().slice(base.length)}`); });
      await page.goto(`${base}#lang=${lang}`, { waitUntil: "networkidle" });
      await page.waitForFunction(() => document.querySelector("#metrics .stat"));
      /* masthead counters against the published stats */
      const mismatch = await page.evaluate(async () => {
        const sum = await fetch("explorer-summary.json", { cache: "no-store" }).then(r => r.json()).catch(() => null);
        const counts = sum?.stats?.counts; if (!counts) return ["explorer-summary.json has no stats.counts"];
        const keys = ["actors", "campaigns", "incidents", "vulnerabilities", "techniques", "sources"];
        const shown = [...document.querySelectorAll("#metrics .stat > b")].map(b => Number((b.firstChild?.textContent || "").replace(/\D/g, "")));
        return keys.map((k, i) => (counts[k] != null && shown[i] !== counts[k] ? `${k}: masthead ${shown[i]} vs stats ${counts[k]}` : null)).filter(Boolean);
      });
      mismatch.forEach(m => fail(ctxName, m));
      /* behaviour from the QA dossier: one build per view (F-01), cross-language search (F-07), the drawer closes and
         graph parameters leave the hash on a page change (F-05, F-06) */
      where = "behaviour";
      const beh = await page.evaluate(async () => {
        const out = [], wait = ms => new Promise(r => setTimeout(r, ms));
        const live = await fetch("build.json", { cache: "no-store" }).then(r => r.ok ? r.json() : null).catch(() => null);
        if (live && live.build !== LLMI_BUILD) out.push(`build id: page ${LLMI_BUILD} vs build.json ${live.build}`);
        await need(["search"]); await loadSyn();
        const a = searchHits("injeção").length, b = searchHits("injection").length;
        if (a < 10 || a < b * 0.8) out.push(`search "injeção" finds ${a}, "injection" ${b}`);
        location.hash = "tab=graph&gmode=overview"; await wait(400);
        showTab("news", true); await wait(100);
        if (/gmode|focus=|gdepth/.test(location.hash)) out.push(`graph parameters left in the hash: ${location.hash}`);
        openNode(state.graph.nodes.find(n => n.type === "actor").id); await wait(600);
        if (!document.querySelector("#drawer.open")) out.push("drawer did not open");
        showTab("hunting", true); await wait(100);
        if (document.querySelector("#drawer.open")) out.push("drawer stayed open over another page");
        location.hash = `lang=${I18N.lang}`; await wait(200);
        return out;
      });
      beh.forEach(m => fail(ctxName, m));
      const pages = await page.evaluate(() => [...new Set(["overview", ...Object.values(TAB_GROUPS).flat()])]);
      NPAGES = pages.length;
      for (const p of pages) {
        where = p;
        await page.evaluate(name => { location.hash = `tab=${name}&lang=${I18N.lang}`; }, p);
        await page.waitForTimeout(150);
        await page.waitForLoadState("networkidle");
        await page.waitForFunction(() => !document.querySelector(".view.active .lazy-note"), null, { timeout: 15000 }).catch(() => fail(`${ctxName} ${p}`, "still loading after 15 s"));
        const bad = await page.evaluate(({ raw, allow }) => {
          const RAW = new RegExp(raw), OK = new RegExp(allow), out = [];
          const visible = el => !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);
          document.querySelectorAll("[data-i18n]").forEach(el => { const s = el.textContent.trim(); if (visible(el) && RAW.test(s) && !OK.test(s)) out.push(`[data-i18n=${el.dataset.i18n}] shows "${s}"`); });
          const root = document.querySelector(".view.active"), w = document.createTreeWalker(root || document.body, NodeFilter.SHOW_TEXT);
          for (let n = w.nextNode(); n; n = w.nextNode()) { const s = n.textContent.trim(); if (s && RAW.test(s) && !OK.test(s) && n.parentElement && visible(n.parentElement) && !n.parentElement.closest("code,pre,.id,.mono,a[href]")) out.push(`raw key "${s}"`); }
          const over = document.documentElement.scrollWidth - document.documentElement.clientWidth;
          if (over > 1) out.push(`horizontal overflow ${over}px`);
          return [...new Set(out)].slice(0, 10);
        }, { raw: RAW_KEY.source, allow: ALLOW.source });
        bad.forEach(b => fail(`${ctxName} ${p}`, b));
        if (shots) await page.screenshot({ path: `${shots}/${width}-${lang}-${p}.png`, fullPage: false });
      }
      await context.close();
    }
  }
  await browser.close();
  if (failures.length) { console.error(failures.join("\n")); console.error(`\n${failures.length} problem(s)`); process.exit(1); }
  console.log(`site smoke: ${widths.length * langs.length} contexts x ${NPAGES} pages, no console errors, raw keys, 4xx, counter drift or overflow`);
})();
