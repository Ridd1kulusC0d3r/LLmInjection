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
  const alsoHref=a=>a.k==="dossier"&&typeof dosHref==="function"&&a.slug?dosHref(a.slug):a.k==="exposure"?"#tab=exposure":a.r?`#tab=reports&report=${encodeURIComponent(a.r)}`:a.h;
  box.innerHTML=`<p class="ent-back"><button type="button" class="export" data-ent-back>← ${esc(t("ent.back"))}</button></p>
  <header class="ent-head"><div class="eyebrow">${esc(typeLabel(n.type))}</div><h2>${esc(n.label)}</h2>
    <p class="id">${esc(n.id)}${nodeDate(n)?` · ${esc(nodeDate(n))}`:""}</p>
    <div class="ent-badges">${conf(d.confidence)}${tradecraft(d,true)}</div>
    ${d.summary||d.hypothesis?`<div class="ent-sum">${clip(d.summary||d.hypothesis,420)}</div>`:""}
    <p class="links ent-acts"><button type="button" class="export${watched?" primary":""}" data-wl="${esc(id)}" aria-pressed="${watched}">${esc(t(watched?"wl.remove":"wl.add"))}</button>
      <a class="export" href="#tab=compare&ids=${encodeURIComponent(id)}" data-nav>${esc(t("cmp.start"))}</a>
      <a class="export" href="#tab=graph&focus=${encodeURIComponent(id)}" data-nav>${esc(t("ent.graph"))}</a>
      <a class="out" href="${esc(entStatic(id))}">${esc(t("ent.static"))}</a>
      <a class="out fb-link" href="${esc(fbHref(`${n.label} (${id})`))}" rel="noopener">${esc(t("fb.link"))}</a></p></header>
  <div class="ent-grid">
    <section class="dp"><h3>${esc(t("ent.timeline"))}</h3><p class="note">${esc(t("ent.timeline.sub"))}</p>
      ${timeline.length?`<ol class="ent-tl">${timeline.map(r=>`<li><time datetime="${esc(r.date)}">${esc(r.date)}</time><span>${entLink(r)} <span class="id">${esc(typeLabel(r.type))} · ${esc(tOr("rel."+r.rel,r.rel))}</span></span></li>`).join("")}</ol>`:`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
    <section class="dp"><h3>${esc(t("ent.facts"))}</h3>${entFacts(d)?`<dl class="facts">${entFacts(d)}</dl>`:`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
    <section class="dp"><h3>${esc(t("drawer.relationships"))}</h3>${Object.keys(groups).length?Object.entries(groups).map(([k,v])=>`<div class="grp"><h4>${esc(k)} · ${v.length}</h4><ul>${v.map(r=>`<li>${entLink(r)} ${conf(r.confidence)}</li>`).join("")}</ul></div>`).join(""):`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
    <section class="dp"><h3>${esc(t("drawer.evidence"))}</h3><p class="note">${esc(t("ent.adm"))}</p>
      ${sources.length?`<ul class="ent-src">${sources.map(s=>`<li>${s.data.url?`<a class="out" href="${esc(s.data.url)}" rel="noopener">${esc(s.label)}</a>`:esc(s.label)} <span class="id">${esc(s.data.publisher||"")}${adm(s)?` · Admiralty ${esc(adm(s))}`:""}</span></li>`).join("")}</ul>`:`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
    <section class="dp"><h3>${esc(t("ent.also"))}</h3>${also.length?`<ul>${also.map(a=>`<li><a href="${esc(alsoHref(a))}"${a.h&&a.h.endsWith(".html")&&a.k==="report"?"":" data-nav"}>${esc(a.t)}</a> <span class="id">${esc(t("ent.k."+a.k))}</span></li>`).join("")}</ul>`:`<p class="empty">${esc(t("ent.empty"))}</p>`}</section>
  </div>${typeof ctiAttrib==="function"?ctiAttrib(id):""}`;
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

/* ---------- data quality: data/quality.json (scripts/data_quality.py) and the narrower stats.json view */
const pct=x=>x==null?"—":nf(x,{style:"percent",maximumFractionDigits:1});
const idsList=(ids)=>(ids||[]).map(id=>state.graph.nodes.some(n=>n.id===id)?`<a href="#" data-id="${esc(id)}">${esc(id)}</a>`:`<code>${esc(id)}</code>`).join(", ");
function renderQuality(){
  const box=$("#qualityBody");if(!box)return;
  const Q=state.quality,st=state.sum?.stats;
  const fromStats=st?`<div class="dp"><h3>${esc(t("q.stats"))}</h3><p class="note">${esc(t("q.stats.sub",{date:st.as_of||""}))} ${esc(t("q.scope.stats"))}</p>
    <div class="bars sm">${["actors","campaigns","incidents"].filter(k=>st.single_publisher?.[k]!=null&&st.counts?.[k]).map(k=>`<div class="bar"><span>${esc(t("q.single",{type:tOr("stat."+k,k)}))}</span><i style="width:${(100*st.single_publisher[k]/st.counts[k]).toFixed(1)}%"></i><b>${pct(st.single_publisher[k]/st.counts[k])}</b></div>`).join("")}</div>
    <p class="links"><a href="#tab=method" data-nav>${esc(t("method.link"))}</a><a href="#tab=releases&rn=RN-2026-12-21-04" data-nav>${esc(t("mx.rn",{id:"RN-2026-12-21-04"}))}</a></p></div>`:"";
  if(!Q||Q.available===false||!Q.summary){box.innerHTML=`<p class="caveat">${esc(t("q.none"))}</p>${fromStats}`;return}
  const S=Q.summary,D=Q.datasets||{},P=Q.publisher_concentration||{},A=Q.verification_age||{},I=Q.iocs||{};
  const ds=Object.keys(D);
  box.innerHTML=`<p class="note">${esc(t("q.asof",{date:Q.meta?.as_of||"",n:nf(S.records||0),sets:ds.map(k=>tOr("stat."+k,k)).join(", ")}))}</p>
  <div class="strip q-strip">${stat(pct(S.single_source_share),t("q.k.single_source_share"))}${stat(pct(S.single_publisher_share),t("q.k.single_publisher_share"))}${stat(pct(S.top5_publisher_share),t("q.k.top5"))}${stat(pct(S.orphan_share),t("q.k.orphan_share"))}${stat(nf(S.missing_evidence||0),t("q.k.missing_evidence"))}${stat(nf(S.iocs_past_valid_until||0),t("q.k.expired"))}</div>
  <p class="note">${esc(t("q.scope.note"))}</p>
  <h3 class="sect">${esc(t("q.bydataset"))}</h3>
  <div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr><th></th><th class="num">${esc(t("q.k.records"))}</th><th class="num">${esc(t("q.k.single_source_share"))}</th><th class="num">${esc(t("q.k.single_publisher_share"))}</th><th class="num">${esc(t("q.k.orphan_share"))}</th><th class="num">${esc(t("q.k.missing_evidence"))}</th></tr></thead><tbody>
  ${ds.map(k=>{const r=D[k];return`<tr><th scope="row">${esc(tOr("stat."+k,k))}</th><td class="num">${nf(r.records||0)}</td><td class="num">${pct(r.single_source_share)}</td><td class="num">${pct(r.single_publisher_share)}</td><td class="num">${pct(r.orphan_share)}</td><td class="num">${nf(r.missing_evidence||0)}</td></tr>`}).join("")}</tbody></table></div>
  ${ds.map(k=>{const r=D[k],parts=[["q.orphans",r.orphan_ids],["q.missing",r.missing_evidence_records],["q.singlesrc",r.single_source_ids]].filter(([,v])=>Array.isArray(v)&&v.length);
    return parts.length?`<details class="q-ids"><summary>${esc(tOr("stat."+k,k))}: ${esc(t("q.ids"))}</summary>${parts.map(([l,v])=>`<p><b>${esc(t(l))}</b> ${idsList(v)}</p>`).join("")}</details>`:""}).join("")}
  <p class="note">${esc(Q.meta?.note||"")}</p>
  <div class="dash two">
    <div class="dp"><h3>${esc(t("q.pubconc"))}</h3><p class="note">${esc(t("q.pubconc.sub",{c:nf(P.citations||0),p:nf(P.publishers||0),hhi:nf(P.hhi??0,{maximumFractionDigits:3})}))}</p>
      <div class="bars sm">${(P.top||[]).slice(0,10).map(x=>`<div class="bar"><span>${esc(x.publisher)}</span><i style="width:${(100*x.share/Math.max(...(P.top||[]).map(y=>y.share))).toFixed(1)}%"></i><b>${pct(x.share)}</b></div>`).join("")}</div></div>
    <div class="dp"><h3>${esc(t("q.age"))}</h3><div class="table-wrap"><table class="tbl"><thead><tr><th></th><th class="num">${esc(t("q.k.records"))}</th><th class="num">${esc(t("q.median"))}</th><th class="num">${esc(t("q.max"))}</th><th class="num">&gt;90</th></tr></thead><tbody>
      ${Object.entries(A).map(([k,v])=>`<tr><th scope="row">${esc(tOr("stat."+k,k))}</th><td class="num">${nf(v.records||0)}</td><td class="num">${nf(v.median_days??0)}</td><td class="num">${nf(v.max_days??0)}</td><td class="num">${nf(Object.entries(v.buckets||{}).filter(([b])=>b!=="0-90"&&b!=="missing").reduce((a,[,n])=>a+n,0))}</td></tr>`).join("")}</tbody></table></div><p class="note">${esc(t("q.age.note"))}</p>
      <h3 class="sect">${esc(t("q.iocs"))}</h3><p>${esc(t("q.iocs.line",{n:nf(I.total||0),a:nf(I.by_status?.active||0),e:nf(I.by_status?.expired||0)}))} <a href="#tab=integrations" data-nav>${esc(t("tab.integrations"))}</a></p></div>
  </div>${fromStats}`;
}

/* ---------- predictions (data/predictions.json) and calibration (data/calibration.json, scripts/calibration.py) */
const ICD_PT={"quase sem chance":"almost-no-chance","muito improvável":"very-unlikely","improvável":"unlikely","chance equilibrada":"even-chance","provável":"likely","muito provável":"very-likely","quase certo":"almost-certain"};
const CONF_PT={alta:"high",moderada:"moderate",baixa:"low"};
const icdLabel=term=>ICD_PT[term]?t("icd."+ICD_PT[term]):term;
function renderPredictions(){
  const box=$("#predBody");if(!box)return;
  const P=state.preds,C=state.calib,list=P?.predictions||[];
  if(!P||P.available===false||!list.length){box.innerHTML=`<p class="caveat">${esc(t("pred.none"))}</p>`;return}
  const counts={};list.forEach(p=>{counts[p.status]=(counts[p.status]||0)+1});
  const want=new URLSearchParams(location.hash.slice(1)).get("pst")||"";
  const rows=list.filter(p=>!want||p.status===want).sort((a,b)=>String(a.resolve_by).localeCompare(String(b.resolve_by)));
  const pt=I18N.lang==="pt";
  const due=(C?.due||[]).map(d=>`<li><time>${esc(d.resolve_by)}</time> · ${esc(t("pred.due.n",{n:nf(d.open)}))}</li>`).join("");
  const pts=(C?.buckets||[]).filter(b=>b.resolved>0&&b.observed_rate!=null).map(b=>[b.forecast,b.observed_rate,b.resolved,b.term]);
  const W=260,H=260,sx=x=>20+x*(W-30),sy=y=>H-20-y*(H-30);
  const diag=pts.length?`<svg class="calib" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(t("pred.calib.aria"))}"><title>${esc(t("pred.calib.aria"))}</title><rect x="20" y="10" width="${W-30}" height="${H-30}" fill="none" stroke="var(--rule-2)"/><line x1="${sx(0)}" y1="${sy(0)}" x2="${sx(1)}" y2="${sy(1)}" stroke="var(--ink-3)" stroke-dasharray="4 4"/>${pts.map(([x,y,n,term])=>`<circle cx="${sx(x).toFixed(1)}" cy="${sy(y).toFixed(1)}" r="${Math.max(3,Math.min(10,2+Math.sqrt(n)))}" fill="var(--signal)" fill-opacity=".75"><title>${esc(`${icdLabel(term)}: ${nf(y,{style:"percent"})} (n=${n})`)}</title></circle>`).join("")}</svg>`:"";
  const made=(C?.buckets||[]).filter(b=>b.made).map(b=>`<div class="bar"><span>${esc(icdLabel(b.term))} <span class="id">${esc(b.band)}</span></span><i style="width:${(100*b.made/Math.max(...C.buckets.map(x=>x.made||0))).toFixed(1)}%"></i><b>${nf(b.made)}</b></div>`).join("");
  box.innerHTML=`<div class="strip q-strip">${stat(nf(list.length),t("pred.total"))}${Object.entries(counts).map(([k,n])=>stat(nf(n),tOr("pred.st."+k,k))).join("")}${stat(C?.brier==null?"—":nf(C.brier,{maximumFractionDigits:3}),t("pred.brier"))}${stat(nf(C?.counts?.overdue||0),t("pred.overdue"))}</div>
    ${C&&C.available!==false?`<div class="dash two"><div class="dp"><h3>${esc(t("pred.calib"))}</h3>${diag||`<p class="note">${esc(t("pred.calib.wait",{n:nf(C.brier_resolved||0)}))}</p>`}<div class="bars sm">${made}</div>${diag?`<p class="note">${esc(t("pred.calib.note"))}</p>`:""}</div>
      <div class="dp"><h3>${esc(t("pred.duelist"))}</h3><ul class="pred-due">${due}</ul><p class="links"><a class="out" href="https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/docs/PREDICTIONS.md" rel="noopener">PREDICTIONS.md</a></p></div></div>`:`<p class="note">${esc(t("pred.nocalib"))}</p>`}
    <p class="note">${esc(P.meta?.policy||"")}</p>
    <div class="tlf chips seg" role="group">${[["",t("tl.f.all"),list.length],...Object.entries(counts).map(([k,n])=>[k,tOr("pred.st."+k,k),n])].map(([k,l,n])=>`<a class="chip${want===k?" on":""}" href="#tab=predictions${k?`&pst=${encodeURIComponent(k)}`:""}" data-nav>${esc(l)} <b>${nf(n)}</b></a>`).join("")}</div>
    <div class="pred-list">${rows.map(p=>{const subj=p.subject&&state.graph.nodes.find(n=>n.id===p.subject);return`<article class="pred" id="${esc(p.id)}">
      <div class="pred-meta"><span class="id">${esc(p.id)}</span><span class="kj-prob">${esc(icdLabel(p.probability?.term||""))} <span class="kj-scale">${esc(p.probability?.band||"")}</span></span>${p.confidence?conf(CONF_PT[p.confidence]||p.confidence):`<span class="id">${esc(t("pred.noconf"))}</span>`}<span class="tcb">${esc(tOr("pred.st."+p.status,p.status))}</span></div>
      <h3>${esc(pt?p.statement:(p.statement_en||p.statement))}</h3>
      <dl class="facts"><dt>${esc(t("pred.made"))}</dt><dd>${esc(p.made_on||"")}</dd><dt>${esc(t("pred.due"))}</dt><dd>${esc(p.resolve_by||"")}${p.horizon?` · ${esc(p.horizon)}`:""}</dd>
      ${subj?`<dt>${esc(t("pred.subject"))}</dt><dd>${ENT_TYPES.includes(subj.type)?`<a href="${entHref(subj.id)}" data-nav>${esc(subj.label)}</a>`:`<a href="#" data-id="${esc(subj.id)}">${esc(subj.label)}</a>`}</dd>`:""}
      ${p.resolution_criteria?`<dt>${esc(t("pred.criteria"))}</dt><dd>${esc(p.resolution_criteria)}</dd>`:""}
      ${p.origin?.file?`<dt>${esc(t("pred.origin"))}</dt><dd><a class="out" href="https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/${esc(p.origin.file)}" rel="noopener">${esc(p.origin.file)}</a> <span class="id">${esc(p.origin.pointer||"")}</span></dd>`:""}
      ${p.resolution?`<dt>${esc(t("pred.resolution"))}</dt><dd>${esc(typeof p.resolution==="string"?p.resolution:p.resolution.note||JSON.stringify(p.resolution))}</dd>`:""}</dl>
      ${(p.sources||[]).length?`<p class="links">${(p.sources||[]).map(sid=>{const s=state.graph.nodes.find(n=>n.id===sid);return s?.data?.url?`<a class="out" href="${esc(s.data.url)}" rel="noopener">${esc(s.data.publisher||s.label)}</a>`:`<code>${esc(sid)}</code>`}).join("")}</p>`:""}</article>`}).join("")}</div>`;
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
