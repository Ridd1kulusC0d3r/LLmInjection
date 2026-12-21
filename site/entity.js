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

/* ---------- data quality (data/quality.json from the data pipeline) and what stats.json already says */
const qLabel=k=>tOr("q.k."+k,String(k).replace(/[_-]/g," "));
function qValue(k,v){
  if(typeof v==="number")return`<div class="stat"><b>${Number.isInteger(v)?nf(v):nf(v,{maximumFractionDigits:2})}</b><span>${esc(qLabel(k))}</span></div>`;
  return"";
}
function qBlock(k,v){
  if(v==null||typeof v==="number"||typeof v==="boolean")return"";
  if(typeof v==="string")return`<p><b>${esc(qLabel(k))}:</b> ${esc(v)}</p>`;
  if(Array.isArray(v)){
    if(!v.length)return`<h3 class="sect">${esc(qLabel(k))}</h3><p class="empty">${esc(t("ent.empty"))}</p>`;
    if(typeof v[0]!=="object")return`<h3 class="sect">${esc(qLabel(k))} · ${nf(v.length)}</h3><p class="id">${v.slice(0,60).map(x=>esc(x)).join(", ")}${v.length>60?" …":""}</p>`;
    const cols=[...new Set(v.slice(0,50).flatMap(o=>Object.keys(o)))].slice(0,6);
    return`<h3 class="sect">${esc(qLabel(k))} · ${nf(v.length)}</h3><div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr>${cols.map(c=>`<th>${esc(qLabel(c))}</th>`).join("")}</tr></thead><tbody>${v.slice(0,50).map(o=>`<tr>${cols.map(c=>{const x=o[c];const id=typeof x==="string"&&state.graph.nodes.some(n=>n.id===x);return`<td>${id?`<a href="#" data-id="${esc(x)}">${esc(x)}</a>`:esc(Array.isArray(x)?x.join(", "):typeof x==="object"&&x?JSON.stringify(x):x??"")}</td>`}).join("")}</tr>`).join("")}</tbody></table></div>${v.length>50?`<p class="note">${esc(t("q.more",{n:nf(v.length-50)}))}</p>`:""}`;
  }
  const nums=Object.entries(v).filter(([,x])=>typeof x==="number");
  if(nums.length&&nums.length===Object.keys(v).length){const mx=Math.max(1,...nums.map(([,x])=>x));const pct=nums.every(([,x])=>x<=1);
    return`<h3 class="sect">${esc(qLabel(k))}</h3><div class="bars sm">${nums.map(([a,x])=>`<div class="bar"><span>${esc(qLabel(a))}</span><i style="width:${(100*x/(pct?1:mx)).toFixed(1)}%"></i><b>${pct?nf(x,{style:"percent",maximumFractionDigits:0}):nf(x)}</b></div>`).join("")}</div>`}
  return`<div class="dp q-sub"><h3>${esc(qLabel(k))}</h3><div class="strip q-strip">${Object.entries(v).map(([a,x])=>qValue(a,x)).join("")}</div>${Object.entries(v).map(([a,x])=>qBlock(a,x)).join("")}</div>`;
}
function renderQuality(){
  const box=$("#qualityBody");if(!box)return;
  const Q=state.quality,st=state.sum?.stats;
  const fromStats=st?`<div class="dp"><h3>${esc(t("q.stats"))}</h3><p class="note">${esc(t("q.stats.sub",{date:st.as_of||""}))}</p>
    <div class="bars sm">${["actors","campaigns","incidents","relationships"].filter(k=>st.single_publisher?.[k]!=null&&st.counts?.[k]).map(k=>`<div class="bar"><span>${esc(t("q.single",{type:tOr("stat."+k,k)}))}</span><i style="width:${(100*st.single_publisher[k]/st.counts[k]).toFixed(1)}%"></i><b>${nf(st.single_publisher[k]/st.counts[k],{style:"percent",maximumFractionDigits:0})}</b></div>`).join("")}</div>
    ${st.sources?.reliability?`<h3 class="sect">${esc(t("q.rel"))}</h3><div class="bars sm">${Object.entries(st.sources.reliability).map(([g,n])=>`<div class="bar"><span>${esc(g)}</span><i style="width:${(100*n/Math.max(...Object.values(st.sources.reliability))).toFixed(1)}%"></i><b>${nf(n)}</b></div>`).join("")}</div>`:""}
    <p class="links"><a href="#tab=method" data-nav>${esc(t("method.link"))}</a><a href="#tab=releases&rn=RN-2026-12-21-04" data-nav>${esc(t("mx.rn",{id:"RN-2026-12-21-04"}))}</a></p></div>`:"";
  if(!Q||Q.available===false){box.innerHTML=`<p class="caveat">${esc(t("q.none"))}</p>${fromStats}`;return}
  const meta=["as_of","generated_by","generated","version"],top=Object.entries(Q).filter(([k])=>!meta.includes(k));
  box.innerHTML=`${Q.as_of?`<p class="note">${esc(t("stat.asof",{date:Q.as_of}).replace("stats.json","quality.json"))}</p>`:""}
    <div class="strip q-strip">${top.map(([k,v])=>qValue(k,v)).join("")}</div>${top.map(([k,v])=>qBlock(k,v)).join("")}${fromStats}`;
}

