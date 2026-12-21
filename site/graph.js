/* Intelligence graph, read as threat intelligence. Loaded on first visit to the tab (LAZY.js_graph in app.js).
   It starts from a question, not from the whole graph: pivot on one entity (the search box, #tab=graph&node=ID or
   focus=ID, otherwise the most-linked actor) and follow the defender path in layers, left to right:
   actor (Quem) → campaign / incident (Evidência) → tool / model (Capacidade) → vulnerability (Fraqueza) →
   technique (Como) → detection / test case (Detectar) → control / framework (Mitigar).
   Nodes inside each layer are ordered by barycenter sweeps to cut crossings. Overview mode aggregates: the top N per
   type by links, the rest in a "+N" bucket, bucket edges summed with their count.
   Edge colour = relationship type and line style = evidence_status, both from data/relationships.json (graph-site.json
   carries them); node size = linked records (sources not counted). The insight panel only counts what the graph holds:
   the focus's relationships and evidence, coverage gaps (techniques in view linked to campaigns or incidents with no
   detection at maturity N2 or above, detections.json maturity_level) and a shortest path (breadth-first, no sources).
   Phones get an adjacency list grouped by relationship; the diagram is one tap away. */
const GX={idx:null,inited:false,caps:{},showSvg:false,lay:null,ctx:null};
const GR_RANK={actor:0,campaign:1,incident:1,tool:2,model:2,vulnerability:3,technique:4,detection:5,"test-case":5,control:6,framework:6,source:7};
const GR_COL=["gr.col.who","gr.col.evidence","gr.col.capability","gr.col.weakness","gr.col.how","gr.col.detect","gr.col.mitigate","gr.col.sources"];
/* label type: the graph reads at 13.5px, never below the 13px floor for graph labels (QA V-01) */
const GR_FS=13.5,GR_LH=16.5;
/* "best source" (QA C-07): nearest to the fact first. A primary or first-party report (vendor or lab research, an
   advisory, an incident disclosure, the project's own repository) ranks before secondary reporting (journalism, secondary
   analysis), which ranks before an aggregator or catalog (MITRE ATLAS, OWASP lists, vulnerability databases, package
   registries). Grade, then Admiralty reliability, break ties. The role is the source's role in data/sources.json. */
const GR_SRC_SECONDARY=new Set(["journalism","news","secondary-analysis","threat-landscape"]);
const GR_SRC_CATALOG=new Set(["aggregator","canonical-framework","canonical-framework-release","canonical-taxonomy","community-taxonomy","taxonomy-reference",
  "vulnerability-database","vulnerability-catalog","vulnerability-scoring","package-registry","container-registry","malicious-package-feed",
  "curated-defence-catalog","control-framework","community-detection-rules","cti-interchange-standard","testing-standard","runtime-control-standard",
  "supply-chain-provenance-standard","secure-ai-framework","research-benchmark","threat-modeling-library"]);
const GR_SRC_TIER=["primary","secondary","catalog"];
const grSrcTier=n=>{const r=n?.data?.role||"";return GR_SRC_CATALOG.has(r)?2:GR_SRC_SECONDARY.has(r)?1:0};
const GR_REL={conducts:"conducts",uses:"uses",demonstrates:"demonstrates","uses-tool":"tool",detects:"detects","mitigated-by":"mitigated",validates:"validates","observed-in":"observedin","sourced-by":"sourced"};
const GR_EV={observed:5,demonstrated:4,reported:3,assessed:2,claimed:1,disputed:0};
const GR_GRADE=g=>"ABCDEF".indexOf(g||"F");
const grMat=m=>{const x=String(m||"").match(/\d+/);return x?+x[0]:-1};
const grRel=r=>GR_REL[r]||"other";
const grRank=ty=>GR_RANK[ty]??4; /* an unknown type reads as "how" */
const grIsMobile=()=>matchMedia("(max-width:640px)").matches;

/* ---------- index: adjacency, degree (sources not counted) and the best detection maturity per technique or tool */
function grIndex(){
  if(GX.idx&&GX.idx.g===state.graph)return GX.idx;
  const byId=new Map(state.graph.nodes.map(n=>[n.id,n])),adj=new Map(),deg=new Map(),det=new Map();
  for(const e of state.graph.edges){
    if(!byId.has(e.source)||!byId.has(e.target))continue;
    (adj.get(e.source)||adj.set(e.source,[]).get(e.source)).push({e,o:e.target,out:true});
    (adj.get(e.target)||adj.set(e.target,[]).get(e.target)).push({e,o:e.source,out:false});
    if(e.relationship!=="sourced-by"){deg.set(e.source,(deg.get(e.source)||0)+1);deg.set(e.target,(deg.get(e.target)||0)+1)}
    if(e.relationship==="detects"&&byId.get(e.source).type==="detection"){const m=grMat(byId.get(e.source).data.maturity_level);if(m>(det.get(e.target)??-1))det.set(e.target,m)}
  }
  const actors=state.graph.nodes.filter(n=>n.type==="actor").sort((a,b)=>(deg.get(b.id)||0)-(deg.get(a.id)||0)||a.label.localeCompare(b.label));
  return GX.idx={g:state.graph,byId,adj,deg,det,top:actors[0]?.id||state.graph.nodes[0]?.id};
}
const grDeg=id=>GX.idx.deg.get(id)||0;
const grNode=id=>GX.idx.byId.get(id);
/* the pivot: focus=ID or node=ID from the URL when it exists, otherwise the most-linked actor */
const grFocus=()=>G.focus&&grNode(G.focus)?G.focus:GX.idx.top;
const grPathEnds=()=>{const p=(G.path||"").split("~");return p.length===2&&grNode(p[0])&&grNode(p[1])?p:null};

/* ---------- which records are in the view */
function grViewSet(){
  const {byId,adj}=GX.idx,pool=new Set(visibleNodes().map(n=>n.id)),ok=id=>{const n=byId.get(id);return!!n&&!G.hidden.has(n.type)&&pool.has(id)};
  if(G.mode==="overview")return new Set([...pool].filter(ok));
  const f=grFocus(),keep=new Set([f]);
  if(G.depth==="chain"){
    /* defender chain: everything reachable from the pivot by always moving one way through the layers,
       down to techniques, detections and controls, and up to the evidence and the actors behind it */
    for(const dir of[1,-1]){let fr=[f];const seen=new Set([f]);
      while(fr.length){const nx=[];for(const x of fr){const r=grRank(byId.get(x).type);
        for(const{o}of adj.get(x)||[]){if(seen.has(o)||!ok(o))continue;const ro=grRank(byId.get(o).type);if(dir>0?ro>r:ro<r){seen.add(o);keep.add(o);nx.push(o)}}}fr=nx}}
  }else{let fr=[f];for(let h=0;h<+G.depth;h++){const nx=[];for(const x of fr)for(const{o}of adj.get(x)||[])if(!keep.has(o)&&ok(o)){keep.add(o);nx.push(o)}fr=nx}}
  return keep;
}
/* shortest chain of relationships between two records; sources are never a step in between */
function grShortest(a,b){
  const{adj,byId}=GX.idx;if(!byId.has(a)||!byId.has(b))return null;if(a===b)return[];
  const prev=new Map([[a,null]]);let fr=[a];
  while(fr.length&&!prev.has(b)){const nx=[];for(const x of fr)for(const{e,o}of adj.get(x)||[]){
    if(prev.has(o))continue;if(o!==b&&byId.get(o).type==="source")continue;prev.set(o,{x,e});nx.push(o)}fr=nx}
  if(!prev.has(b))return null;
  const steps=[];for(let c=b;prev.get(c);c=prev.get(c).x)steps.unshift({from:prev.get(c).x,to:c,e:prev.get(c).e});return steps;
}
/* coverage gaps: techniques in the view linked to a campaign or incident in the view, with no detection at N2 or above */
function grGaps(set){
  const{adj,byId,det}=GX.idx,out=[];
  for(const id of set){const n=byId.get(id);if(n.type!=="technique")continue;
    const ev=(adj.get(id)||[]).filter(x=>set.has(x.o)&&["campaign","incident"].includes(byId.get(x.o).type)&&["uses","demonstrates"].includes(x.e.relationship));
    const m=det.get(id)??-1;if(ev.length&&m<2)out.push({id,n,ev:new Set(ev.map(x=>x.o)).size,m})}
  return out.sort((a,b)=>b.ev-a.ev||a.n.label.localeCompare(b.n.label));
}

