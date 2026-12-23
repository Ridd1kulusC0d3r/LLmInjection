/* Timeline swimlanes: the same items as the chronology list (timelineItems in app.js, so every filter applies),
   laid out in lanes by actor or by case lane (case-coverage.json), month by month, with a month brush, bursts and
   quiet periods. On phones each lane folds into a compact card with a sparkline. The full list stays one toggle away.
   Loaded on first visit to the timeline; renderTimeline calls renderTimelineLanes(items). */
const TLL={view:"lanes",by:"actor",from:"",to:"",all:false,sel:null,cases:null,casesLoading:false};
const TLL_TOP=12;
(function tllStyle(){if(document.getElementById("tllStyle"))return;const s=document.createElement("style");s.id="tllStyle";s.textContent=`
.tll-bar{display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center;margin:6px 0 12px}
.tll-ov{position:relative;height:64px;margin:4px 0 2px;touch-action:none;cursor:crosshair;user-select:none}
.tll-ov svg{display:block;width:100%;height:100%}.tll-ov .sel{fill:var(--signal-soft);stroke:var(--signal);stroke-width:1}
.tll-ov .b{fill:var(--seq-2)}.tll-ov .b.burst{fill:var(--seq-4)}.tll-ov .quiet{fill:var(--rule-2);opacity:.55}
.tll-rng{display:grid;grid-template-columns:auto 1fr;gap:6px 10px;align-items:center;font:12px var(--mono);color:var(--ink-3);margin-bottom:6px}
.tll-rng input{width:100%;min-width:0}
.tll-sum{font-size:13px;color:var(--ink-2);margin:6px 0 12px}.tll-sum b{color:var(--ink)}
.tll-grid{display:grid;grid-template-columns:minmax(140px,220px) minmax(0,1fr) 48px;gap:0;border-top:1px solid var(--rule-2)}
.tll-grid>div{border-bottom:1px solid var(--rule-2);padding:5px 0;min-width:0}
.tll-name{font-size:13px;padding-right:10px!important;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.tll-n{font:600 12px var(--mono);text-align:right;color:var(--ink-3)}
.tll-row{display:grid;position:relative;align-items:center;min-height:22px}
.tll-row .q{position:absolute;top:0;bottom:0;background:var(--rule-2);opacity:.45}
.tll-c{all:unset;cursor:pointer;display:flex;align-items:center;justify-content:center;height:22px;position:relative}
.tll-c i{display:block;border-radius:50%;background:var(--seq-3)}.tll-c.burst i{box-shadow:0 0 0 2px var(--card),0 0 0 3.5px var(--seq-4)}
.tll-c[aria-pressed=true] i{background:var(--ink)}.tll-c:focus-visible{outline:2px solid var(--signal)}
.tll-axis{display:grid;font:12px var(--mono);color:var(--ink-3)}.tll-axis span{overflow:visible;white-space:nowrap}
.tll-pick{margin:16px 0;padding:12px 14px;border:1px solid var(--rule-2);border-radius:12px;background:var(--card)}
.tll-cards{display:none}
.tll-card{border-top:1px solid var(--rule-2);padding:10px 0}.tll-card summary{display:grid;grid-template-columns:minmax(0,1fr) auto auto;gap:10px;align-items:center;cursor:pointer;list-style:none}
.tll-card summary::-webkit-details-marker{display:none}.tll-card summary b{overflow:hidden;text-overflow:ellipsis;white-space:nowrap;font-size:14px}
.tll-card ul{margin:8px 0 0;padding:0;list-style:none}.tll-card li{padding:6px 0;border-top:1px dashed var(--rule-2);font-size:13px;cursor:pointer;overflow-wrap:anywhere}.tll-card li .id{margin-right:6px}
.tll-burst{font:600 12px var(--mono);color:var(--signal);background:var(--signal-soft);border-radius:var(--pill);padding:1px 6px;margin-left:6px}
@media(max-width:640px){.tll-grid,.tll-axis-wrap{display:none}.tll-cards{display:block}}
`;document.head.appendChild(s)})();
const tllMonth=d=>/^\d{4}-\d{2}/.test(d)?d.slice(0,7):"";
function tllSpan(a,b){const out=[];let[y,m]=a.split("-").map(Number);const[ey,em]=b.split("-").map(Number);while(y<ey||(y===ey&&m<=em)){out.push(`${y}-${String(m).padStart(2,"0")}`);if(++m>12){m=1;y++}}return out}
/* bursts: a month at or above max(3, mean + 2 sd) of its series; quiet: three or more empty months in a row */
function tllBursts(counts){const n=counts.length||1,mu=counts.reduce((a,b)=>a+b,0)/n,sd=Math.sqrt(counts.reduce((a,b)=>a+(b-mu)**2,0)/n),th=Math.max(3,mu+2*sd);return counts.map(c=>c>=th)}
function tllQuiet(counts){const out=[];let s=-1;counts.forEach((c,i)=>{if(!c){if(s<0)s=i}else{if(s>=0&&i-s>=3)out.push([s,i-1]);s=-1}});if(s>=0&&counts.length-s>=3)out.push([s,counts.length-1]);return out}
function tllHash(){const p=new URLSearchParams(location.hash.slice(1));TLL.view=p.get("tlv")==="list"?"list":"lanes";TLL.by=p.get("tlby")==="case"?"case":"actor";
  const r=(p.get("tlr")||"").split("..");if(r.length===2&&/^\d{4}-\d{2}$/.test(r[0])&&/^\d{4}-\d{2}$/.test(r[1])){TLL.from=r[0];TLL.to=r[1]}}
