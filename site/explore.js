/* Explorer pages built from read-only build outputs (scripts/build_explorer_data.py, build_tool_dossiers.py,
   source_radar.py): global search, tool dossiers, source radar, PIRs, ACH, Diamond Model, actors by country and
   the method page. Every file is fetched on first use through need() in app.js. Loaded before app.js. */
const EX={releases:null,search:null,radar:null,analysis:null,countries:null,whatsnew:null,dossier:null,dosCache:{},tier:"",lin:"",geo:"origin",wnType:"",wnStatus:"",wnLimit:120,sel:-1};
const exLang=()=>I18N.lang;
/* pt text first in Portuguese; other languages read English when the record has it, with a visible marker */
const ptOnly=()=>exLang()==="pt"?"":`<p class="note lang-note">${esc(t("ex.ptonly"))}</p>`;
const blufOf=d=>exLang()==="pt"?d.bluf_pt:d.bluf_en||d.bluf_pt;
const ccName=code=>{if(!code)return t("geo.unattributed");try{return new Intl.DisplayNames([I18N.locale],{type:"region"}).of(code)||code}catch(_){return code}};
const nodeChip=(id,label)=>nodeById(id)?`<a href="#" class="tchip" data-id="${esc(id)}">${esc(label||nodeById(id).label)}</a>`:`<code class="id">${esc(id)}</code>`;
const srcLink=id=>{const n=nodeById(id);return n?`<a class="out" href="${esc(n.data.url)}" rel="noopener">${esc(n.label)}</a> <span class="id">${esc(grade(n.data.grade))}</span>`:`<code class="id">${esc(id)}</code>`};
const methodLink=()=>`<a href="#tab=method" class="mlink">${esc(t("method.link"))}</a>`;

/* ---------- global search over every entity (search-index.json), results grouped by type */
const SEARCH_ORDER=["dossier","tool","actor","campaign","incident","vulnerability","technique","detection","hub","pir","ach","diamond","news","report","control","test-case","source","model","framework"];
/* cross-language search (QA F-07): each query word matches itself or any word of its group in search-synonyms.json
   (injeção ↔ injection, ferramenta ↔ tool...), stop words are dropped, and a record also matches on its type label in
   the reader's language and in English. Whole-query matches on the ID or the label still rank first. */
