// Records the frames for the README GIFs: node scripts/record_tour.js <base-url> <out-dir> [tour|graph|filters|orchestration|timeline|spaces]
// Needs Playwright (npm i playwright) and a built site:
//   python scripts/build_site.py --out _site && python -m http.server 8000 --directory _site
// Then: python scripts/make_tour_gif.py <out-dir> assets/explorer-<name>.gif
// Set CHROMIUM_PATH to use an already installed Chromium instead of Playwright's own.
const { chromium } = require("playwright");
const fs = require("fs");

const [base = "http://localhost:8000/", out = "tour-frames", name = "tour"] = process.argv.slice(2);
fs.mkdirSync(out, { recursive: true });

(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROMIUM_PATH || undefined, args: ["--no-sandbox", "--disable-gpu"] });
  const page = await browser.newPage({ viewport: { width: 1200, height: 760 } });
  const steps = []; // [file, hold in ms], read by make_tour_gif.py
  let n = 0;
  const pause = (ms) => page.waitForTimeout(ms);
  const snap = async (hold) => {
    const file = `f${String(++n).padStart(2, "0")}.png`;
    await page.screenshot({ path: `${out}/${file}` });
    steps.push([file, hold]);
  };
  const scrollTo = async (y) => { await page.evaluate((v) => window.scrollTo({ top: v, behavior: "instant" }), y); await pause(250); };
  // instant scroll: the site's smooth scrolling would otherwise still be moving when the frame is taken
  const into = async (sel) => { await page.evaluate((s) => window.scrollTo({ top: document.querySelector(s).getBoundingClientRect().top + window.scrollY - 90, behavior: "instant" }), sel); await pause(300); };
  // Top-level sections are .tab buttons; every page inside a section is a .sub button that only exists while
  // its section is open, so pages are opened through the hash, which the site resolves to section + page.
  const tab = async (t) => {
    if (await page.locator(`.tab[data-tab="${t}"]`).count()) await page.click(`.tab[data-tab="${t}"]`);
    else { await page.evaluate((v) => { const q = new URLSearchParams(location.hash.slice(1)); q.set("tab", v); location.hash = q.toString(); }, t); await pause(500); }
    await scrollTo(0); await pause(200);
  };
  const open = async (hash) => { await page.goto(`${base}#${hash}`); await page.waitForSelector(".tab"); await pause(800); };

  // Click through the DOM so a node that is still settling, or partly off-screen, does not stall the recording.
  // A missing selector is reported and skipped, so one renamed element costs a frame, not the whole GIF.
  const tap = async (sel, wait = 450) => {
    const ok = await page.evaluate((s) => { const e = document.querySelector(s); if (!e) return false; e.dispatchEvent(new MouseEvent("click", { bubbles: true })); return true; }, sel);
    if (!ok) console.warn(`missing: ${sel}`);
    await pause(wait); return ok;
  };
  const pivot = async (sel, wait = 900) => {   // double-click pivots the graph onto a node
    const ok = await page.evaluate((s) => { const e = document.querySelector(s); if (!e) return false; e.dispatchEvent(new MouseEvent("dblclick", { bubbles: true })); return true; }, sel);
    if (!ok) console.warn(`missing: ${sel}`);
    await pause(wait); return ok;
  };
  const hover = async (sel) => { const l = page.locator(sel).first(); if (await l.count()) { await l.hover({ force: true }); await pause(300); } else console.warn(`missing: ${sel}`); };

  if (name === "tour") {
    // one pass through the seven sections, in the order a first-time visitor meets them
    await open("tab=overview&lang=en");
    await snap(2200);                                                     // hero, stat cards with confidence bars
    await into("#personas"); await snap(1800);                           // start by role
    await into(".dash.three"); await snap(1800);                         // state of the evidence
    await tab("news"); await snap(1900);                                 // dated news, with status and sources
    await tab("exposure"); await snap(1900);                             // offensive tools: exposure as threat intelligence
    await tab("matrix"); await snap(1700);                               // technique matrix
    await tab("coverage"); await snap(1700);                             // detection coverage
    await tab("graph"); await into("#graphSvg"); await snap(1600);       // graph: defender's chain from one actor
    await tap('.node[data-nid="CAMPAIGN-APT28-PROMPTSTEAL"]', 600); await snap(2000);
    await tab("timeline"); await snap(1700);                             // timeline in lanes
    await tab("labs"); await snap(1500);                                 // labs and third-party repositories
    await page.evaluate(() => { document.documentElement.dataset.theme = "dark"; }); await tab("overview"); await snap(1700);   // dark theme
    await page.evaluate(() => { document.documentElement.dataset.theme = "light"; });
    await open("tab=overview&lang=pt"); await page.reload(); await page.waitForSelector(".tab"); await pause(700);
    await snap(1800);                                                     // Portuguese interface
  } else if (name === "graph") {
    await open("tab=graph&lang=en"); await into("#graphSvg"); await snap(1600);                 // ego view around one actor, left to right: who, evidence, how, detect, mitigate
    await hover('.node[data-nid="LLMI-T013"]'); await snap(1200);                             // hover traces the links
    await pivot('.node[data-nid="LLMI-T013"]'); await into("#graphSvg"); await snap(2000);    // double-click pivots onto the technique
    await tap('#graphTools [data-zoom="fit"]', 500); await snap(1500);
    await tap('#grDepth [data-gdepth="chain"]', 800); await snap(1900);                       // the whole defender's chain
    await tap('#graphTypes [data-gtype="source"]', 300); await tap('#graphTypes [data-gtype="test-case"]', 500); await snap(1400);   // hide columns
    await tap('#grModes [data-gmode="overview"]', 900); await into("#graphSvg"); await snap(2200);   // aggregated overview of the whole dataset
  } else if (name === "filters") {
    await open("tab=overview&lang=en"); await into(".dash.three"); await snap(1500);
    await hover('#dashConf [data-filter="confidence:high"]'); await snap(900);
    await tap('#dashConf [data-filter="confidence:high"]', 600); await snap(1800);            // filter by a segment
    await into("#actors"); await snap(1500);                                                   // lists follow the filter
    await tap('#filterChips [data-unset="confidence"]', 400);
    await into("#dashMaturity"); await snap(1200);
    await tap('#dashMaturity [data-filter="maturity:observed-in-the-wild"]', 700); await scrollTo(250); await snap(1900);   // maturity bar opens coverage
    await open("tab=overview&lang=en"); await into("#dashGrades"); await snap(1200);
    await tap('#dashGrades [data-filter="rel:A"]', 700); await scrollTo(250); await snap(1800);   // grade bar opens sources
  } else if (name === "orchestration") {
    // LLMI-T015 Agentic Attack Orchestration: from the technique to a campaign, its actor and the defences
    await open("tab=graph&focus=LLMI-T015&lang=en"); await into("#graphSvg"); await snap(2000);   // the technique's neighbourhood
    await tap('#graphTools [data-zoom="in"]', 400); await tap('#graphTools [data-zoom="in"]', 500); await snap(1600);
    await pivot('.node[data-nid="CAMPAIGN-VAPOR-PANDA-ARTEX"]'); await into("#graphSvg"); await snap(2200);   // pivot onto one ARTEX campaign
    await tap('#grDepth [data-gdepth="chain"]', 800); await snap(2000);                       // its chain down to detections and controls
    await pivot('.node.t-actor'); await into("#graphSvg"); await snap(1900);                  // and onto its actor
    await open("tab=graph&focus=LLMI-T015&lang=pt"); await page.reload(); await page.waitForSelector(".tab"); await pause(900);
    await into("#graphSvg"); await snap(1800);                                                 // Portuguese
  } else if (name === "timeline") {
    await open("tab=timeline&lang=en"); await into("#timeline"); await snap(1800);            // lanes by actor, with peaks and silences
    await tap('[data-tlby="case"]', 600); await snap(1600);                                   // lanes by case
    await page.selectOption("#tlTech", "LLMI-T015"); await pause(600); await into("#timeline"); await snap(2000);   // only Agentic Attack Orchestration
    await tap('[data-tlv="list"]', 600); await into("#timelineList"); await snap(1700);       // the same records as a list
    await tap("#timelineList .e[data-id]", 600); await snap(2200);                            // one record
    await page.keyboard.press("Escape"); await pause(300);
    await tap('[data-tlv="lanes"]', 400);
    await page.selectOption("#tlTech", "LLMI-T028"); await pause(500); await into("#timeline"); await snap(1800);   // another technique
  } else if (name === "spaces") {
    await open("tab=reports&lang=en"); await into("#reports"); await snap(1500);
    await open("tab=reports&report=reports/dossiers/artex.md&lang=en"); await into("#reportView"); await snap(2200);   // a report in the site's style
    await tab("exposure"); await snap(1800);
    await page.evaluate(() => { const e = document.querySelector("#exposure [class*=quad], #exposure svg"); if (e) window.scrollTo({ top: e.getBoundingClientRect().top + scrollY - 90, behavior: "instant" }); }); await pause(300); await snap(2000);   // AOF quadrant
    await tab("trends"); await into("#trends"); await snap(1800);
    await tab("ttps"); await into("#ttps"); await snap(1500);
    await tab("hunting"); await into("#hunting"); await snap(1700);
    await tab("ach"); await snap(1700);
    await tab("threatmodel"); await into("#threatmodel"); await snap(1700);
  }
  fs.writeFileSync(`${out}/steps.json`, JSON.stringify(steps));
  await browser.close();
})();
