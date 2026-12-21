/* Entity pages, comparison and the local watchlist. Loaded on first use (LAZY.js_p1 in app.js).
   #tab=entity&entity=<ID>   one page per actor, campaign, incident, tool, vulnerability or detection
   #tab=compare&ids=<A>,<B>  two or three records side by side
   The watchlist lives in this browser only (localStorage), and the page works without it. */
const ENT_TYPES=["actor","campaign","incident","tool","vulnerability","detection"];
const ENT_SKIP=new Set(["id","type","name","summary","evidence_status","ai_role_basis","reliability","credibility","source_ids","sources","external_mappings","label","hypothesis","verification","confidence","ai_role_evidence"]);
const clip=(x,n)=>{x=String(x||"");if(x.length<=n)return esc(x);const cut=x.slice(0,n).replace(/\s+\S*$/,"");return`${esc(cut)}… <details class="ent-more"><summary>${esc(t("ent.more"))}</summary>${esc(x.slice(cut.length))}</details>`};
const entHref=id=>`#tab=entity&entity=${encodeURIComponent(id)}`;
const entStatic=id=>`static/${I18N.lang==="pt"?"":"en/"}e/${id.replace(/[^A-Za-z0-9._-]/g,"_")}.html`;

/* ---------- watchlist: per-browser, never required */
const WL_KEY="llmi.watchlist";
function wlGet(){try{const v=JSON.parse(localStorage.getItem(WL_KEY)||"[]");return Array.isArray(v)?v.filter(x=>typeof x==="string"):[]}catch(_){return[]}}
function wlSet(ids){try{localStorage.setItem(WL_KEY,JSON.stringify([...new Set(ids)].slice(0,200)));return true}catch(_){return false}}
function wlToggle(id){const w=wlGet();const ok=wlSet(w.includes(id)?w.filter(x=>x!==id):[...w,id]);if(!ok)alert(t("wl.nostore"));}