const loadSyn=()=>EX.synP||(EX.synP=fetch("search-synonyms.json").then(r=>r.ok?r.json():null).catch(()=>null).then(d=>{EX.syn=d||{groups:[],stop:[]};EX.synIdx=null;if(state.search)renderAll();return EX.syn}));
function synIndex(){
  if(EX.synIdx)return EX.synIdx;
  const m=new Map();for(const g of EX.syn?.groups||[]){const ns=g.map(norm);for(const w of ns)m.set(w,[...new Set([...(m.get(w)||[]),...ns])])}
  const idx={m,stop:new Set((EX.syn?.stop||[]).map(norm))};if(EX.syn)EX.synIdx=idx;return idx;
}
function queryWords(q){const{m,stop}=synIndex();const ws=norm(q).split(/[\s,;:/()]+/).filter(Boolean),keep=ws.filter(w=>!stop.has(w));return(keep.length?keep:ws).map(w=>m.get(w)||[w])}
const wordsIn=(ws,h)=>ws.length>0&&ws.every(vs=>vs.some(v=>h.includes(v)));
/* used by the Explorer-wide filter (visibleNodes in app.js) as well as the search box */
function searchMatch(text,q){return wordsIn(queryWords(q),norm(text))}
const typeWords=ty=>norm(tOr("stype."+ty,typeLabel(ty))+" "+(I18N.fallback["stype."+ty]||I18N.fallback["type."+ty]||ty));
function searchHits(q){
  const rows=EX.search?.rows||[],n=norm(q).trim();if(n.length<2)return[];
  const ws=queryWords(q),out=[],tw={};
  for(const r of rows){
    const id=norm(r.i),l=norm(r.l),k=norm(r.k||"");
    let s=id===n?100:l===n?90:l.startsWith(n)?60:id.includes(n)?50:l.includes(n)?40:k.includes(n)?15:0;
    if(!s&&wordsIn(ws,l+" "+k+" "+id+" "+(tw[r.t]??=typeWords(r.t))))s=wordsIn(ws,l)?30:10;
    if(s)out.push([s,r]);
  }
  return out.sort((a,b)=>b[0]-a[0]||SEARCH_ORDER.indexOf(a[1].t)-SEARCH_ORDER.indexOf(b[1].t)).map(x=>x[1]);
}
function renderSearchResults(){
  const box=$("#searchResults"),q=$("#search").value;if(!box)return;
  if(norm(q).trim().length<2){box.hidden=true;box.innerHTML="";return}
  if(!EX.search||!EX.syn){box.hidden=false;box.innerHTML=`<p class="note">${esc(t("common.loading"))}</p>`;Promise.all([need(["search"]),loadSyn()]).then(renderSearchResults);return}
  const hits=searchHits(q),groups={};hits.forEach(r=>{(groups[r.t]=groups[r.t]||[]).push(r)});
  const types=Object.keys(groups).sort((a,b)=>SEARCH_ORDER.indexOf(a)-SEARCH_ORDER.indexOf(b));
  box.hidden=false;EX.sel=-1;
  box.innerHTML=hits.length?`<p class="note sres-h">${esc(t("search.results",{n:nf(hits.length)}))} · ${esc(t("search.hint"))}</p>`+types.map(ty=>`<div class="sgrp"><h4>${esc(tOr("stype."+ty,typeLabel(ty)))} · ${nf(groups[ty].length)}</h4>${groups[ty].slice(0,6).map(r=>`<a class="sres" role="option" href="${esc(r.h)}" data-sres><b>${esc(r.l)}</b><span class="id">${esc(r.i.replace(/^DOSSIER-/,""))}${r.d?" · "+esc(r.d):""}</span></a>`).join("")}</div>`).join(""):
    `<p class="empty">${esc(t("search.none"))}</p>`;
}
/* phone: the search and the four filters fold behind one "Filters (n)" button; n counts what is switched on */
function initFilterToggle(){
  const b=$("#filtersBtn"),box=$("#mainControls");if(!b||!box)return;
  const upd=()=>{const n=["type","region","confidence","evidence"].filter(k=>state[k]).length+(state.search?1:0);$("#filtersN").textContent=n?`(${nf(n)})`:""};
  b.onclick=()=>{const open=!box.classList.contains("open");box.classList.toggle("open",open);b.setAttribute("aria-expanded",open)};
  box.addEventListener("change",upd);box.addEventListener("input",upd);
  const chips=$("#filterChips");if(chips&&typeof MutationObserver==="function")new MutationObserver(upd).observe(chips,{childList:true,subtree:true});
  upd();
}
function initSearch(){
  initFilterToggle();
  const inp=$("#search");if(!inp)return;
  inp.setAttribute("aria-controls","searchResults");inp.setAttribute("aria-autocomplete","list");
  inp.addEventListener("focus",()=>{need(["search"]);loadSyn()});
  inp.addEventListener("input",renderSearchResults);
  const move=d=>{const items=[...document.querySelectorAll("#searchResults .sres")];if(!items.length)return;EX.sel=Math.max(-1,Math.min(items.length-1,EX.sel+d));
    if(EX.sel<0){inp.focus();return}items[EX.sel].focus()};
  const keys=e=>{if(e.key==="ArrowDown"){e.preventDefault();move(1)}else if(e.key==="ArrowUp"){e.preventDefault();move(-1)}else if(e.key==="Escape"){$("#searchResults").hidden=true;inp.focus()}};
  inp.addEventListener("keydown",keys);
  $("#searchResults").addEventListener("keydown",keys);
  $("#searchResults").addEventListener("click",e=>{if(!e.target.closest("[data-sres]"))return;inp.value="";state.search="";$("#searchResults").hidden=true;renderAll()});
  document.addEventListener("click",e=>{if(!e.target.closest(".controls"))$("#searchResults").hidden=true});
  document.addEventListener("keydown",e=>{const typing=/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement?.tagName||"");
    if((e.key==="/"&&!typing)||((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==="k")){e.preventDefault();inp.focus();inp.select()}});
}