/* ---------- layout: layers, buckets, barycenter ordering, wrapped labels */
function grMeasure(s){
  if(!GX.ctx){GX.ctx=document.createElement("canvas").getContext("2d");GX.ctx.font=`${GR_FS}px ${getComputedStyle(document.body).fontFamily}`}
  return GX.ctx.measureText(s).width;
}
function grWrap(s,max){const lines=[];let cur="";for(const w of String(s).split(/\s+/)){const nx=cur?cur+" "+w:w;if(!cur||grMeasure(nx)<=max)cur=nx;else{lines.push(cur);cur=w}}if(cur)lines.push(cur);return lines}
/* overview: at most two lines, the second cut with an ellipsis; the full name stays in the node's tooltip */
function grWrap2(s,max){const l=grWrap(s,max);if(l.length<=2&&l.every(x=>grMeasure(x)<=max))return l;let b=l.slice(1).join(" ");while(b.length>1&&grMeasure(b+"…")>max)b=b.slice(0,-1);return[l[0],b.trimEnd()+"…"]}
function grLayout(set){
  const{byId,adj}=GX.idx,ov=G.mode==="overview",cap=ov?8:14,f=ov?null:grFocus(),pe=grPathEnds(),steps=pe?grShortest(pe[0],pe[1]):null;
  const must=new Set([f,G.sel,...(steps||[]).flatMap(s=>[s.from,s.to])].filter(Boolean));
  if(steps)steps.forEach(s=>{set.add(s.from);set.add(s.to)});
  /* rank inside a type: links to other records in this view, then links overall */
  const inView=new Map();for(const id of set)inView.set(id,(adj.get(id)||[]).filter(x=>set.has(x.o)).length);
  const groups=new Map();for(const id of set){const ty=byId.get(id).type;(groups.get(ty)||groups.set(ty,[]).get(ty)).push(id)}
  const disp=new Map(),items=new Map();
  for(const[ty,ids]of groups){
    ids.sort((a,b)=>must.has(b)-must.has(a)||inView.get(b)-inView.get(a)||grDeg(b)-grDeg(a)||byId.get(a).label.localeCompare(byId.get(b).label));
    const c=GX.caps[ty]??cap,top=ids.filter((id,i)=>i<c||must.has(id)),rest=ids.filter(id=>!top.includes(id));
    top.forEach(id=>{disp.set(id,id);items.set(id,{id,ty,n:byId.get(id)})});
    if(rest.length){const bid="+"+ty;rest.forEach(id=>disp.set(id,bid));items.set(bid,{id:bid,ty,bucket:rest.length,members:rest})}
  }
  /* edges: real records one by one; anything touching a bucket summed per pair */
  const edges=[],agg=new Map();
  for(const id of set)for(const{e,o,out}of adj.get(id)||[]){
    if(!out||!set.has(o))continue;const a=disp.get(e.source),b=disp.get(e.target);if(!a||!b||a===b)continue;
    if(a[0]!=="+"&&b[0]!=="+")edges.push({a,b,e});
    else{const k=a+"|"+b,x=agg.get(k)||agg.set(k,{a,b,n:0,rels:{}}).get(k);x.n++;x.rels[e.relationship]=(x.rels[e.relationship]||0)+1}
  }
  /* layers: one column per rank, types stacked in TYPE_ORDER inside it */
  const ranks=[...new Set([...items.values()].map(x=>grRank(x.ty)))].sort((a,b)=>a-b);
  const cols=ranks.map(r=>({r,groups:TYPE_ORDER.concat([...groups.keys()].filter(x=>!TYPE_ORDER.includes(x))).filter(ty=>groups.has(ty)&&grRank(ty)===r).map(ty=>({ty,total:groups.get(ty).length,ids:[...items.values()].filter(x=>x.ty===ty).map(x=>x.id)}))}));
  const colOf=new Map();cols.forEach((c,i)=>c.groups.forEach(g=>g.ids.forEach(id=>colOf.set(id,i))));
  const nb=new Map(),link=(a,b)=>{(nb.get(a)||nb.set(a,[]).get(a)).push(b);(nb.get(b)||nb.set(b,[]).get(b)).push(a)};
  edges.forEach(x=>link(x.a,x.b));agg.forEach(x=>link(x.a,x.b));
  /* barycenter: a node's position is the mean of its neighbours' positions; two sweeps each way, buckets stay last */
  const pos=new Map(),place=()=>cols.forEach(c=>{const all=c.groups.flatMap(g=>g.ids);all.forEach((id,i)=>pos.set(id,(i+.5)/all.length))});
  place();
  for(let s=0;s<4;s++){const order=s%2?[...cols.keys()].reverse():[...cols.keys()];
    for(const ci of order){const c=cols[ci];for(const g of c.groups){
      const bc=id=>{const ns=(nb.get(id)||[]).filter(o=>(s%2?colOf.get(o)>ci:colOf.get(o)<ci));return ns.length?ns.reduce((t,o)=>t+pos.get(o),0)/ns.length:pos.get(id)};
      const real=g.ids.filter(id=>id[0]!=="+"),bk=g.ids.filter(id=>id[0]==="+"),w=new Map(real.map(id=>[id,bc(id)]));
      g.ids=[...real.sort((a,b)=>w.get(a)-w.get(b)),...bk]}
      const all=c.groups.flatMap(g=>g.ids);all.forEach((id,i)=>pos.set(id,(i+.5)/all.length))}}
  /* geometry */
  const wrap=ov?160:190,gap=ov?52:60,top=58,rOf=x=>x.bucket?8:Math.min(11,4+Math.sqrt(grDeg(x.id))*1.15);
  let cx=26;const colX=[];
  for(const c of cols){
    let maxW=0;
    for(const g of c.groups)for(const id of g.ids){const it=items.get(id);
      it.r=rOf(it);
      const lab=it.bucket?t("gr.more",{n:nf(it.bucket)}):it.n.label;
      it.lines=it.bucket?[lab]:ov?grWrap2(lab,wrap):grWrap(lab,wrap);
      it.tw=Math.max(...it.lines.map(grMeasure));maxW=Math.max(maxW,it.tw)}
    for(const g of c.groups)maxW=Math.max(maxW,grMeasure(`${typeLabel(g.ty)} · ${g.total}`)*.9-17);
    maxW=Math.max(maxW,grMeasure(t(GR_COL[c.r]||GR_COL[4]))*.95-9);
    colX.push(cx);c.x=cx;c.w=17+maxW;cx+=c.w+gap;
  }
  const W=cx-gap+26;let H=0;
  for(const c of cols){let y=0;c.rows=[];
    for(const g of c.groups){c.rows.push({head:g,y:y+14});y+=26;
      for(const id of g.ids){const it=items.get(id),h=Math.max(it.r*2+8,it.lines.length*GR_LH+9);it.x=c.x;it.y=y+h/2;it.col=cols.indexOf(c);y+=h}
      y+=10}
    c.h=y;H=Math.max(H,y)}
  for(const c of cols){const off=(H-c.h)/2;c.rows.forEach(r=>r.y+=top+off);c.groups.forEach(g=>g.ids.forEach(id=>items.get(id).y+=top+off))}
  return{items,edges,agg:[...agg.values()],cols,W,H:H+top+20,set,steps,disp};
}

