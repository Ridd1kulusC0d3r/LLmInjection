/* Collection gaps register (data/collection-gaps.json): what we do not know, which PIR it limits and what collection would close it. */
const CG_TYPE={feed:()=>t("cti.ct.feed"),parceiro:()=>t("cti.ct.partner"),telemetria:()=>t("cti.ct.telemetry"),"fonte-primária":()=>t("cti.ct.primary"),varredura:()=>t("cti.ct.sweep")};
const CG_ST={aberta:()=>t("cti.cgs.open"),parcial:()=>t("cti.cgs.partial"),fechada:()=>t("cti.cgs.closed")};
const CG_RV={pendente:()=>t("cti.rv.pending"),analista:()=>t("cti.rv.analyst")};
const CG_PAGE=40;
function renderGaps(){
  const box=$("#cgBody");if(!box)return;const D=SP.cti?.cg;
  if(!D){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const f=CTI.f.cg,all=D.gaps,lim=+f.lim||CG_PAGE;
  const rows=all.filter(r=>(!f.pir||r.pir===f.pir)&&(!f.pr||r.priority===f.pr)&&(!f.ty||r.collection_type===f.ty)&&(!f.rv||r.review===f.rv));
  const by=(k,v)=>all.filter(r=>r[k]===v).length;
  const pirRow=(SP.cti.pirs||[]).map(p=>`<div><b>${nf(by("pir",p.id))}</b><span>${esc(p.id)}</span></div>`).join("");
  box.innerHTML=ctiHead(D.meta,"Registro de lacunas de coleta")+
    `<div class="kpis cti-kpis"><div><b>${nf(all.length)}</b><span>${esc(t("cti.cg.total"))}</span></div>${pirRow}<div><b>${nf(by("review","pendente"))}</b><span>${esc(CG_RV.pendente())}</span></div></div>
    <p class="note">${esc(t("cti.cg.origins",{n:nf(all.reduce((a,r)=>a+(r.origin||[]).length,0))}))}</p>
    ${ctiChips("cg","pir","PIR",ctiPirOpts())}${ctiChips("cg","pr",t("cti.priority"),Object.keys({alta:1,"média":1,baixa:1}).map(k=>[k,ctiPrio(k)]))}
    ${ctiChips("cg","ty",t("cti.cg.type"),Object.keys(CG_TYPE).map(k=>[k,CG_TYPE[k]()]))}${ctiChips("cg","rv",t("cti.cg.review"),Object.keys(CG_RV).map(k=>[k,CG_RV[k]()]))}
    <p class="id">${esc(t("cti.shown",{n:nf(rows.length),total:nf(all.length)}))}</p>
    ${rows.length?`<div class="cti-list">${rows.slice(0,lim).map(r=>`<article class="pir cti-card" id="${esc(r.id)}"><header><span class="id">${esc(r.id)}</span>${ctiRef(r.pir)}
      <span class="tlb${r.priority==="alta"?" kev":""}">${esc(t("cti.priority"))}: ${esc(ctiPrio(r.priority))}</span><span class="tlb">${esc(CG_ST[r.status]?.()||r.status)}</span>
      <span class="tlb${r.review==="analista"?" agent":""}">${esc(CG_RV[r.review]?.()||r.review)}</span></header>
      <h3>${esc(r.unknown)}</h3><p>${esc(r.why)}</p>
      <dl class="facts"><dt>${esc(t("cti.cg.type"))}</dt><dd>${esc(CG_TYPE[r.collection_type]?.()||r.collection_type)} · ${esc(r.collection_source)}</dd>
      ${(r.feeds||[]).length?`<dt>${esc(t("cti.cg.feeds"))}</dt><dd>${ctiRefs(r.feeds)}</dd>`:""}
      ${(r.refs||[]).length?`<dt>${esc(t("cti.refs"))}</dt><dd>${ctiRefs(r.refs)}</dd>`:""}</dl>
      <details><summary>${esc(t("cti.cg.origin",{n:nf((r.origin||[]).length)}))}</summary><ul>${(r.origin||[]).map(o=>`<li>${ctiRef(o.file)} <code class="id">${esc(o.pointer)}</code><br>${esc(o.text)}</li>`).join("")}</ul></details></article>`).join("")}</div>
      ${rows.length>lim?`<p><button type="button" class="export" data-ctif="cg:lim:${lim+CG_PAGE}">${esc(t("common.more",{n:nf(rows.length-lim)}))}</button></p>`:""}`:`<p class="empty">${esc(t("common.nothing"))}</p>`}`;
}
