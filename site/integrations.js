/* Integrations page (inside "Offensive frameworks"): consume LLMInjection in MISP / OpenCTI / SIEM, and pivot every IOC
   to third-party lookup services. Data: integrations.json, built by scripts/build_integrations.py. Indicators stay
   defanged on screen; the value is refanged only inside a pivot link, which opens the lookup service, never the indicator.
   Loaded before app.js; uses its globals at call time. */
const INT={data:null,loading:null,type:"",fam:"",q:""};
async function loadIntegrations(){
  if(INT.data||INT.loading)return INT.loading;
  INT.loading=fetch("integrations.json").then(r=>r.ok?r.json():null).catch(()=>null).then(d=>{INT.data=d;return d});
  return INT.loading;
}
const intTx=o=>(I18N.lang==="pt"?o.pt:o.en)||o.en||"";
const intRefang=v=>v.replace(/\[\.\]/g,".").replace(/hxxp/g,"http").replace(/\[:\]/g,":");
/* mirrors pivot_url() in scripts/build_integrations.py */
function intPivot(spec,value){
  if(value.startsWith("*."))value=value.slice(2);
  if(typeof spec==="object"){const q=spec.query.split("{v}").join(value);return spec.url.replace("{q64}",encodeURIComponent(btoa(unescape(encodeURIComponent(q)))))}
  return spec.split("{v}").join(encodeURIComponent(value).replace(/%3A/g,":").replace(/%2F/g,"/"));
}
const intShort=name=>name.replace(/\s*\(.*\)$/,"").replace(/^Recorded Future /,"").replace(/^LevelBlue Open Threat Exchange/,"OTX").replace(/^Hurricane Electric BGP Toolkit/,"HE BGP");
function intRows(){
  const D=INT.data,q=norm(INT.q);
  return D.iocs.filter(r=>(!INT.type||r.type===INT.type)&&(!INT.fam||r.family===INT.fam)&&(!q||norm(r.indicator+" "+r.context+" "+r.family+" "+r.source_id).includes(q)));
}
function intTable(){
  const D=INT.data,rows=intRows();
  const body=rows.map(r=>{const v=intRefang(r.indicator);const expired=r.status==="expired"||(r.valid_until&&r.valid_until<new Date().toISOString().slice(0,10));
    const links=D.tools.filter(t=>t.pivots&&t.pivots[r.type]).map(t=>`<a class="pv" href="${esc(intPivot(t.pivots[r.type],v))}" target="_blank" rel="noopener noreferrer nofollow" title="${esc(t.name)}">${esc(intShort(t.name))}</a>`).join("");
    return`<tr${expired?' class="ioc-expired"':""}><td><code class="ioc">${esc(r.indicator)}</code><div class="id">${esc(r.type)} · ${esc(r.family)}</div></td><td>${esc(r.context)}<div>${srcChips([r.source_id])}</div></td><td class="id">${r.valid_until||r.first_seen?iocValidity(r).replace(/^<br>/,""):`${esc(r.status||"")}${r.last_seen?`<br>${esc(r.last_seen)}`:""}`}${r.to_block===true?`<br><span class="tcb">${esc(t("ioc.block"))}</span>`:r.to_block===false?`<br><span class="tcb">${esc(t("ioc.noblock"))}</span>`:""}</td><td><div class="pvs">${links}</div></td></tr>`}).join("");
  return`<p class="note">${esc(t("int.ioc.count",{n:nf(rows.length),all:nf(D.iocs.length)}))}</p><div class="table-wrap" tabindex="0"><table class="tbl intioc"><thead><tr><th>${esc(t("hub.ind"))}</th><th>${esc(t("hub.ctx"))}</th><th>${esc(t("int.status"))}</th><th>${esc(t("int.pivot"))}</th></tr></thead><tbody>${body||`<tr><td colspan="4" class="empty">${esc(t("int.ioc.none"))}</td></tr>`}</tbody></table></div>`;
}
function renderIntegrations(){
  const box=$("#intBody");if(!box)return;
  if(!INT.data){box.innerHTML=`<p class="note">${esc(t("int.loading"))}</p>`;loadIntegrations().then(d=>{if(d)renderIntegrations();else box.innerHTML=`<p class="note">${esc(t("int.none"))}</p>`});return}
  const D=INT.data,M=D.meta,feed=M.site+"misp-feed/";
  const types=Object.keys(M.counts).sort(),fams=[...new Set(D.iocs.map(r=>r.family))].sort();
  const art=a=>`<a class="out tchip" href="${esc(/^(detections|data)\//.test(a)?REPO_BLOB+a:a)}" rel="noopener">${esc(a.split("/").pop())}</a>`;
  box.innerHTML=`<h3 class="sect">${esc(t("int.consume"))}</h3>
    <div class="intfeed"><div><b>${esc(t("int.misp.title"))}</b><p class="note">${esc(t("int.misp.body"))}</p></div><div class="intcopy"><code>${esc(feed)}</code><button type="button" class="export" data-copy="${esc(feed)}">${esc(t("int.copy"))}</button></div>
      <ul class="plain id">${M.misp_events.map(e=>`<li><a href="misp-feed/${esc(e.uuid)}.json">${esc(e.info)}</a> · ${esc(e.date)}</li>`).join("")}</ul></div>
    <div class="intplat">${D.platforms.map(p=>`<div class="dp"><h3>${esc(p.name)}</h3><p>${esc(intTx({en:p.how_en,pt:p.how_pt}))}</p><p>${p.artifacts.map(art).join(" ")}</p></div>`).join("")}</div>
    <h3 class="sect">${esc(t("int.pivots"))}</h3><p class="note">${esc(intTx({en:M.rule_en,pt:M.rule_pt}))}</p>
    <div class="controls" style="padding-top:8px"><input id="intQ" type="search" value="${esc(INT.q)}" placeholder="${esc(t("int.search"))}" aria-label="${esc(t("int.search"))}">
      <select id="intType" aria-label="${esc(t("hub.type"))}"><option value="">${esc(t("int.alltypes"))}</option>${types.map(x=>`<option value="${esc(x)}"${x===INT.type?" selected":""}>${esc(x)} (${M.counts[x]})</option>`).join("")}</select>
      <select id="intFam" aria-label="${esc(t("hub.family"))}"><option value="">${esc(t("int.allfams"))}</option>${fams.map(x=>`<option value="${esc(x)}"${x===INT.fam?" selected":""}>${esc(x)}</option>`).join("")}</select></div>
    <div id="intTable">${intTable()}</div>
    <h3 class="sect">${esc(t("int.catalog"))}</h3><div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr><th>${esc(t("int.tool"))}</th><th>${esc(t("int.cat"))}</th><th>${esc(t("int.types"))}</th><th>${esc(t("int.access"))}</th><th>${esc(t("int.mode"))}</th><th>${esc(t("int.use"))}</th></tr></thead><tbody>${D.tools.map(x=>`<tr><td><a class="out" href="${esc(x.url)}" target="_blank" rel="noopener noreferrer"><b>${esc(x.name)}</b></a></td><td class="id">${esc(x.category)}</td><td class="id">${esc(Object.keys(x.pivots||{}).join(", ")||"–")}${x.query_syntax?`<br><code>${esc(x.query_syntax)}</code>`:""}</td><td class="id">${esc(x.access)} · ${esc(x.auth)}</td><td class="id">${esc(x.mode.map(m=>t("int.mode."+m)).join(", "))}<br>${esc(t("int.ls."+x.link_status))}</td><td>${esc(intTx({en:x.use_en,pt:x.use_pt}))}</td></tr>`).join("")}</tbody></table></div>
    <p class="note" style="margin-top:14px">${esc(t("int.static"))} <a href="static/integrations.html">static/integrations.html</a></p>`;
  const redraw=()=>{$("#intTable").innerHTML=intTable();afterRender()};
  $("#intQ").oninput=e=>{INT.q=e.target.value;redraw()};
  $("#intType").onchange=e=>{INT.type=e.target.value;redraw()};
  $("#intFam").onchange=e=>{INT.fam=e.target.value;redraw()};
  box.querySelectorAll("[data-copy]").forEach(b=>b.onclick=()=>{navigator.clipboard?.writeText(b.dataset.copy).then(()=>{b.textContent=t("int.copied")},()=>{})});
}