/* ---------- drawing */
const grLeft=it=>it.x-it.r-3;
const grRight=it=>it.x+it.r+7+it.tw+5;
function grCurve(a,b){
  if(a.col===b.col){const x=grLeft(a),y1=a.y,y2=b.y,dx=Math.min(70,18+Math.abs(y2-y1)*.25);return`M${grLeft(a)} ${y1}C${x-dx} ${y1} ${x-dx} ${y2} ${grLeft(b)} ${y2}`}
  const[l,r]=a.col<b.col?[a,b]:[b,a],x1=grRight(l),x2=grLeft(r),dx=Math.max(30,(x2-x1)*.5);
  return`M${x1.toFixed(1)} ${l.y.toFixed(1)}C${(x1+dx).toFixed(1)} ${l.y.toFixed(1)} ${(x2-dx).toFixed(1)} ${r.y.toFixed(1)} ${x2.toFixed(1)} ${r.y.toFixed(1)}`;
}
const grRelLabel=r=>tOr("rel."+r,r);
function grEdgeTitle(x){
  const e=x.e,a=grNode(e.source),b=grNode(e.target);
  return`${a.label} — ${grRelLabel(e.relationship)} → ${b.label}\n${t("evid.label")}: ${e.evidence_status?evLabel(e.evidence_status):t("gr.ev.none")} · ${t("gr.conf")}: ${confLabel(e.confidence)} · ${t("gr.side.sources",{n:nf((e.evidence_sources||[]).length)})}`;
}
function grSvg(L){
  const pathKeys=new Set((L.steps||[]).map(s=>[s.from,s.to].sort().join("|"))),onPath=new Set((L.steps||[]).flatMap(s=>[s.from,s.to]));
  const gaps=new Set(grGaps(L.set).map(g=>g.id)),f=G.mode==="overview"?null:grFocus();
  const heads=L.cols.map((c,i)=>`<text class="gcol" x="${c.x-8}" y="22">${esc(t(GR_COL[c.r]||GR_COL[4]))}</text><line class="gcol-rule" x1="${c.x-8}" x2="${c.x+c.w}" y1="32" y2="32"/>`+
    c.rows.map(r=>`<text class="ghead" x="${c.x-8}" y="${r.y.toFixed(1)}">${esc(typeLabel(r.head.ty))} · ${esc(nf(r.head.total))}</text>`).join("")).join("");
  const es=L.edges.map(x=>{const a=L.items.get(x.a),b=L.items.get(x.b),ev=x.e.evidence_status||"none",p=pathKeys.has([x.a,x.b].sort().join("|"));
    return`<path class="edge r-${grRel(x.e.relationship)} ev-${esc(ev)}${p?" path":""}" data-a="${esc(x.a)}" data-b="${esc(x.b)}" d="${grCurve(a,b)}"><title>${esc(grEdgeTitle(x))}</title></path>`}).join("");
  const ag=L.agg.map(x=>{const a=L.items.get(x.a),b=L.items.get(x.b),top=Object.entries(x.rels).sort((p,q)=>q[1]-p[1]),d=grCurve(a,b),w=Math.min(2,1+Math.log2(x.n+1)*.25);
    const[l,r]=a.col<=b.col?[a,b]:[b,a],mx=(grRight(l)+grLeft(r))/2,my=(l.y+r.y)/2;
    const ttl=`${t("gr.agg.title",{n:nf(x.n)})}: ${top.map(([k,v])=>`${grRelLabel(k)} ${nf(v)}`).join(", ")}`;
    return`<g class="eagg"><path class="edge agg" data-a="${esc(x.a)}" data-b="${esc(x.b)}" d="${d}" style="stroke-width:${w.toFixed(1)}"><title>${esc(ttl)}</title></path>${x.n>1&&a.col!==b.col?`<text class="ecount" x="${mx.toFixed(1)}" y="${(my+3.5).toFixed(1)}" text-anchor="middle">${esc(nf(x.n))}</text>`:""}</g>`}).join("");
  let k=0;
  const ns=[...L.items.values()].map(it=>{
    const isF=it.id===f,gap=gaps.has(it.id)||(it.bucket&&it.ty==="technique"&&it.members.some(m=>gaps.has(m)));
    const cls=`node t-${esc(it.ty)}${it.bucket?" bucket":""}${isF?" focus":""}${gap?" is-gap":""}${onPath.has(it.id)?" onpath":""}`;
    const d=it.n?.data||{},name=it.bucket?t("gr.more.title",{n:nf(it.bucket),type:typeLabel(it.ty)}):`${it.n.label} (${typeLabel(it.ty)}, ${d.confidence?confLabel(d.confidence):t("conf.notrated")}, ${t("gr.deg",{n:nf(grDeg(it.id))})}${gaps.has(it.id)?", "+t("gr.gap.mark"):""})`;
    const y0=-(it.lines.length-1)*GR_LH/2,lh=it.lines.length*GR_LH;
    const glyph=it.bucket?`<circle class="bk" r="${it.r}"/><text class="bkn" y="3" text-anchor="middle">+</text>`:`<g class="glyph">${confShape(d.confidence,0,0,it.r)}</g>`;
    return`<g class="${cls}" data-nid="${esc(it.id)}" data-col="${it.col}" tabindex="${k++===0?0:-1}" role="button" aria-pressed="false" aria-label="${esc(name)}" transform="translate(${it.x.toFixed(1)} ${it.y.toFixed(1)})"><title>${esc(name)}</title>`+
      `<rect class="hit" x="${-it.r-5}" y="${Math.min(-it.r,y0-GR_LH*.7)-3}" width="${it.r*2+14+it.tw}" height="${Math.max(it.r*2,lh)+6}" rx="7"/>`+
      /* the pivot wears a dark halo and ring; red stays for coverage gaps only (QA F-09) */
      `${isF?`<circle class="halo" r="${it.r+(gap?11:8)}"/>`:""}${gap?`<circle class="ring ring-gap" r="${it.r+3.5}"/>`:""}${isF?`<circle class="ring ring-focus" r="${it.r+(gap?7:4)}"/>`:""}${glyph}`+
      /* a backing card under the label, so an edge passing through the column never runs across the text (QA V-04) */
      `<rect class="lbg" x="${it.r+(isF?(gap?9:6):4)}" y="${(y0-GR_LH*.68).toFixed(1)}" width="${(it.tw+6).toFixed(1)}" height="${(lh+2).toFixed(1)}" rx="3"/>`+
      `<text x="${it.r+(isF?(gap?12:9):7)}" y="${(y0+GR_FS*.34).toFixed(1)}">${it.lines.map((l,i)=>`<tspan x="${it.r+(isF?(gap?12:9):7)}" dy="${i?GR_LH:0}">${esc(l)}</tspan>`).join("")}</text></g>`}).join("");
  /* column and type headings sit above the edges (with a paper halo) so a bundle never runs through them */
  return`<rect class="gbg" x="-5000" y="-5000" width="${L.W+10000}" height="${L.H+10000}"/><g class="edges${L.steps?" has-path":""}">${ag}${es}</g>${heads}${ns}`;
}
function grLegend(L){
  const rels=[...new Set([...L.edges.map(x=>x.e.relationship),...L.agg.flatMap(x=>Object.keys(x.rels))])].sort((a,b)=>Object.keys(GR_REL).indexOf(a)-Object.keys(GR_REL).indexOf(b));
  const line=(cls,lab)=>`<span class="gl"><svg viewBox="0 0 28 8" aria-hidden="true"><path class="edge ${cls}" d="M1 4H27"/></svg>${esc(lab)}</span>`;
  const evs=new Set(L.edges.map(x=>x.e.evidence_status||"none"));
  const evItems=[["ev-observed",[ "observed","demonstrated"]],["ev-reported",["reported"]],["ev-assessed",["assessed","claimed"]],["ev-disputed",["disputed"]]].map(([c,v])=>line("r-plain "+c,v.map(evLabel).join(" / ")));
  if(evs.has("none"))evItems.push(line("r-plain ev-none",t("gr.ev.none")));
  const confs=CONF_ORDER.filter(c=>[...L.items.values()].some(it=>it.n?.data?.confidence===c));
  return`<div class="glg"><b>${esc(t("gr.legend.rel"))}</b>${rels.map(r=>line("r-"+grRel(r),grRelLabel(r))).join("")}</div>
    <div class="glg"><b>${esc(t("gr.legend.ev"))}</b>${evItems.join("")}</div>
    <div class="glg"><b>${esc(t("gr.legend.node"))}</b>${confs.map(c=>`<span title="${esc(tOr("confnote."+c,""))}">${conf(c)}</span>`).join("")}<span class="gl">${esc(t("gr.legend.size"))}</span><span class="gl"><svg viewBox="0 0 14 14" aria-hidden="true"><circle class="ring-l" cx="7" cy="7" r="5.5"/></svg>${esc(t("gr.legend.gap"))}</span>${G.mode==="overview"?"":`<span class="gl"><svg viewBox="0 0 14 14" aria-hidden="true"><circle class="ring-f" cx="7" cy="7" r="5.5"/></svg>${esc(t("gr.legend.focus"))}</span>`}<span class="gl"><svg viewBox="0 0 28 8" aria-hidden="true"><path class="edge agg-l" d="M1 4H27"/></svg>${esc(t("gr.legend.agg"))}</span></div>`;
}