/* ---------- tool dossiers: the canonical page for every offensive tool in the exposure tracker */
function dosRow(slug){return(SP.dosIdx?.index||[]).find(x=>x.slug===slug)}
const dosHref=slug=>`#tab=dossiers&dossier=${encodeURIComponent(slug)}`;
const dosLinkFor=toolId=>{const x=(SP.dosIdx?.index||[]).find(d=>d.tool_id===toolId);return x?dosHref(x.slug):""};
function renderDossiers(){
  const box=$("#dosBody");if(!box)return;const I=SP.dosIdx;
  if(!I||!I.index?.length){box.innerHTML=`<p class="empty">${esc(t("dos.none"))}</p>`;return}
  if(EX.dossier&&dosRow(EX.dossier)){renderDossier(EX.dossier);return}
  /* the index itself (tiers, evidence order, exposure, table toggle) is in tools-page.js, loaded on first visit */
  if(typeof renderToolsPage==="function"){renderToolsPage(box);return}
  box.innerHTML=`<ul class="plain">${I.index.map(x=>`<li><a href="${esc(dosHref(x.slug))}" data-nav>${esc(x.name)}</a> <span class="id">${esc(t("dos.tier.n",{t:x.tier}))}</span></li>`).join("")}</ul>`;
}
async function renderDossier(slug){
  const box=$("#dosBody"),row=dosRow(slug);if(!box||!row)return;
  let d=EX.dosCache[slug];
  if(!d){box.innerHTML=`<p class="note">${esc(t("common.loading"))}</p>`;d=await fetch(`dossiers/${encodeURIComponent(slug)}.json`).then(r=>r.ok?r.json():null).catch(()=>null);EX.dosCache[slug]=d;
    if(EX.dossier!==slug)return;if(!d){box.innerHTML=`<p class="empty">${esc(t("dos.fail"))}</p>`;return}}
  const m=d.meta,e=d.exposure,i=d.identity,tp=d.threat_profile,dm=d.diamond;
  const fam=m.hub_id&&SP.hub?.families.find(f=>f.id===m.hub_id);
  const where=[m.tool_id&&nodeById(m.tool_id)?`<a href="#" data-id="${esc(m.tool_id)}">${esc(t("dos.where.graph"))} · ${esc(m.tool_id)}</a>`:"",
    fam?`<a href="#tab=hub&fam=${esc(fam.id)}" data-nav>${esc(t("dos.where.hub"))} · ${esc(fam.name)}</a>`:"",
    e?`<a href="#tab=exposure" data-nav>${esc(t("dos.where.exposure",{n:nf(e.active)}))}</a>`:"",
    m.diamond_id?`<a href="#tab=diamond&dm=${esc(m.diamond_id)}" data-nav>${esc(t("dos.where.diamond"))} · ${esc(m.diamond_id)}</a>`:"",
    e?.tracker_url?`<a class="out" href="${esc(e.tracker_url)}" rel="noopener">offensive.agency</a>`:"",
    ...(i.upstream||[]).slice(0,2).map(u=>/^https?:\/\//.test(u.url)?`<a class="out" href="${esc(u.url)}" rel="noopener">${esc(u.kind)}</a>`:`<span>${esc(u.kind)}: <code>${esc(u.url)}</code></span>`),
    `<a class="out" href="${esc(row.page)}">${esc(t("dos.where.static"))}</a>`].filter(Boolean);
  const tbl=(head,rows)=>rows.length?`<div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr>${head.map(h=>`<th>${esc(t(h))}</th>`).join("")}</tr></thead><tbody>${rows.map(r=>`<tr>${r.map(c=>`<td>${c}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`:"";
  const vert=(k)=>{const v=dm[k]||{};return`<div class="dv"><h4>${esc(t("dm."+k))}</h4><p>${esc(v.text||"–")}</p>${(v.refs||[]).length?`<p class="chips">${v.refs.map(r=>nodeChip(r)).join("")}</p>`:""}${(v.evidence||[]).length?`<p class="id">${v.evidence.map(x=>`${esc(x.source_id)} <b>${esc(x.admiralty||"")}</b>`).join(" · ")}</p>`:""}</div>`};
  const fact=(k,v)=>v&&String(v).trim()?`<dt>${esc(t(k))}</dt><dd>${esc(v)}</dd>`:"";
  box.innerHTML=`<p><a href="#tab=dossiers" class="export" data-nav data-dos-back>← ${esc(t("dos.back"))}</a></p>
    <div class="eyebrow">${esc(t("dos.eyebrow"))} · TLP:${esc(m.tlp)}</div><h2 id="dosTitle">${esc(m.name)}</h2>
    <p class="note">${esc(t("dos.meta",{tier:m.tier,date:m.as_of}))} · ${esc(m.classification)} · ${esc(m.dual_use?t("dos.dual"):t("dos.notdual"))} · ${esc(t("dos.malicious"))}: <b>${esc(m.malicious_use_evidence)}</b></p>
    <p class="links dwhere"><span class="id">${esc(t("dos.where"))}</span>${where.join("")}</p>
    <p class="bluf">${esc(blufOf(d))}</p>${exLang()!=="pt"&&exLang()!=="en"?`<p class="note lang-note">${esc(t("ex.enonly"))}</p>`:""}
    ${ptOnly()}
    <dl class="facts">${fact("dos.f.aliases",(i.aliases||[]).join(", "))}${fact("dos.f.maint",i.maintainer)}${fact("dos.f.status",i.status)}${fact("dos.f.license",i.license)}${fact("dos.f.first",i.first_seen)}${fact("dos.f.last",i.last_activity)}</dl>
    ${e?`<h3 class="sect">${esc(t("dos.exposure"))}</h3><div class="strip" style="grid-template-columns:repeat(4,1fr)">${stat(nf(e.active),t("exp.active"))}${stat(nf(e.confirmed),t("exp.confirmed"))}${stat(nf(e.new),t("exp.new"))}${stat(nf(e.all_time),t("dos.alltime"))}</div><p class="note">${esc(d.exposure_notes||t("dos.exposure.note"))}</p>`:""}
    <h3 class="sect">${esc(t("dos.profile"))}</h3><p>${esc(tp.summary||"")}</p>
    ${(tp.observed_users||[]).length?`<p class="chips">${tp.observed_users.map(u=>nodeChip(u.ref)).join("")}</p>`:""}
    <h3 class="sect">${esc(t("dm.title"))}</h3><div class="dgrid">${vert("adversary")}${vert("capability")}${vert("infrastructure")}${vert("victim")}</div>
    <p class="note"><b>${esc(t("dm.socio"))}:</b> ${esc(dm.socio_political||"–")} · <b>${esc(t("dm.tech"))}:</b> ${esc(dm.technological||"–")}</p>
    ${(d.ttps||[]).length?`<h3 class="sect">${esc(t("dos.ttps"))}</h3>`+tbl(["dos.th.phase","dos.th.behaviour","ATT&CK","dos.th.observed"],d.ttps.map(x=>[esc(x.phase),esc(x.text),(x.attack||[]).map(attackChip).join(" "),esc(x.observed?t("dos.yes"):t("dos.capability"))])):""}
    ${(d.judgments||[]).length?`<h3 class="sect">${esc(t("dos.judgments"))}</h3>`+tbl(["dos.th.judgment","dos.th.prob","dos.th.conf","dos.th.basis"],d.judgments.map(j=>[esc(j.statement),esc(j.probability),esc(j.confidence),esc(j.basis)]))+`<p class="note">${methodLink()}</p>`:""}
    ${(d.hunting||[]).length?`<h3 class="sect">${esc(t("dos.hunting"))}</h3>`+tbl(["dos.th.hyp","dos.th.data","dos.th.dets"],d.hunting.map(h=>[esc(h.hypothesis),esc((h.data_sources||[]).join(", ")),(h.existing_detections||[]).map(x=>nodeChip(x,x)).join(" ")||"–"])):""}
    ${(d.gaps||[]).length?`<h3 class="sect">${esc(t("dos.gaps"))}</h3>`+tbl(["dos.th.gap","dos.th.pir"],d.gaps.map(g=>[esc(g.gap),esc(g.pir)])):""}
    <h3 class="sect">${esc(t("dos.sources"))}</h3><ul class="plain">${[...new Set(d.source_ids||[])].sort().map(s=>`<li>${srcLink(s)}</li>`).join("")}</ul>
    <p class="note">${esc(t("dos.full"))} <a class="out" href="${esc(row.page)}">${esc(t("dos.where.static"))}</a></p>`;
  if(typeof setPageTitle==="function")setPageTitle(m.name);
}

/* ---------- source radar: unvalidated leads, labelled as such */
function renderRadar(){
  const box=$("#radarBody");if(!box)return;const R=EX.radar||{},items=R.items||[],m=R.meta||{};
  const feeds=`<p class="links"><a class="out" href="radar.xml">Atom (radar.xml)</a><a class="out" href="radar.json">JSON</a><a class="out" href="static/radar.html">${esc(t("radar.static"))}</a></p>`;
  if(!items.length){box.innerHTML=`<p class="note warn">${esc(t("radar.lead"))}</p><div class="unpub" role="status"><b>${esc(t("radar.unpub"))}</b><p>${esc(t("radar.empty"))}</p></div>${feeds}`;return}
  const disc=(R.discovered_sources||[]).slice(0,30);
  box.innerHTML=`<p class="note warn">${esc(t("radar.lead"))}</p><p class="note">${esc(t("radar.meta",{date:(m.generated_at||"").slice(0,16).replace("T"," "),n:nf(m.item_count||items.length),days:nf(m.window_days||45)}))}</p>${feeds}
    <div class="tl" style="margin-top:14px">${items.slice(0,150).map(it=>`<div class="d">${esc((it.first_seen||"").slice(0,10))}</div><div class="e"><div class="kind"><span class="tlb">${esc(t("radar.badge"))}</span> · ${esc(t("radar.score",{n:it.score}))}${(it.tags||[]).length?" · "+esc(it.tags.join(", ")):""}</div><h3><a class="out" href="${esc(it.url)}" rel="noopener">${esc(it.title)}</a></h3><p>${esc((it.summary||"").slice(0,260))}</p><p class="id">${(it.sources||[]).map(s=>esc(s.name)).join(", ")}</p></div>`).join("")}</div>
    ${disc.length?`<h3 class="sect">${esc(t("radar.disc"))}</h3><div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr><th>${esc(t("radar.th.source"))}</th><th class="num">${esc(t("radar.th.mentions"))}</th><th>${esc(t("radar.th.kind"))}</th></tr></thead><tbody>${disc.map(x=>`<tr><td><a class="out" href="${esc(x.url)}" rel="noopener">${esc(x.key)}</a></td><td class="num">${nf(x.mentions)}</td><td>${esc(x.kind)}</td></tr>`).join("")}</tbody></table></div>`:""}`;
}

/* ---------- PIRs, ACH, Diamond Model */
function anHead(meta){return`<p class="note">${esc(meta?.method_pt||"")}</p>${meta?._en?`<p class="note lang-note">${esc(t("dm.lang"))}</p>`:ptOnly()}`}
function renderPirs(){
  const box=$("#pirBody"),A=EX.analysis;if(!box)return;if(!A){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const want=new URLSearchParams(location.hash.slice(1)).get("pir");
  box.innerHTML=anHead(A.meta.pirs)+`<p class="note">${esc(t("pir.review",{date:A.meta.pirs.review||"–",asof:A.meta.pirs.as_of}))} ${methodLink()}</p>
    <div class="pirs">${A.pirs.map(p=>`<article class="pir${want===p.id?" on":""}" id="${esc(p.id)}"><header><span class="id">${esc(p.id)}</span><span class="tlb ${p.priority==="alta"?"kev":""}">${esc(t("pir.priority"))}: ${esc(p.priority)}</span></header>
      <h3>${esc(p.question)}</h3><p class="note"><b>${esc(t("pir.consumer"))}:</b> ${esc(p.consumer)}</p>
      <p class="pstatus"><b>${esc(t("pir.status"))}:</b> ${esc(p.status_pt)}</p>
      <details><summary>${esc(t("pir.eeis",{n:p.eeis.length}))}</summary><ul>${p.eeis.map(x=>`<li>${esc(x)}</li>`).join("")}</ul></details>
      <p class="chips">${p.techniques.map(x=>nodeChip(x.id,x.id.replace("LLMI-","")+" · "+x.name)).join("")}</p>
      <p class="links">${p.diamonds.map(x=>`<a href="#tab=diamond&dm=${esc(x.id)}" data-nav>${esc(t("pir.diamond"))} · ${esc(x.title)}</a>`).join("")}</p>
      <p class="id">${esc(t("pir.hunts"))}: ${p.hunts.map(h=>`${esc(h.id)} (${esc(h.title)})`).join(" · ")||"–"}</p>
      <p class="id">${esc(t("pir.feeds"))}: ${p.feeds.map(f=>esc(f.name||f.id)).join(" · ")}</p></article>`).join("")}</div>
    <h3 class="sect">${esc(t("pir.dossiers",{n:nf(A.dossier_pirs.length)}))}</h3><p class="note">${esc(t("pir.dossiers.note"))}</p>
    <div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr><th>${esc(t("pir.th.tool"))}</th><th>${esc(t("dos.th.gap"))}</th><th>${esc(t("dos.th.pir"))}</th></tr></thead><tbody>${A.dossier_pirs.map(g=>`<tr><td><a href="${esc(dosHref(g.slug))}" data-nav>${esc(g.name)}</a></td><td>${esc(g.gap)}</td><td>${esc(g.pir)}</td></tr>`).join("")}</tbody></table></div>`;
  if(want)requestAnimationFrame(()=>document.getElementById(want)?.scrollIntoView({block:"start"}));
}
const ACH_CLS={CC:"cc",C:"c",N:"n",I:"i",II:"ii"};
function renderAch(){
  const box=$("#achBody"),A=EX.analysis;if(!box)return;if(!A){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const want=new URLSearchParams(location.hash.slice(1)).get("ach");
  box.innerHTML=anHead(A.meta.ach)+`<p class="note">${esc(t("ach.legend"))} ${methodLink()}</p>`+A.ach.map(a=>{const hs=a.hypotheses;
    return`<article class="achx${want===a.id?" on":""}" id="${esc(a.id)}"><div class="eyebrow">${esc(a.id)}</div><h3>${esc(a.question)}</h3>
    <ol class="hyps">${hs.map(h=>`<li><b>${esc(h.id)}</b> ${esc(h.text)}${a.survivors.includes(h.id)?` <span class="tlb ai">${esc(t("ach.survives"))}</span>`:""}</li>`).join("")}</ol>
    <div class="table-wrap" tabindex="0"><table class="tbl achm"><thead><tr><th>${esc(t("ach.th.ev"))}</th><th>${esc(t("ach.th.grade"))}</th><th>${esc(t("ach.th.diag"))}</th>${hs.map(h=>`<th class="num">${esc(h.id)}</th>`).join("")}</tr></thead>
    <tbody>${a.evidence.map(e=>`<tr><td>${esc(e.text)}<br><span class="id">${esc(e.source_ref.publisher||e.source)}</span></td><td>${esc(e.grade)}</td><td>${esc(e.diagnosticity)}</td>${hs.map(h=>`<td class="num"><span class="achr ${ACH_CLS[e.ratings[h.id]]||""}">${esc(e.ratings[h.id]||"–")}</span></td>`).join("")}</tr>`).join("")}
    <tr class="achs"><th colspan="3">${esc(t("ach.score"))}</th>${hs.map(h=>`<td class="num"><b>${esc(String(a.scores[h.id]))}</b></td>`).join("")}</tr></tbody></table></div>
    <p class="ach-concl"><b>${esc(t("ach.conclusion"))}:</b> ${esc(a.conclusion.preferred)} · ${esc(a.conclusion.likelihood)} · ${esc(t("dos.th.conf"))} ${esc(a.conclusion.confidence)}. ${esc(a.conclusion.text)}</p>
    ${a.red_team?`<p class="note"><b>${esc(t("ach.redteam"))}:</b> ${esc(a.red_team)}</p>`:""}
    ${(a.indicators_of_change||[]).length?`<p class="note"><b>${esc(t("ach.change"))}:</b></p><ul>${a.indicators_of_change.map(x=>`<li>${esc(x)}</li>`).join("")}</ul>`:""}
    ${(a.gaps||[]).length?`<p class="note"><b>${esc(t("dos.gaps"))}:</b> ${a.gaps.map(esc).join(" · ")}</p>`:""}</article>`}).join("");
  if(want)requestAnimationFrame(()=>document.getElementById(want)?.scrollIntoView({block:"start"}));
}
// QA F-04: the English UI reads the Diamond *_en fields; the Portuguese stays the record. Judgments, evidence claims,
// diagrams and the per-tool table have no translation, and the es/ru/zh UIs show the Portuguese record: both marked lang="pt".
function dmLocal(A){
  if(!A||exLang()!=="en")return A;
  const M=A.meta.diamonds,tx=(o,k)=>o[k+"_en"]||o[k];
  return{...A,meta:{...A.meta,diamonds:{...M,method_pt:tx(M,"method"),caveat_pt:tx(M,"caveat"),_en:!!M.method_en}},
    diamonds:A.diamonds.map(d=>({...d,...Object.fromEntries(["title","short","bluf","socio_political","technological"].map(k=>[k,tx(d,k)])),
      ...Object.fromEntries(["adversary","capability","infrastructure","victim"].map(k=>[k,{...d[k],text:tx(d[k],"text")}]))}))};
}
function dmMarkLang(box){
  const L=exLang();if(L==="pt")return;
  const sel=L==="en"?".dmx>ul,.dmx details ul,.tbl tbody":".dmx h3,.dmx .bluf,.dv>p:first-of-type,.dmx>.note,.dmx>ul,.dmx details ul,.tbl tbody,.note.warn";
  box.querySelectorAll(sel).forEach(e=>e.lang="pt");
  if(L!=="en")box.querySelector(".note")?.setAttribute("lang","pt");
}
function renderDiamonds(){
  const box=$("#dmBody"),A=dmLocal(EX.analysis);if(!box)return;if(!A){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const want=new URLSearchParams(location.hash.slice(1)).get("dm");
  const regName=r=>/^[A-Z]{2}$/.test(r)?ccName(r):tOr("region."+r,r);
  const vert=(d,k)=>{const v=d[k];return`<div class="dv"><h4>${esc(t("dm."+k))}</h4><p>${esc(v.text||"–")}</p>${(v.regions||[]).length?`<p class="id">${esc(v.regions.map(regName).join(" · "))}</p>`:""}${v.refs.length?`<p class="chips">${v.refs.map(r=>nodeChip(r.id,r.name)).join("")}</p>`:""}${v.evidence.length?`<details><summary class="id">${esc(t("dm.evidence",{n:v.evidence.length}))}</summary><ul class="plain">${v.evidence.map(e=>`<li><b class="adm">${esc(e.admiralty)}</b> ${e.url?`<a class="out" href="${esc(e.url)}" rel="noopener">${esc(e.publisher||e.id)}</a>`:esc(e.id)} · ${esc(e.claim)}</li>`).join("")}</ul></details>`:""}</div>`};
  box.innerHTML=anHead(A.meta.diamonds)+`<p class="note warn">${esc(A.meta.diamonds.caveat_pt||"")}</p><p class="note">${esc(t("dm.adm"))} ${methodLink()}</p>`+A.diamonds.map(d=>`<article class="dmx${want===d.id?" on":""}" id="${esc(d.id)}">
    <div class="eyebrow">${esc(d.id)} · ${esc(t("dm.kind."+d.kind))}</div><h3>${esc(d.title)}</h3><p class="bluf">${esc(d.bluf)}</p>
    <div class="dmrow"><img class="dmsvg" loading="lazy" decoding="async" src="${esc(d.svg)}" alt="${esc(t("dm.svg",{name:d.title}))}" width="420" height="420"><div class="dgrid">${vert(d,"adversary")}${vert(d,"capability")}${vert(d,"infrastructure")}${vert(d,"victim")}</div></div>
    <p class="note"><b>${esc(t("dm.socio"))}:</b> ${esc(d.socio_political||"–")} · <b>${esc(t("dm.tech"))}:</b> ${esc(d.technological||"–")}</p>
    ${(d.judgments||[]).length?`<ul>${d.judgments.map(j=>`<li>${esc(j.text)} <span class="id">${esc(j.likelihood)} · ${esc(t("dos.th.conf"))} ${esc(j.confidence)}</span></li>`).join("")}</ul>`:""}
    <p class="links">${d.dossier?`<a href="${esc(dosHref(d.dossier))}" data-nav>${esc(t("dm.dossier"))}</a>`:""}${nodeById(d.subject)?`<a href="#" data-id="${esc(d.subject)}">${esc(t("dos.where.graph"))}</a>`:""}</p></article>`).join("")+
    `<h3 class="sect">${esc(t("dm.tools",{n:nf(A.tool_diamonds.length)}))}</h3><div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr><th>${esc(t("pir.th.tool"))}</th>${["adversary","capability","infrastructure","victim"].map(k=>`<th>${esc(t("dm."+k))}</th>`).join("")}</tr></thead><tbody>${A.tool_diamonds.map(x=>`<tr><td><a href="${esc(dosHref(x.slug))}" data-nav><b>${esc(x.name)}</b></a><br><span class="id">${esc(t("dos.tier.n",{t:x.tier}))}</span></td>${["adversary","capability","infrastructure","victim"].map(k=>`<td>${esc((x[k]||"–").slice(0,160))}${(x[k]||"").length>160?"…":""}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`;
  dmMarkLang(box);
  if(want)requestAnimationFrame(()=>document.getElementById(want)?.scrollIntoView({block:"start"}));
}

/* ---------- actors by country: origin (vendor attribution) and victim geography, kept apart */
function renderCountries(){
  const box=$("#geoBody"),C=EX.countries;if(!box)return;if(!C){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const prov=C.mode==="provisional-from-nexus-text";
  const tabs=`<div class="chips seg" role="group" aria-label="${esc(t("geo.view"))}">${["origin","victim"].map(k=>`<button type="button" class="chip${EX.geo===k?" on":""}" data-geo="${k}" aria-pressed="${EX.geo===k}">${esc(t("geo.view."+k))}</button>`).join("")}</div>`;
  const caveat=`<div class="caveat"><p><b>${esc(t("geo.caveat.h"))}</b> ${esc(t("geo.caveat"))}</p>${prov?`<p>${esc(t("geo.provisional"))}</p>`:""}<p>${methodLink()}</p></div>`;
  const noReg=`<span class="noreg">${esc(t("geo.noregional"))}</span>`;
  const actorLine=a=>`<li>${nodeChip(a.id,a.name)} <span class="id">${esc(tOr("geo.type."+(a.nexus_type||"unclassified"),a.nexus_type||""))}</span><br><span class="note"><b>${esc(t("geo.basis"))}:</b> ${esc(a.attribution_basis||(prov?t("geo.basis.text",{text:a.nexus_text||"–"}):"–"))}</span><br><span class="note"><b>${esc(t("geo.attrconf"))}:</b> ${esc(a.attribution_confidence?tOr("geo.conf."+a.attribution_confidence,a.attribution_confidence):t("geo.conf.none"))} · <b>${esc(t("geo.reccconf"))}:</b> ${esc(confLabel(a.record_confidence))}${a.evidence_status?` · <b>${esc(t("evid.label"))}:</b> ${esc(evLabel(a.evidence_status))}`:""}${a.publishers.length?` · <b>${esc(t("geo.vendors"))}:</b> ${esc(a.publishers.join(", "))}`:""}</span></li>`;
  const confSum=g=>Object.entries(g.attribution_confidence||{}).map(([k,n])=>`${esc(k==="not-stated"?t("geo.conf.none"):tOr("geo.conf."+k,k))} ${nf(n)}`).join(" · ");
  const roles=g=>Object.entries(g.ai_roles||{}).sort((a,b)=>b[1]-a[1]).map(([k,n])=>`<span class="tchip">${esc(k)} ${nf(n)}</span>`).join(" ");
  let body="";
  if(EX.geo==="origin"){
    const rows=[...C.countries,{...C.unattributed,country:null}];
    /* no actor-incident relationship exists yet, so every incident count would read 0: say so instead of showing a column of zeros */
    const showInc=rows.some(g=>(g.incident_count||0)>0);
    body=`<p class="note">${esc(t("geo.origin.sub"))}${showInc?"":" "+esc(t("geo.noinc"))}</p><div class="table-wrap" tabindex="0"><table class="tbl geo"><thead><tr><th>${esc(t("geo.th.country"))}</th><th class="num">${esc(t("geo.th.actors"))}</th><th class="num">${esc(t("geo.th.campaigns"))}</th>${showInc?`<th class="num">${esc(t("geo.th.incidents"))}</th>`:""}<th>${esc(t("geo.th.roles"))}</th><th>${esc(t("geo.attrconf"))}</th><th>${esc(t("geo.th.where"))}</th></tr></thead><tbody>${rows.map(g=>{const acts=(g.actors||[]).map(id=>C.actors[id]).filter(Boolean);
      return`<tr><td><b>${esc(g.country?ccName(g.country):t("geo.unattributed"))}</b>${g.country?` <span class="id">${esc(g.country)}</span>`:""}<details><summary class="id">${esc(t("geo.actors.list",{n:nf(acts.length)}))}</summary><ul class="plain geoacts">${acts.map(actorLine).join("")}</ul></details></td><td class="num">${nf(g.actor_count||0)}</td><td class="num">${nf(g.campaign_count||0)}</td>${showInc?`<td class="num">${nf(g.incident_count||0)}</td>`:""}<td>${roles(g)}</td><td class="id">${confSum(g)||esc(t("geo.conf.none"))}</td><td>${(g.victim_regions||[]).length?esc(g.victim_regions.slice(0,6).map(r=>/^[A-Z]{2}$/.test(r)?ccName(r):r).join(", ")):noReg}</td></tr>`}).join("")}</tbody></table></div>`;
  }else{
    const V=C.victims,max=Math.max(1,...V.countries.map(v=>v.campaign_count+v.incident_count));
    body=`<p class="note">${esc(t("geo.victim.sub",{n:nf(V.without_geography)}))}</p>
      <div class="bars geobars">${V.countries.map(v=>`<div class="bar"><span>${esc(ccName(v.country))}</span><i style="width:${(100*(v.campaign_count+v.incident_count)/max).toFixed(1)}%"></i><b>${nf(v.campaign_count+v.incident_count)}</b></div>`).join("")}</div>
      <div class="table-wrap" tabindex="0"><table class="tbl geo"><thead><tr><th>${esc(t("geo.th.country"))}</th><th class="num">${esc(t("geo.th.campaigns"))}</th><th class="num">${esc(t("geo.th.incidents"))}</th><th>${esc(t("geo.th.records"))}</th></tr></thead><tbody>${V.countries.map(v=>`<tr><td><b>${esc(ccName(v.country))}</b> <span class="id">${esc(v.country)}</span></td><td class="num">${nf(v.campaign_count)}</td><td class="num">${nf(v.incident_count)}</td><td><details><summary class="id">${esc(t("geo.records",{n:nf(v.campaign_count+v.incident_count)}))}</summary><p class="chips">${[...v.campaigns,...v.incidents].map(id=>nodeChip(id)).join("")}</p></details></td></tr>`).join("")}</tbody></table></div>
      <h3 class="sect">${esc(t("geo.broad"))}</h3><p class="note">${esc(t("geo.broad.note"))}</p><ul class="plain">${V.regions.map(r=>`<li><b>${esc(tOr("region."+r.region,r.region))}</b> · ${esc(t("geo.broad.n",{c:nf(r.campaign_count),i:nf(r.incident_count)}))}</li>`).join("")}</ul>
      <h3 class="sect">${esc(t("geo.latam"))}</h3><div class="table-wrap" tabindex="0"><table class="tbl"><tbody>${V.latam.map(x=>`<tr><td>${esc(ccName(x.country))}</td><td>${x.cases?esc(t("geo.cases",{n:nf(x.cases)})):noReg}</td></tr>`).join("")}</tbody></table></div>`;
  }
  box.innerHTML=caveat+tabs+body;
  box.querySelectorAll("[data-geo]").forEach(b=>b.onclick=()=>{EX.geo=b.dataset.geo;patchHash({geo:EX.geo==="origin"?null:EX.geo});renderCountries();afterRender()});
}

/* ---------- method and confidence: one legend for every badge on the site */
const METHOD_SECTIONS=[["sep",["source","evidence","confidence"]],["evid",["observed","demonstrated","reported","claimed","assessed","disputed"]],
  ["conf",["high","moderate","low","single","legacy"]],["icd",["almost","verylikely","likely","even","unlikely","veryunlikely","remote","conf"]],
  ["aib",["runtime","stated","notshown","label"]],["adm",["relA","relB","relC","relD","relE","relF","cred1","cred2","cred3","cred4","cred5","cred6","example"]],
  ["grade",["A","B","C","D","E"]],["attr",["labels","vendor","country","conf"]],["det",["N0","N1","N2","N3","N4"]],["tlp",["clear"]]];
function renderMethod(){
  const box=$("#methodBody");if(!box)return;
  box.innerHTML=METHOD_SECTIONS.map(([s,items])=>`<section class="msec" id="m-${s}"><h3>${esc(t("method."+s+".h"))}</h3><p>${esc(t("method."+s+".p"))}</p><dl class="mdl">${items.map(k=>`<dt>${esc(t("method."+s+"."+k+".k"))}</dt><dd>${esc(t("method."+s+"."+k+".v"))}</dd>`).join("")}</dl></section>`).join("")+
    `<p class="links"><a class="out" href="https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/docs/METHODOLOGY.md" rel="noopener">METHODOLOGY.md</a><a class="out" href="https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/docs/SOURCE-GRADING.md" rel="noopener">SOURCE-GRADING.md</a><a class="out" href="https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/docs/TRADECRAFT.md" rel="noopener">TRADECRAFT.md</a><a class="out" href="static/method.html">${esc(t("radar.static"))}</a></p><p class="links"><a href="#tab=releases" data-nav>${esc(t("rn.link"))} →</a></p>`;
}

/* ---------- methodology release notes: only logic, structure or assessment changes (ingestion goes to the changelog).
   Bodies arrive as HTML rendered at build time by scripts/release_notes_view.py; pt for Portuguese, en for every other locale. */
function renderReleases(){
  const box=$("#rnBody"),R=EX.releases;if(!box)return;if(!R){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const L=exLang()==="pt"?"pt":"en",want=new URLSearchParams(location.hash.slice(1)).get("rn");
  box.innerHTML=`<p class="caveat">${esc(R.scope[L])}</p>${L!=="pt"&&exLang()!=="en"?`<p class="note">${esc(t("rn.enonly"))}</p>`:""}
    <p class="links"><a href="#tab=method" data-nav>${esc(t("method.link"))}</a><a class="out" href="https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/docs/RELEASE-NOTES.md" rel="noopener">RELEASE-NOTES.md</a><a class="out" href="https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/docs/INTELLIGENCE-CHANGELOG.md" rel="noopener">${esc(t("new.th.log"))}</a><a class="out" href="static/release-notes.html">${esc(t("radar.static"))}</a></p>
    ${R.notes.length?R.notes.map(n=>`<article class="rn" id="${esc(n.id)}"><div class="rn-meta"><time datetime="${esc(n.date)}">${esc(n.date)}</time> <span class="id">${esc(n.id)}</span> ${n.kinds.map(k=>`<span class="tcb rn-${esc(k)}">${esc(t("rn.kind."+k))}</span>`).join("")}</div>
      <h3>${esc(n.title[L])}</h3><p>${esc(n.summary[L])}</p>
      <details${want===n.id?" open":""}><summary>${esc(t("rn.more"))}</summary><div class="rn-body md">${n.body_html[L]}</div>
      ${n.docs.length?`<p class="links">${n.docs.map(d=>`<a class="out" href="${esc(d.url)}" rel="noopener">${esc(d.path)}</a>`).join("")}</p>`:""}</details></article>`).join(""):`<p class="empty">${esc(t("rn.none"))}</p>`}`;
}

/* ---------- hash parameters owned by these pages */
function applyExploreHash(p){
  const d=p.get("dossier")||null;if(d!==EX.dossier){EX.dossier=d;invalidate("dossiers")}
  const g=p.get("geo")==="victim"?"victim":"origin";if(g!==EX.geo){EX.geo=g;invalidate("countries")}
  if(p.get("rn"))invalidate("releases");
  ["pir","ach","dm"].forEach((k,i)=>{if(p.get(k))invalidate(["pirs","ach","diamond"][i])});
}
