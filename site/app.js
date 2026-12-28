const state={tlf:"",tech:"",grade:"",graph:null,landscape:null,diff:null,eco:[],cov:null,translations:null,search:"",type:"",confidence:"",evidence:"",region:"",ecoClass:"",ecoSection:""};
const TYPE_ORDER=["actor","campaign","incident","vulnerability","tool","technique","test-case","detection","control","framework","model","source"];
/* ICD 203 confidence (high/moderate/low) on every dataset since 2026-12 (vulnerabilities and the landscape migrated
   last); the legacy values stay here only so an old snapshot still renders. Filters and legends show only the values present. */
const CONF_ALL=["confirmed","high","moderate","medium","low","unverified"];
let CONF_ORDER=CONF_ALL;
const EVID_ORDER=["observed","demonstrated","reported","claimed","assessed","disputed"];
const MATURITY_ORDER=["observed-in-the-wild","disclosed-vulnerability","research-demonstrated","no-linked-evidence"];
const DATASET_TYPE={actors:"actor",campaigns:"campaign",incidents:"incident",techniques:"technique","test-cases":"test-case",controls:"control",detections:"detection",vulnerabilities:"vulnerability",models:"model",frameworks:"framework"};
const EVID=["campaign","incident","vulnerability"];

function esc(v){return String(v??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));}
const $=s=>document.querySelector(s);
const typeLabel=x=>tOr("type."+x,x), confLabel=x=>tOr("conf."+x,x), evLabel=x=>tOr("evid."+x,x), matLabel=x=>tOr("mat."+x,String(x||"").replace(/-/g," "));
const grade=g=>t("common.grade.short",{g});

/* Confidence is encoded by shape so it survives greyscale and colour-blindness. */
function confShape(c,x=6,y=6,r=4.5){
  switch(c){
    case"confirmed":return`<rect class="mk" x="${x-r}" y="${y-r}" width="${2*r}" height="${2*r}"/>`;
    case"high":return`<circle class="mk" cx="${x}" cy="${y}" r="${r}"/>`;
    case"moderate":case"medium":return`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M${x} ${y-r}A${r} ${r} 0 0 0 ${x} ${y+r}Z" fill="currentColor"/>`;
    case"low":return`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="currentColor" stroke-width="1.4"/>`;
    case"unverified":return`<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="currentColor" stroke-width="1.4" stroke-dasharray="2.2 2"/>`;
    default:return`<path d="M${x} ${y-r}L${x+r} ${y}L${x} ${y+r}L${x-r} ${y}Z" fill="none" stroke="currentColor" stroke-width="1.2"/>`;
  }
}
/* Evidence status (what the source shows) and AI-role basis sit next to confidence, never merged into it. */
function tradecraft(d,full){
  const b=[];
  if(d.evidence_status)b.push(`<span class="tcb ev-${esc(d.evidence_status)}" title="${esc(tOr("evidnote."+d.evidence_status,""))}">${esc(t("evid.label"))}: ${esc(evLabel(d.evidence_status))}</span>`);
  if(d.ai_role_basis)b.push(`<span class="tcb ai-${esc(d.ai_role_basis)}" title="${esc(tOr("aibnote."+d.ai_role_basis,""))}">${esc(t("aib.label"))}: ${esc(tOr("aib."+d.ai_role_basis,d.ai_role_basis))}</span>`);
  if(d.attribution_confidence)b.push(`<span class="tcb">${esc(t("geo.attrconf"))}: ${esc(tOr("geo.conf."+d.attribution_confidence,d.attribution_confidence))}</span>`);
  if(d.reliability||d.credibility)b.push(`<span class="tcb" title="${esc(t("adm.note"))}">Admiralty ${esc((d.reliability||"?")+(d.credibility||"?"))}</span>`);
  if(d.maturity_level)b.push(`<span class="tcb">${esc(t("det.maturity"))}: ${esc(d.maturity_level)}</span>`);
  if(!b.length)return"";
  return`<span class="tcbs">${b.join("")}${full?` <a class="tcb-help" href="#tab=method" data-nav>${esc(t("method.link"))}</a>`:""}</span>`;
}
const conf=c=>c?`<span class="conf"><svg viewBox="0 0 12 12" aria-hidden="true" fill="currentColor">${confShape(c)}</svg>${esc(confLabel(c))}</span>`:"";

/* Boot downloads only what the home page needs: the graph, the curated landscape, the diff and a small summary.
   Everything else is fetched the first time a page that uses it opens (see LAZY and VIEW_NEEDS). */
async function load(){
  const opt=u=>fetch(u).then(r=>r.ok?r.json():null).catch(()=>null);
  /* Home shows only what changed in the latest diff; the summary carries those IDs, so the full intelligence-diff.json is not fetched */
  const [g,l,sm]=await Promise.all([fetch("graph-site.json").then(r=>r.ok?r.json():fetch("graph.json").then(x=>x.json())).then(unpackGraph),fetch("landscape.json").then(r=>r.json()),opt("explorer-summary.json")]);
  Object.assign(state,{graph:g,landscape:l,diff:sm?.changes||null,sum:sm});
  await setLang(detectLang(),{persist:false});
  filtersFromHash(new URLSearchParams(location.hash.slice(1)));initControls();buildFilters();renderAll();applyHash();if(typeof loadRelated==="function")loadRelated();
}
/* graph-site.json (built by site_graph in scripts/build_site.py): node rows [id, type index, label, data with base-36 keys
   into dkeys]; id, type and name are filled back from the row unless the record marks them absent (null). Edge rows are
   [id, source, target, relationship, confidence, evidence_status, evidence_sources] as indexes into rels/confs/evs; the
   sourced-by edges build_graph.py derives from source_ids are rebuilt here in the same order with the same ids. Heavy
   text fields come later from graph-detail.json (mergeDetail). graph.json, the fallback, is already complete. */