/* ---------- view box: pan and zoom, as before */
function setView(v,animate=true){
  const svg=$("#graphSvg"),from=G.view||v;cancelAnimationFrame(G.anim);
  const apply=b=>{G.view=b;svg.setAttribute("viewBox",`${b.x.toFixed(1)} ${b.y.toFixed(1)} ${b.w.toFixed(1)} ${b.h.toFixed(1)}`)};
  if(!animate||matchMedia("(prefers-reduced-motion:reduce)").matches){apply(v);return}
  const t0=performance.now(),D=280,ease=k=>1-Math.pow(1-k,3);
  const step=now=>{const k=Math.min(1,(now-t0)/D),e=ease(k),m=a=>from[a]+(v[a]-from[a])*e;apply({x:m("x"),y:m("y"),w:m("w"),h:m("h")});if(k<1)G.anim=requestAnimationFrame(step)};
  G.anim=requestAnimationFrame(step);
}
const graphAR=()=>{const svg=$("#graphSvg");return svg.clientWidth/Math.max(1,svg.clientHeight)||1.6};
function clampView(v){const f=G.full,ar=graphAR(),maxW=Math.max(f.w*1.1,f.h*ar*1.05),w=Math.min(Math.max(v.w,f.w/8,120),maxW),h=w/ar;
  const x=w>=f.w?f.x+(f.w-w)/2:Math.min(Math.max(v.x,f.x-40),f.x+f.w-w+40),y=h>=f.h?f.y+(f.h-h)/2:Math.min(Math.max(v.y,f.y-20),f.y+f.h-h+20);return{x,y,w,h}}
function zoomAt(factor,cx,cy,animate=true){
  const v=G.view;if(!v)return;const w=v.w*factor,h=v.h*factor;
  cx??=v.x+v.w/2;cy??=v.y+v.h/2;
  setView(clampView({x:cx-(cx-v.x)*factor,y:cy-(cy-v.y)*factor,w,h}),animate);
}
/* the svg is as tall as the layout needs at reading size, within the window */
function grSize(){
  const svg=$("#graphSvg"),f=G.full;if(!f||!svg.clientWidth)return 1;
  /* fit the whole width when that keeps labels at 70% or more of their size; otherwise read at 90% and pan */
  const fit=svg.clientWidth/(f.w+20),s=fit>=.7?Math.min(1.15,fit):.9;
  svg.style.height=Math.round(Math.max(200,Math.min(f.h*s+8,innerHeight*.78)))+"px";return s;
}
/* fit the width, top first; never smaller than reading size (pan for the rest) */
function graphFit(){const svg=$("#graphSvg"),f=G.full,s=grSize(),w=svg.clientWidth/s,h=w/graphAR();setView(clampView({x:f.x-10,y:f.y,w,h}))}
function graphStart(){
  const svg=$("#graphSvg"),f=G.full;if(!f||!svg.clientWidth)return;G.sized=true;
  const s=grSize(),w=svg.clientWidth/s,h=w/graphAR(),it=GX.lay?.items.get(G.mode==="overview"?"":grFocus());
  let x=f.x-10,y=f.y;
  if(it){if(it.x+it.tw+40>x+w)x=it.x-w*.25;if(it.y>y+h*.8)y=it.y-h/2}
  setView(clampView({x,y,w,h}),false);
}
function graphOverview(){const f=G.full,ar=graphAR();let h=f.h+20,w=h*ar;if(w<f.w){w=f.w;h=w/ar}setView(clampView({x:0,y:0,w,h}))}

