/* Indicators and warnings (data/indicators-warnings.json): signals that raise or lower each key judgment and PIR. */
const IW_ST={observed:()=>t("cti.st.observed"),partially:()=>t("cti.st.partially"),"not-observed":()=>t("cti.st.notobserved")};
const IW_DIR={raises:()=>t("cti.dir.raises"),lowers:()=>t("cti.dir.lowers")};
function renderIw(){
  const box=$("#iwBody");if(!box)return;const D=SP.cti?.iw;
  if(!D){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const f=CTI.f.iw,all=D.indicators;
  const rows=all.filter(r=>(!f.kj||r.kj.includes(f.kj))&&(!f.pir||r.pir.includes(f.pir))&&(!f.st||r.status===f.st)&&(!f.dir||r.direction===f.dir));
  const n=k=>all.filter(r=>r.status===k).length;
  const kj=f.kj&&ctiKj(f.kj);
  box.innerHTML=ctiHead(D.meta,"Indicadores e alertas (I&W)")+
    `<div class="kpis cti-kpis"><div><b>${nf(all.length)}</b><span>${esc(t("cti.iw.total"))}</span></div><div><b>${nf(n("observed"))}</b><span>${esc(IW_ST.observed())}</span></div><div><b>${nf(n("partially"))}</b><span>${esc(IW_ST.partially())}</span></div><div><b>${nf(n("not-observed"))}</b><span>${esc(IW_ST["not-observed"]())}</span></div><div><b>${nf(all.filter(r=>r.confidence==="baixa").length)}</b><span>${esc(t("cti.lowconf"))}</span></div></div>
    ${ctiChips("iw","kj",t("cti.kj"),ctiKjOpts())}${ctiChips("iw","pir","PIR",ctiPirOpts())}
    ${ctiChips("iw","st",t("cti.status"),Object.keys(IW_ST).map(k=>[k,IW_ST[k]()]))}${ctiChips("iw","dir",t("cti.direction"),Object.keys(IW_DIR).map(k=>[k,IW_DIR[k]()]))}
    ${kj?`<blockquote class="cti-kj"><b>${esc(kj.id)}</b> ${esc(kj.text)} <span class="id">${esc(kj.probability)} · ${esc(t("cti.conf"))}: ${esc(ctiConf(kj.confidence))}</span></blockquote>`:""}
    <p class="id">${esc(t("cti.shown",{n:nf(rows.length),total:nf(all.length)}))}</p>
    ${rows.length?`<div class="cti-list">${rows.map(r=>`<article class="pir cti-card st-${esc(r.status)}" id="${esc(r.id)}"><header><span class="id">${esc(r.id)}</span>
      <span class="tlb${r.direction==="raises"?" kev":""}">${r.direction==="raises"?"▲":"▼"} ${esc(IW_DIR[r.direction]?.()||r.direction)}</span>
      <span class="tlb${r.status==="observed"?" agent":""}">${esc(IW_ST[r.status]?.()||r.status)}</span>
      <span class="tlb">${esc(t("cti.conf"))}: ${esc(ctiConf(r.confidence))}</span></header>
      <h3>${esc(r.signal)}</h3>
      <p class="id">${ctiRefs(r.kj)} ${ctiRefs(r.pir)}</p>
      <dl class="facts"><dt>${esc(t("cti.iw.where"))}</dt><dd>${ctiRefs(r.observe?.feeds)}${r.observe?.logs?` · ${esc(r.observe.logs)}`:""}</dd>
      <dt>${esc(t("cti.evidence"))}</dt><dd>${ctiRefs(r.evidence)}</dd>
      ${(r.baseline||[]).length?`<dt>${esc(t("cti.iw.baseline"))}</dt><dd>${ctiRefs(r.baseline)}</dd>`:""}
      <dt>${esc(t("cti.checked"))}</dt><dd>${esc(r.last_checked)}</dd></dl>
      ${r.note?`<p class="note">${esc(r.note)}</p>`:""}</article>`).join("")}</div>`:`<p class="empty">${esc(t("common.nothing"))}</p>`}`;
}
