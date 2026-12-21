/* Detection coverage grid for the "Detecção e defesa" page: techniques x log sources, each cell the best maturity
   (N0-N4) of the detections in it. Data: detection-matrix.json (scripts/build_detection_matrix.py). Loaded on first
   visit; the existing detection list (renderDetection in spaces.js) and the log-source table stay one toggle away. */
const DM={view:"grid",sel:null,gaps:false};
const DM_VIEWS=["grid","list","logsrc"];
const dmLvl=lv=>lv?Math.min(4,1+["N0","N1","N2","N3","N4"].indexOf(lv)):0;   /* N0..N4 -> heat h1..h4 (N3 and N4 share the darkest) */
const dmCol=k=>t("dm.src."+k);
(function dmStyle(){if(document.getElementById("dmStyle"))return;const s=document.createElement("style");s.id="dmStyle";s.textContent=`
.dm-seg{margin:0 0 14px}.dm-grid td,.dm-grid th{text-align:center;padding:6px 4px}.dm-grid th[scope=row],.dm-grid td.dm-t{text-align:left;min-width:220px}
.dm-grid tbody th{text-transform:none;letter-spacing:0;font:inherit;font-size:14px}.dm-grid tbody tr.dm-sum th{font:600 12px var(--mono)}
.dm-grid thead th{font-size:11px;vertical-align:bottom;max-width:92px;white-space:normal;line-height:1.25}
.dm-cell{all:unset;cursor:pointer;box-sizing:border-box}.dm-cell:focus-visible{outline:2px solid var(--signal);outline-offset:2px}
.dm-cell .heat{min-width:44px}.dm-cell .heat small{font-weight:500;opacity:.85;margin-left:3px}.dm-cell[aria-pressed=true] .heat{outline:2px solid var(--ink);outline-offset:1px}
.dm-gap{display:inline-block;margin-left:6px;padding:1px 7px;border-radius:var(--pill);font:600 10px var(--mono);letter-spacing:.04em;background:var(--signal-soft);color:var(--signal)}
.dm-sum td,.dm-sum th{border-top:2px solid var(--rule);font:600 12px var(--mono)}.dm-rsum{font:12px var(--mono);color:var(--ink-3);white-space:nowrap}
.dm-legend{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 12px;font-size:12px}.dm-legend .heat{min-width:38px}
.dm-pick{margin:16px 0;padding:14px 16px;border:1px solid var(--rule-2);border-radius:12px;background:var(--card)}.dm-pick ul{margin:8px 0 0;padding-left:18px}.dm-pick li{margin:4px 0;cursor:pointer}
.dm-chk{display:inline-flex;gap:8px;align-items:center;font-size:14px;cursor:pointer}.dm-grid tbody th,.dm-grid thead th:first-child{position:sticky;left:0;background:var(--card);z-index:1}
@media(max-width:640px){.dm-grid th[scope=row]{min-width:140px;max-width:160px}.dm-grid tbody th{font-size:13px}}
.dm-tools{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 12px}
`;document.head.appendChild(s)})();
function dmHash(){const p=new URLSearchParams(location.hash.slice(1)),v=p.get("dv");DM.view=DM_VIEWS.includes(v)?v:"grid";DM.gaps=p.get("dgap")==="1"}
function dmCell(r,c){
  const x=r.cells[c];
  if(!x)return`<td><span class="heat h0" aria-label="${esc(t("dm.cell.none"))}">–</span></td>`;
  const on=DM.sel&&DM.sel.t===r.id&&DM.sel.c===c;
  return`<td><button type="button" class="dm-cell" data-dm="${esc(r.id)}|${esc(c)}" aria-pressed="${!!on}" aria-label="${esc(t("dm.cell.aria",{t:r.name,s:dmCol(c),lv:x.best,n:x.detections.length}))}"><span class="heat h${dmLvl(x.best)}">${esc(x.best)}<small>×${x.detections.length}</small></span></button></td>`;
}
function dmDetItem(id){
  const d=SP.dm.detections[id]||{};
  return`<li data-id="${esc(id)}"><span class="heat h${dmLvl(d.level)}">${esc(d.level||"?")}</span> <span class="id">${esc(id)}</span> ${esc(d.name||id)}</li>`;
}
function dmGrid(M){
  const cols=M.columns.map(c=>c.key),rows=M.rows.filter(r=>!DM.gaps||r.gap);
  const head=`<thead><tr><th scope="col">${esc(t("dm.th.tech"))}</th>${M.columns.map(c=>`<th scope="col" title="${esc(c.name)}">${esc(dmCol(c.key))}</th>`).join("")}<th scope="col">${esc(t("dm.th.row"))}</th></tr></thead>`;
  const body=rows.map(r=>`<tr><th scope="row"><a href="#" data-id="${esc(r.id)}"><b>${esc(r.name)}</b></a>${r.gap?`<span class="dm-gap" title="${esc(t("dm.gap.tip",{n:nf(r.events)}))}">${esc(t("dm.gap"))}</span>`:""}<br><span class="id">${esc(r.id)}</span></th>${cols.map(c=>dmCell(r,c)).join("")}<td class="dm-rsum">${esc(t("dm.rowsum",{n:nf(r.detections.length),s:nf(r.strong),c:nf(Object.keys(r.cells).length)}))}<br>${r.best?`<span class="heat h${dmLvl(r.best)}">${esc(r.best)}</span>`:"–"}</td></tr>`).join("");
  const foot=`<tr class="dm-sum"><th scope="row">${esc(t("dm.colsum"))}</th>${M.columns.map(c=>`<td title="${esc(t("dm.colsum.tip"))}">${nf(c.techniques)}<br><span class="id">${nf(c.detections)} · ${nf(c.strong)}</span></td>`).join("")}<td>${nf(M.summary.covered)}/${nf(M.summary.techniques)}</td></tr>`;
  return`<div class="table-wrap" tabindex="0"><table class="tbl dm-grid"><caption class="note">${esc(t("dm.caption"))}</caption>${head}<tbody>${body||`<tr><td colspan="${cols.length+2}" class="empty">${esc(t("common.nothing"))}</td></tr>`}${foot}</tbody></table></div>`;
}
function dmPick(M){
  if(!DM.sel)return"";
  const r=M.rows.find(x=>x.id===DM.sel.t),x=r?.cells[DM.sel.c];if(!x)return"";
  return`<div class="dm-pick" id="dmPick" role="region" aria-live="polite"><b>${esc(r.name)} × ${esc(dmCol(DM.sel.c))}</b> <span class="note">${esc(t("dm.pick.n",{n:nf(x.detections.length)}))}</span><ul>${x.detections.map(dmDetItem).join("")}</ul></div>`;
}
function dmLogsrc(M){
  return`<div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr><th>${esc(t("dm.ls.src"))}</th><th>${esc(t("dm.ls.need"))}</th><th>${esc(t("dm.ls.rule"))}</th><th>${esc(t("dm.ls.strong"))}</th><th>${esc(t("dm.ls.techs"))}</th></tr></thead><tbody>${M.columns.map(c=>`<tr><td><b>${esc(dmCol(c.key))}</b><br><span class="id">${esc(c.name)}</span></td><td>${nf(c.detections)}</td><td>${nf(c.rule)}</td><td>${nf(c.strong)}</td><td>${nf(c.techniques)}</td></tr>`).join("")}</tbody></table></div><p class="note">${esc(t("dm.ls.note"))}</p>`;
}
function dmCsv(M){
  const rows=[["technique","name","gap","best",...M.columns.map(c=>c.key),"detections"]];
  M.rows.forEach(r=>rows.push([r.id,r.name,r.gap,r.best||"",...M.columns.map(c=>r.cells[c.key]?`${r.cells[c.key].best} ${r.cells[c.key].detections.join(" ")}`:""),r.detections.join(" ")]));
  return rows.map(r=>r.map(v=>`"${String(v).replace(/"/g,'""')}"`).join(",")).join("\n");
}
function renderDetMatrix(){
  const sec=$("#detection"),list=$("#detBody");if(!sec||!list)return;
  let box=$("#dmBox");
  if(!box){box=document.createElement("div");box.id="dmBox";list.before(box);dmHash();
    box.addEventListener("click",e=>{
      const v=e.target.closest("[data-dv]");if(v){DM.view=v.dataset.dv;patchHash({dv:DM.view==="grid"?null:DM.view});renderDetMatrix();afterRender();return}
      const c=e.target.closest("[data-dm]");
      if(c){const[tq,s]=c.dataset.dm.split("|");DM.sel=DM.sel&&DM.sel.t===tq&&DM.sel.c===s?null:{t:tq,c:s};renderDetMatrix();afterRender();
        const x=SP.dm.rows.find(r=>r.id===tq)?.cells[s];if(DM.sel&&x&&x.detections.length===1)openNode(x.detections[0]);else $("#dmPick")?.scrollIntoView({block:"nearest"});return}
      if(e.target.closest("[data-dmcsv]")){const a=document.createElement("a");a.href=URL.createObjectURL(new Blob(["\ufeff"+dmCsv(SP.dm)],{type:"text/csv"}));a.download="detection-coverage-matrix.csv";a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)}
    });
    box.addEventListener("change",e=>{if(e.target.id==="dmGaps"){DM.gaps=e.target.checked;patchHash({dgap:DM.gaps?"1":null});renderDetMatrix();afterRender()}});
  }
  const M=SP.dm,seg=`<div class="chips seg dm-seg" role="group" aria-label="${esc(t("dm.view.aria"))}">${DM_VIEWS.map(v=>`<button type="button" class="chip${DM.view===v?" on":""}" data-dv="${v}" aria-pressed="${DM.view===v}">${esc(t("dm.view."+v))}</button>`).join("")}</div>`;
  list.hidden=DM.view!=="list";
  if(!M){box.innerHTML=seg+(DM.view==="list"?"":`<p class="note">${esc(t("dm.unavailable"))}</p>`);return}
  if(DM.view==="list"){box.innerHTML=seg;return}
  if(DM.view==="logsrc"){box.innerHTML=seg+dmLogsrc(M);return}
  const s=M.summary,lv=M.levels;
  const legend=`<div class="dm-legend" aria-label="${esc(t("dm.legend"))}">${["N0","N1","N2","N3"].map(l=>`<span><span class="heat h${dmLvl(l)}">${l}</span> ${esc(t("dm.lv."+l))} (${nf(l==="N3"?(lv.N3||0)+(lv.N4||0):lv[l]||0)})</span>`).join("")}<span><span class="heat h0">–</span> ${esc(t("dm.cell.none"))}</span></div>`;
  box.innerHTML=seg+`<div class="strip" style="grid-template-columns:repeat(3,1fr)">${stat(nf(s.covered)+"/"+nf(s.techniques),t("dm.stat.covered"))}${stat(nf(s.gaps),t("dm.stat.gaps"))}${stat(nf((lv.N2||0)+(lv.N3||0)+(lv.N4||0))+"/"+nf(s.detections),t("dm.stat.strong"))}</div>
    <p class="note">${esc(t("dm.rule"))}</p>
    <div class="dm-tools"><label class="dm-chk"><input type="checkbox" id="dmGaps"${DM.gaps?" checked":""}> ${esc(t("dm.onlygaps",{n:nf(s.gaps)}))}</label><button type="button" class="export" data-dmcsv>${esc(t("common.export"))}</button></div>
    ${legend}${dmGrid(M)}${dmPick(M)}${M.unmapped.length?`<div class="dm-pick"><b>${esc(t("dm.unmapped"))}</b><ul>${M.unmapped.map(dmDetItem).join("")}</ul></div>`:""}`;
}