/* ---------- selection: highlight its links and describe it in the side panel */
function graphSelect(id,{center=false}={}){
  const svg=$("#graphSvg");if(id&&id[0]==="+"){grExpand(id.slice(1));return}
  G.sel=id;const near=new Set(id?[id]:[]);
  svg.querySelectorAll(".edge").forEach(l=>{const hit=!!id&&(l.dataset.a===id||l.dataset.b===id);l.classList.toggle("on",hit);if(hit){near.add(l.dataset.a);near.add(l.dataset.b)}});
  svg.querySelectorAll(".node").forEach(g=>{g.classList.toggle("dim",!!id&&!near.has(g.dataset.nid));g.classList.toggle("on",g.dataset.nid===id);g.setAttribute("aria-pressed",g.dataset.nid===id)});
  svg.classList.toggle("has-sel",!!id);
  const card=$("#graphSel");
  if(!id||!grNode(id)){card.hidden=true;card.innerHTML="";return}
  const n=grNode(id),links=[...near].filter(x=>x!==id&&x[0]!=="+").map(grNode).filter(Boolean).sort((a,b)=>TYPE_ORDER.indexOf(a.type)-TYPE_ORDER.indexOf(b.type));
  const rl=typeof reportLinks==="function"?reportLinks(id):[];
  card.hidden=false;
  card.innerHTML=`<div class="gsel-head"><span class="eyebrow">${esc(t("graph.selected"))} · ${esc(typeLabel(n.type))}</span><h3>${esc(n.label)}</h3><div class="gsel-meta">${n.data.confidence?conf(n.data.confidence):""}<span class="id">${esc(n.id)}</span></div>${tradecraft(n.data)}</div>
    <p class="note">${esc(t("graph.linked",{n:nf(links.length)}))}</p>
    ${rl.length?`<p class="note" style="margin-top:8px">${esc(t("rl.here",{n:rl.length}))}</p>${linksRow(id,3)}<button type="button" class="export" data-explode="${esc(id)}">${esc(t("rl.explode"))}</button>`:""}
    <ul class="gsel-list">${links.slice(0,40).map(x=>`<li><button type="button" class="gsel-go" data-go="${esc(x.id)}"><span class="gsel-type">${esc(typeLabel(x.type))}</span>${esc(x.label)}</button></li>`).join("")}</ul>
    <div class="gsel-actions gsel-report"><button type="button" class="export${G.pick.includes(id)?" on":""}" data-pick="${esc(id)}" aria-pressed="${G.pick.includes(id)}">${esc(t(G.pick.includes(id)?"srp.picked":"srp.pick"))}</button><a class="export" href="${esc(reportHref(G.pick.includes(id)?G.pick:[...G.pick,id]))}" target="_blank" rel="noopener">${esc(t(G.pick.length&&!(G.pick.length===1&&G.pick[0]===id)?"srp.openwith":"srp.openone"))} ↗</a></div>
    <div class="gsel-actions"><button type="button" class="export primary" data-open="${esc(id)}">${esc(t("graph.open"))}</button>${grFocus()===id&&G.mode!=="overview"?"":`<button type="button" class="export" data-focus="${esc(id)}">${esc(t("graph.focus"))}</button>`}<button type="button" class="export" data-clear>${esc(t("graph.clear"))}</button></div>`;
  const it=GX.lay?.items.get(id);
  if(center&&it&&G.view){const v=G.view;setView(clampView({x:it.x-v.w*.3,y:it.y-v.h/2,w:v.w,h:v.h}))}
}
function grExpand(ty){GX.caps[ty]=(GX.caps[ty]??(G.mode==="overview"?8:14))+12;renderGraph()}

