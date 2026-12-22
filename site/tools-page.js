/* Offensive tools page (the dossier index), ordered by threat weight: tier A, B, C; inside a tier, malicious use
   confirmed, then single-source, then not found. Each card carries the BLUF, tier, kind, evidence, confidence of the
   first key judgment, last update and the tool's exposure (active IPs and 28-day trend from exposure-brief.json, built
   by scripts/build_exposure_brief.py). Lineage chips filter by derivation family (derived-from edges). A toggle shows the same tools as one full table with every field.
   Loaded on first visit (LAZY.js_tools in app.js); renderDossiers in explore.js calls renderToolsPage. */
const TP_TIERS=["A","B","C"],TP_EV=["confirmed","single-source","not-found"];
const TP_EV_PT={"confirmada":"confirmed","relatada por fonte única":"single-source","não encontrada":"not-found"};
const tpEv=x=>x.evidence||TP_EV_PT[x.malicious_use_evidence]||"not-found";
const tpView=()=>new URLSearchParams(location.hash.slice(1)).get("tview")==="table"?"table":"cards";
const tpKind=k=>k?tOr("tp.kind."+k,k):"–";
const tpExp=x=>{const s=x.exposure_slug||x.slug;return SP.expb?.agents?.[s]?{slug:s,a:SP.expb.agents[s]}:null};
/* the same reading as the Exposure page: below 50 IPs a percentage misleads, so the change is shown in IPs */
function tpDelta(d){
  if(!d)return"";const diff=d.now-d.then,small=!d.then||d.then<50,dir=diff>0?"up":diff<0?"down":"flat";
  const val=small?t("exp.d.abs",{n:(diff>0?"+":"")+nf(diff)}):(d.pct>0?"+":"")+nf(d.pct,{maximumFractionDigits:1})+"%";
  const title=t("exp.d.title",{from:d.from,then:nf(d.then),now:nf(d.now)})+(small?" · "+t("exp.d.small",{then:nf(d.then)}):"");
  return`<span class="xd xd-${dir}" title="${esc(title)}"><span aria-hidden="true">${dir==="up"?"▲":dir==="down"?"▼":"■"}</span> ${esc(val)} <em>${esc(t("exp.d.days",{n:d.days}))}</em></span>`;
}
const tpConf=c=>c?`<span class="kj-conf c-${esc(c)}" title="${esc(t("rep.kj.conf"))}"><svg viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="4.5"/></svg>${esc(t("rep.kj.c."+c))}</span>`:"";
const tpEvBadge=x=>`<span class="xev xev-${esc(tpEv(x))}" title="${esc(t("dos.malicious"))}: ${esc(x.malicious_use_evidence||"")}">${esc(t("exp.ev."+tpEv(x)))}</span>`;
/* lineage comes from derived-from relationships between tools (scripts/build_tool_dossiers.py lineage()) */
const tpName=(I,id)=>(I.index.find(d=>d.tool_id===id)||{}).name||id.replace(/^TOOL-/,"");
const tpDer=x=>{if(!x.derived_from)return"";const I=SP.dosIdx,n=tpName(I,x.derived_from);
  return`<span class="id tp-der" title="${esc(t("tp.der.title",{s:x.derived_status||"–"}))}">${esc(t("tp.der",{name:""}))}${x.derived_from_slug?`<a href="${esc(dosHref(x.derived_from_slug))}" data-nav>${esc(n)}</a>`:esc(n)}</span>`};