/* ---------- predictions and calibration (data/predictions.json, data/calibration.json) */
const pList=P=>Array.isArray(P)?P:(P?.predictions||P?.items||[]);
function predCell(p,...keys){for(const k of keys)if(p[k]!=null&&p[k]!=="")return p[k];return""}
function renderPredictions(){
  const box=$("#predBody");if(!box)return;
  const P=state.preds,C=state.calib,list=pList(P);
  if(!P||P.available===false||!list.length){box.innerHTML=`<p class="caveat">${esc(t("pred.none"))}</p>`;return}
  const status=p=>String(predCell(p,"status","outcome_status","state")||"open");
  const counts={};list.forEach(p=>{const s=status(p);counts[s]=(counts[s]||0)+1});
  const want=new URLSearchParams(location.hash.slice(1)).get("pst")||"";
  const rows=list.filter(p=>!want||status(p)===want);
  const prob=p=>{const v=predCell(p,"probability","p","likelihood");return typeof v==="number"?nf(v,{style:"percent",maximumFractionDigits:0}):esc(v)};
  const bins=Array.isArray(C?.bins)?C.bins:Array.isArray(C?.buckets)?C.buckets:[];
  const pt=b=>[+predCell(b,"predicted","p","forecast","bin_mid","mean_probability"),+predCell(b,"observed","hit_rate","frequency","actual"),+predCell(b,"n","count")||0];
  const pts=bins.map(pt).filter(([x,y])=>isFinite(x)&&isFinite(y));
  const W=260,H=260,sx=x=>20+x*(W-30),sy=y=>H-20-y*(H-30);
  const diag=pts.length?`<svg class="calib" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(t("pred.calib.aria"))}"><title>${esc(t("pred.calib.aria"))}</title><rect x="20" y="10" width="${W-30}" height="${H-30}" fill="none" stroke="var(--rule-2)"/><line x1="${sx(0)}" y1="${sy(0)}" x2="${sx(1)}" y2="${sy(1)}" stroke="var(--ink-3)" stroke-dasharray="4 4"/>${pts.map(([x,y,n])=>`<circle cx="${sx(x).toFixed(1)}" cy="${sy(y).toFixed(1)}" r="${Math.max(3,Math.min(10,2+Math.sqrt(n)))}" fill="var(--signal)" fill-opacity=".75"><title>${esc(`${nf(x,{style:"percent"})} → ${nf(y,{style:"percent"})} (n=${n})`)}</title></circle>`).join("")}<text x="${W/2}" y="${H-4}" font-size="10" text-anchor="middle" fill="var(--ink-3)">${esc(t("pred.calib.x"))}</text><text x="8" y="${H/2}" font-size="10" text-anchor="middle" fill="var(--ink-3)" transform="rotate(-90 8 ${H/2})">${esc(t("pred.calib.y"))}</text></svg>`:"";
  const brier=C&&typeof (C.brier??C.brier_score)==="number"?C.brier??C.brier_score:null;
  box.innerHTML=`<div class="strip q-strip">${stat(nf(list.length),t("pred.total"))}${Object.entries(counts).map(([k,n])=>stat(nf(n),tOr("pred.st."+k,k))).join("")}${brier!=null?stat(nf(brier,{maximumFractionDigits:3}),t("pred.brier")):""}</div>
    ${diag?`<div class="dp pred-cal"><h3>${esc(t("pred.calib"))}</h3>${diag}<p class="note">${esc(t("pred.calib.note"))}</p></div>`:C&&C.available!==false?"":`<p class="note">${esc(t("pred.nocalib"))}</p>`}
    <div class="tlf chips seg" role="group">${[["",t("tl.f.all"),list.length],...Object.entries(counts).map(([k,n])=>[k,tOr("pred.st."+k,k),n])].map(([k,l,n])=>`<a class="chip${want===k?" on":""}" href="#tab=predictions${k?`&pst=${encodeURIComponent(k)}`:""}" data-nav>${esc(l)} <b>${nf(n)}</b></a>`).join("")}</div>
    <div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr><th>ID</th><th>${esc(t("pred.statement"))}</th><th>${esc(t("rep.kj.prob"))}</th><th>${esc(t("th.conf"))}</th><th>${esc(t("pred.made"))}</th><th>${esc(t("pred.due"))}</th><th>${esc(t("pred.status"))}</th></tr></thead>
    <tbody>${rows.map(p=>`<tr><td class="id">${esc(predCell(p,"id"))}</td><td>${esc(predCell(p,"statement","claim","title","text"))}</td><td>${prob(p)}</td><td>${conf(predCell(p,"confidence"))}</td><td class="id">${esc(predCell(p,"made","created","date","issued"))}</td><td class="id">${esc(predCell(p,"resolve_by","due","deadline","horizon"))}</td><td>${esc(tOr("pred.st."+status(p),status(p)))}${predCell(p,"outcome")?` · ${esc(predCell(p,"outcome"))}`:""}</td></tr>`).join("")}</tbody></table></div>`;
}

/* ---------- glossary: the terms the reports and the Explorer use */
const GLOSSARY=["bluf","kj","icd","conf","evid","adm","ioc","ioa","ttp","pir","ach","diamond","kev","tlp","taxii"];
function renderGlossary(){
  const box=$("#glossaryBody");if(!box)return;
  const q=norm($("#glFilter")?.value||"");
  const rows=GLOSSARY.map(k=>[k,t("gl."+k),t("gl."+k+".d")]).filter(([,a,b])=>!q||norm(a+" "+b).includes(q)).sort((a,b)=>a[1].localeCompare(b[1],I18N.locale));
  box.innerHTML=rows.length?`<dl class="gloss">${rows.map(([k,a,b])=>`<div id="gl-${k}"><dt>${esc(a)}</dt><dd>${esc(b)}</dd></div>`).join("")}</dl>`:`<p class="empty">${esc(t("common.nothing"))}</p>`;
}
document.addEventListener("input",e=>{if(e.target.id==="glFilter")renderGlossary()});