/* ---------- insight panel: what the view says, counted from the graph */
function grFocusPanel(L){
  const{adj,byId}=GX.idx;
  if(G.mode==="overview"){
    const by={};for(const id of L.set){const ty=byId.get(id).type;by[ty]=(by[ty]||0)+1}
    const rc={};for(const id of L.set)for(const{e,o,out}of adj.get(id)||[])if(out&&L.set.has(o))rc[e.relationship]=(rc[e.relationship]||0)+1;
    return`<section class="gi"><span class="eyebrow">${esc(t("gr.mode.overview"))}</span><p class="gi-lead">${esc(t("gr.overview.note",{n:8}))}</p>
      <p class="note">${esc(t("gr.side.inview",{n:nf(L.set.size),e:nf(Object.values(rc).reduce((a,b)=>a+b,0))}))}</p>
      <ul class="gi-bars">${TYPE_ORDER.filter(x=>by[x]).map(x=>`<li><span>${esc(typeLabel(x))}</span><b>${esc(nf(by[x]))}</b></li>`).join("")}</ul>
      <h4>${esc(t("gr.side.relsview"))}</h4><ul class="gi-bars">${Object.entries(rc).sort((a,b)=>b[1]-a[1]).map(([k,v])=>`<li><i class="sw r-${grRel(k)}"></i><span>${esc(grRelLabel(k))}</span><b>${esc(nf(v))}</b></li>`).join("")}</ul></section>`;
  }
  const f=grFocus(),n=byId.get(f),all=adj.get(f)||[],rels=all.filter(x=>x.e.relationship!=="sourced-by");
  const groups={};rels.forEach(x=>{const k=x.out?grRelLabel(x.e.relationship):t("rel.incoming",{rel:grRelLabel(x.e.relationship)});(groups[k]=groups[k]||{n:0,r:x.e.relationship}).n++});
  const ev={};rels.forEach(x=>{if(x.e.evidence_status)ev[x.e.evidence_status]=(ev[x.e.evidence_status]||0)+1});
  const best=Object.keys(ev).sort((a,b)=>GR_EV[b]-GR_EV[a])[0];
  const cf={};rels.forEach(x=>{if(x.e.confidence)cf[x.e.confidence]=(cf[x.e.confidence]||0)+1});
  const srcIds=new Set([...(n.data.source_ids||[]),...all.filter(x=>x.e.relationship==="sourced-by").map(x=>x.o),...rels.flatMap(x=>x.e.evidence_sources||[])]);
  const srcs=[...srcIds].map(s=>byId.get(s)).filter(s=>s&&s.type==="source").sort((a,b)=>grSrcTier(a)-grSrcTier(b)||GR_GRADE(a.data.grade)-GR_GRADE(b.data.grade)||GR_GRADE(a.data.reliability)-GR_GRADE(b.data.reliability)||a.label.localeCompare(b.label));
  const bs=srcs[0];
  const inView=L.edges.length+L.agg.reduce((a,x)=>a+x.n,0);
  return`<section class="gi gi-focus"><span class="eyebrow">${esc(t("gr.side.focus"))} · ${esc(typeLabel(n.type))}</span><h3>${esc(n.label)}</h3>
    <div class="gsel-meta">${n.data.confidence?conf(n.data.confidence):`<span class="note">${esc(t("conf.notrated"))}</span>`}<span class="id">${esc(n.id)}</span></div>${tradecraft(n.data)}
    <p class="note">${esc(t("gr.side.inview",{n:nf(L.set.size),e:nf(inView)}))}</p>
    <h4>${esc(t("gr.side.rels"))}</h4>${rels.length?`<ul class="gi-bars">${Object.entries(groups).sort((a,b)=>b[1].n-a[1].n).map(([k,v])=>`<li><i class="sw r-${grRel(v.r)}"></i><span>${esc(k)}</span><b>${esc(nf(v.n))}</b></li>`).join("")}</ul>`:`<p class="note">–</p>`}
    <h4>${esc(t("gr.side.best"))}</h4>${best?`<p class="gi-ev"><span class="tcb ev-${esc(best)}">${esc(evLabel(best))}</span> ${esc(t("gr.side.bestof",{n:nf(ev[best]),m:nf(rels.length)}))}</p><p class="gi-dist">${Object.entries(ev).sort((a,b)=>GR_EV[b[0]]-GR_EV[a[0]]).map(([k,v])=>`<span>${esc(evLabel(k))} <b>${esc(nf(v))}</b></span>`).join("")}</p>`:`<p class="note">${esc(t("gr.side.noev"))}</p>`}
    ${Object.keys(cf).length?`<p class="gi-dist"><em>${esc(t("gr.side.econf"))}</em>${CONF_ALL.filter(c=>cf[c]).map(c=>`<span>${conf(c)} <b>${esc(nf(cf[c]))}</b></span>`).join("")}</p>`:""}
    <h4>${esc(t("gr.side.sources",{n:nf(srcs.length)}))}</h4>${bs?`<p class="gi-src">${bs.data.url?`<a class="out" href="${esc(bs.data.url)}" rel="noopener" target="_blank">${esc(bs.label)}</a>`:`<b>${esc(bs.label)}</b>`}<span class="id" title="${esc(t("gr.side.bestsrc.tip"))}">${esc(t("gr.side.bestsrc"))} <abbr class="gi-tip" title="${esc(t("gr.side.bestsrc.tip"))}">?</abbr> · ${esc(t("gr.src.tier."+GR_SRC_TIER[grSrcTier(bs)]))} · ${esc(grade(bs.data.grade))}${bs.data.reliability?` · Admiralty ${esc(bs.data.reliability+(bs.data.credibility||""))}`:""}${bs.data.publisher?" · "+esc(bs.data.publisher):""}</span></p>`:""}
    <div class="gsel-actions"><button type="button" class="export primary" data-open="${esc(f)}">${esc(t("graph.open"))}</button></div></section>`;
}
function grGapPanel(L){
  const gaps=grGaps(L.set),techs=[...L.set].filter(id=>grNode(id).type==="technique").length;
  const matTxt=m=>m<0?t("gr.gap.nodet"):"N"+m;
  return`<section class="gi gi-gap"><h4>${esc(t("gr.gap.title"))}${techs?` <span class="gi-n">${esc(t("gr.gap.count",{n:nf(gaps.length),m:nf(techs)}))}</span>`:""}</h4>
    <p class="note">${esc(t("gr.gap.sub"))}</p>
    ${!techs?"":gaps.length?`<ul class="gi-list">${gaps.slice(0,12).map(g=>`<li><button type="button" class="gsel-go" data-go="${esc(g.id)}"><b>${esc(g.n.label)}</b><span class="id">${esc(t("gr.gap.row",{c:nf(g.ev),m:matTxt(g.m)}))}</span></button></li>`).join("")}</ul>${gaps.length>12?`<p class="note">${esc(t("gr.more",{n:nf(gaps.length-12)}))}</p>`:""}`:`<p class="gi-ok">${esc(t("gr.gap.none"))}</p>`}</section>`;
}
const grOpt=n=>`${n.label} · ${n.id}`;
const grParse=v=>{const m=String(v||"").match(/ · ([^·]+)$/),id=(m?m[1]:v||"").trim();return grNode(id)?id:null};
function grPathPanel(L){
  const pe=grPathEnds(),from=pe?pe[0]:(G.mode==="overview"?"":grFocus()),to=pe?pe[1]:"";
  let res="";
  if(pe){const s=L.steps;
    res=s===null?`<p class="gi-warn">${esc(t("gr.path.none"))}</p>`:`<p class="note">${esc(t("gr.path.found",{n:nf(s.length)}))}</p><ol class="gi-path"><li><button type="button" class="gsel-go" data-go="${esc(pe[0])}">${esc(grNode(pe[0]).label)}</button></li>${s.map(x=>{const fwd=x.e.source===x.from;return`<li><span class="gi-rel"><i class="sw r-${grRel(x.e.relationship)}"></i>${esc(fwd?grRelLabel(x.e.relationship):t("rel.incoming",{rel:grRelLabel(x.e.relationship)}))}${x.e.evidence_status?` · ${esc(evLabel(x.e.evidence_status))}`:""}</span><button type="button" class="gsel-go" data-go="${esc(x.to)}"><span class="gsel-type">${esc(typeLabel(grNode(x.to).type))}</span>${esc(grNode(x.to).label)}</button></li>`}).join("")}</ol>`}
  return`<section class="gi gi-pathf"><h4>${esc(t("gr.path.title"))}</h4><p class="note">${esc(t("gr.path.sub"))}</p>
    <form id="grPathForm" class="gi-form"><label><span>${esc(t("gr.path.from"))}</span><input id="grFrom" list="grList" autocomplete="off" value="${esc(from&&grNode(from)?grOpt(grNode(from)):"")}"></label>
    <label><span>${esc(t("gr.path.to"))}</span><input id="grTo" list="grList" autocomplete="off" value="${esc(to?grOpt(grNode(to)):"")}"></label>
    <div class="gsel-actions"><button type="submit" class="export primary">${esc(t("gr.path.go"))}</button>${pe?`<button type="button" class="export" data-path-clear>${esc(t("gr.path.clear"))}</button>`:""}</div><p class="gi-warn" id="grPathMsg" hidden>${esc(t("gr.path.unknown"))}</p></form>${res}</section>`;
}
/* phone: the pivot's relationships as a list, grouped by relationship; the diagram is optional */
function grList(L){
  const{adj,byId}=GX.idx,tog=`<button type="button" class="export" data-gsvg aria-pressed="${GX.showSvg}">${esc(t(GX.showSvg?"gr.list.hide":"gr.list.show"))}</button>`;
  if(G.mode==="overview"){
    const by={};for(const id of L.set){const n=byId.get(id);(by[n.type]=by[n.type]||[]).push(n)}
    return`<div class="glist-h"><p class="note">${esc(t("gr.list.note"))}</p>${tog}</div>`+TYPE_ORDER.filter(x=>by[x]).map(x=>`<div class="grp"><h4>${esc(typeLabel(x))} · ${esc(nf(by[x].length))}</h4><ul>${by[x].sort((a,b)=>grDeg(b.id)-grDeg(a.id)).slice(0,8).map(n=>`<li><button type="button" class="gsel-go" data-focus="${esc(n.id)}">${esc(n.label)} <span class="id">${esc(t("gr.deg",{n:nf(grDeg(n.id))}))}</span></button></li>`).join("")}</ul></div>`).join("");
  }
  const f=grFocus(),groups={};
  (adj.get(f)||[]).forEach(x=>{const o=byId.get(x.o);if(o.type==="source"&&G.hidden.has("source"))return;const k=x.out?grRelLabel(x.e.relationship):t("rel.incoming",{rel:grRelLabel(x.e.relationship)});(groups[k]=groups[k]||{r:x.e.relationship,v:[]}).v.push(x)});
  return`<div class="glist-h"><p class="note">${esc(t("gr.list.note"))}</p>${tog}</div><h3 class="glist-t">${esc(byId.get(f).label)}</h3>`+Object.entries(groups).sort((a,b)=>b[1].v.length-a[1].v.length).map(([k,g])=>`<div class="grp"><h4><i class="sw r-${grRel(g.r)}"></i>${esc(k)} · ${esc(nf(g.v.length))}</h4><ul>${g.v.map(x=>{const o=byId.get(x.o);return`<li><button type="button" class="gsel-go" data-focus="${esc(o.id)}"><span class="gsel-type">${esc(typeLabel(o.type))}</span>${esc(o.label)}</button>${x.e.evidence_status?`<span class="tcb ev-${esc(x.e.evidence_status)}">${esc(evLabel(x.e.evidence_status))}</span>`:""}</li>`}).join("")}</ul></div>`).join("");
}