function entModel(id){
  const nodes=new Map(state.graph.nodes.map(x=>[x.id,x])),n=nodes.get(id);if(!n)return null;
  const d=n.data,rels=[],srcIds=[...(d.source_ids||[])];
  state.graph.edges.forEach(e=>{
    if(e.source!==id&&e.target!==id)return;
    const out=e.source===id,o=nodes.get(out?e.target:e.source);if(!o)return;
    if(o.type==="source"){srcIds.push(o.id);return}
    srcIds.push(...(e.evidence_sources||[]));
    rels.push({rel:e.relationship,out,id:o.id,label:o.label,type:o.type,confidence:e.confidence||"",date:nodeDate(o)});
  });
  const seen=new Set(),sources=[];
  srcIds.forEach(s=>{const x=nodes.get(s);if(x&&!seen.has(s)){seen.add(s);sources.push(x)}});
  const adm=s=>`${s.data.reliability||""}${s.data.credibility||""}`;
  sources.sort((a,b)=>(adm(a)||"Z9").localeCompare(adm(b)||"Z9"));
  return{n,rels,sources,adm,timeline:rels.filter(r=>r.date).sort((a,b)=>b.date.localeCompare(a.date))};
}
const entLink=r=>ENT_TYPES.includes(r.type)?`<a href="${entHref(r.id)}" data-nav>${esc(r.label)}</a>`:`<a href="#" data-id="${esc(r.id)}">${esc(r.label)}</a>`;
function entFacts(d){
  const v=(k,x)=>k==="confidence"||k==="attribution_confidence"?confLabel(x):Array.isArray(x)?x.join(", "):x;
  return Object.entries(d).filter(([k,x])=>!ENT_SKIP.has(k)&&x!==null&&x!==""&&(typeof x!=="object"||(Array.isArray(x)&&x.length&&x.every(y=>typeof y!=="object"))))
    .map(([k,x])=>`<dt>${esc(tOr("fact."+k,k.replace(/_/g," ")))}</dt><dd>${esc(v(k,x))}</dd>`).join("");
}
function renderEntity(id){
  const box=$("#entityBody");if(!box)return;
  const m=id&&entModel(id);
  if(!m){box.innerHTML=`<p class="empty">${esc(t("ent.none",{id:id||""}))}</p>`;return}
  const {n,rels,sources,adm,timeline}=m,d=n.data,also=(state.xref||{})[id]||[];
  document.title=`${n.label} · LLMInjection`;
  const groups={};rels.forEach(r=>{const k=r.out?tOr("rel."+r.rel,r.rel):t("rel.incoming",{rel:tOr("rel."+r.rel,r.rel)});(groups[k]=groups[k]||[]).push(r)});
  const watched=wlGet().includes(id);
  const alsoHref=a=>a.k==="dossier"&&typeof dosHref==="function"&&a.slug?dosHref(a.slug):a.r?`#tab=reports&report=${encodeURIComponent(a.r)}`:a.h;
  box.innerHTML=`<p class="ent-back"><button type="button" class="export" data-ent-back>← ${esc(t("ent.back"))}</button></p>
  <header class="ent-head"><div class="eyebrow">${esc(typeLabel(n.type))}</div><h2>${esc(n.label)}</h2>
    <p class="id">${esc(n.id)}${nodeDate(n)?` · ${esc(nodeDate(n))}`:""}</p>
    <div class="ent-badges">${conf(d.confidence)}${tradecraft(d,true)}</div>
    ${d.summary||d.hypothesis?`<div class="ent-sum">${clip(d.summary||d.hypothesis,420)}</div>`:""}
    <p class="links ent-acts"><button type="button" class="export${watched?" primary":""}" data-wl="${esc(id)}" aria-pressed="${watched}">${esc(t(watched?"wl.remove":"wl.add"))}</button>
      <a class="export" href="#tab=compare&ids=${encodeURIComponent(id)}" data-nav>${esc(t("cmp.start"))}</a>
      <a class="export" href="#tab=graph&focus=${encodeURIComponent(id)}" data-nav>${esc(t("ent.graph"))}</a>
      <a class="out" href="${esc(entStatic(id))}">${esc(t("ent.static"))}</a></p></header>
  <div class="ent-grid">
    <section class="dp"><h3>${esc(t("ent.timeline"))}</h3><p class="note">${esc(t("ent.timeline.sub"))}</p>
      ${timeline.length?`<ol class="ent-tl">${timeline.map(r=>`<li><time datetime="${esc(r.date)}">${esc(r.date)}</time><span>${entLink(r)} <span class="id">${esc(typeLabel(r.type))} · ${esc(tOr("rel."+r.rel,r.rel))}</span></span></li>`).join("")}</ol>`:`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
    <section class="dp"><h3>${esc(t("ent.facts"))}</h3>${entFacts(d)?`<dl class="facts">${entFacts(d)}</dl>`:`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
    <section class="dp"><h3>${esc(t("drawer.relationships"))}</h3>${Object.keys(groups).length?Object.entries(groups).map(([k,v])=>`<div class="grp"><h4>${esc(k)} · ${v.length}</h4><ul>${v.map(r=>`<li>${entLink(r)} ${conf(r.confidence)}</li>`).join("")}</ul></div>`).join(""):`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
    <section class="dp"><h3>${esc(t("drawer.evidence"))}</h3><p class="note">${esc(t("ent.adm"))}</p>
      ${sources.length?`<ul class="ent-src">${sources.map(s=>`<li>${s.data.url?`<a class="out" href="${esc(s.data.url)}" rel="noopener">${esc(s.label)}</a>`:esc(s.label)} <span class="id">${esc(s.data.publisher||"")}${adm(s)?` · Admiralty ${esc(adm(s))}`:""}</span></li>`).join("")}</ul>`:`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
    <section class="dp"><h3>${esc(t("ent.also"))}</h3>${also.length?`<ul>${also.map(a=>`<li><a href="${esc(alsoHref(a))}"${a.h&&a.h.endsWith(".html")&&a.k!=="dossier"?"":" data-nav"}>${esc(a.t)}</a> <span class="id">${esc(t("ent.k."+a.k))}</span></li>`).join("")}</ul>`:`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
  </div>`;
  if(curPage==="entity")$("#entity").scrollIntoView({block:"start"});
}

/* ---------- comparison: two or three records side by side */
function renderCompare(){
  const box=$("#compareBody");if(!box)return;
  const ids=(new URLSearchParams(location.hash.slice(1)).get("ids")||"").split(",").filter(Boolean).slice(0,3);
  const ms=ids.map(entModel).filter(Boolean);
  const opts=state.graph.nodes.filter(n=>ENT_TYPES.includes(n.type)&&!ids.includes(n.id)).sort((a,b)=>a.label.localeCompare(b.label,I18N.locale));
  const pick=ms.length<3?`<label class="cmp-add">${esc(t("cmp.add"))} <select id="cmpAdd"><option value="">—</option>${ENT_TYPES.map(ty=>`<optgroup label="${esc(typeLabel(ty))}">${opts.filter(n=>n.type===ty).map(n=>`<option value="${esc(n.id)}">${esc(n.label)}</option>`).join("")}</optgroup>`).join("")}</select></label>`:"";
  const wl=wlGet().filter(id=>!ids.includes(id)&&state.graph.nodes.some(n=>n.id===id));
  const wlHtml=wl.length?`<p class="links">${esc(t("wl.title"))}: ${wl.map(id=>`<a href="#tab=compare&ids=${encodeURIComponent([...ids,id].slice(-3).join(","))}" data-nav>${esc(nodeById(id)?.label||id)}</a>`).join("")}</p>`:"";
  if(!ms.length){box.innerHTML=`<p class="empty">${esc(t("cmp.none"))}</p>${pick}${wlHtml}`;bindCmp(ids);return}
  const row=(k,f)=>`<tr><th scope="row">${esc(k)}</th>${ms.map(m=>`<td>${f(m)}</td>`).join("")}</tr>`;
  const shared=(()=>{if(ms.length<2)return new Set();const sets=ms.map(m=>new Set(m.rels.map(r=>r.id)));return new Set([...sets[0]].filter(x=>sets.every(s=>s.has(x))))})();
  box.innerHTML=`<div class="table-wrap"><table class="cmp"><thead><tr><th></th>${ms.map(m=>`<th scope="col"><a href="${entHref(m.n.id)}" data-nav>${esc(m.n.label)}</a><br><span class="id">${esc(typeLabel(m.n.type))} · ${esc(m.n.id)}</span> <button type="button" class="chip" data-cmp-rm="${esc(m.n.id)}" aria-label="${esc(t("cmp.remove"))}">×</button></th>`).join("")}</tr></thead><tbody>
    ${row(t("th.conf"),m=>conf(m.n.data.confidence)||"—")}
    ${row(t("evid.label"),m=>esc(m.n.data.evidence_status?evLabel(m.n.data.evidence_status):"—"))}
    ${row(t("ent.date"),m=>esc(nodeDate(m.n)||"—"))}
    ${row(t("ent.summary"),m=>clip(m.n.data.summary||m.n.data.hypothesis||"",260))}
    ${row(t("drawer.relationships"),m=>String(m.rels.length))}
    ${row(t("drawer.evidence"),m=>m.sources.map(s=>`${esc(s.data.publisher||s.label)}${m.adm(s)?` <span class="id">${esc(m.adm(s))}</span>`:""}`).join("<br>")||"—")}
    ${row(t("cmp.shared"),m=>m.rels.filter(r=>shared.has(r.id)).map(entLink).join("<br>")||"—")}
  </tbody></table></div>${pick}${wlHtml}`;
  bindCmp(ids);
}
function bindCmp(ids){
  const s=$("#cmpAdd");if(s)s.onchange=()=>{if(s.value)location.hash=`#tab=compare&ids=${encodeURIComponent([...ids,s.value].join(","))}`};
}
document.addEventListener("click",e=>{
  const w=e.target.closest("[data-wl]");if(w){wlToggle(w.dataset.wl);renderEntity(w.dataset.wl);return}
  const b=e.target.closest("[data-ent-back]");if(b){history.length>1?history.back():showTab("overview",true);return}
  const r=e.target.closest("[data-cmp-rm]");if(r){const ids=(new URLSearchParams(location.hash.slice(1)).get("ids")||"").split(",").filter(x=>x&&x!==r.dataset.cmpRm);location.hash=`#tab=compare&ids=${encodeURIComponent(ids.join(","))}`}
});
