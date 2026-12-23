/* Sources page: a quality panel above the source registry, from sources-panel.json (scripts/build_source_panel.py).
   Admiralty grid (reliability x credibility), concentration (facts and relationships resting on one source, and the
   sources that carry the most), age since publication, sources behind "alta" confidence judgments, and the type and
   feed mix. A click on any cell or bar filters the list below through #sf=<kind>:<value>; the list keeps its own
   pagination and facets. Loaded on first visit (LAZY.js_src in app.js); renderSources in app.js calls in here. */
const SQ={key:""};
const sqRows=()=>{const P=state.srcPanel;if(!P?.rows)return[];if(SQ.rowsFor!==P){const c=P.cols;SQ.rows=P.rows.map(r=>Object.fromEntries(c.map((k,i)=>[k,r[i]])));SQ.rowsFor=P}return SQ.rows};
const sqSel=()=>new URLSearchParams(location.hash.slice(1)).get("sf")||"";
/* every clickable cell or bar is one predicate over the per-source rows */
const SQ_PRED={
  adm:v=>r=>r.rel+r.cred===v, rel:v=>r=>r.rel===v, cred:v=>r=>String(r.cred)===v,
  age:v=>r=>r.age===v, fam:v=>r=>r.family===v, role:v=>r=>r.role===v, feed:v=>r=>!!r.feed===(v==="1"),
  sole:v=>r=>v==="any"?r.sole>0:(r.sole_in||[]).includes(v), uncited:()=>r=>!r.cites, alta:v=>r=>r.alta>0&&(v==="any"||r.rel===v),
  src:v=>r=>r.id===v, top:v=>r=>sqTop(+v).some(x=>x.id===r.id)
};
function sqParse(sf){const i=sf.indexOf(":");return i<0?null:[sf.slice(0,i),sf.slice(i+1)]}
/* called by renderSources (app.js): the ids the panel filter keeps, or null when no panel filter is on */
function srcPanelIds(){
  const p=sqParse(sqSel());if(!p||!SQ_PRED[p[0]]||!state.srcPanel)return null;
  return new Set(sqRows().filter(SQ_PRED[p[0]](p[1])).map(r=>r.id));
}
const sqTop=n=>[...sqRows()].sort((a,b)=>b.cites-a.cites||b.sole-a.sole||a.id.localeCompare(b.id)).slice(0,n);
const sqLabel=(k,v)=>({adm:()=>"Admiralty "+v,rel:()=>t("sq.adm.rel")+" "+v,cred:()=>t("sq.adm.cred")+" "+v,age:()=>t("sq.age."+v),fam:()=>t("sq.fam."+v),role:()=>v,
  feed:()=>v==="1"?t("sq.feed.yes"):t("sq.feed.no"),sole:()=>v==="any"?t("sq.conc.sole"):t("sq.conc.sole.in",{ds:t("sq.ds."+v)}),uncited:()=>t("sq.conc.uncited"),
  alta:()=>v==="any"?t("sq.alta.short"):t("sq.alta.short")+" · "+t("sq.adm.rel")+" "+v,src:()=>nodeById(v)?.label||v,top:()=>t("sq.conc.top.n",{n:v})}[k]||(()=>v))();