/* ---------- render */
function renderGraph(){
  grIndex();if(!GX.inited)grInit();
  const ov=G.mode==="overview",f=grFocus(),fn=grNode(f);
  document.querySelectorAll("[data-gmode]").forEach(b=>{const on=b.dataset.gmode===G.mode;b.classList.toggle("on",on);b.setAttribute("aria-pressed",on)});
  document.querySelectorAll("[data-gdepth]").forEach(b=>{const on=b.dataset.gdepth===G.depth;b.classList.toggle("on",on);b.setAttribute("aria-pressed",on);b.disabled=ov});
  $("#grDepth").classList.toggle("off",ov);
  const si=$("#grSearch");if(si&&document.activeElement!==si)si.value=ov?"":grOpt(fn);
  if(!$("#grList").childElementCount)$("#grList").innerHTML=state.graph.nodes.filter(n=>n.type!=="source").sort((a,b)=>TYPE_ORDER.indexOf(a.type)-TYPE_ORDER.indexOf(b.type)||a.label.localeCompare(b.label)).map(n=>`<option value="${esc(grOpt(n))}">${esc(typeLabel(n.type))}</option>`).join("");
  $("#graphFocus").hidden=ov;
  $("#graphFocus").innerHTML=ov?"":`<span class="chip on">${esc(t("graph.focused",{name:fn.label}))}</span>${G.focus?`<button type="button" class="chip" data-unfocus title="${esc(t("gr.unfocus"))}">${esc(t("gr.unfocus"))}<span aria-hidden="true">×</span></button>`:`<span class="note">${esc(t("gr.default"))}</span>`}<button type="button" class="chip" data-explode="${esc(f)}">${esc(t("rl.focus"))}</button><a class="chip" href="${esc(reportHref([f]))}" target="_blank" rel="noopener">${esc(t("srp.focusreport"))} ↗</a>`;
  /* type chips: counts are what this view would hold with the type switched on */
  const hid=G.hidden;G.hidden=new Set();const full=grViewSet();G.hidden=hid;
  const cnt={};for(const id of full){const ty=grNode(id).type;cnt[ty]=(cnt[ty]||0)+1}
  $("#graphTypes").innerHTML=TYPE_ORDER.filter(x=>cnt[x]).map(x=>{const on=!G.hidden.has(x);return`<button type="button" class="chip${on?" on":""}" data-gtype="${esc(x)}" aria-pressed="${on}" title="${esc(t("graph.legend.toggle"))}">${esc(typeLabel(x))}<b>${esc(nf(cnt[x]))}</b></button>`}).join("");
  const L=GX.lay=grLayout(grViewSet()),svg=$("#graphSvg");
  G.full={x:0,y:0,w:L.W,h:L.H};
  svg.innerHTML=grSvg(L);svg.classList.toggle("has-path",!!L.steps);
  $("#graphLegend").innerHTML=grLegend(L);
  $("#graphCount").textContent=t("graph.count",{n:nf(L.set.size),e:nf(L.edges.length+L.agg.reduce((a,x)=>a+x.n,0))});
  $("#graphInsight").innerHTML=grFocusPanel(L)+grGapPanel(L)+grPathPanel(L);
  /* source links and publishers arrive with the record detail; fill them in when it lands */
  if(!state.graph.complete)need(["gdetail"]).then(()=>{if(GX.lay===L&&!$("#graphInsight").contains(document.activeElement))$("#graphInsight").innerHTML=grFocusPanel(L)+grGapPanel(L)+grPathPanel(L)});
  $("#graphList").innerHTML=grList(L);
  $(".glayout").classList.toggle("show-svg",GX.showSvg);
  G.view=null;G.sized=false;
  if(svg.clientWidth)requestAnimationFrame(()=>{graphStart();if(G.sel&&L.items.has(G.sel))graphSelect(G.sel)});
  if(G.sel&&L.items.has(G.sel))graphSelect(G.sel);else graphSelect(null);
}
function grSetFocus(id){G.focus=id;G.mode="ego";G.sel=null;GX.caps={};patchHash({focus:id,gmode:null});renderGraph();
  if(grIsMobile()&&!GX.showSvg)$("#graphList").scrollIntoView({block:"start",behavior:"smooth"})}