function unpackGraph(g){
  if(!g||g.packed!==2){if(g)g.complete=true;return g}
  const K=g.dkeys,T=g.types;
  g.nodes=g.nodes.map(([id,ti,label,d])=>{const data={};for(const c in d)data[K[parseInt(c,36)]]=d[c];
    if(!("id"in data))data.id=id;if(!("type"in data))data.type=T[ti];if(!("name"in data))data.name=label;return{id,type:T[ti],label,data}});
  g.edges=g.edges.map(([id,source,target,r,c,e,src])=>{const x={id,source,target,relationship:g.rels[r],confidence:g.confs[c]};if(e!==null)x.evidence_status=g.evs[e];x.evidence_sources=src;return x});
  const seen=new Set(g.edges.map(e=>e.source+"\u0000"+e.target+"\u0000"+e.relationship));let n=g.edges.length;
  for(const nd of g.nodes)for(const sid of nd.data.source_ids||[]){const k=nd.id+"\u0000"+sid+"\u0000sourced-by";if(seen.has(k))continue;seen.add(k);n++;
    g.edges.push({id:"AUTO-SRC-"+String(n).padStart(4,"0"),source:nd.id,target:sid,relationship:"sourced-by",confidence:"confidence"in nd.data?nd.data.confidence:"high",evidence_sources:[sid]})}
  return g;
}
/* the fields graph-site.json leaves out (summaries, hypotheses, URLs...), merged into node.data on first need */
function mergeDetail(d){
  const g=state.graph;if(!g||g.complete||!d?.detail)return;const K=g.dkeys,by=new Map(g.nodes.map(n=>[n.id,n]));
  for(const id in d.detail){const n=by.get(id);if(!n)continue;const x=d.detail[id];for(const c in x)n.data[K[parseInt(c,36)]]=x[c]}
  g.complete=true;
}
/* ---------- lazy data: one fetch per file, shared by every page that needs it */
const LAZY={
  eco:["ecosystem.json",d=>{state.eco=Array.isArray(d)?d:[];fillEcoFilters()}],
  cov:["coverage.json",d=>{state.cov=d;if(d)buildCoverageControls()}],
  reports:["reports.json",d=>{SP.reports=d}],
  trends:["trends.json",d=>{SP.trends=d}],
  sub:["subscribe.json",d=>{SP.sub=d}],
  vault:["payload-vault.json",d=>{SP.vault=d}],
  hub:["hub.json",d=>{SP.hub=d}],
  exp:["exposure.json",d=>{SP.exp=d}],
  expb:["exposure-brief.json",d=>{SP.expb=d}],
  aofq:["aof-quadrant.json",d=>{SP.aofq=d}],
  js_exp:["exposure.js",()=>{}],
  js_tools:["tools-page.js",()=>{}],
  labs:["third-party.json",d=>{SP.labs=d}],
  js_labs:["labs.js",()=>{}],
  osintia:["osintia.json",d=>{SP.osintia=d}],
  js_osintia:["osintia.js",()=>{}],
  js_src:["sources-panel.js",()=>{}],
  srcpanel:["sources-panel.json",d=>{state.srcPanel=d}],
  unv:["unverified-sources.json",d=>{state.unv=d}],
  dosidx:["dossiers-index.json",d=>{SP.dosIdx=d;SP.dos=new Set((d?.index||[]).map(x=>x.slug))}],
  news:["news.json",d=>{if(typeof NEWS!=="undefined")NEWS.data=d}],
  translations:["translations.json",d=>{state.translations=d}],
  radar:["radar.json",d=>{EX.radar=d}],
  analysis:["analysis.json",d=>{EX.analysis=d}],
  releases:["release-notes-view.json",d=>{EX.releases=d}],
  countries:["geo-view.json",d=>{EX.countries=d}],
  whatsnew:["whats-new.json",d=>{EX.whatsnew=d}],
  search:["search-index.json",d=>{EX.search=d}],
  /* page code loaded on first use, so the home page does not pay for it */
  js_rep:["reportview.js",()=>{}],
  js_p1:["entity.js",()=>{}],
  js_dm:["detection-matrix.js",()=>{}],
  dm:["detection-matrix.json",d=>{SP.dm=d}],
  js_tl:["timeline-lanes.js",()=>{}],
  js_graph:["graph.js",()=>{}],
  gdetail:["graph-detail.json",d=>mergeDetail(d)],
  xref:["entity-xref.json",d=>{state.xref=d||{}}],
  quality:["quality.json",d=>{state.quality=d}],
  preds:["predictions.json",d=>{state.preds=d}],
  calib:["calibration.json",d=>{state.calib=d}],
  /* analytic registers (I&W, key assumptions, collection gaps, victimology) and actor attribution history */
  cti:["cti-views.json",d=>{SP.cti=d}],
  vic:["victimology.json",d=>{SP.vic=d}],
  attrib:["attribution-history.json",d=>{SP.attrib=d}],
  js_ctic:["cti-common.js",()=>{}],
  js_iw:["cti-iw.js",()=>{}],
  js_ka:["cti-ka.js",()=>{}],
  js_cg:["cti-gaps.js",()=>{}],
  js_vic:["cti-victims.js",()=>{}],
  js_ent:["cti-entity.js",()=>{}]
};
/* "Isto foi útil?": opens the feedback issue form with the page filled in; nothing else is sent */
const fbHref=p=>"https://github.com/Ridd1kulusC0d3r/LLmInjection/issues/new?template=feedback-inteligencia.yml&produto="+encodeURIComponent(p);
const loadScript=u=>new Promise(res=>{const s=document.createElement("script");s.src=vurl(u);s.onload=()=>res(true);s.onerror=()=>res(null);document.head.appendChild(s)});
const loaded={},done=new Set();
function need(keys){return Promise.all(keys.map(k=>loaded[k]||(loaded[k]=(LAZY[k][0].endsWith(".js")?loadScript(LAZY[k][0]):fetch(LAZY[k][0]).then(r=>r.ok?r.json():null).catch(()=>null)).then(d=>{LAZY[k][1](d);done.add(k);return d}))))}
const have=keys=>keys.every(k=>done.has(k));
function visibleNodes(){
  const q=norm(state.search);
  return state.graph.nodes.filter(n=>{
    const c=n.data.confidence||"";
    return(!state.type||n.type===state.type)&&(!state.confidence||c===state.confidence)&&(!state.evidence||n.data.evidence_status===state.evidence)&&(!state.region||(n.data.regions||[]).includes(state.region))&&(!q||(typeof searchMatch==="function"?searchMatch(n.label+" "+typeLabel(n.type)+" "+JSON.stringify(n.data),state.search):norm(n.label+" "+JSON.stringify(n.data)).includes(q)));
  });
}
/* filter selects hold stable English values and translated labels; rebuilt on language change */
function fillSelect(sel,allKey,values,labelFn,current){
  sel.innerHTML=`<option value="">${esc(t(allKey))}</option>`+values.map(v=>`<option value="${esc(v)}">${esc(labelFn(v))}</option>`).join("");
  sel.value=current||"";
}
const byLabel=fn=>(a,b)=>fn(a).localeCompare(fn(b),I18N.locale);
function buildFilters(){
  fillSelect($("#typeFilter"),"filter.type.all",[...new Set(state.graph.nodes.map(n=>n.type))].sort(byLabel(typeLabel)),typeLabel,state.type);
  {const rl=x=>/^[A-Z]{2}$/.test(x)&&typeof ccName==="function"?`${ccName(x)} (${x})`:tOr("region."+x,x);
    fillSelect($("#regionFilter"),"filter.region.any",[...new Set(state.graph.nodes.flatMap(n=>n.data.regions||[]))].sort(byLabel(rl)),rl,state.region)}
  const present=new Set(state.graph.nodes.map(n=>n.data.confidence).filter(Boolean));
  CONF_ORDER=CONF_ALL.filter(c=>present.has(c));
  fillSelect($("#confidenceFilter"),"filter.conf.any",CONF_ORDER,confLabel,state.confidence);
  const ev=new Set(state.graph.nodes.map(n=>n.data.evidence_status).filter(Boolean));
  fillSelect($("#evidenceFilter"),"filter.evid.any",EVID_ORDER.filter(c=>ev.has(c)),evLabel,state.evidence);
  fillEcoFilters();
  const legend=CONF_ORDER.map(c=>`<span title="${esc(t("confnote."+c))}">${conf(c)}</span>`).join("")+`<span class="conf"><svg viewBox="0 0 12 12" aria-hidden="true" fill="currentColor">${confShape("")}</svg>${esc(t("conf.notrated"))}</span>`;
  $("#confLegend").innerHTML=legend;
  buildCoverageControls();
  {const m=state.landscape.meta||{};const el=$("#asof");el.textContent=t("mast.asof",{date:m.data_updated||m.as_of||"n/a"});if(m.as_of)el.title=t("mast.curated",{date:m.as_of});}
  $("#dataNotice").hidden=I18N.lang==="en";
  const sel=$("#lang");sel.innerHTML=LANGS.map(l=>`<option value="${l.code}">${esc(l.name)}</option>`).join("");sel.value=I18N.lang;
}
function fillEcoFilters(){
  fillSelect($("#ecoClass"),"filter.eco.class.all",[...new Set(state.eco.map(e=>e.evidence_class))].sort(byLabel(x=>tOr("ecoclass."+x,x))),x=>tOr("ecoclass."+x,x),state.ecoClass);
  fillSelect($("#ecoSection"),"filter.eco.section.all",[...new Set(state.eco.map(e=>e.section))].sort(byLabel(x=>tOr("ecosec."+x,x))),x=>tOr("ecosec."+x,x),state.ecoSection);
}
function initControls(){
  if(typeof initSearch==="function")initSearch();
  /* search reads every field of a record, so the first keystroke brings in the record detail */
  $("#search").addEventListener("input",e=>{state.search=e.target.value;if(state.graph.complete)renderAll();else need(["gdetail"]).then(renderAll)});
  $("#typeFilter").addEventListener("change",e=>{state.type=e.target.value;renderAll()});
  $("#regionFilter").addEventListener("change",e=>{state.region=e.target.value;renderAll()});
  $("#confidenceFilter").addEventListener("change",e=>{state.confidence=e.target.value;renderAll()});
  $("#evidenceFilter").addEventListener("change",e=>{state.evidence=e.target.value;renderAll()});
  $("#ecoClass").addEventListener("change",e=>{state.ecoClass=e.target.value;renderEcosystem();afterRender()});
  $("#ecoSection").addEventListener("change",e=>{state.ecoSection=e.target.value;renderEcosystem();afterRender()});
  $("#lang").addEventListener("change",e=>switchLang(e.target.value));
  document.querySelectorAll(".tab").forEach(b=>{b.onclick=()=>showTab(b.dataset.tab,true);b.onkeydown=tabKeys});
  /* group labels (Defense, Reference) open the first section of their group */
  $("#subnav").addEventListener("click",e=>{const b=e.target.closest("[data-sub]");if(b)showTab(b.dataset.sub,true)});
  document.querySelectorAll("[data-export]").forEach(b=>b.onclick=()=>exportCsv(b.dataset.export));
  window.addEventListener("hashchange",applyHash);
  $("#closeDrawer").onclick=closeDrawer;
  document.addEventListener("keydown",e=>{
    if(e.key==="Escape"&&$("#drawer").classList.contains("open"))closeDrawer();
    if(e.key==="Escape"&&!$("#navMenu")?.hidden){toggleNavMenu(false);$("#navMenuBtn")?.focus()}
    if(e.key==="Tab"&&$("#drawer").classList.contains("open")&&$("#drawer").contains(document.activeElement))trapFocus(e);
    if((e.key==="Enter"||e.key===" ")&&e.target.matches?.("[data-filter]")){e.preventDefault();applyFilter(e.target.dataset.filter);return}
    if((e.key==="Enter"||e.key===" ")&&e.target.matches?.("[data-id]:not(a):not(button)")){e.preventDefault();openNode(e.target.dataset.id)}
  });
  document.addEventListener("click",e=>{if(e.target.closest("#navMenuBtn")){toggleNavMenu();return}
    const pg=e.target.closest("[data-pg]");if(pg){const [k,v]=pg.dataset.pg.split(":");patchHash({[k]:+v?v:null});PAGERS[k]?.();return}
    const fc=e.target.closest("[data-facet]");if(fc){const [k,v]=fc.dataset.facet.split(":");state[k]=state[k]===v?"":v;patchHash({sp:null});renderAll();return}const nm=e.target.closest("[data-nm]");if(nm){e.preventDefault();showTab(nm.dataset.nm,true);return}const mx=e.target.closest("[data-mx]");if(mx){openMetric(mx.dataset.mx);return}const f=e.target.closest("[data-filter]");if(f){applyFilter(f.dataset.filter);return}
    const u=e.target.closest("[data-unset]");if(u){const k=u.dataset.unset;state[k]="";const sel={type:"#typeFilter",confidence:"#confidenceFilter",evidence:"#evidenceFilter",region:"#regionFilter"}[k];if(sel)$(sel).value="";renderAll();return}
    if(e.target.closest(".rlink,.rlink-inline,a.out,a[data-nav]"))return;   /* external links and in-page navigation never open the drawer */
    const el=e.target.closest("[data-id]");if(el&&!el.closest("svg")){if(e.target.closest("a[href]"))e.preventDefault();openNode(el.dataset.id)}});
  $("#theme").onclick=()=>{
    const cur=document.documentElement.dataset.theme||(matchMedia("(prefers-color-scheme:dark)").matches?"dark":"light");
    const next=cur==="dark"?"light":"dark";document.documentElement.dataset.theme=next;
    try{localStorage.setItem("llmi-theme",next)}catch(_){}
  };
  try{const th=localStorage.getItem("llmi-theme");if(th)document.documentElement.dataset.theme=th}catch(_){}
}
async function switchLang(code){
  await setLang(code);
  patchHash({lang:code==="en"?null:code});
  buildFilters();renderAll();renderSubnav();if(typeof renderRelated==="function")renderRelated();
}
const stat=(v,k)=>`<div class="stat"><b>${v}</b><span>${esc(k)}</span></div>`;

/* ---------- tabs, hash, keyboard */
/* eleven top-level tabs; a tab with several pages shows them in the sub-navigation. Every page keeps its own id, so old
   links such as #tab=trends or #tab=coverage still open the right page inside its group. */