/* lane keys of one item: actors that conduct it (vulnerabilities inherit the actor of the campaign they were seen in), or its case lanes */
function tllLanesOf(items){
  const map=new Map(),name=new Map();
  if(TLL.by==="actor"){
    const conducts=new Map();state.graph.edges.forEach(e=>{if(e.relationship==="conducts"&&e.source.startsWith("ACTOR-"))(conducts.get(e.target)||conducts.set(e.target,[]).get(e.target)).push(e.source)});
    const seen=new Map();state.graph.edges.forEach(e=>{if(e.relationship==="observed-in")(seen.get(e.source)||seen.set(e.source,[]).get(e.source)).push(e.target)});
    items.forEach(({n})=>{const a=new Set(conducts.get(n.id)||[]);(seen.get(n.id)||[]).forEach(c=>(conducts.get(c)||[]).forEach(x=>a.add(x)));map.set(n.id,[...a])});
    state.graph.nodes.forEach(n=>{if(n.type==="actor")name.set(n.id,n.label)});
  }else{
    const lanes=TLL.cases?.lanes||[];
    lanes.forEach(l=>{name.set(l.id,caseTx(l.title));l.cases.forEach(c=>(map.get(c.id)||map.set(c.id,[]).get(c.id)).push(l.id))});
  }
  return{map,name};
}
function tllItemsHtml(list){return`<ul class="plain">${list.map(({n,date})=>`<li data-id="${esc(n.id)}"><span class="id">${esc(date)}</span> <span class="id">${esc(typeLabel(n.type))}</span> ${esc(n.label)}</li>`).join("")}</ul>`}
function renderTimelineLanes(items){
  const sec=$("#timeline"),hist=$("#tlHist"),list=$("#timelineList"),more=$("#tlMore");if(!sec||!list)return;
  let box=$("#tlLanes");
  if(!box){box=document.createElement("div");box.id="tlLanes";hist.before(box);tllHash();tllBind(box)}
  TLL.items=items;
  const seg=`<div class="tll-bar"><div class="chips seg" role="group" aria-label="${esc(t("tll.view.aria"))}">${["lanes","list"].map(v=>`<button type="button" class="chip${TLL.view===v?" on":""}" data-tlv="${v}" aria-pressed="${TLL.view===v}">${esc(t("tll.view."+v))}</button>`).join("")}</div>${TLL.view==="lanes"?`<div class="chips seg" role="group" aria-label="${esc(t("tll.by.aria"))}">${["actor","case"].map(v=>`<button type="button" class="chip${TLL.by===v?" on":""}" data-tlby="${v}" aria-pressed="${TLL.by===v}">${esc(t("tll.by."+v))}</button>`).join("")}</div>`:""}</div>`;
  const lanesOn=TLL.view==="lanes";
  hist.hidden=list.hidden=lanesOn;if(more&&lanesOn)more.hidden=true;
  if(!lanesOn){box.innerHTML=seg;return}
  if(TLL.by==="case"&&!TLL.cases){
    if(!TLL.casesLoading){TLL.casesLoading=true;fetch("case-coverage.json").then(r=>r.ok?r.json():null).catch(()=>null).then(d=>{TLL.cases=d||{lanes:[]};if(TLL.items)renderTimelineLanes(TLL.items);afterRender()})}
    box.innerHTML=seg+`<p class="note">${esc(t("common.loading"))}</p>`;return;
  }
  const dated=items.filter(x=>tllMonth(x.date)),undated=items.filter(x=>!tllMonth(x.date));
  if(!dated.length){box.innerHTML=seg+`<p class="empty">${esc(t("common.nothing"))}</p>`+(undated.length?`<div class="tll-pick"><b>${esc(t("tll.undated",{n:nf(undated.length)}))}</b>${tllItemsHtml(undated)}</div>`:"");return}
  const allM=dated.map(x=>tllMonth(x.date)).sort(),span=tllSpan(allM[0],allM[allM.length-1]);
  const last=span[span.length-1],def=span[Math.max(0,span.length-24)];
  let from=span.includes(TLL.from)?TLL.from:def,to=span.includes(TLL.to)?TLL.to:last;if(from>to)[from,to]=[to,from];
  TLL.span=span;TLL.cur=[from,to];
  const tot=span.map(m=>0),idx=new Map(span.map((m,i)=>[m,i]));dated.forEach(x=>tot[idx.get(tllMonth(x.date))]++);
  const burst=tllBursts(tot),quiet=tllQuiet(tot),i0=idx.get(from),i1=idx.get(to),M=span.slice(i0,i1+1);
  /* overview with the brush: all months, the selected window shaded */
  const W=span.length,mx=Math.max(1,...tot);
  const ov=`<div class="tll-ov" id="tllOv" role="img" aria-label="${esc(t("tll.ov.aria",{a:from,b:to}))}"><svg viewBox="0 0 ${W} 40" preserveAspectRatio="none">${quiet.map(([a,b])=>`<rect class="quiet" x="${a}" y="0" width="${b-a+1}" height="40"/>`).join("")}<rect class="sel" x="${i0}" y="0" width="${i1-i0+1}" height="40"/>${tot.map((c,i)=>c?`<rect class="b${burst[i]?" burst":""}" x="${i+.12}" y="${40-38*c/mx}" width=".76" height="${38*c/mx}"/>`:"").join("")}</svg></div>
    <div class="tll-rng"><label for="tllFrom">${esc(t("tll.from"))}</label><input type="range" id="tllFrom" min="0" max="${W-1}" value="${i0}" aria-valuetext="${esc(from)}"><label for="tllTo">${esc(t("tll.to"))}</label><input type="range" id="tllTo" min="0" max="${W-1}" value="${i1}" aria-valuetext="${esc(to)}"></div>
    <div class="chips seg" role="group" aria-label="${esc(t("tll.zoom"))}">${[["all",0],["y2",24],["y1",12],["m6",6]].map(([k,n])=>`<button type="button" class="chip${(n?(i1===W-1&&i1-i0+1===Math.min(n,W)):(i0===0&&i1===W-1))?" on":""}" data-tlz="${n}">${esc(t("tll.z."+k))}</button>`).join("")}</div>`;
  const bm=span.filter((m,i)=>burst[i]&&i>=i0&&i<=i1),qm=quiet.filter(([a,b])=>b>=i0&&a<=i1).map(([a,b])=>`${span[a]}–${span[b]}`);
  const inRange=dated.filter(x=>{const m=tllMonth(x.date);return m>=from&&m<=to});
  const sum=`<p class="tll-sum">${esc(t("tll.sum",{n:nf(inRange.length),all:nf(items.length),a:from,b:to}))} <b>${esc(t("tll.bursts"))}</b> ${esc(bm.map(m=>`${m} (${tot[idx.get(m)]})`).join(", ")||t("tll.none"))}. <b>${esc(t("tll.quiet"))}</b> ${esc(qm.join(", ")||t("tll.none"))}.</p>`+(undated.length?`<details class="tll-pick"><summary>${esc(t("tll.undated",{n:nf(undated.length)}))}</summary>${tllItemsHtml(undated)}</details>`:"");
  /* lanes */
  const{map,name}=tllLanesOf(items),lanes=new Map(),OTHER="@other";
  items.forEach(x=>{const ks=(map.get(x.n.id)||[]).filter(k=>name.has(k));(ks.length?ks:[OTHER]).forEach(k=>(lanes.get(k)||lanes.set(k,[]).get(k)).push(x))});
  const laneName=k=>k===OTHER?t(TLL.by==="actor"?"tll.other.actor":"tll.other.case"):name.get(k)||k;
  const order=[...lanes.keys()].sort((a,b)=>(a===OTHER)-(b===OTHER)||lanes.get(b).length-lanes.get(a).length||laneName(a).localeCompare(laneName(b)));
  const shown=TLL.all?order:[...order.filter(k=>k!==OTHER).slice(0,TLL_TOP),...(lanes.has(OTHER)?[OTHER]:[])];   /* the unattributed lane is always shown */
  const cols=`grid-template-columns:repeat(${M.length},minmax(0,1fr))`,step=Math.ceil(M.length/12);
  const qbands=quiet.map(([a,b])=>[Math.max(a,i0),Math.min(b,i1)]).filter(([a,b])=>a<=b);
  const lmx=Math.max(1,...order.flatMap(k=>{const c={};lanes.get(k).forEach(x=>{const m=tllMonth(x.date);if(m)c[m]=(c[m]||0)+1});return Object.values(c)}));
  const laneData=k=>{const c=span.map(()=>0);lanes.get(k).forEach(x=>{const m=tllMonth(x.date);if(m)c[idx.get(m)]++});return{c,b:tllBursts(c)}};
  const grid=shown.map(k=>{const{c,b}=laneData(k),nm=laneName(k),out=lanes.get(k).length-lanes.get(k).filter(x=>{const m=tllMonth(x.date);return m>=from&&m<=to}).length;
    return`<div class="tll-name" title="${esc(nm)}">${k!==OTHER&&k.includes("-")&&nodeById(k)?`<a href="#" data-id="${esc(k)}">${esc(nm)}</a>`:esc(nm)}</div><div class="tll-row" style="${cols}">${qbands.map(([a,bb])=>`<span class="q" style="left:${(100*(a-i0)/M.length).toFixed(2)}%;width:${(100*(bb-a+1)/M.length).toFixed(2)}%"></span>`).join("")}${M.map((m,j)=>{const n=c[i0+j];if(!n)return"<span></span>";const sz=(6+12*Math.sqrt(n/lmx)).toFixed(1),on=TLL.sel&&TLL.sel.k===k&&TLL.sel.m===m;
      return`<button type="button" class="tll-c${b[i0+j]?" burst":""}" data-tlc="${esc(k)}|${m}" aria-pressed="${!!on}" aria-label="${esc(t("tll.cell.aria",{l:nm,m,n:nf(n)}))}" title="${esc(m)}: ${n}"><i style="width:${sz}px;height:${sz}px"></i></button>`}).join("")}</div><div class="tll-n" title="${esc(t("tll.out",{n:nf(out)}))}">${nf(lanes.get(k).length)}</div>`}).join("");
  const axis=`<div class="tll-axis-wrap tll-grid" style="border-top:0"><div></div><div class="tll-axis" style="${cols}">${M.map((m,j)=>`<span>${j%step?"":esc(m.slice(2))}</span>`).join("")}</div><div></div></div>`;
  const cards=shown.map(k=>{const{c,b}=laneData(k),sub=c.slice(i0,i1+1),lst=lanes.get(k).filter(x=>{const m=tllMonth(x.date);return!m||(m>=from&&m<=to)}),nb=b.slice(i0,i1+1).filter(Boolean).length;
    return`<details class="tll-card"><summary><b>${esc(laneName(k))}${nb?`<span class="tll-burst">${esc(t("tll.burst.n",{n:nf(nb)}))}</span>`:""}</b>${spark(sub,90,22)}<span class="tll-n">${nf(lst.length)}/${nf(lanes.get(k).length)}</span></summary>${tllItemsHtml(lst)}${lst.length<lanes.get(k).length?`<p class="note">${esc(t("tll.out",{n:nf(lanes.get(k).length-lst.length)}))}</p>`:""}</details>`}).join("");
  let pick="";
  if(TLL.sel&&lanes.has(TLL.sel.k)){const xs=lanes.get(TLL.sel.k).filter(x=>tllMonth(x.date)===TLL.sel.m);if(xs.length)pick=`<div class="tll-pick" id="tllPick" aria-live="polite"><b>${esc(laneName(TLL.sel.k))} · ${esc(TLL.sel.m)}</b> <span class="note">${esc(t("tll.pick.n",{n:nf(xs.length)}))}</span>${tllItemsHtml(xs)}</div>`}
  const moreBtn=order.length>shown.length||TLL.all?`<p><button type="button" class="export" data-tlall>${esc(TLL.all?t("tll.fewer",{n:nf(TLL_TOP)}):t("tll.alllanes",{n:nf(order.length)}))}</button></p>`:"";
  box.innerHTML=seg+ov+sum+axis+`<div class="tll-grid">${grid}</div><div class="tll-cards">${cards}</div>`+moreBtn+pick+`<p class="note">${esc(t(TLL.by==="actor"?"tll.note.actor":"tll.note.case"))}</p>`;
}
function tllSet(i0,i1){const s=TLL.span;if(!s)return;i0=Math.max(0,Math.min(s.length-1,i0));i1=Math.max(0,Math.min(s.length-1,i1));if(i0>i1)[i0,i1]=[i1,i0];TLL.from=s[i0];TLL.to=s[i1];TLL.sel=null;patchHash({tlr:`${TLL.from}..${TLL.to}`});renderTimelineLanes(TLL.items);afterRender()}
function tllBind(box){
  box.addEventListener("click",e=>{
    const v=e.target.closest("[data-tlv]");if(v){TLL.view=v.dataset.tlv;patchHash({tlv:TLL.view==="list"?null:"list"});if(TLL.view==="list"){renderTimeline()}else renderTimelineLanes(TLL.items);afterRender();return}
    const b=e.target.closest("[data-tlby]");if(b){TLL.by=b.dataset.tlby;TLL.sel=null;patchHash({tlby:TLL.by==="case"?"case":null});renderTimelineLanes(TLL.items);afterRender();return}
    const z=e.target.closest("[data-tlz]");if(z){const n=+z.dataset.tlz,W=TLL.span.length;tllSet(n?Math.max(0,W-n):0,W-1);return}
    if(e.target.closest("[data-tlall]")){TLL.all=!TLL.all;renderTimelineLanes(TLL.items);afterRender();return}
    const c=e.target.closest("[data-tlc]");if(c){const[k,m]=c.dataset.tlc.split("|");TLL.sel=TLL.sel&&TLL.sel.k===k&&TLL.sel.m===m?null:{k,m};renderTimelineLanes(TLL.items);afterRender();$("#tllPick")?.scrollIntoView({block:"nearest"})}
  });
  box.addEventListener("change",e=>{if(e.target.id==="tllFrom"||e.target.id==="tllTo")tllSet(+$("#tllFrom").value,+$("#tllTo").value)});
  /* drag across the overview to pick a window */
  let drag=null;const at=e=>{const r=$("#tllOv").getBoundingClientRect();return Math.floor((e.clientX-r.left)/r.width*TLL.span.length)};
  box.addEventListener("pointerdown",e=>{if(!e.target.closest("#tllOv"))return;drag=at(e);e.target.closest("#tllOv").setPointerCapture?.(e.pointerId)});
  box.addEventListener("pointerup",e=>{if(drag===null)return;const a=drag;drag=null;const b=at(e);tllSet(Math.min(a,b),Math.max(a,b))});
}