/* ---------- events, wired once */
function grInit(){
  GX.inited=true;const svg=$("#graphSvg");
  $("#graphTools").onclick=e=>{const b=e.target.closest("button");if(!b)return;({in:()=>zoomAt(1/1.3),out:()=>zoomAt(1.3),fit:graphFit,all:graphOverview})[b.dataset.zoom]?.()};
  $("#graphTypes").onclick=e=>{const b=e.target.closest("[data-gtype]");if(!b)return;const x=b.dataset.gtype;G.hidden.has(x)?G.hidden.delete(x):G.hidden.add(x);renderGraph()};
  $("#grModes").onclick=e=>{const b=e.target.closest("[data-gmode]");if(!b||b.dataset.gmode===G.mode)return;G.mode=b.dataset.gmode;G.sel=null;GX.caps={};patchHash({gmode:G.mode==="overview"?"overview":null});renderGraph()};
  $("#grDepth").onclick=e=>{const b=e.target.closest("[data-gdepth]");if(!b||b.disabled)return;G.depth=b.dataset.gdepth;GX.caps={};patchHash({gdepth:G.depth==="chain"?null:G.depth});renderGraph()};
  $("#grSearch").onchange=e=>{const id=grParse(e.target.value);if(id)grSetFocus(id)};
  $("#grSearch").onkeydown=e=>{if(e.key==="Enter"){const id=grParse(e.target.value);if(id){e.preventDefault();grSetFocus(id)}}};
  $("#graphFocus").onclick=e=>{if(e.target.closest("[data-unfocus]"))grSetFocus(null)};
  $("#graphPick").onclick=e=>{const u=e.target.closest("[data-unpick]");if(u)setPick(G.pick.filter(x=>x!==u.dataset.unpick));else if(e.target.closest("[data-unpick-all]"))setPick([])};
  const side=e=>{const go=e.target.closest("[data-go]"),op=e.target.closest("[data-open]"),fo=e.target.closest("[data-focus]"),pk=e.target.closest("[data-pick]");
    if(pk){const x=pk.dataset.pick;setPick(G.pick.includes(x)?G.pick.filter(y=>y!==x):[...G.pick,x])}
    else if(fo)grSetFocus(fo.dataset.focus);
    else if(go){const id=go.dataset.go;if(GX.lay.items.has(id))graphSelect(id,{center:true});else grSetFocus(id)}
    else if(op)openNode(op.dataset.open);
    else if(e.target.closest("[data-clear]"))graphSelect(null);
    else if(e.target.closest("[data-path-clear]")){G.path=null;patchHash({path:null});renderGraph()}
    else if(e.target.closest("[data-gsvg]")){GX.showSvg=!GX.showSvg;renderGraph()}};
  $("#graphSide").onclick=side;$("#graphList").onclick=side;
  $("#graphSide").onsubmit=e=>{if(e.target.id!=="grPathForm")return;e.preventDefault();
    const a=grParse($("#grFrom").value),b=grParse($("#grTo").value);
    if(!a||!b){$("#grPathMsg").hidden=false;return}
    G.path=a+"~"+b;patchHash({path:G.path});renderGraph()};
  const hover=(id,on)=>{if(G.sel)return;
    const near=new Set([id]);svg.querySelectorAll(".edge").forEach(l=>{const hit=l.dataset.a===id||l.dataset.b===id;l.classList.toggle("on",on&&hit);if(hit){near.add(l.dataset.a);near.add(l.dataset.b)}});
    svg.querySelectorAll(".node").forEach(g=>{g.classList.toggle("dim",on&&!near.has(g.dataset.nid));g.classList.toggle("on",on&&g.dataset.nid===id)})};
  svg.onmouseover=e=>{const g=e.target.closest(".node");if(g)hover(g.dataset.nid,true)};
  svg.onmouseout=e=>{const g=e.target.closest(".node");if(g)hover(g.dataset.nid,false)};
  svg.onfocusin=e=>{const g=e.target.closest(".node");if(g)hover(g.dataset.nid,true)};
  svg.onfocusout=e=>{const g=e.target.closest(".node");if(g)hover(g.dataset.nid,false)};
  /* drag pans, a click without movement selects; Ctrl/Cmd + wheel zooms around the pointer */
  let drag=null;
  const toSvg=(cx,cy)=>{const r=svg.getBoundingClientRect(),v=G.view;return{x:v.x+(cx-r.left)/r.width*v.w,y:v.y+(cy-r.top)/r.height*v.h}};
  svg.onpointerdown=e=>{if(e.button!==0||!G.view)return;drag={x:e.clientX,y:e.clientY,v:{...G.view},moved:false,id:e.pointerId}};
  svg.onpointermove=e=>{if(!drag)return;const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
    if(!drag.moved&&Math.hypot(dx,dy)<4)return;
    if(!drag.moved){drag.moved=true;svg.setPointerCapture(drag.id);svg.classList.add("panning")}
    const r=svg.getBoundingClientRect();setView(clampView({...drag.v,x:drag.v.x-dx/r.width*drag.v.w,y:drag.v.y-dy/r.height*drag.v.h}),false)};
  svg.onpointerup=e=>{const d=drag;drag=null;svg.classList.remove("panning");if(!d||d.moved)return;
    const g=e.target.closest(".node");if(g){graphSelect(G.sel===g.dataset.nid?null:g.dataset.nid);g.focus?.({preventScroll:true})}else graphSelect(null)};
  svg.onpointercancel=()=>{drag=null;svg.classList.remove("panning")};
  svg.onwheel=e=>{if(!G.view)return;
    if(e.ctrlKey||e.metaKey){e.preventDefault();const p=toSvg(e.clientX,e.clientY);zoomAt(e.deltaY>0?1.15:1/1.15,p.x,p.y,false);return}
    /* plain wheel scrolls the graph; at its top or bottom edge the page takes over */
    const v=G.view,r=svg.getBoundingClientRect(),dy=e.deltaY/r.height*v.h,dx=e.deltaX/r.width*v.w,next=clampView({...v,x:v.x+dx,y:v.y+dy});
    if(Math.abs(next.y-v.y)<.5&&Math.abs(next.x-v.x)<.5)return;
    e.preventDefault();setView(next,false)};
  svg.ondblclick=e=>{const g=e.target.closest(".node");if(g){if(g.dataset.nid[0]!=="+")grSetFocus(g.dataset.nid)}else{const p=toSvg(e.clientX,e.clientY);zoomAt(1/1.6,p.x,p.y)}};
  /* roving tabindex: one tab stop for the graph; arrows move by position, Space selects, Enter opens, F pivots */
  svg.onkeydown=e=>{
    const g=e.target.closest(".node");if(!g)return;const id=g.dataset.nid;
    if(e.key==="Enter"){e.preventDefault();if(id[0]==="+")grExpand(id.slice(1));else openNode(id);return}
    if(e.key===" "){e.preventDefault();graphSelect(G.sel===id?null:id);return}
    if((e.key==="f"||e.key==="F")&&id[0]!=="+"){e.preventDefault();grSetFocus(id);requestAnimationFrame(()=>svg.querySelector(`.node[data-nid="${CSS.escape(id)}"]`)?.focus());return}
    if(e.key==="Escape"&&G.sel){graphSelect(null);return}
    if(e.key==="+"||e.key==="="){zoomAt(1/1.3);return}if(e.key==="-"){zoomAt(1.3);return}if(e.key==="0"){graphFit();return}
    const L=GX.lay,me=L.items.get(id),list=[...L.items.values()];let next=null;
    if(e.key==="ArrowDown"||e.key==="ArrowUp"){const dn=e.key==="ArrowDown";next=list.filter(x=>x.col===me.col&&(dn?x.y>me.y:x.y<me.y)).sort((a,b)=>dn?a.y-b.y:b.y-a.y)[0]}
    else if(e.key==="ArrowRight"||e.key==="ArrowLeft"){const st=e.key==="ArrowRight"?1:-1;
      for(let c=me.col+st;c>=0&&c<L.cols.length&&!next;c+=st){const inCol=list.filter(x=>x.col===c);if(inCol.length)next=inCol.sort((a,b)=>Math.abs(a.y-me.y)-Math.abs(b.y-me.y))[0]}}
    else return;
    e.preventDefault();
    if(next){const el=svg.querySelector(`.node[data-nid="${CSS.escape(next.id)}"]`);if(el){svg.querySelectorAll(".node").forEach(n=>n.tabIndex=-1);el.tabIndex=0;el.focus();
      const v=G.view;if(v&&(next.x<v.x||next.x+next.tw>v.x+v.w||next.y<v.y||next.y>v.y+v.h))setView(clampView({x:next.x-v.w*.3,y:next.y-v.h/2,w:v.w,h:v.h}))}}
  };
  let rt=0;window.addEventListener("resize",()=>{clearTimeout(rt);rt=setTimeout(()=>{if(curPage==="graph"&&G.full)graphStart()},150)});
}