/* seven top-level groups; every older #tab= value is still a page and lands in its group */
const TAB_GROUPS={news:["news","whatsnew","radar","timeline"],hub:["dossiers","osintia","labs","hub","exposure","landscape","trends","countries","latam"],ttps:["ttps","matrix","threatmodel"],hunting:["hunting","detection","coverage","integrations"],reports:["reports","pirs","ach","diamond","predictions","iw","assumptions","gaps","victims","graph","compare"],ecosystem:["ecosystem","sources","quality","method","glossary","releases","languages"]};
const GROUP_LABEL={overview:"tab.overview",news:"tab.news",hub:"grp.threats",ttps:"grp.techniques",hunting:"grp.defend",reports:"grp.analysis",ecosystem:"tabgrp.reference"};
/* phone: the tab row becomes a menu, so nothing scrolls sideways */
function renderNavMenu(){
  const box=$("#navMenu");if(!box)return;
  box.innerHTML=Object.keys(GROUP_LABEL).map(g=>`<div class="nm-g"><div class="nm-h">${esc(t(GROUP_LABEL[g]))}</div>${(TAB_GROUPS[g]||[g]).filter(p=>document.getElementById(p)).map(p=>`<a href="#tab=${p}" data-nm="${p}"${p===curPage?' aria-current="page"':""}>${esc(t("tab."+p))}</a>`).join("")}</div>`).join("");
  const cur=$("#navMenuCur");if(cur)cur.textContent=t("tab."+curPage);
}
function toggleNavMenu(open){const b=$("#navMenuBtn"),m=$("#navMenu");if(!b||!m)return;open=open??m.hidden;if(open)renderNavMenu();m.hidden=!open;b.setAttribute("aria-expanded",open)}
const groupOf=name=>name==="entity"?"hub":Object.keys(TAB_GROUPS).find(g=>TAB_GROUPS[g].includes(name))||name;
let curPage="overview";
function renderSubnav(){
  const nav=$("#subnav");if(!nav)return;const grp=groupOf(curPage),pages=TAB_GROUPS[grp];
  nav.hidden=!pages;if(!pages){nav.innerHTML="";return}
  nav.innerHTML=pages.map((p,i)=>`<button type="button" class="sub${p===curPage?" on":""}"${i?` id="tab-${p}"`:""} data-sub="${p}" aria-pressed="${p===curPage}">${esc(t("tab."+p))}</button>`).join("");
}
function showTab(name,push){
  if(!document.getElementById(name)?.classList.contains("view"))return;
  const tab=document.querySelector(`.tab[data-tab="${groupOf(name)}"]`);if(!tab)return;
  /* a page change closes the record drawer, and graph parameters live in the hash only while the graph is shown */
  if(name!==curPage){if($("#drawer").classList.contains("open"))closeDrawer();graphHash(name==="graph")}
  curPage=name;document.body.classList.toggle("home",name==="overview");
  document.querySelectorAll(".tab").forEach(x=>{const on=x===tab;x.classList.toggle("active",on);x.setAttribute("aria-selected",on);x.tabIndex=on?0:-1});
  document.querySelectorAll(".view").forEach(x=>x.classList.toggle("active",x.id===name));
  tab.setAttribute("aria-controls",name);renderSubnav();toggleNavMenu(false);{const cur=$("#navMenuCur");if(cur)cur.textContent=t("tab."+name)}
  {const bar=tab.parentElement;if(bar&&bar.scrollWidth>bar.clientWidth){const l=tab.offsetLeft-bar.offsetLeft,r=l+tab.offsetWidth;if(l<bar.scrollLeft)bar.scrollLeft=l-24;else if(r>bar.scrollLeft+bar.clientWidth)bar.scrollLeft=r-bar.clientWidth+24}}
  if(push)patchHash({tab:name});
  if(dirty.has(name)||name==="integrations")renderView(name);
  /* the graph is laid out while hidden; size the first view once it has real dimensions */
  if(name==="graph"&&G.full&&!G.sized&&$("#graphSvg").clientWidth&&typeof graphStart==="function"){G.sized=true;graphStart()}
}
function graphHash(on){patchHash(on?{focus:G.focus,gmode:G.mode==="overview"?"overview":null,gdepth:G.depth==="chain"?null:G.depth,path:G.path,pick:G.pick.length?G.pick.join(","):null}:{focus:null,gmode:null,gdepth:null,path:null,pick:null})}
function tabKeys(e){
  const tabs=[...document.querySelectorAll(".tab")],i=tabs.indexOf(e.currentTarget);
  const to={ArrowRight:(i+1)%tabs.length,ArrowLeft:(i-1+tabs.length)%tabs.length,Home:0,End:tabs.length-1}[e.key];
  if(to===undefined)return;
  e.preventDefault();tabs[to].focus();showTab(tabs[to].dataset.tab,true);
}
function patchHash(patch){
  const p=new URLSearchParams(location.hash.slice(1));
  Object.entries(patch).forEach(([k,v])=>v==null?p.delete(k):p.set(k,v));
  const h=p.toString()?"#"+p.toString():location.pathname+location.search;
  try{history.replaceState(null,"",h)}catch(_){location.hash=h}
}
function applyHash(){
  const p=new URLSearchParams(location.hash.slice(1));
  const l=p.get("lang");if(l&&l!==I18N.lang&&LANGS.some(x=>x.code===l)){switchLang(l);return}
  applyCoverageHash(p);
  if(filtersFromHash(p)&&state.graph)renderAll();
  /* graph pivot: focus=ID, or node=ID when the graph tab is asked for (the record drawer opens as well); gmode, gdepth and path=A~B */
  {const f=p.get("focus")||(p.get("tab")==="graph"?p.get("node"):null)||null,m=p.get("gmode")==="overview"?"overview":"ego",dp=["1","2"].includes(p.get("gdepth"))?p.get("gdepth"):"chain",pa=p.get("path")||null;
    if(f!==G.focus||m!==G.mode||dp!==G.depth||pa!==G.path){Object.assign(G,{focus:f,mode:m,depth:dp,path:pa,view:null});invalidate("graph")}}
  if(p.has("pick")||G.pick.length){const k=(p.get("pick")||"").split(",").filter(Boolean);if(k.join()!==G.pick.join()){G.pick=k;renderPick()}}
  if(p.has("tlf")||state.tlf){const x=p.get("tlf")||"";if(x!==(state.tlf||"")){state.tlf=x;invalidate("timeline")}}
  if(p.has("tech")||state.tech){const x=p.get("tech")||"";if(x!==state.tech){state.tech=x;const s=$("#tlTech");if(s)s.value=x;invalidate("timeline")}}
  if(p.get("reports")){const r=p.get("reports");requestAnimationFrame(()=>explodeReports(r==="@focus"&&G.focus?[...egoIds(G.focus)]:[r],t("rl.title",{name:nodeById(r==="@focus"?G.focus:r)?.label||r})))}
  if(p.get("fam")&&p.get("fam")!==SP.hubSel){SP.hubSel=p.get("fam");invalidate("hub")}
  if(p.get("report")&&p.get("report")!==SP.report){SP.report=p.get("report");invalidate("reports")}
  {const ef=p.get("agent")||(p.get("tab")==="exposure"?p.get("report"):"")||"";if(ef!==(SP.expFocus||"")){SP.expFocus=ef;invalidate("exposure")}}
  if(typeof applyExploreHash==="function")applyExploreHash(p);
  if(p.get("entity")&&p.get("entity")!==state.entity){state.entity=p.get("entity");dirty.add("entity")}
  if(["compare","predictions"].includes(p.get("tab")))dirty.add(p.get("tab"));
  if(p.get("tab"))showTab(p.get("tab"),false);else if(p.get("entity"))showTab("entity",false);
  if(!p.get("node")&&$("#drawer").classList.contains("open"))closeDrawer();
  if(p.get("node")){const tb=nodeTab(p.get("node"));if(tb&&!p.get("tab"))showTab(tb,false);openNode(p.get("node"),false)}
}
function nodeTab(id){const n=state.graph.nodes.find(x=>x.id===id);return{technique:"coverage",source:"sources",actor:"overview",campaign:"timeline",incident:"timeline",vulnerability:"timeline"}[n?.type]||null}
/* ---------- pages render when they are shown, not all at once; a filter change marks every page stale */
const VIEW_NEEDS={overview:[],ecosystem:["eco"],coverage:["cov","eco"],matrix:["cov","eco","vault"],hunting:["cov"],ttps:["cov"],timeline:["js_tl"],detection:["reports","dm","js_dm"],trends:["reports"],
  reports:["reports","sub","js_rep"],graph:["js_graph"],hub:["hub","dosidx"],exposure:["exp","expb","aofq","js_exp","hub","dosidx"],dossiers:["dosidx","hub","exp","expb","js_tools"],labs:["labs","js_labs"],osintia:["osintia","exp","js_osintia"],sources:["srcpanel","js_src"],news:["news"],languages:["translations"],
  radar:["radar"],pirs:["analysis"],ach:["analysis"],diamond:["analysis"],countries:["countries"],releases:["releases"],whatsnew:["whatsnew"],threatmodel:["cov"],latam:[],entity:["js_p1","xref","dosidx","attrib","js_ent"],compare:["js_p1"],quality:["js_p1","quality"],glossary:["js_p1"],predictions:["js_p1","preds","calib"],
  iw:["cti","js_ctic","js_iw"],assumptions:["cti","js_ctic","js_ka"],gaps:["cti","js_ctic","js_cg"],victims:["cti","vic","js_ctic","js_vic"]};
VIEW_NEEDS.trends.push("trends"); // QA C-02: event-date series from trends.json (kept off the line above for merge safety)
const VIEW_RENDER={overview:()=>{renderDashboard();renderActors();renderDomains()},landscape:()=>renderLandscape(),whatsnew:()=>renderWhatsNew(),
  graph:()=>{renderGraph();renderPick()},coverage:()=>renderCoverage(),timeline:()=>renderTimeline(),sources:()=>renderSources(),languages:()=>renderLanguages(),
  ecosystem:()=>renderEcosystem(),hub:()=>renderHub(),matrix:()=>renderMatrix(),reports:()=>renderReports(),trends:()=>renderTrends(),ttps:()=>renderTTPs(),
  hunting:()=>renderHunting(),detection:()=>{renderDetection();if(typeof renderDetMatrix==="function")renderDetMatrix()},exposure:()=>renderExposure(),threatmodel:()=>renderThreatModel(),latam:()=>renderLatam(),
  news:()=>renderNews(),integrations:()=>renderIntegrations(),dossiers:()=>renderDossiers(),labs:()=>renderLabs(),osintia:()=>renderOsintia(),radar:()=>renderRadar(),pirs:()=>renderPirs(),ach:()=>renderAch(),
  diamond:()=>renderDiamonds(),countries:()=>renderCountries(),method:()=>renderMethod(),releases:()=>renderReleases(),
  entity:()=>renderEntity(state.entity),compare:()=>renderCompare(),quality:()=>renderQuality(),glossary:()=>renderGlossary(),predictions:()=>renderPredictions(),
  iw:()=>renderIw(),assumptions:()=>renderKa(),gaps:()=>renderGaps(),victims:()=>renderVictims()};
const dirty=new Set(Object.keys(VIEW_RENDER));
/* Home and the graph render from the boot graph; every other page waits for the record detail (graph-detail.json) */
const BOOT_VIEWS=new Set(["overview","graph"]);
function renderView(name){
  const fn=VIEW_RENDER[name];if(!fn)return;const deps=[...(VIEW_NEEDS[name]||[]),...(BOOT_VIEWS.has(name)||state.graph?.complete?[]:["gdetail"])];
  if(!have(deps)){const box=document.getElementById(name);if(box&&!box.querySelector(".lazy-note"))box.insertAdjacentHTML("beforeend",`<p class="note lazy-note">${esc(t("common.loading"))}</p>`);
    need(deps).then(()=>{box?.querySelector(".lazy-note")?.remove();if(curPage===name||dirty.has(name))renderView(name)});return}
  dirty.delete(name);fn();afterRender();
}
function invalidate(name){dirty.add(name);if(curPage===name)renderView(name)}
/* rows and cards that open a record must be reachable and operable from the keyboard */
function afterRender(){
  document.querySelectorAll("[data-filter]").forEach(el=>{el.tabIndex=0;el.setAttribute("role","button");if(!el.title)el.title=t("dash.filter.hint")});
  renderChips();
  document.querySelectorAll("[data-id]:not(a):not(.node)").forEach(el=>{if(!el.hasAttribute("tabindex"))el.tabIndex=0;if(el.tagName!=="TR"&&!el.hasAttribute("role"))el.setAttribute("role","button")});
}

