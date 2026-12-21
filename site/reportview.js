/* Reports page: a landing that separates product types (main report first), and a report view sorted by weight:
   masthead → BLUF → ranked key judgments → analysis with a side table of contents → appendices, collapsed.
   The structure comes from the build (reports-view/<n>.json, see scripts/report_structure.py); this file only lays it out.
   Loaded on demand the first time the Reports page opens. */
const PROD_GROUPS=[["alert",["alert"]],["weekly",["weekly"]],["trends",["trends"]],["monthly",["monthly"]],["quarterly",["quarterly"]],["dossier",["dossier","actor"]],["threatmodel",["threatmodel"]],["intel",["intel"]]];
const PROD_OTHER=["platform","diff","intake","report","template"];
function renderSubscribe(){
  const b=$("#subscribe");if(!b)return;const c=SP.sub||{};
  const form=c.email_form_action?`<form class="subform" action="${esc(c.email_form_action)}" method="post" target="_blank" rel="noopener"><input type="email" name="${esc(c.email_field||"email")}" required placeholder="${esc(t("sub.placeholder"))}" aria-label="${esc(t("sub.placeholder"))}"><button type="submit" class="export primary">${esc(t("sub.cta"))}</button></form>`:`<p class="note">${esc(t("sub.soon"))}</p>`;
  b.innerHTML=`<div><span class="eyebrow">${esc(t("sub.eyebrow"))}</span><h3>${esc(t("sub.title"))}</h3><p class="note">${esc(t("sub.body",{when:t("sub.when")}))}</p></div><div class="subacts">${form}<div class="subfeeds">${c.archive?`<a class="export" href="${esc(c.archive)}" target="_blank" rel="noopener">${esc(t("sub.archive"))}</a>`:""}<a class="export" href="feed.xml">RSS / Atom</a><a class="export" href="feed.json">JSON Feed</a></div></div>`;
}
const repTitle=r=>r.product==="platform"?t("rep.platform"):r.title;
const repDate=r=>r.asof||r.date||"";
function dlLinks(r,{web=true}={}){
  return[r.pdf?`<a class="export primary" href="${esc(r.pdf)}" download>PDF ↓</a>`:"",r.docx?`<a class="export" href="${esc(r.docx)}" download>DOCX ↓</a>`:"",
    `<a class="export" href="${esc(r.path)}" download>Markdown ↓</a>`,web&&r.page?`<a class="export" href="${esc(r.page)}" rel="noopener">${esc(t("rep.web"))}</a>`:"",
    `<a class="out" href="${esc(r.github)}" rel="noopener">${esc(t("rep.github"))}</a>`].filter(Boolean).join("");
}
const tlpBadge=x=>`<span class="tlpb">${esc(x||"TLP:CLEAR")}</span>`;
function repMeta(r){
  return[r.code?`<b>${esc(r.code)}</b>${r.version?" · v"+esc(r.version):""}`:"",repDate(r)?esc(t("rep.asof",{date:repDate(r)})):"",r.kj?esc(t("rep.kjn",{n:nf(r.kj)})):"",r.minutes?esc(t("rep.min",{n:nf(r.minutes)})):""].filter(Boolean).map(x=>`<span>${x}</span>`).join("");
}
function renderReports(){
  renderSubscribe();
  const box=$("#reportList"),view=$("#reportView");if(!box)return;
  const rows=SP.reports?.reports||[];
  if(!rows.length){box.innerHTML=`<p class="empty">${esc(t("rep.none"))}</p>`;view.hidden=true;return}
  const main=rows.find(r=>r.main);
  const row=r=>`<li><button type="button" class="rrow" data-report="${esc(r.path)}"><span class="rr-t">${esc(repTitle(r))}</span><span class="id">${esc(repDate(r))}${r.version?" · v"+esc(r.version):""}${r.pdf?" · PDF":""}</span></button></li>`;
  const card=r=>`<button type="button" class="rcard rc-${esc(r.product)}" data-report="${esc(r.path)}"><span class="eyebrow">${esc(t("rep.prod."+(r.product||"report")))} · ${esc(t("rep.latest"))}</span><b>${esc(repTitle(r))}</b>${r.bluf?`<span class="rc-bluf">${esc(r.bluf.length>180?r.bluf.slice(0,179)+"…":r.bluf)}</span>`:""}<span class="id">${esc(repDate(r))}${r.version?" · v"+esc(r.version):""}${r.pdf?" · PDF":""}</span></button>`;
  const groups=PROD_GROUPS.map(([g,ps])=>[g,rows.filter(r=>ps.includes(r.product)&&r!==main)]);
  const other=rows.filter(r=>PROD_OTHER.includes(r.product||r.kind));
  box.innerHTML=(main?`<section class="rl-main" aria-labelledby="rl-main-t"><div class="rl-main-h"><span class="eyebrow">${esc(t("rep.main"))} · ${esc(t("rep.prod."+main.product))}</span>${tlpBadge(main.tlp)}</div>
      <h3 id="rl-main-t">${esc(main.title)}</h3><p class="rl-meta">${repMeta(main)}</p>
      ${main.bluf?`<p class="rl-bluf"><b>BLUF</b> ${esc(main.bluf)}</p>`:""}
      <div class="rl-acts"><button type="button" class="export primary" data-report="${esc(main.path)}">${esc(t("rep.read"))} →</button>${dlLinks(main)}</div><p class="note">${esc(t("rep.mainnote"))}</p></section>`:"")+
    `<div class="rl-groups">${groups.map(([g,v])=>`<section class="rl-g"><h3 class="sect">${esc(t("rep.grp."+g))} <span class="n">${nf(v.length)}</span></h3>${v.length?card(v[0])+(v.length>1?`<ul class="rrows" aria-label="${esc(t("rep.older"))}">${v.slice(1).map(row).join("")}</ul>`:""):`<p class="note rl-none">${esc(t("rep.grp.none"))}</p>`}</section>`).join("")}</div>`+
    (other.length?`<details class="rl-other"><summary>${esc(t("rep.other"))} <span class="n">${nf(other.length)}</span></summary><p class="note">${esc(t("rep.other.sub"))}</p><ul class="rrows">${other.map(r=>`<li><button type="button" class="rrow" data-report="${esc(r.path)}"><span class="rr-k">${esc(t("rep.prod."+(r.product||r.kind)))}</span><span class="rr-t">${esc(repTitle(r))}</span><span class="id">${esc(repDate(r))}</span></button></li>`).join("")}</ul></details>`:"");
  box.querySelectorAll("[data-report]").forEach(b=>b.onclick=()=>openReport(b.dataset.report,true));
  if(SP.report)openReport(SP.report,false);else showReportList(true);
}
function showReportList(on){const sec=$("#reports");if(!sec)return;sec.classList.toggle("reading",!on);$("#reportView").hidden=on}
/* reports without a designed PDF: print the rendered report alone, in the site's style */
function printReport(article,title){
  if(!article)return;const w=window.open("","_blank");if(!w){window.print();return}
  const css=[...document.querySelectorAll('link[rel="stylesheet"]')].map(l=>`<link rel="stylesheet" href="${l.href}">`).join("");
  w.document.write(`<!doctype html><html lang="${document.documentElement.lang}"><head><meta charset="utf-8"><title>${esc(title)}</title>${css}<style>body{background:#fff;padding:24px 32px}.rv-doc{max-width:860px;margin:0 auto}@page{size:A4;margin:16mm}</style></head><body><article class="md-doc rv-doc">${article.innerHTML}</article></body></html>`);
  w.document.close();w.addEventListener("load",()=>{w.document.querySelectorAll("details").forEach(d=>d.open=true);w.focus();w.print()});
}
const probLabel=p=>p?tOr("icd."+p.key,p.label):"";
function kjCards(cards){
  const card=(c,lead)=>{const p=c.probability;
    const scale=p?`<div class="kj-scale" role="img" aria-label="${esc(t("rep.kj.prob"))}: ${esc(probLabel(p))}, ${p.band[0]}–${p.band[1]}%"><i style="left:${p.band[0]}%;width:${Math.max(2,p.band[1]-p.band[0])}%"></i></div>`:"";
    return`<article class="kj${lead?" kj-lead":""}"><div class="kj-h"><span class="kj-rank" aria-label="${esc(t("rep.kj.rank",{n:c.rank}))}">${c.rank}</span><span class="kj-id">${esc(c.id)}</span>${p?`<span class="kj-prob p-${esc(p.key)}" title="${esc(t("rep.kj.prob"))} · ${esc(p.label)}">${esc(probLabel(p))} <em>${p.band[0]}–${p.band[1]}%</em></span>`:""}${c.confidence?`<span class="kj-conf c-${esc(c.confidence)}" title="${esc(t("rep.kj.conf"))}"><svg viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="4.5"/></svg>${esc(t("rep.kj.c."+c.confidence))}</span>`:""}</div>${scale}<p class="kj-t">${c.text}</p>${c.basis?`<p class="kj-b"><b>${esc(t("rep.kj.basis"))}:</b> ${c.basis}</p>`:""}</article>`};
  return(cards.length?`<div class="kjs kj-first">${cards.slice(0,3).map(c=>card(c,true)).join("")}</div>`:"")+(cards.length>3?`<div class="kjs rest">${cards.slice(3).map(c=>card(c,false)).join("")}</div>`:"");
}
function rvSubheads(h){return[...h.matchAll(/<h3 id="([^"]+)"[^>]*>([\s\S]*?)<\/h3>/g)].map(m=>[m[1],m[2].replace(/<[^>]+>/g,"").trim()])}
async function openReport(path,push){
  const r=(SP.reports?.reports||[]).find(x=>x.path===path),view=$("#reportView");if(!r)return;
  SP.report=path;if(push)patchHash({tab:"reports",report:path});
  showReportList(false);view.innerHTML=`<p class="note">${esc(t("rep.loading"))}</p>`;
  const back=`<div class="rv-bar"><button type="button" class="export" data-close-report>← ${esc(t("rep.back"))}</button><span class="id">${esc(t("rep.prod."+(r.product||r.kind)))} · ${esc(r.path)}</span></div>`;
  try{
    if(!r.view)throw new Error("no view");
    const v=await fetch(r.view).then(x=>{if(!x.ok)throw new Error(x.status);return x.json()});
    if(SP.report!==path)return;
    const longtbl=h=>h.replace(/<summary data-rows="(\d+)">\d+<\/summary>/g,(_,n)=>`<summary data-rows="${n}">▸ ${esc(t("rep.longtbl",{n:nf(+n)}))}</summary>`);
    const toc=[(v.bluf||v.kj.length)?`<button type="button" class="l2" data-goto="rv-lead">${esc(t("rep.toc.lead"))}</button>`:"",
      ...v.sections.map(s=>`<button type="button" class="l2" data-goto="${esc(s.id)}">${esc(s.title)}</button>`+rvSubheads(s.html).map(([i,x])=>`<button type="button" class="l3" data-p="${esc(s.id)}" data-goto="${esc(i)}">${esc(x)}</button>`).join("")),
      v.appendices.length?`<div class="h ax">${esc(t("rep.appx"))}</div>`+v.appendices.map(a=>`<button type="button" class="l2 ax" data-goto="${esc(a.id)}">${esc(a.title)}</button>`).join(""):""].join("");
    const appx=v.appendices.map((a,k)=>`<details class="appx" id="${esc(a.id)}"><summary><span class="ax-l">${k<26?String.fromCharCode(65+k):k}</span><span class="ax-t">${esc(a.title)}</span>${a.rows?`<span class="ax-n">${esc(t("rep.rows",{n:nf(a.rows)}))}</span>`:a.items?`<span class="ax-n">${esc(t("rep.items",{n:nf(a.items)}))}</span>`:""}<span class="ax-o">${esc(t("rep.appx.open"))}</span></summary><div class="ax-b">${a.html}</div></details>`).join("");
    view.innerHTML=`${back}<div class="rv">
      <header class="rv-mast"><div class="rv-mbar"><span>LLMINJECTION / ${esc(t("rep.prod."+(r.product||v.product)).toUpperCase())}</span>${tlpBadge(v.tlp)}</div>
        <h2 class="rv-title">${esc(repTitle({...v,product:r.product}))}</h2><p class="rl-meta">${repMeta({...r,...v,kj:v.kj.length})}<span>${esc(t("rep.sections",{n:nf(v.sections.length)}))}${v.appendices.length?" · "+esc(t("rep.appxn",{n:nf(v.appendices.length)})):""}</span></p>
        <div class="rl-acts">${dlLinks({...r,docx:v.docx||r.docx})}${r.pdf?"":`<button type="button" class="export" data-print-report>${esc(t("rep.print"))}</button>`}<a class="out fb-link" href="${esc(fbHref(r.path))}" rel="noopener">${esc(t("fb.link"))}</a></div>
        ${v.kpis.length?`<div class="rv-kpis">${v.kpis.map(([a,b])=>`<div><b>${esc(a)}</b><span>${esc(b)}</span></div>`).join("")}</div>`:""}
        ${I18N.lang!=="pt"&&/[ãçõê]/.test(v.title+v.bluf)?`<p class="note rv-lang">${esc(t("rep.lang.note"))}</p>`:""}</header>
      <div class="rv-lead" id="rv-lead">${v.bluf?`<section class="bluf-box"><h3 class="lh">BLUF <span>${esc(t("rep.bluf.sub"))}</span></h3><div class="bluf-t">${v.bluf}</div></section>`:""}
        ${v.actions?`<section class="do-now" aria-label="${esc(t("rep.now"))}">${v.actions}</section>`:""}
        ${v.kj.length?`<section class="kj-box"><h3 class="lh">${esc(t("rep.kj"))} <span>${esc(t("rep.kj.sub",{n:nf(v.kj.length)}))}</span></h3>${kjCards(v.kj)}${v.kj_note?`<details class="kj-note"><summary>${esc(t("rep.kj.note"))}</summary>${v.kj_note}</details>`:""}</section>`:""}
        ${v.history?`<details class="history"><summary>${esc(t("rep.history"))} <span class="n">${nf(v.history_count)}</span></summary><div class="hist-b">${v.history}</div></details>`:""}</div>
      <div class="rv-layout">${toc?`<nav class="rv-toc" aria-label="${esc(t("rep.toc"))}"><div class="h">${esc(t("rep.toc"))}</div>${toc}</nav>`:""}
        <article class="md-doc rv-doc">${v.lead||""}${v.chart||""}${longtbl(v.sections.map(s=>s.head+s.html).join(""))}${appx?`<h2 class="appx-h" id="rv-appx">${esc(t("rep.appx"))} <span>${esc(t("rep.appx.sub"))}</span></h2>${appx}`:""}</article></div></div>`;
    view.querySelectorAll(".tfilter").forEach(f=>{f.placeholder=t("rep.filter");f.setAttribute("aria-label",t("rep.filter"));f.oninput=()=>{const q=f.value.toLowerCase();f.parentNode.querySelectorAll("tbody tr").forEach(tr=>{tr.hidden=q&&!tr.textContent.toLowerCase().includes(q)})}});
    view.querySelectorAll("[data-copy]").forEach(b=>{b.textContent=t("rep.copy");b.onclick=()=>navigator.clipboard?.writeText(b.parentNode.querySelector("code").textContent).then(()=>{b.textContent=t("rl.copied")},()=>{})});
    const nav=view.querySelector(".rv-toc"),go=id=>{const el=document.getElementById(id);if(!el)return;for(let d=el;d;d=d.parentElement)if(d.tagName==="DETAILS")d.open=true;el.scrollIntoView({behavior:"smooth",block:"start"})};
    nav?.addEventListener("click",e=>{const b=e.target.closest("[data-goto]");if(b)go(b.dataset.goto)});
    if(nav&&"IntersectionObserver"in window){const l2=[...nav.querySelectorAll(".l2:not(.ax)")];
      const io=new IntersectionObserver(es=>{es.forEach(x=>{if(!x.isIntersecting)return;const cur=l2.find(b=>b.dataset.goto===x.target.id);if(!cur)return;
        nav.querySelectorAll(".on").forEach(b=>b.classList.remove("on"));cur.classList.add("on");nav.querySelectorAll(".l3").forEach(b=>b.classList.toggle("vis",b.dataset.p===x.target.id))})},{rootMargin:"0px 0px -70% 0px"});
      view.querySelectorAll(".rv-doc h2[id]").forEach(h=>io.observe(h))}
    view.querySelector("[data-print-report]")?.addEventListener("click",()=>printReport(view.querySelector(".rv-doc"),v.title));
  }catch(e){
    /* no structured view (older build): fall back to the Markdown, rendered flat */
    try{const text=await fetch(path).then(x=>{if(!x.ok)throw new Error(x.status);return x.text()});
      view.innerHTML=`${back}<div class="rl-acts" style="margin:12px 0">${dlLinks(r)}<a class="out fb-link" href="${esc(fbHref(path))}" rel="noopener">${esc(t("fb.link"))}</a></div><article class="md-doc">${md(text,path)}</article>`}
    catch(e2){view.innerHTML=`${back}<p class="empty">${esc(t("rep.fail",{msg:e2.message}))}</p>`}
  }
  view.querySelector("[data-close-report]").onclick=()=>{SP.report=null;patchHash({report:null});showReportList(true);$("#reports").scrollIntoView({block:"start"})};
  requestAnimationFrame(()=>{if(curPage==="reports"&&!$("#drawer").classList.contains("open"))$("#reports").scrollIntoView({block:"start"})});
}