function tpFamilies(all){
  const roots=new Map();all.forEach(x=>{if(x.derived_from)roots.set(x.lineage_root,(roots.get(x.lineage_root)||0)+1)});
  return[...roots].map(([id,n])=>({id,n:n+(all.some(x=>x.tool_id===id)?1:0)})).sort((a,b)=>b.n-a.n||a.id.localeCompare(b.id));
}
const tpInLin=x=>!EX.lin||(EX.lin==="*"?!!x.derived_from:(x.lineage_root===EX.lin||x.tool_id===EX.lin));
function tpExposure(x){
  const e=tpExp(x);if(!e)return`<p class="tp-exp tp-noexp">${esc(t("tp.noexp"))}</p>`;
  const a=e.a,s=(a.s28||[]).map(v=>v??0);
  return`<a class="tp-exp" href="#tab=exposure&agent=${encodeURIComponent(e.slug)}" data-nav title="${esc(t("tp.exp.go"))}"><span class="tp-exp-n"><b>${nf(a.active)}</b> ${esc(t("exp.active"))}</span>${typeof spark==="function"&&s.length>1?spark(s,96,22):""}${tpDelta(a.d28)}<span class="id">${esc(e.slug)}</span></a>`;
}
function tpCard(x){
  const b=blufOf(x)||"";
  return`<article class="tcard tcard-${esc(tpEv(x))}" id="tool-${esc(x.slug)}">
    <div class="eyebrow">${esc(t("dos.tier.n",{t:x.tier}))} · ${esc(tpKind(x.kind))}</div>
    <h4><a href="${esc(dosHref(x.slug))}" data-nav>${esc(x.name)}</a></h4>
    <p class="tp-badges">${tpEvBadge(x)}${tpConf(x.confidence)}<span class="id">${esc(x.dual_use?t("dos.dual"):t("dos.notdual"))}</span>${tpDer(x)}</p>
    <p class="tp-bluf">${esc(b)}</p>
    ${tpExposure(x)}
    <p class="tp-foot"><span class="id">${esc(t("tp.asof",{date:x.as_of||"–"}))}</span><a class="export" href="${esc(dosHref(x.slug))}" data-nav>${esc(t("dos.open"))} →</a></p>
  </article>`;
}
function tpTable(rows){
  const th=["tp.th.tool","dos.tier","tp.th.der","tp.th.kind","tp.th.class","dos.malicious","dos.th.conf","tp.th.kj","tp.th.dual","exp.active","tp.th.trend","tp.th.asof","tp.th.bluf"];
  return`<div class="table-wrap" tabindex="0"><table class="tbl tp-tbl"><thead><tr>${th.map(k=>`<th scope="col">${esc(t(k))}</th>`).join("")}</tr></thead><tbody>${rows.map(x=>{const e=tpExp(x);
    return`<tr id="tool-${esc(x.slug)}"><td><b><a href="${esc(dosHref(x.slug))}" data-nav>${esc(x.name)}</a></b><br><a class="out id" href="${esc(x.page)}">${esc(t("dos.where.static"))}</a></td><td>${esc(x.tier)}</td><td>${tpDer(x)||"–"}</td><td>${esc(tpKind(x.kind))}</td><td lang="pt">${esc(x.classification||"–")}</td><td>${tpEvBadge(x)}</td><td>${tpConf(x.confidence)||"–"}</td><td lang="pt">${x.kj_first?esc(x.kj_first)+(x.kj_prob?` <span class="id">(${esc(x.kj_prob)})</span>`:""):"–"}${x.judgments>1?` <span class="id">${esc(t("tp.kj.more",{n:nf(x.judgments-1)}))}</span>`:""}</td><td>${esc(x.dual_use?t("dos.dual"):t("dos.notdual"))}</td><td class="num">${e?`<a href="#tab=exposure&agent=${encodeURIComponent(e.slug)}" data-nav>${nf(e.a.active)}</a>`:esc(t("tp.noexp"))}</td><td>${e?tpDelta(e.a.d28)||"–":"–"}</td><td class="id">${esc(x.as_of||"–")}</td><td class="tp-bluf-full">${esc(blufOf(x)||"")}</td></tr>`}).join("")}</tbody></table></div>`;
}
const tpSort=(a,b)=>(b.active||0)-(a.active||0)||a.name.localeCompare(b.name);
function renderToolsPage(box){
  const I=SP.dosIdx,all=I.index,view=tpView();
  const rows=all.filter(x=>(!EX.tier||x.tier===EX.tier)&&tpInLin(x)),fams=tpFamilies(all),nDer=all.filter(x=>x.derived_from).length;
  const ordered=TP_TIERS.flatMap(k=>TP_EV.flatMap(ev=>rows.filter(x=>x.tier===k&&tpEv(x)===ev).sort(tpSort)));
  /* a tier or evidence value outside the known sets still shows, at the end */
  const rest=rows.filter(x=>!ordered.includes(x)).sort(tpSort);
  const sections=view==="table"?tpTable([...ordered,...rest]):TP_TIERS.map(k=>{const inTier=rows.filter(x=>x.tier===k);if(!inTier.length)return"";
    return`<section class="tp-tier tp-tier-${k}" aria-labelledby="tp-h-${k}"><h3 class="sect" id="tp-h-${k}">${esc(t("tp.tier."+k))} <span class="id">${esc(t("tp.count",{n:nf(inTier.length)}))}</span></h3>
      ${TP_EV.map(ev=>{const g=inTier.filter(x=>tpEv(x)===ev).sort(tpSort);return g.length?`<h4 class="tp-ev"><span class="xev xev-${ev}">${esc(t("exp.ev."+ev))}</span> <span class="id">${nf(g.length)}</span></h4><div class="tcards">${g.map(tpCard).join("")}</div>`:""}).join("")}</section>`}).join("")+(rest.length?`<div class="tcards">${rest.map(tpCard).join("")}</div>`:"");
  const missing=(I.no_dossier||[]).filter(id=>!EX.tier&&!EX.lin);
  box.innerHTML=`<p class="note">${esc(t("dos.tiers"))} ${methodLink()}</p><p class="note">${esc(t("tp.lead"))}</p>
    <div class="tp-bar"><div class="chips seg" role="group" aria-label="${esc(t("dos.tier"))}"><button type="button" class="chip${EX.tier?"":" on"}" data-dtier="" aria-pressed="${!EX.tier}">${esc(t("dos.all"))}<b>${nf(all.length)}</b></button>${TP_TIERS.map(k=>`<button type="button" class="chip${EX.tier===k?" on":""}" data-dtier="${k}" aria-pressed="${EX.tier===k}">${esc(t("dos.tier.n",{t:k}))}<b>${nf(all.filter(x=>x.tier===k).length)}</b></button>`).join("")}</div>
    ${fams.length?`<div class="chips seg tp-lin" role="group" aria-label="${esc(t("tp.lin.aria"))}"><button type="button" class="chip${EX.lin?"":" on"}" data-dlin="" aria-pressed="${!EX.lin}">${esc(t("tp.lin.all"))}</button><button type="button" class="chip${EX.lin==="*"?" on":""}" data-dlin="*" aria-pressed="${EX.lin==="*"}">${esc(t("tp.lin.derived"))}<b>${nf(nDer)}</b></button>${fams.map(f=>`<button type="button" class="chip${EX.lin===f.id?" on":""}" data-dlin="${esc(f.id)}" aria-pressed="${EX.lin===f.id}">${esc(t("tp.lin.fam",{name:tpName(I,f.id)}))}<b>${nf(f.n)}</b></button>`).join("")}</div>`:""}
    <div class="chips seg" role="group" aria-label="${esc(t("tp.view.aria"))}">${["cards","table"].map(v=>`<button type="button" class="chip${view===v?" on":""}" data-tview="${v}" aria-pressed="${view===v}">${esc(t("tp.view."+v))}</button>`).join("")}</div></div>
    ${sections}
    ${missing.length?`<h3 class="sect">${esc(t("tp.nodossier",{n:nf(missing.length)}))}</h3><p class="note">${esc(t("tp.nodossier.note"))}</p><p class="chips">${missing.map(id=>nodeChip(id)).join("")}</p>`:""}`;
  box.querySelectorAll("[data-dtier]").forEach(b=>b.onclick=()=>{EX.tier=b.dataset.dtier;renderDossiers();afterRender()});
  box.querySelectorAll("[data-dlin]").forEach(b=>b.onclick=()=>{EX.lin=b.dataset.dlin;renderDossiers();afterRender()});
  box.querySelectorAll("[data-tview]").forEach(b=>b.onclick=()=>{patchHash({tview:b.dataset.tview==="table"?"table":null});renderDossiers();afterRender()});
}