/* ---------- CSV: UTF-8 with a byte-order mark so Excel reads accents and non-Latin text */
function csvCell(v){const s=Array.isArray(v)?v.join("; "):String(v??"");return /[",\n]/.test(s)?`"${s.replace(/"/g,'""')}"`:s}
function csvText(headers,rows){return"﻿"+[headers,...rows].map(r=>r.map(csvCell).join(",")).join("\r\n")}
function exportCsv(kind){
  let headers,rows;
  const ids=new Set(visibleNodes().map(n=>n.id));
  if(kind==="coverage"){[headers,rows]=state.cov?coverageCsv():[["id","technique","maturity","evidence","tests","detections","controls","tools"],techStats().filter(r=>ids.has(r.n.id)).map(r=>[r.n.id,r.n.label,r.n.data.maturity,r.evidence,r.tests,r.detections,r.controls,r.tools])]}
  else if(kind==="ecosystem"){headers=["id","repository","evidence_class","section","priority","status","techniques","grade","summary"];rows=ecoRows().map(e=>[e.id,`${e.owner}/${e.name}`,e.evidence_class,e.section,e.priority,e.status,e.techniques,e.source_grade,e.summary])}
  else if(kind==="sources"){headers=["id","name","publisher","grade","published","url"];rows=visibleNodes().filter(n=>n.type==="source").map(n=>[n.id,n.label,n.data.publisher,n.data.grade,n.data.published,n.data.url])}
  else{headers=["id","type","name","date","confidence","regions"];rows=timelineItems().map(({n,date})=>[n.id,n.type,n.label,date,n.data.confidence,n.data.regions])}
  const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([csvText(headers,rows)],{type:"text/csv;charset=utf-8"}));a.download=`llminjection-${kind}.csv`;document.body.appendChild(a);a.click();a.remove();
}

/* ---------- renderers */
/* headline counts: the big number is the total from data/stats.json (the graph is the fallback); beneath it a thin bar
   splits the records by ICD 203 confidence (sources by Admiralty reliability). With a confidence, evidence or region filter
   on, the big number becomes the filtered count and the total fades beside it. Segments open the matching records. */
const MX=[["actors","actor"],["campaigns","campaign"],["incidents","incident"],["vulnerabilities","vulnerability"],["techniques","technique"],["sources","source"]];
const MX_SHADE={confirmed:1,high:1,moderate:.45,medium:.45,low:.2,unverified:.1,A:1,B:.62,C:.34,D:.16};
function renderMetrics(){
  const st=state.sum?.stats||{},S=st.counts,by={};state.graph.nodes.forEach(n=>(by[n.type]=by[n.type]||[]).push(n));
  const on=[["confidence",n=>n.data.confidence],["evidence",n=>n.data.evidence_status],["region",n=>(n.data.regions||[]).length?n.data.regions:null]].filter(([k])=>state[k]);
  const hit=(n,k,get)=>{const v=get(n);return Array.isArray(v)?v.includes(state[k]):v===state[k]};
  $("#metrics").innerHTML=MX.map(([k,ty])=>{
    const all=by[ty]||[],total=S&&S[k]!=null?S[k]:all.length;
    const applies=on.filter(([,get])=>all.some(n=>get(n)!=null));
    const rows=applies.length?all.filter(n=>applies.every(([f,get])=>hit(n,f,get))):all;
    const big=applies.length?`${nf(rows.length)}<small>${esc(t("mx.of",{n:nf(total)}))}</small>`:nf(total);
    const src=ty==="source",field=src?n=>n.data.reliability:n=>n.data.confidence;
    const order=src?["A","B","C","D","E","F"]:CONF_ALL,cnt={};
    const fromStats=!applies.length&&!src&&st.confidence?.[k];
    if(fromStats)Object.assign(cnt,fromStats);else rows.forEach(n=>{const v=field(n);if(v)cnt[v]=(cnt[v]||0)+1});
    const segs=order.filter(v=>cnt[v]);
    let bar,line;
    if(!segs.length){bar=`<span class="hc-bar hc-none" aria-hidden="true"></span>`;line=esc(t(on.length&&!applies.length?"mx.na":"mx.noscale"))}
    else{
      const lab=v=>src?v:confLabel(v).toLowerCase();
      const tip=v=>src?t("mx.seg.src",{n:nf(cnt[v]),g:v}):t("mx.seg",{type:t("stat."+k),n:nf(cnt[v]),c:lab(v)});
      bar=`<span class="hc-bar" role="group" aria-label="${esc(t(src?"mx.bar.rel":"mx.bar.conf",{type:t("stat."+k)}))}">${segs.map(v=>`<button type="button" data-mx="${ty}:${v}" style="flex-grow:${cnt[v]};--o:${MX_SHADE[v]??.3}" title="${esc(tip(v))}" aria-label="${esc(tip(v))}"></button>`).join("")}</span>`;
      line=(src?esc(t("mx.rel"))+" ":"")+segs.map(v=>`${nf(cnt[v])} ${esc(lab(v))}`).join(" · ");
    }
    if(on.length&&!applies.length)line=esc(t("mx.na"));
    return`<div class="stat hc${applies.length?" hc-f":""}"><b>${big}</b><span>${esc(t("stat."+k))}</span>${bar}<em class="hc-l">${line}</em></div>`;
  }).join("");
  renderPersonas();
  if(st.as_of)$("#metrics").title=t("stat.asof",{date:st.as_of});
  const sp=st.single_publisher,cc=st.counts,why=$("#mxWhy");
  if(why){why.hidden=!(sp&&cc);if(sp&&cc)why.innerHTML=`${esc(t("mx.why",{a:nf(sp.actors||0),at:nf(cc.actors||0),c:nf(sp.campaigns||0),ct:nf(cc.campaigns||0),i:nf(sp.incidents||0),it:nf(cc.incidents||0)}))} <a href="#tab=method" data-nav>${esc(t("method.link"))}</a> · <a href="#tab=releases&amp;rn=RN-2026-12-21-04" data-nav>${esc(t("mx.rn",{id:"RN-2026-12-21-04"}))}</a>`}
}
/* Home entry points by reader: each persona gets the three or four places to start */
const PERSONAS=[["analyst",["reports","pirs","ach","timeline"]],["soc",["hunting","detection","hub","coverage"]],["exec",["reports","whatsnew","landscape","countries"]],["research",["graph","sources","method","matrix"]]];
function renderPersonas(){
  const box=$("#personas");if(!box)return;
  box.innerHTML=`<h2 class="ps-h">${esc(t("persona.title"))}</h2><div class="ps">`+PERSONAS.map(([k,pages])=>`<div class="pc"><h3>${esc(t("persona."+k))}</h3><p>${esc(t("persona."+k+".sub"))}</p><ul>${pages.map(p=>`<li><a href="#tab=${p}" data-nm="${p}">${esc(t("tab."+p))}</a></li>`).join("")}</ul></div>`).join("")+`</div>`;
}
/* a segment sets the type and confidence (or reliability) filters and opens the list that shows those records */
function openMetric(spec){
  const [ty,v]=spec.split(":");state.type=ty;$("#typeFilter").value=ty;
  if(ty==="source"){state.rel=v;state.confidence="";$("#confidenceFilter").value=""}else{state.confidence=v;$("#confidenceFilter").value=v}
  renderAll();
  if(ty==="actor"){$("#actors")?.scrollIntoView({behavior:"smooth",block:"start"});return}
  showTab(ty==="source"?"sources":"timeline",true);
}
function renderActors(){
  const ns=visibleNodes().filter(n=>n.type==="actor");
  $("#actors").innerHTML=ns.map(n=>`<div class="row" data-id="${esc(n.id)}"><div class="k">${esc(n.data.nexus||t("actors.unattributed"))}</div><div><h3>${esc(n.label)}</h3><p>${esc(n.data.summary||"")}</p></div><div>${conf(n.data.confidence)}${tradecraft(n.data)}</div></div>`).join("")||`<p class="empty">${esc(t("actors.none"))}</p>`;
}
function renderDomains(){
  $("#domains").innerHTML=(state.landscape.domains||[]).map(d=>`<div class="dom"><header><h3>${esc(d.name)}</h3><span class="trend ${esc(d.trend)}">${esc(tOr("trend."+d.trend,d.trend))}</span></header><p>${esc(d.summary)}</p><div class="tags">${(d.defensive_focus||[]).slice(0,4).map(x=>`<span>${esc(x)}</span>`).join("")}</div></div>`).join("");
}
const fmt=v=>v&&typeof v==="object"&&"from"in v?`${esc(v.from)} → ${esc(v.to)}`:typeof v==="number"?(v>=1e6?nf(v,{notation:"compact",maximumFractionDigits:1}):nf(v)):esc(v);
function renderLandscape(){
  const L=state.landscape;
  /* C-01: the citation column says what was checked (the source states the figure), not that the phenomenon is confirmed;
     metric_kind says what kind of number it is, and metrics that are not about AI are shown apart, as context */
  const srcNode=id=>id?state.graph.nodes.find(n=>n.id===id&&n.type==="source"):null;
  const adm=m=>{const n=srcNode(m.source.source_id);return n?.data.reliability?`Admiralty ${n.data.reliability}${n.data.credibility||""}`:t("land.grade.legacy",{g:m.source.grade})};
  const cite=m=>`<span class="tlb" title="${esc(t("land.cite."+(m.citation_status||"verified")+".tip"))}">${esc(t("land.cite."+(m.citation_status||"verified")))}</span>`;
  const kind=m=>m.metric_kind?`<span class="tlb">${esc(t("land.kind."+m.metric_kind))}</span>`:"";
  const head=`<thead><tr><th>${esc(t("th.metric"))}</th><th class="num">${esc(t("th.value"))}</th><th>${esc(t("th.unit"))}</th><th>${esc(t("land.th.kind"))}</th><th>${esc(t("th.source"))}</th><th>${esc(t("land.th.cite"))}</th></tr></thead>`;
  const row=m=>`<tr><td>${esc(m.name)}${m.caveat?`<br><span class="note">${esc(m.caveat)}</span>`:""}</td><td class="num"><b>${fmt(m.value)}</b></td><td>${esc(m.unit)}<br><span class="id">${esc(m.timeframe)}</span></td><td>${kind(m)}</td><td><a href="${esc(m.source.url)}" rel="noopener">${esc(m.source.publisher)}</a> <span class="id">${esc(adm(m))}</span></td><td>${cite(m)}</td></tr>`;
  const ai=(L.key_metrics||[]).filter(m=>m.ai_specific!==false),ctx=(L.key_metrics||[]).filter(m=>m.ai_specific===false);
  $("#metricTable").innerHTML=head+`<tbody>${ai.map(row).join("")}</tbody>`;
  const cbox=$("#metricContext");
  if(cbox)cbox.innerHTML=ctx.length?`<h2>${esc(t("land.context"))}</h2><p class="sub">${esc(t("land.context.sub"))}</p><div class="table-wrap" tabindex="0"><table class="tbl">${head}<tbody>${ctx.map(row).join("")}</tbody></table></div>`:"";
  const groups={};(L.sector_signals||[]).forEach(s=>(groups[s.metric]=groups[s.metric]||[]).push(s));
  $("#sectors").innerHTML=Object.entries(groups).map(([metric,rows])=>{
    const max=Math.max(...rows.map(r=>r.value));
    return`<h3 style="margin:0 0 8px">${esc(metric)}${rows.every(r=>r.ai_specific===false)?` <span class="tlb">${esc(t("land.context.tag"))}</span>`:""}</h3><div class="bars">`+rows.map(r=>`<div class="bar"><span>${esc(r.sector)}</span><i style="width:${(100*r.value/max).toFixed(1)}%" title="${esc(r.source)}"></i><b>${fmt(r.value)}${r.unit==="percent"?"%":""}</b></div>`).join("")+`</div><p class="note" style="margin:-14px 0 24px">${esc(rows[0].source)}${rows[0].timeframe?", "+esc(rows[0].timeframe):""}</p>`;
  }).join("");
  $("#leads").innerHTML=(L.research_queue||[]).map(q=>`<div class="dom"><header><h3 style="font-weight:500">${esc(q.claim)}</h3></header><p>${esc(q.reason)}</p><div class="tags"><span>${esc(q.status)}</span></div></div>`).join("");
}
/* ---------- graph: curved edges, pan and zoom on the viewBox, a pinned selection, type toggles */
/* sources, frameworks, models and test cases start hidden: sources are evidence in the record drawer, not nodes */
const G={hidden:new Set(["source","framework","model","test-case"]),sel:null,view:null,full:null,anim:0,focus:null,pick:[],mode:"ego",depth:"chain",path:null};
/* the report basket: records picked in the graph, opened together as an on-demand report page */
const reportHref=(ids,depth=1)=>`report.html#ids=${ids.map(encodeURIComponent).join(",")}&depth=${depth}&lang=${I18N.lang}`;
function setPick(ids){G.pick=[...new Set(ids)].filter(id=>state.graph.nodes.some(n=>n.id===id)).slice(0,40);patchHash({pick:G.pick.length?G.pick.join(","):null});renderPick();if(G.sel&&typeof graphSelect==="function")graphSelect(G.sel)}
function renderPick(){
  const box=$("#graphPick");if(!box)return;
  box.hidden=!G.pick.length;if(!G.pick.length){box.innerHTML="";return}
  const lab=id=>state.graph.nodes.find(n=>n.id===id)?.label||id;
  box.innerHTML=`<span class="gpick-h">${esc(t("srp.basket",{n:nf(G.pick.length)}))}</span>${G.pick.map(id=>`<button type="button" class="chip on" data-unpick="${esc(id)}" title="${esc(t("srp.remove"))}">${esc(lab(id))}<span aria-hidden="true">×</span></button>`).join("")}<a class="export primary" href="${esc(reportHref(G.pick))}" target="_blank" rel="noopener">${esc(t("srp.openreport"))} ↗</a><button type="button" class="export" data-unpick-all>${esc(t("srp.clear"))}</button>`;
}
/* focus: the record, its direct links, and what those evidence and actor records link to (sources left out) */
function egoIds(id){
  const nodes=new Map(state.graph.nodes.map(n=>[n.id,n])),adj=new Map();
  state.graph.edges.forEach(e=>{(adj.get(e.source)||adj.set(e.source,[]).get(e.source)).push(e.target);(adj.get(e.target)||adj.set(e.target,[]).get(e.target)).push(e.source)});
  const keep=new Set([id]),hop=x=>(adj.get(x)||[]).filter(y=>nodes.get(y)?.type!=="source"||nodes.get(id)?.type==="source");
  const first=hop(id);first.forEach(x=>keep.add(x));
  first.filter(x=>["campaign","incident","vulnerability","actor"].includes(nodes.get(x)?.type)).forEach(x=>hop(x).forEach(y=>keep.add(y)));
  return keep;
}
/* the graph page itself (layout, pivot, overview, insight panel) lives in graph.js, loaded on first visit (LAZY.js_graph) */
function techStats(){
  const nodes=new Map(state.graph.nodes.map(n=>[n.id,n]));
  return state.graph.nodes.filter(n=>n.type==="technique").map(n=>{
    const es=state.graph.edges.filter(e=>e.source===n.id||e.target===n.id);
    const other=e=>e.source===n.id?e.target:e.source;
    const evidence=new Set(es.map(other).filter(o=>EVID.includes(nodes.get(o)?.type)));
    const c=rel=>es.filter(e=>e.relationship===rel).length;
    return{n,evidence:evidence.size,tests:c("validates"),detections:c("detects"),controls:c("mitigated-by"),tools:state.eco.length?state.eco.filter(e=>(e.techniques||[]).includes(n.id)).length:(state.sum?.eco?.per_technique?.[n.id]||0)};
  });
}
const nodeDate=n=>String(n.data.reported||n.data.first_seen||n.data.date||n.data.published||"");
/* chronology filters: KEV entries, flaws found by AI agents, attacks run with agents, ARTEX-family use */
const AGENT_TOOLS=new Set(["TOOL-ARTEX","TOOL-ANTIFOX","TOOL-PENTAGI","TOOL-CAIRN","TOOL-CYBERSTRIKEAI","TOOL-HEXSTRIKE-AI","TOOL-STRIX","TOOL-SCOPESENTRY"]);
const ARTEX_FAMILY=new Set(["TOOL-ARTEX","TOOL-ANTIFOX","TOOL-SCOPESENTRY"]);
function tlTools(id){return state.graph.edges.filter(e=>e.source===id&&e.relationship==="uses-tool").map(e=>e.target)}
function tlFacets(n){
  const tools=tlTools(n.id),d=n.data;
  const agent=tools.some(x=>AGENT_TOOLS.has(x))||d.ai_relation==="exploited-by-ai-agent"||state.graph.edges.some(e=>e.source===n.id&&e.target==="LLMI-T015"&&["demonstrates","uses"].includes(e.relationship));
  return{tools,kev:!!d.kev_added,ai:d.ai_relation==="ai-discovered",agent,artex:tools.some(x=>ARTEX_FAMILY.has(x))};
}
function timelineItems(){
  const linked=state.tech?new Set(state.graph.edges.filter(e=>e.source===state.tech||e.target===state.tech).map(e=>e.source===state.tech?e.target:e.source)):null;
  return visibleNodes().filter(n=>["campaign","incident","vulnerability"].includes(n.type)&&(!linked||linked.has(n.id))).map(n=>({n,f:tlFacets(n),date:nodeDate(n)||t("common.undated")}))
    .filter(x=>!state.tlf||x.f[state.tlf]).sort((a,b)=>b.date.localeCompare(a.date))}
function renderTimeline(){
  const sel=$("#tlTech");
  if(sel){const techs=state.graph.nodes.filter(n=>n.type==="technique");sel.innerHTML=`<option value="">${esc(t("tl.tech.all"))}</option>`+techs.map(n=>`<option value="${esc(n.id)}">${esc(n.id.slice(5))} · ${esc(n.label)}</option>`).join("");sel.value=state.tech||"";
    sel.onchange=e=>{state.tech=e.target.value;state.tlLimit=0;patchHash({tech:state.tech||null});renderTimeline();afterRender()}}
  const all=visibleNodes().filter(n=>["campaign","incident","vulnerability"].includes(n.type)).map(tlFacets),cnt=k=>all.filter(f=>f[k]).length;
  const fbox=$("#tlFilters");if(fbox){fbox.innerHTML=[["",t("tl.f.all"),all.length],["agent",t("tl.f.agent"),cnt("agent")],["artex",t("tl.f.artex"),cnt("artex")],["kev",t("tl.f.kev"),cnt("kev")],["ai",t("tl.f.ai"),cnt("ai")]].map(([k,l,c])=>`<button type="button" class="chip${(state.tlf||"")===k?" on":""}" data-tlf="${k}" aria-pressed="${(state.tlf||"")===k}">${esc(l)}<b>${nf(c)}</b></button>`).join("");
    fbox.onclick=e=>{const b=e.target.closest("[data-tlf]");if(!b)return;state.tlf=b.dataset.tlf;state.tlLimit=0;patchHash({tlf:state.tlf||null});renderTimeline();afterRender()}}
  const items=timelineItems(),byM={};items.forEach(({date})=>{const m=/^\d{4}-\d{2}/.test(date)?date.slice(0,7):"";if(m)byM[m]=(byM[m]||0)+1});
  const ms=Object.keys(byM).sort(),mx=Math.max(1,...Object.values(byM)),step=ms.length>24?4:ms.length>12?2:1;  /* phones show every step-th month label */
  $("#tlHist").innerHTML=ms.length?`<div class="mchart sm" role="img" aria-label="${esc(t("tl.hist.aria"))}">${ms.map((m,i)=>`<div class="mcol${i%step&&i!==ms.length-1?" lskip":""}"><div class="mstack"><i style="height:${(100*byM[m]/mx).toFixed(1)}%;background:var(--seq-3)"></i></div><b>${byM[m]}</b><span>${esc(m.slice(2))}</span></div>`).join("")}</div><p class="note">${esc(t("tl.count",{n:nf(items.length)}))}</p>`:"";
  const badges=(n,f)=>[f.kev?`<span class="tlb kev" title="CISA KEV">KEV ${esc(n.data.kev_added)}</span>`:"",f.ai?`<span class="tlb ai">${esc(t("tl.b.ai"))}</span>`:"",n.data.ai_relation==="exploited-by-ai-agent"?`<span class="tlb agent">${esc(t("tl.b.agent"))}</span>`:"",n.data.ai_relation==="targets-ai-agents"?`<span class="tlb tool">${esc(t("tl.b.targets"))}</span>`:"",...f.tools.map(x=>`<span class="tlb tool">${esc(state.graph.nodes.find(y=>y.id===x)?.label||x)}</span>`)].join("");
  const lim=state.tlLimit||60;
  $("#timelineList").innerHTML=items.slice(0,lim).map(({n,f,date})=>`<div class="d">${esc(date)}</div><div class="e" data-id="${esc(n.id)}"><div class="kind">${esc(typeLabel(n.type))}${(n.data.regions||[]).length?" · "+esc(n.data.regions.join(", ")):""}${badges(n,f)?` <span class="tlbs">${badges(n,f)}</span>`:""}</div><h3>${esc(n.label)}</h3><p>${esc(n.data.summary||"")}</p><div style="margin-top:6px">${conf(n.data.confidence)}${tradecraft(n.data)}</div>${linksRow(n.id,3)}</div>`).join("")||`<p class="empty">${esc(t("common.nothing"))}</p>`;
  const more=$("#tlMore");if(more){more.hidden=items.length<=lim;more.textContent=t("common.more",{n:nf(Math.max(0,items.length-lim))});more.onclick=()=>{state.tlLimit=lim+100;renderTimeline();afterRender()}}
  if(typeof renderTimelineLanes==="function")renderTimelineLanes(items);
}
/* a numbered pager: the page lives in the URL under its own key, so a paged list can be shared */
const PAGE_SIZE=60;
function pager(total,page,key){
  const pages=Math.ceil(total/PAGE_SIZE);if(pages<=1)return"";
  const from=page*PAGE_SIZE+1,to=Math.min(total,(page+1)*PAGE_SIZE);
  const nums=[...new Set([0,page-1,page,page+1,pages-1].filter(i=>i>=0&&i<pages))].sort((x,y)=>x-y);
  let last=-1;const btns=nums.map(i=>{const gap=i-last>1?`<span class="pg-gap">…</span>`:"";last=i;return`${gap}<button type="button" data-pg="${key}:${i}"${i===page?' aria-current="page" class="on"':""}>${i+1}</button>`}).join("");
  return`<nav class="pager" aria-label="${esc(t("pg.aria"))}"><span class="pg-info">${esc(t("pg.info",{from:nf(from),to:nf(to),n:nf(total)}))}</span><button type="button" data-pg="${key}:${page-1}"${page?"":" disabled"}>← ${esc(t("pg.prev"))}</button>${btns}<button type="button" data-pg="${key}:${page+1}"${page<pages-1?"":" disabled"}>${esc(t("pg.next"))} →</button></nav>`;
}
const PAGERS={sp:()=>{renderSources();afterRender();$("#sources").scrollIntoView({block:"start"})}};
function renderSources(){
  const base=visibleNodes().filter(n=>n.type==="source");
  const sel=typeof srcPanelIds==="function"?srcPanelIds():null;   /* the quality panel above the list (sources-panel.js) narrows it */
  const rows=base.filter(n=>(!state.grade||n.data.grade===state.grade)&&(!state.rel||n.data.reliability===state.rel)&&(!sel||sel.has(n.id)));
  const cnt=(k,v)=>base.filter(n=>n.data[k]===v).length;
  /* C-04: the site shows Admiralty reliability only; the legacy grade stays in the JSON for audit, so its facet renders nothing */
  const facet=(k,label,vals)=>k==="grade"?"":`<div class="facet"><span class="facet-l">${esc(label)}</span>${vals.filter(v=>cnt(k==="rel"?"reliability":"grade",v)).map(v=>`<button type="button" class="chip${state[k]===v?" on":""}" data-facet="${k}:${v}" aria-pressed="${state[k]===v}">${esc(v)} <b>${nf(cnt(k==="rel"?"reliability":"grade",v))}</b></button>`).join("")}</div>`;
  const pages=Math.max(1,Math.ceil(rows.length/PAGE_SIZE)),page=Math.min(Math.max(0,+new URLSearchParams(location.hash.slice(1)).get("sp")||0),pages-1);
  const list=rows.slice(page*PAGE_SIZE,(page+1)*PAGE_SIZE).map(n=>`<div class="it" data-id="${esc(n.id)}"><div class="grade" aria-label="${esc(grade(n.data.grade))}">${esc(n.data.grade)}</div><div><h3>${esc(n.label)}</h3><p>${esc(n.data.publisher||"")} · ${esc(n.data.role||"")}${n.data.published?" · "+esc(n.data.published):""}${n.data.reliability?` · Admiralty ${esc(n.data.reliability+(n.data.credibility||""))}`:""} · <a class="rlink-inline" href="${esc(n.data.url)}" target="_blank" rel="noopener">${esc(t("rl.open"))} ↗</a></p></div></div>`).join("");
  if(typeof renderSourcePanel==="function")renderSourcePanel();
  $("#sourceList").innerHTML=`<div class="facets">${facet("rel",t("mx.rel"),["A","B","C","D","E","F"])}${facet("grade",t("pg.grade"),["A","B","C","D","E"])}</div>`+(list?pager(rows.length,page,"sp")+`<div class="src">${list}</div>`+pager(rows.length,page,"sp"):`<p class="empty">${esc(t("common.nothing"))}</p>`);
  if(typeof renderUnverified==="function")renderUnverified();
}
/* what's new: the records themselves, each with its own date and the changelog entry that mentions it */
function renderWhatsNew(){
  const box=$("#diffSummary"),body=$("#wnBody"),W=EX.whatsnew;
  if(!W){box.innerHTML=stat("–",t("new.nodiff"));body.innerHTML="";return}
  const s=W.summary||{};
  let last="";try{last=localStorage.getItem("llmi-wn-seen")||""}catch(_){}
  const newer=last?W.items.filter(r=>(r.changelog?.date||r.date||"")>last).length:0;
  box.innerHTML=stat(nf(s.added||0),t("new.added"))+stat(nf(s.changed||0),t("new.changed"))+stat(nf(s.removed||0),t("new.removed"))+(last?stat(nf(newer),t("new.since",{date:last})):"");
  const types=Object.entries(W.counts||{}).filter(([k])=>k!=="relationship").sort((a,b)=>b[1]-a[1]);
  const rows=W.items.filter(r=>(!EX.wnType||r.type===EX.wnType)&&(!EX.wnStatus||r.status===EX.wnStatus));
  const lab=r=>r.href?(r.href.startsWith("#node=")?`<a href="#" data-id="${esc(r.id)}">${esc(r.label)}</a>`:`<a href="${esc(r.href)}" data-nav>${esc(r.label)}</a>`):esc(r.label);
  body.innerHTML=`<p class="note">${esc(t("new.base",{base:W.baseline||"–",cur:(W.current||"").slice(0,10)}))}${W.counts?.relationship?" · "+esc(t("new.rels",{n:nf(W.counts.relationship)})):""}</p>
    <div class="chips seg" role="group" aria-label="${esc(t("new.filter"))}"><button type="button" class="chip${EX.wnType?"":" on"}" data-wnt="">${esc(t("new.all"))}<b>${nf(W.items.length)}</b></button>${types.map(([k,n])=>`<button type="button" class="chip${EX.wnType===k?" on":""}" data-wnt="${esc(k)}">${esc(tOr("stype."+k,typeLabel(k)))}<b>${nf(n)}</b></button>`).join("")}</div>
    <div class="chips seg" role="group" aria-label="${esc(t("new.filter.status"))}">${["","added","changed","removed"].map(k=>`<button type="button" class="chip${EX.wnStatus===k?" on":""}" data-wns="${k}">${esc(k?t("new."+k):t("new.all"))}</button>`).join("")}</div>
    <div class="table-wrap" tabindex="0" style="margin-top:14px"><table class="tbl wn"><thead><tr><th>${esc(t("th.date"))}</th><th>${esc(t("th.status"))}</th><th>${esc(t("th.type"))}</th><th>${esc(t("th.record"))}</th><th>${esc(t("new.th.log"))}</th></tr></thead><tbody>${rows.slice(0,EX.wnLimit).map(r=>`<tr><td class="id">${esc(r.date||"–")}${r.date_kind?`<br><span class="note">${esc(tOr("new.dk."+r.date_kind,r.date_kind))}</span>`:""}</td><td><span class="tlb wn-${esc(r.status)}">${esc(t("new."+r.status))}</span></td><td>${esc(tOr("stype."+r.type,typeLabel(r.type)))}</td><td>${lab(r)}<br><span class="id">${esc(r.id)}</span></td><td>${r.changelog?`<span class="id">${esc(r.changelog.date)}</span> ${esc(r.changelog.title)}`:"–"}</td></tr>`).join("")||`<tr><td colspan="5">${esc(t("new.nochanges"))}</td></tr>`}</tbody></table></div>
    ${rows.length>EX.wnLimit?`<p><button type="button" class="export" data-wnmore>${esc(t("common.more",{n:nf(rows.length-EX.wnLimit)}))}</button></p>`:""}`;
  body.querySelectorAll("[data-wnt]").forEach(b=>b.onclick=()=>{EX.wnType=b.dataset.wnt;EX.wnLimit=120;renderWhatsNew();afterRender()});
  body.querySelectorAll("[data-wns]").forEach(b=>b.onclick=()=>{EX.wnStatus=b.dataset.wns;EX.wnLimit=120;renderWhatsNew();afterRender()});
  body.querySelector("[data-wnmore]")?.addEventListener("click",()=>{EX.wnLimit+=200;renderWhatsNew();afterRender()});
  const newest=W.items.reduce((m,r)=>{const d=r.changelog?.date||r.date||"";return d>m?d:m},"");
  try{if(newest)localStorage.setItem("llmi-wn-seen",newest)}catch(_){}
}
const link=(id,text)=>`<a href="#" data-id="${esc(id)}">${esc(text)}</a>`;
const meter=(label,n,total,cls="",f="")=>`<div class="meter ${cls}"${f?` data-filter="${f}"`:""}><span>${esc(label)}</span><em>${n}/${total}</em><i><b style="width:${total?(100*n/total).toFixed(1):0}%"></b></i></div>`;
function renderDashboard(){
  const rows=techStats(),N=rows.length;
  const full=rows.filter(r=>r.tests&&r.detections&&r.controls).length;
  $("#dashCoverage").innerHTML=meter(t("cov.test"),rows.filter(r=>r.tests).length,N)+meter(t("cov.det"),rows.filter(r=>r.detections).length,N)+meter(t("cov.ctl"),rows.filter(r=>r.controls).length,N,"","cov:noctl")+meter(t("cov.full"),full,N,"hero")+meter(t("cov.tool"),rows.filter(r=>r.tools).length,N)+(cs=>cs?meter(t("cov.rules"),cs.detections_with_rule_file,cs.detections_total,"","cov:spec")+meter(t("cov.bench"),cs.with_benchmark,N,"","cov:nobench"):"")(state.cov?.summary||state.sum?.coverage)+`<p class="note" style="margin-top:12px"><a href="#tab=coverage&view=cases">${esc(t("cov.cases.link"))}</a></p>`;
  /* priority gaps: the graph's rule (site/graph.js grGaps): a technique a campaign or incident uses or demonstrates,
     with no detection at maturity N2 or above */
  const byId=new Map(state.graph.nodes.map(n=>[n.id,n])),lvl=m=>{const x=String(m||"").match(/\d+/);return x?+x[0]:-1};
  const gaps=rows.map(r=>{const id=r.n.id,ev=new Set(),best={v:-1};
    state.graph.edges.forEach(e=>{const o=e.source===id?e.target:e.target===id?e.source:null;if(!o)return;const on=byId.get(o);if(!on)return;
      if(["uses","demonstrates"].includes(e.relationship)&&["campaign","incident"].includes(on.type))ev.add(o);
      if(e.relationship==="detects"&&on.type==="detection")best.v=Math.max(best.v,lvl(on.data.maturity_level))});
    return{...r,evidence:ev.size,best:best.v}}).filter(r=>r.evidence&&r.best<2).sort((a,b)=>b.evidence-a.evidence||a.n.label.localeCompare(b.n.label));
  const noCtl=rows.filter(r=>!r.controls).sort((a,b)=>b.evidence-a.evidence);
  const gapRow=(r,txt)=>`<div class="gap-item" data-id="${esc(r.n.id)}"><span class="id">${esc(r.n.id.slice(-4))}</span><span><b>${esc(r.n.label)}</b><span class="tags note">${esc(txt)}</span></span></div>`;
  const why=r=>[r.best<0?t("gaps.nodet"):t("gaps.best",{m:"N"+r.best}),r.tests?"":t("gaps.notest")].filter(Boolean).join(", ");
  $("#dashGaps").innerHTML=gaps.length?`<div class="gaplist">`+gaps.slice(0,6).map(r=>gapRow(r,`${t("gaps.linked",{n:r.evidence})} · ${why(r)}`)).join("")+`</div>`:
    `<p class="empty" style="padding-top:0">${esc(t("gaps.none"))}</p>`+(noCtl.length?`<p class="note" style="margin-top:14px">${esc(t("gaps.next"))}</p><div class="gaplist">`+noCtl.slice(0,5).map(r=>gapRow(r,`${t("gaps.linked",{n:r.evidence})} · ${t("gaps.noctl")}`)).join("")+`</div>`:"");
  const rated=state.graph.nodes.filter(n=>n.data.confidence),tot=rated.length,by={};rated.forEach(n=>by[n.data.confidence]=(by[n.data.confidence]||0)+1);
  const ramp=["var(--seq-4)","var(--seq-3)","var(--seq-2)","var(--seq-1)","var(--seq-0)"];
  $("#dashConf").innerHTML=`<div class="stack" role="img" aria-label="${esc(t("dash.conf.aria"))}">${CONF_ORDER.map((c,i)=>by[c]?`<i data-filter="confidence:${c}" title="${esc(confLabel(c))}: ${by[c]}" style="width:${(100*by[c]/tot).toFixed(1)}%;background:${ramp[i]}"></i>`:"").join("")}</div><div class="leg">${CONF_ORDER.map(c=>`<span data-filter="confidence:${c}">${conf(c)}</span><b>${by[c]||0}</b>`).join("")}</div><p class="note" style="margin-top:12px">${esc(t("dash.conf.note",{n:nf(tot)}))}</p>`;
  const L=state.landscape,pick=["METRIC-WEF-AI-DRIVER","METRIC-GTIG-6H-HARVEST","METRIC-GTIG-DISTILL","METRIC-IBM-SUPPLYCHAIN"].map(id=>(L.key_metrics||[]).find(m=>m.id===id)).filter(Boolean);
  const heads=pick.length?pick:(L.key_metrics||[]).slice(0,4);
  $("#dashHeadlines").innerHTML=heads.map(m=>`<div class="head"><b>${fmt(m.value)}${/percent/.test(m.unit)?"%":""}</b><span>${esc(m.name)}</span><small>${esc(m.unit.replace(/^percent.*/,"percent"))} · ${esc(m.source.publisher)}${m.metric_kind?" · "+esc(t("land.kind."+m.metric_kind)):""}${m.ai_specific===false?" · "+esc(t("land.context.tag")):""}</small></div>`).join("");
  const ecoById=new Map(state.eco.map(e=>[e.id,e])),label=id=>state.graph.nodes.find(n=>n.id===id)?.label||ecoById.get(id)?.name||id;
  const ds=Object.entries(state.diff?.datasets||{}),ecoAdded=(ds.find(([k])=>k==="ecosystem.json")?.[1].added||[]).length;
  const added=ds.filter(([k])=>!/relationships|sources|ecosystem/.test(k)).flatMap(([k,v])=>v.added.map(id=>[DATASET_TYPE[k.replace(".json","")]||k.replace(".json",""),id]));
  $("#dashChanges").innerHTML=state.diff?`<div class="chg">${added.slice(0,8).map(([k,id])=>`<span class="k">${esc(typeLabel(k))}</span><span>${link(id,label(id))}</span>`).join("")}${ecoAdded?`<span class="k">${esc(t("tab.ecosystem"))}</span><span>${esc(t("changes.eco",{n:nf(ecoAdded)}))}</span>`:""}</div><p class="chg-more">${added.length>8?esc(t("changes.more",{n:nf(added.length-8)}))+" · ":""}${esc(t("changes.summary",{added:nf(state.diff.summary.added),removed:nf(state.diff.summary.removed),changed:nf(state.diff.summary.changed),date:String(state.diff.baseline||"").slice(0,10)}))}</p>`:`<p class="empty">${esc(t("diff.none"))}</p>`;
  const tl=state.graph.nodes.filter(n=>["campaign","incident","vulnerability"].includes(n.type)).map(n=>({n,date:nodeDate(n)})).filter(x=>x.date).sort((a,b)=>b.date.localeCompare(a.date)).slice(0,7);
  $("#dashTimeline").innerHTML=`<div class="mini">${tl.map(({n,date})=>`<span class="d">${esc(date.slice(0,10))}</span><span>${link(n.id,n.label)}<br><span class="note">${esc(typeLabel(n.type))} · ${esc(n.data.confidence?confLabel(n.data.confidence):(n.data.severity||""))}</span></span>`).join("")}</div>`;
  const mt={};rows.forEach(r=>mt[r.n.data.maturity]=(mt[r.n.data.maturity]||0)+1);
  $("#dashMaturity").innerHTML=`<div class="bars sm">${MATURITY_ORDER.map(k=>`<div class="bar" data-filter="maturity:${k}"><span>${esc(matLabel(k))}</span><i style="width:${(100*(mt[k]||0)/Math.max(1,...Object.values(mt))).toFixed(1)}%"></i><b>${mt[k]||0}</b></div>`).join("")}</div><p class="note" style="margin-top:8px">${esc(t("dash.maturity.note"))}</p>`;
  const src=state.graph.nodes.filter(n=>n.type==="source"),gs=["A","B","C","D","E","F"].map(g=>[g,src.filter(n=>n.data.reliability===g).length]).filter(x=>x[1]),mx=Math.max(1,...gs.map(x=>x[1]));
  $("#dashGrades").innerHTML=`<div class="bars sm">${gs.map(([g,n])=>`<div class="bar" data-filter="rel:${g}"><span>${esc(t("mx.relchip",{g}))}</span><i style="width:${(100*n/mx).toFixed(1)}%"></i><b>${n}</b></div>`).join("")}</div>`;
  const es=state.eco.length?{total:state.eco.length,start_here:state.eco.filter(e=>e.priority==="start-here").length,by_class:state.eco.reduce((m,e)=>(m[e.evidence_class]=(m[e.evidence_class]||0)+1,m),{})}:(state.sum?.eco||{total:0,start_here:0,by_class:{}});
  const cl=es.by_class;const cm=Math.max(1,...Object.values(cl));
  $("#dashEco").innerHTML=es.total?`<div class="bars sm">${Object.entries(cl).sort((a,b)=>b[1]-a[1]).map(([k,n])=>`<div class="bar" data-filter="eco:${esc(k)}"><span>${esc(tOr("ecoclass."+k,k))}</span><i style="width:${(100*n/cm).toFixed(1)}%"></i><b>${n}</b></div>`).join("")}</div><p class="note" style="margin-top:8px">${esc(t("dash.eco.note",{n:nf(es.total),s:nf(es.start_here)}))}</p>`:`<p class="empty">${esc(t("dash.eco.none"))}</p>`;
}
/* ---------- chart filters: every bar, meter and segment on the dashboard narrows the Explorer */
const MAT_SHOW={"observed-in-the-wild":"observed","no-linked-evidence":"noev"};
function applyFilter(spec){
  const i=spec.indexOf(":"),kind=spec.slice(0,i),val=spec.slice(i+1);
  if(kind==="confidence"){state.confidence=state.confidence===val?"":val;$("#confidenceFilter").value=state.confidence;renderAll();return}
  if(kind==="grade"){state.grade=state.grade===val?"":val;renderAll();showTab("sources",true);return}
  if(kind==="rel"){state.rel=state.rel===val?"":val;renderAll();showTab("sources",true);return}
  if(kind==="eco"){state.ecoClass=val;$("#ecoClass").value=val;renderEcosystem();afterRender();showTab("ecosystem",true);return}
  if(kind==="maturity"||kind==="cov"){const show=kind==="cov"?val:(MAT_SHOW[val]||"");COV.show=show;COV.view="matrix";const sel=$("#covShow");if(sel)sel.value=show;$("#covView").value="matrix";
    patchHash({show:show||null,view:null});renderCoverage();showTab("coverage",true)}
}
function renderChips(){
  const chips=[["type",state.type,typeLabel],["confidence",state.confidence,confLabel],["evidence",state.evidence,evLabel],["region",state.region,x=>tOr("region."+x,x)],["grade",state.grade,g=>grade(g)],["rel",state.rel,g=>t("mx.relchip",{g})]].filter(c=>c[1]);
  $("#filterChips").innerHTML=chips.map(([k,v,lab])=>`<button type="button" class="chip on" data-unset="${k}" title="${esc(t("filter.clear"))}">${esc(t("filter.active",{f:lab(v)}))}<span aria-hidden="true">×</span></button>`).join("");
  $("#filterChips").hidden=!chips.length;
  document.querySelectorAll("[data-filter]").forEach(el=>{const [k,v]=el.dataset.filter.split(":");el.classList.toggle("sel",(k==="confidence"&&state.confidence===v)||(k==="grade"&&state.grade===v)||(k==="rel"&&state.rel===v))});
}
function ecoRows(){
  const q=norm(state.search),rank=e=>e.priority==="start-here"?0:1;
  return state.eco.filter(e=>(!state.ecoClass||e.evidence_class===state.ecoClass)&&(!state.ecoSection||e.section===state.ecoSection)&&(!q||norm(e.name+" "+e.owner+" "+e.summary).includes(q)))
    .sort((a,b)=>rank(a)-rank(b)||(b.verification?.last_commit||"").localeCompare(a.verification?.last_commit||"")||a.id.localeCompare(b.id));
}
/* activity from the shallow-clone check in data/ecosystem.json: days between the last commit and the newest check */
const ecoRef=()=>state.eco.reduce((m,e)=>(e.verification?.checked||"")>m?e.verification.checked:m,"");
function ecoAct(e,ref){
  const v=e.verification||{};if(!v.last_commit||!ref)return"unknown";
  const d=(Date.parse(ref)-Date.parse(v.last_commit))/864e5;return v.reachable===false?"stale":d<=90?"active":d<=365?"quiet":"stale";
}
function renderEcosystem(){
  const rows=ecoRows(),all=state.eco,ref=ecoRef();
  const count=f=>all.filter(f).length,secs=[...new Set(all.map(e=>e.section))].sort((a,b)=>count(e=>e.section===b)-count(e=>e.section===a));
  const sum=$("#ecoSummary");
  if(sum)sum.innerHTML=`<div class="strip">${stat(nf(all.length),t("eco.s.total"))}${stat(nf(count(e=>e.priority==="start-here")),t("eco.starthere"))}${stat(nf(count(e=>e.verification?.reachable)),t("eco.s.reach"))}${stat(nf(count(e=>ecoAct(e,ref)==="active")),t("eco.s.active"))}${stat(nf(new Set(all.map(e=>e.verification?.license).filter(Boolean)).size),t("eco.s.lic"))}${stat(nf(count(e=>(e.techniques||[]).length)),t("eco.s.tech"))}</div>
    <div class="rcards ecosec">${secs.map(k=>`<button type="button" class="rcard${state.ecoSection===k?" on":""}" data-ecosec="${esc(k)}" aria-pressed="${state.ecoSection===k}"><span class="eyebrow">${esc(t("eco.s.n",{n:nf(count(e=>e.section===k))}))}</span><b>${esc(tOr("ecosec."+k,k))}</b></button>`).join("")}</div>
    <p class="note">${esc(t("eco.s.note",{day:ref||"–"}))}</p>`;
  sum?.querySelectorAll("[data-ecosec]").forEach(b=>b.onclick=()=>{const k=b.dataset.ecosec;state.ecoSection=state.ecoSection===k?"":k;const sel=$("#ecoSection");if(sel)sel.value=state.ecoSection;renderEcosystem();afterRender()});
  const act=e=>{const v=e.verification||{},k=ecoAct(e,ref);return`<span class="act ${k}">${esc(t("eco.act."+k))}</span><br><span class="id">${esc(v.last_commit||"–")}${v.license?" · "+esc(v.license):""}</span>`};
  $("#ecoCount").textContent=t("eco.count",{n:nf(rows.length),total:nf(all.length)});
  $("#ecoTable").innerHTML=`<thead><tr><th>${esc(t("th.project"))}</th><th>${esc(t("th.class"))}</th><th>${esc(t("th.techniques"))}</th><th>${esc(t("th.activity"))}</th><th>${esc(t("th.scope"))}</th></tr></thead><tbody>`+(rows.map(e=>`<tr><td><a class="out" href="${esc(e.url)}" rel="noopener"><b>${esc(e.owner)}/${esc(e.name)}</b></a>${e.priority==="start-here"?`<span class="eco-flag">${esc(t("eco.starthere"))}</span>`:""}${e.status==="archived-reported"?`<span class="eco-flag mute">${esc(t("eco.archived"))}</span>`:""}<br><span class="id">${esc(e.id)} · ${esc(grade(e.source_grade))} · ${esc(tOr("ecosec."+e.section,e.section))}</span></td><td><span class="id">${esc(tOr("ecoclass."+e.evidence_class,e.evidence_class))}</span></td><td>${(e.techniques||[]).map(x=>link(x,x.slice(-4))).join(" ")||`<span class="id">${esc(t("common.none"))}</span>`}</td><td>${act(e)}</td><td>${esc(e.summary)}</td></tr>`).join("")||`<tr><td colspan="5">${esc(t("eco.nomatch"))}</td></tr>`)+"</tbody>";
}
function renderLanguages(){
  $("#langPicker").innerHTML=LANGS.map(l=>`<button type="button" class="lang-btn${l.code===I18N.lang?" on":""}" data-lang="${l.code}" lang="${l.htmlLang}" aria-pressed="${l.code===I18N.lang}">${esc(l.name)}</button>`).join("");
  $("#langPicker").querySelectorAll("button").forEach(b=>b.onclick=()=>{switchLang(b.dataset.lang);$("#lang").value=b.dataset.lang});
  const tr=state.translations,base=tr?.base||"";
  const cell=p=>p?`<a class="out" href="${esc(base+p)}" rel="noopener">${esc(p.split("/").pop())}</a>`:`<span class="id">${esc(t("lang.na"))}</span>`;
  const rows=LANGS.map(l=>{const m=(tr?.languages||[]).find(x=>x.code===l.code)||{};
    return`<tr><td lang="${l.htmlLang}"><b>${esc(l.name)}</b></td><td>${l.code==="en"?esc(t("lang.original")):esc(t("lang.yes"))}</td><td>${cell(m.readme)}</td><td>${cell(m.regional)}</td><td>${esc(m.review==="original"?t("lang.original"):t("lang.status.machine"))}</td></tr>`}).join("");
  $("#langTable").innerHTML=`<thead><tr><th>${esc(t("th.language"))}</th><th>${esc(t("th.interface"))}</th><th>${esc(t("th.readme"))}</th><th>${esc(t("th.regional"))}</th><th>${esc(t("th.review"))}</th></tr></thead><tbody>${rows}</tbody>`;
}
/* ---------- drawer */
let lastFocus=null;
function focusables(root){return[...root.querySelectorAll('a[href],button:not([disabled]),summary,[tabindex]:not([tabindex="-1"])')].filter(x=>x.offsetParent!==null)}
function trapFocus(e){
  const f=focusables($("#drawer"));if(!f.length)return;
  const first=f[0],last=f[f.length-1];
  if(e.shiftKey&&document.activeElement===first){e.preventDefault();last.focus()}
  else if(!e.shiftKey&&document.activeElement===last){e.preventDefault();first.focus()}
}
function closeDrawer(){
  const d=$("#drawer");if(!d.classList.contains("open"))return;
  d.classList.remove("open");d.setAttribute("aria-hidden","true");
  patchHash({node:null});
  if(lastFocus&&document.contains(lastFocus))lastFocus.focus();
}
const SKIP=new Set(["id","type","name","summary","evidence_status","ai_role_basis","reliability","credibility","attribution_confidence","maturity_level","source_ids","sources","external_mappings","label","hypothesis","verification"]);
function openNode(id,push=true){
  const n=state.graph.nodes.find(x=>x.id===id);if(!n)return;
  if(!state.graph.complete){need(["gdetail"]).then(()=>openNode(id,push));return}
  if(n.type==="technique"&&!have(["eco"])){need(["eco"]).then(()=>openNode(id,push));return}
  if(n.type==="tool"&&!have(["dosidx"])){need(["dosidx"]).then(()=>openNode(id,push));return}
  if(push)patchHash({node:id});
  if(!$("#drawer").classList.contains("open"))lastFocus=document.activeElement;
  const nodes=new Map(state.graph.nodes.map(x=>[x.id,x])),groups={};
  state.graph.edges.filter(e=>e.source===id||e.target===id).forEach(e=>{
    const out=e.source===id,other=out?e.target:e.source,rel=tOr("rel."+e.relationship,e.relationship),key=out?rel:t("rel.incoming",{rel});
    (groups[key]=groups[key]||[]).push({other,label:nodes.get(other)?.label||other,confidence:e.confidence});
  });
  const rel=Object.entries(groups).map(([k,v])=>`<div class="grp"><h4>${esc(k)} · ${v.length}</h4><ul>${v.map(x=>`<li><a href="#" data-id="${esc(x.other)}">${esc(x.label)}</a> ${conf(x.confidence)}</li>`).join("")}</ul></div>`).join("");
  const factVal=(k,v)=>k==="maturity"?matLabel(v):k==="confidence"?confLabel(v):Array.isArray(v)?v.join(", "):v;
  const facts=Object.entries(n.data).filter(([k,v])=>!SKIP.has(k)&&v!==null&&v!==""&&(typeof v!=="object"||(Array.isArray(v)&&v.every(x=>typeof x!=="object")))).map(([k,v])=>`<dt>${esc(tOr("fact."+k,k.replace(/_/g," ")))}</dt><dd>${esc(factVal(k,v))}</dd>`).join("");
  const srcIds=(n.data.source_ids||[]).map(s=>nodes.get(s)).filter(Boolean),srcObj=Array.isArray(n.data.sources)?n.data.sources.filter(s=>s&&s.url):[];
  const sources=[...srcIds.map(s=>`<li><a class="out" href="${esc(s.data.url)}" rel="noopener">${esc(s.label)}</a> <span class="id">${esc(grade(s.data.grade))}${s.data.reliability?` · Admiralty ${esc(s.data.reliability+(s.data.credibility||""))}`:""} · ${esc(s.data.publisher||"")}</span></li>`),...srcObj.map(s=>`<li><a class="out" href="${esc(s.url)}" rel="noopener">${esc(s.title||s.url)}</a> <span class="id">${esc(grade(s.grade||""))} · ${esc(s.publisher||"")}</span></li>`)].join("");
  const mapped=(n.data.external_mappings||[]).map(m=>`<li><a class="out" href="${esc(m.url)}" rel="noopener">${esc(m.framework)} ${esc(m.id)}</a> <span class="id">${esc(m.relation)} · ${esc(m.name)}</span></li>`).join("");
  const tools=n.type==="technique"?state.eco.filter(e=>(e.techniques||[]).includes(id)):[];
  $("#drawerBody").innerHTML=`<div class="eyebrow">${esc(typeLabel(n.type))}</div><h2 id="drawerTitle">${esc(n.label)}</h2><p class="id">${esc(n.id)}</p>${["actor","campaign","incident","tool","vulnerability","detection"].includes(n.type)?`<p><a class="export" href="#tab=entity&entity=${encodeURIComponent(n.id)}" data-nav data-close>${esc(t("ent.open"))} →</a></p>`:""}${n.type==="tool"&&dosLinkFor(id)?`<p><a class="export primary" href="${esc(dosLinkFor(id))}" data-nav>${esc(t("dos.open"))} →</a></p>`:""}${conf(n.data.confidence)}${tradecraft(n.data,true)}${n.data.summary?`<p style="margin-top:12px">${esc(n.data.summary)}</p>`:""}${n.data.hypothesis?`<p style="margin-top:12px">${esc(n.data.hypothesis)}</p>`:""}${facts?`<dl class="facts">${facts}</dl>`:""}${rel?`<h3>${esc(t("drawer.relationships"))}</h3>${rel}`:""}${mapped?`<h3>${esc(t("drawer.mappings"))}</h3><ul>${mapped}</ul>`:""}${tools.length?`<h3>${esc(t("drawer.tools"))}</h3><ul>${tools.map(e=>`<li><a class="out" href="${esc(e.url)}" rel="noopener">${esc(e.owner)}/${esc(e.name)}</a> <span class="id">${esc(tOr("ecoclass."+e.evidence_class,e.evidence_class))}</span></li>`).join("")}</ul>`:""}${sources?`<h3>${esc(t("drawer.evidence"))}</h3><ul>${sources}</ul>`:""}<details><summary>${esc(t("drawer.raw"))}</summary><pre>${esc(JSON.stringify(n.data,null,2))}</pre></details>`;
  const d=$("#drawer");d.classList.add("open");d.setAttribute("aria-hidden","false");
  $("#closeDrawer").focus();
}
/* the global filters live in the URL, so a filtered view can be shared and survives a reload */
const FILTER_HASH={type:"type",confidence:"conf",evidence:"ev",region:"region",rel:"rel",grade:"grade"};
const FILTER_SEL={type:"#typeFilter",confidence:"#confidenceFilter",evidence:"#evidenceFilter",region:"#regionFilter"};
function filtersFromHash(p){
  let ch=false;
  for(const [k,h] of Object.entries(FILTER_HASH)){const v=p.get(h)||"";if(v!==(state[k]||"")){state[k]=v;ch=true;const sel=FILTER_SEL[k]&&$(FILTER_SEL[k]);if(sel)sel.value=v}}
  return ch;
}
function renderAll(){
  if(!state.graph)return;
  patchHash(Object.fromEntries(Object.entries(FILTER_HASH).map(([k,h])=>[h,state[k]||null])));
  Object.keys(VIEW_RENDER).forEach(v=>dirty.add(v));
  renderMetrics();renderView(curPage);afterRender();
}
load().catch(e=>{document.body.insertAdjacentHTML("afterbegin",`<p role="alert" style="padding:12px 28px;background:var(--signal);color:var(--signal-ink);margin:0">${esc(t("err.load",{msg:e.message}))}</p>`)});