const sqBtn=(sf,inner,cls,n)=>`<button type="button" class="${cls}${sqSel()===sf?" on":""}" data-sf="${esc(sf)}" aria-pressed="${sqSel()===sf}" title="${esc(t("sq.filter.hint",{n:nf(n)}))}">${inner}</button>`;
function sqBars(items,total){
  const max=Math.max(1,...items.map(x=>x.n));
  return`<div class="sq-bars">${items.map(x=>x.n?sqBtn(x.sf,`<span class="sq-bl">${esc(x.label)}</span><span class="sq-track"><i style="width:${(100*x.n/max).toFixed(1)}%"></i></span><span class="sq-bn">${nf(x.n)}${total?` <em>${nf(Math.round(100*x.n/total))}%</em>`:""}</span>`,"sq-bar",x.n):`<div class="sq-bar sq-zero"><span class="sq-bl">${esc(x.label)}</span><span class="sq-track"></span><span class="sq-bn">0</span></div>`).join("")}</div>`;
}
function sqGrid(P){
  const R=["A","B","C","D","E","F"],C=[1,2,3,4,5,6],max=Math.max(1,...Object.values(P.grid)),rowN=r=>C.reduce((s,c)=>s+(P.grid[r+c]||0),0),colN=c=>R.reduce((s,r)=>s+(P.grid[r+c]||0),0);
  return`<p class="id sq-axes">${esc(t("sq.adm.rel"))} ↓ · ${esc(t("sq.adm.cred"))} →</p><div class="table-wrap sq-gwrap" tabindex="0"><table class="sq-grid" aria-label="${esc(t("sq.adm"))}"><thead><tr><th scope="col"><span class="vh">${esc(t("sq.adm.rel"))}</span></th>${C.map(c=>`<th scope="col" title="${esc(t("sq.cred."+c))}">${colN(c)?sqBtn("cred:"+c,String(c),"sq-h",colN(c)):c}</th>`).join("")}<th scope="col">Σ</th></tr></thead>
    <tbody>${R.map(r=>`<tr><th scope="row" title="${esc(t("sq.rel."+r))}">${rowN(r)?sqBtn("rel:"+r,r,"sq-h",rowN(r)):r}</th>${C.map(c=>{const n=P.grid[r+c]||0,lvl=n?Math.min(4,1+Math.floor(4*n/max-1e-9)):0;
      return`<td class="sq-c h${lvl}">${n?sqBtn("adm:"+r+c,nf(n),"sq-cell",n):`<span class="sq-0" aria-label="${esc(r+c)}: 0">·</span>`}</td>`}).join("")}<td class="num id">${nf(rowN(r))}</td></tr>`).join("")}</tbody></table></div>
    <p class="note sq-legend">${R.map(r=>`<b>${r}</b> ${esc(t("sq.rel."+r))}`).join(" · ")}<br>${C.map(c=>`<b>${c}</b> ${esc(t("sq.cred."+c))}`).join(" · ")}</p>`;
}
function renderSourcePanel(){
  const box=$("#srcPanel"),P=state.srcPanel;if(!box)return;
  if(!P?.rows){box.innerHTML="";return}
  const sf=sqSel(),key=[sf,I18N.lang,P.meta.ref_day].join("|");if(SQ.key===key&&box.firstChild)return;SQ.key=key;
  const rows=sqRows(),N=rows.length,c=P.concentration,M=P.meta,top=sqTop(30),pct=(a,b)=>nf(Math.round(100*a/(b||1)));
  const ds=[...M.datasets,"relationships"],dsN=k=>k==="relationships"?[c.rels_single,c.rels]:[c.by_dataset[k].single,c.by_dataset[k].records];
  const soleIn=k=>rows.filter(r=>(r.sole_in||[]).includes(k)).length;
  const altaRel=["A","B","C","D","E","F"].map(r=>({sf:"alta:"+r,label:t("sq.adm.rel")+" "+r,n:rows.filter(x=>x.alta>0&&x.rel===r).length}));
  const topRow=(r,i)=>{const n=nodeById(r.id);return`<tr><td class="num id">${i+1}</td><td><b><a href="#" data-id="${esc(r.id)}">${esc(n?.label||r.id)}</a></b><br><span class="id">${esc(n?.data.publisher||"")} · ${esc(r.role)}</span></td><td class="id">${esc(r.rel+r.cred)}</td><td class="num">${nf(r.cites)}</td><td class="num">${nf(r.facts)}</td><td class="num">${nf(r.rels)}</td><td class="num">${nf(r.sole)}</td><td class="num">${nf(r.alta)}</td><td>${sqBtn("src:"+r.id,esc(t("sq.only")),"sq-mini",1)}</td></tr>`};
  const topTbl=list=>`<div class="table-wrap" tabindex="0"><table class="tbl sq-top"><thead><tr><th>#</th><th scope="col">${esc(t("sq.th.source"))}</th><th scope="col">Admiralty</th><th scope="col" class="num">${esc(t("sq.th.cites"))}</th><th scope="col" class="num">${esc(t("sq.th.facts"))}</th><th scope="col" class="num">${esc(t("sq.th.rels"))}</th><th scope="col" class="num">${esc(t("sq.th.sole"))}</th><th scope="col" class="num">${esc(t("sq.th.alta"))}</th><th scope="col"><span class="vh">${esc(t("sq.only"))}</span></th></tr></thead><tbody>${list.map(topRow).join("")}</tbody></table></div>`;
  const p=sqParse(sf),active=p&&SQ_PRED[p[0]]?srcPanelIds():null;
  box.innerHTML=`<section class="sq" aria-labelledby="sqTitle"><h3 class="sect" id="sqTitle">${esc(t("sq.title"))}</h3>
    <p class="note">${esc(t("sq.sub",{n:nf(N),date:M.ref_day}))}</p>
    <div class="sq-panels">
      <div class="sq-p sq-adm"><h4>${esc(t("sq.adm"))}</h4>${sqGrid(P)}</div>
      <div class="sq-p sq-conc"><h4>${esc(t("sq.conc"))}</h4>
        <div class="strip sq-kpi">${stat(pct(c.facts_single,c.facts)+"%",t("sq.conc.facts",{s:nf(c.facts_single),n:nf(c.facts)}))}${stat(pct(c.rels_single,c.rels)+"%",t("sq.conc.rels",{s:nf(c.rels_single),n:nf(c.rels)}))}</div>
        ${sqBars(ds.map(k=>({sf:"sole:"+k,label:t("sq.ds."+k)+" · "+t("sq.conc.of",{s:nf(dsN(k)[0]),n:nf(dsN(k)[1])}),n:soleIn(k)})))}
        <p class="note">${esc(t("sq.conc.bars"))}</p>
        ${sqBars([{sf:"sole:any",label:t("sq.conc.sole"),n:c.sources_sole},{sf:"uncited:1",label:t("sq.conc.uncited"),n:c.uncited}],N)}</div>
      <div class="sq-p sq-age"><h4>${esc(t("sq.age"))}</h4>${sqBars(M.age_buckets.map(k=>({sf:"age:"+k,label:t("sq.age."+k),n:P.ages[k]})),N)}<p class="note">${esc(t("sq.age.note",{date:M.ref_day}))}</p></div>
      <div class="sq-p sq-alta"><h4>${esc(t("sq.alta"))}</h4><div class="strip sq-kpi">${stat(nf(P.alta.sources),t("sq.alta.sub",{j:nf(P.alta.judgments)}))}</div>${sqBars([{sf:"alta:any",label:t("sq.alta.short"),n:P.alta.sources},...altaRel],P.alta.sources)}</div>
      <div class="sq-p sq-mix"><h4>${esc(t("sq.mix"))}</h4>${sqBars(M.families.map(k=>({sf:"fam:"+k,label:t("sq.fam."+k),n:P.families[k]})),N)}
        <details><summary class="id">${esc(t("sq.roles"))}</summary>${M.families.map(f=>`<p class="sq-roles"><b>${esc(t("sq.fam."+f))}</b> ${M.roles[f].map(r=>{const n=rows.filter(x=>x.role===r).length;return sqBtn("role:"+r,`${esc(r)} <b>${nf(n)}</b>`,"chip",n)}).join(" ")}</p>`).join("")}</details>
        ${sqBars([{sf:"feed:1",label:t("sq.feed.yes"),n:P.feed},{sf:"feed:0",label:t("sq.feed.no"),n:N-P.feed}],N)}<p class="note">${esc(t("sq.feed.note",{n:nf(M.feed_hosts)}))}</p></div>
    </div>
    <h4 class="sq-toph">${esc(t("sq.conc.top"))}</h4><p class="note">${esc(t("sq.conc.top.note"))}</p>
    ${topTbl(top.slice(0,10))}<details class="sq-more"><summary>${esc(t("sq.conc.more",{n:nf(top.length-10)}))}</summary>${topTbl(top.slice(10))}</details>
    <p class="sq-top-f">${sqBtn("top:10",esc(t("sq.conc.top.n",{n:10})),"chip",10)} ${sqBtn("top:30",esc(t("sq.conc.top.n",{n:30})),"chip",30)}</p>
    ${active?`<div class="chips filters sq-on" role="status"><span class="chip on">${esc(t("sq.filter",{label:sqLabel(p[0],p[1]),n:nf(active.size)}))}</span><button type="button" class="chip on" data-sf="">${esc(t("sq.clear"))} ✕</button></div>`:""}
  </section>`;
  box.querySelectorAll("[data-sf]").forEach(b=>b.onclick=()=>{const v=b.dataset.sf;patchHash({sf:v&&v!==sqSel()?v:null,sp:null});renderSources();afterRender();
    if(v)requestAnimationFrame(()=>$("#sourceList").scrollIntoView({block:"start",behavior:"smooth"}))});
}

/* Opt-in list of sources NOT read in the original: research-queue leads (secondary coverage, claims, catalogs) from
   unverified-sources.json (scripts/build_source_panel.py --unverified). Hidden by default; #unv=1 shows it, each row
   marked "not verified". Nothing here backs a record in data/. */
const UV={limit:60,q:""};
const uvOn=()=>new URLSearchParams(location.hash.slice(1)).get("unv")==="1";
function renderUnverified(){
  const box=$("#unverifiedList");if(!box)return;
  const n=state.srcPanel?.meta?.unverified;if(!n){box.innerHTML="";return}
  const on=uvOn();
  const head=`<section class="uv" aria-labelledby="uv-h"><h3 class="sect" id="uv-h">${esc(t("uv.title"))} <span class="id">${nf(n)}</span></h3><p class="note">${esc(t("uv.note"))}</p>
    <p><button type="button" class="chip${on?" on":""}" data-uv aria-pressed="${on}">${esc(on?t("uv.hide"):t("uv.show",{n:nf(n)}))}</button></p>`;
  if(!on){box.innerHTML=head+"</section>";box.querySelector("[data-uv]").onclick=()=>{patchHash({unv:"1"});renderUnverified();afterRender()};return}
  if(!state.unv){box.innerHTML=head+`<p class="note">${esc(t("common.loading"))}</p></section>`;need(["unv"]).then(()=>{renderUnverified();afterRender()});box.querySelector("[data-uv]").onclick=()=>{patchHash({unv:null});renderUnverified();afterRender()};return}
  const U=state.unv,c=U.cols,rows=U.rows.map(r=>Object.fromEntries(c.map((k,i)=>[k,r[i]])));
  const q=UV.q.trim().toLowerCase(),hit=q?rows.filter(r=>(r.title+" "+r.url+" "+r.summary).toLowerCase().includes(q)):rows;
  const host=u=>{try{return new URL(u).host.replace(/^www\./,"")}catch(_){return""}};
  box.innerHTML=head+`<p><label class="uv-q">${esc(t("uv.search"))} <input type="search" value="${esc(UV.q)}" data-uvq></label> <span class="id">${nf(hit.length)}</span></p>
    <div class="src uv-list">${hit.slice(0,UV.limit).map(r=>`<div class="it uv-it"><div class="grade uv-badge" title="${esc(t("uv.badge.title"))}">?</div><div><h3><a class="out" href="${esc(r.url)}" rel="noopener nofollow">${esc(r.title||r.url)}</a></h3><p><span class="xev xev-not-found">${esc(t("uv.badge"))}</span> ${esc(host(r.url))} · ${esc(r.kind)}${r.published?" · "+esc(r.published):""} · <span class="id">${esc(r.id)}</span></p>${r.summary?`<p class="note">${esc(r.summary)}</p>`:""}</div></div>`).join("")}</div>
    ${hit.length>UV.limit?`<p><button type="button" class="export" data-uvmore>${esc(t("common.more",{n:nf(hit.length-UV.limit)}))}</button></p>`:""}</section>`;
  box.querySelector("[data-uv]").onclick=()=>{patchHash({unv:null});renderUnverified();afterRender()};
  const inp=box.querySelector("[data-uvq]");inp.oninput=()=>{UV.q=inp.value;UV.limit=60;clearTimeout(UV.tm);UV.tm=setTimeout(()=>{renderUnverified();const i=$("[data-uvq]");if(i){i.focus();i.setSelectionRange(i.value.length,i.value.length)}},200)};
  box.querySelector("[data-uvmore]")?.addEventListener("click",()=>{UV.limit+=120;renderUnverified();afterRender()});
}
