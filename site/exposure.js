/* Exposure tab, read as threat intelligence: masthead and BLUF, KPI with context, trend, defender actions, then the
   agents ranked by threat weight (confirmed abuse, documented, long tail). Loaded on first visit to the tab.
   Counts come from exposure.json (offensive.agency on ONYPHE data); everything analytic comes from exposure-brief.json,
   built by scripts/build_exposure_brief.py from data/. Nothing here is typed by hand. */
const EXPV={};
const expPct=(p,signed=true)=>p==null?"–":(signed&&p>0?"+":"")+nf(p,{maximumFractionDigits:Math.abs(p)>=100?0:1})+"%";
/* below EXP_MIN_BASE IPs a percentage misleads (a tracker that just added an agent shows +3,909%): show the absolute change */
const EXP_MIN_BASE=50;
const expDelta=(d,lab)=>{if(!d||(d.pct==null&&d.then))return"";const diff=d.now-d.then,small=!d.then||d.then<EXP_MIN_BASE;
  const dir=diff>0?"up":diff<0?"down":"flat",val=small?t("exp.d.abs",{n:(diff>0?"+":"")+nf(diff)}):expPct(d.pct);
  const title=t("exp.d.title",{from:d.from,then:nf(d.then),now:nf(d.now)})+(small?" · "+t("exp.d.small",{then:nf(d.then)}):"");
  return`<span class="xd xd-${dir}${small?" xd-abs":""}" title="${esc(title)}"><span aria-hidden="true">${dir==="up"?"▲":dir==="down"?"▼":"■"}</span> ${esc(val)} <em>${esc(lab||t("exp.d.days",{n:d.days}))}</em></span>`};
const expEvid=e=>tOr("exp.ev."+e,e||"–");
/* focus from the hash: #tab=exposure&report=reports/dossiers/<slug>.md (links from dossiers) or &agent=<slug> */
function expFocusSlug(){
  const p=new URLSearchParams(location.hash.slice(1)),r=p.get("report")||"",m=r.match(/^reports\/dossiers\/([\w-]+)\.md$/);
  return p.get("agent")||(m?m[1]:null);
}
function expTrendSvg(T,w){
  const h=190,pl=46,pr=12,pt=12,pb=26,n=T.days.length;if(n<2)return"";
  const max=Math.max(1,...T.total),raw=max/4,mag=Math.pow(10,Math.floor(Math.log10(raw))),step=[1,2,2.5,5,10].find(k=>k*mag>=raw)*mag;
  const top=Math.ceil(max/step)*step,x=i=>pl+(w-pl-pr)*i/(n-1),y=v=>pt+(h-pt-pb)*(1-v/top);
  const line=(vals,cls)=>`<polyline class="${cls}" points="${vals.map((v,i)=>v==null?"":x(i).toFixed(1)+","+y(v).toFixed(1)).filter(Boolean).join(" ")}"/>`;
  const ticks=[];for(let v=0;v<=top;v+=step)ticks.push(v);
  const xl=[0,Math.floor((n-1)/2),n-1].map(i=>`<text class="xt" x="${x(i).toFixed(1)}" y="${h-8}" text-anchor="${i===0?"start":i===n-1?"end":"middle"}">${esc(T.days[i].slice(5).split("-").reverse().join("/"))}</text>`).join("");
  /* where the tracker added agents: the total jumps partly because coverage grew */
  const adds=T.tracked.map((c,i)=>i&&c>T.tracked[i-1]?i:null).filter(i=>i!=null).map(i=>`<line class="add" x1="${x(i).toFixed(1)}" x2="${x(i).toFixed(1)}" y1="${h-pb}" y2="${h-pb+5}"><title>${esc(t("exp.tr.added",{day:T.days[i],a:T.tracked[i-1],b:T.tracked[i]}))}</title></line>`).join("");
  const last=n-1,lab=t("exp.tr.aria",{from:T.days[0],to:T.days[last],t0:nf(T.total[0]),t1:nf(T.total[last]),l0:nf(T.lead[0]??0),l1:nf(T.lead[last]??0),lead:EXPV.leadName});
  return`<svg class="xtrend" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}" role="img" aria-label="${esc(lab)}">
    ${ticks.map(v=>`<line class="g" x1="${pl}" x2="${w-pr}" y1="${y(v).toFixed(1)}" y2="${y(v).toFixed(1)}"/><text class="yt" x="${pl-6}" y="${(y(v)+3.5).toFixed(1)}" text-anchor="end">${esc(nf(v,{notation:v>=10000?"compact":"standard"}))}</text>`).join("")}
    ${line(T.panel,"s-panel")}${line(T.total,"s-total")}${line(T.lead,"s-lead")}${adds}${xl}</svg>`;
}
function expKj(kj){
  if(!kj)return"";const p=kj.probability,other=I18N.lang!==kj.lang;
  return`<div class="xkj"><div class="kj-h">${p?`<span class="kj-prob p-${esc(p.key)}" title="${esc(t("rep.kj.prob"))} · ${esc(p.label)}">${esc(tOr("icd."+p.key,p.label))} <em>${p.band[0]}–${p.band[1]}%</em></span>`:""}${kj.confidence?`<span class="kj-conf c-${esc(kj.confidence)}" title="${esc(t("rep.kj.conf"))}"><svg viewBox="0 0 12 12" aria-hidden="true"><circle cx="6" cy="6" r="4.5"/></svg>${esc(t("rep.kj.c."+kj.confidence))}</span>`:""}<span class="id">${esc(t("exp.kj.top",{n:kj.of}))}</span></div>
    ${p?`<div class="kj-scale" role="img" aria-label="${esc(t("rep.kj.prob"))}: ${esc(tOr("icd."+p.key,p.label))}, ${p.band[0]}–${p.band[1]}%"><i style="left:${p.band[0]}%;width:${Math.max(2,p.band[1]-p.band[0])}%"></i></div>`:""}
    <p class="kj-t" lang="${esc(kj.lang)}">${esc(kj.text)}${other?` <span class="id">(${esc(kj.lang.toUpperCase())})</span>`:""}</p></div>`;
}
const expDets=(ids,max=6)=>ids.slice(0,max).map(d=>`<a href="#" class="tchip" data-id="${esc(d)}">${esc(d)}</a>`).join(" ")+(ids.length>max?` <span class="id">+${nf(ids.length-max)}</span>`:"");
const expHunts=hs=>hs.map(h=>`<a class="tchip" href="#tab=pirs&pir=${encodeURIComponent(h.pir||"")}" data-nav title="${esc(h.title)}" lang="pt">${esc(h.id)}</a>`).join(" ");
function expName(a,slug){return SP.dos?.has(slug)?`<a href="${esc(dosHref(slug))}" data-nav>${esc(a.name)}</a>`:esc(a.name)}
function expCard(slug,a,raw,focus){
  const fp=raw?.fingerprints||[],lead=slug===EXPV.lead;
  return`<article class="xcard${lead?" xlead":""}${focus?" exp-focus":""}" id="exp-${esc(slug)}" tabindex="-1" aria-labelledby="exph-${esc(slug)}">
    ${focus?`<p class="xfocus">${esc(t("exp.focus",{name:a.name}))} ${SP.dos?.has(slug)?`<a href="${esc(dosHref(slug))}" data-nav>${esc(t("exp.focus.dossier"))} →</a>`:""} <a href="#tab=reports&report=${encodeURIComponent("reports/dossiers/"+slug+".md")}" data-nav>${esc(t("exp.focus.report"))} →</a></p>`:""}
    <header class="xc-h"><h4 id="exph-${esc(slug)}">${expName(a,slug)}</h4><span class="xtier">${esc(t("dos.tier.n",{t:a.tier||"–"}))}</span><span class="xev xev-${esc(a.evidence||"none")}">${esc(expEvid(a.evidence))}</span></header>
    <div class="xc-num"><b>${nf(a.active)}</b><span>${esc(t("exp.c.active",{pct:expPct(a.share,false)}))}</span></div>
    <div class="xshare" role="img" aria-label="${esc(t("exp.c.share",{pct:expPct(a.share,false)}))}"><i style="width:${Math.max(.5,a.share).toFixed(1)}%"></i></div>
    <p class="xc-d">${expDelta(a.d7,t("exp.d.7"))} ${expDelta(a.d30)}</p>
    <dl class="xc-f"><div><dt>${esc(t("exp.confirmed"))}</dt><dd>${nf(a.confirmed)}</dd></div><div><dt>${esc(t("exp.new"))}</dt><dd>${nf(a.new)}</dd></div><div><dt>${esc(t("exp.c.camp"))}</dt><dd>${nf(a.campaigns)}</dd></div><div><dt>${esc(t("exp.c.inc"))}</dt><dd>${nf(a.incidents)}</dd></div></dl>
    ${expKj(a.kj)}
    <div class="xhunt"><h5>${esc(t("exp.hunt"))}</h5>${a.detections.length?`<p><span class="id">${esc(t("exp.hunt.det"))}</span> ${expDets(a.detections)}</p>`:""}${a.hunts.length?`<p><span class="id">${esc(t("exp.hunt.packs"))}</span> ${expHunts(a.hunts)}</p>`:""}
      <p class="xc-links">${raw?`<a class="out" href="${esc(raw.tracker_url)}" rel="noopener">offensive.agency</a>`:""}${fp.length?`<details><summary class="id">${esc(t("exp.fp.n",{n:fp.length}))}</summary><ul class="plain id">${fp.map(f=>`<li><code>${esc(f)}</code></li>`).join("")}</ul></details>`:""}</p></div>
  </article>`;
}
function expRows(slugs,B,raw,focus){
  return`<div class="table-wrap" tabindex="0"><table class="tbl xrows"><thead><tr><th scope="col">${esc(t("exp.agent"))}</th><th scope="col">${esc(t("exp.ev"))}</th><th scope="col">${esc(t("exp.active"))}</th><th scope="col">${esc(t("exp.d.7"))}</th><th scope="col">${esc(t("exp.trend"))}</th><th scope="col">${esc(t("exp.hunt.det"))}</th></tr></thead><tbody>${slugs.map(s=>{const a=B.agents[s],r=raw[s];
    return`<tr id="exp-${esc(s)}" class="${focus===s?"exp-focus":""}" tabindex="-1"><th scope="row">${expName(a,s)}${r?`<br><a class="out id" href="${esc(r.tracker_url)}" rel="noopener">offensive.agency</a>`:""}${focus===s?`<br><a class="id" href="#tab=reports&report=${encodeURIComponent("reports/dossiers/"+s+".md")}" data-nav>${esc(t("exp.focus.report"))} →</a>`:""}</th><td><span class="xev xev-${esc(a.evidence||"none")}">${esc(expEvid(a.evidence))}</span></td><td class="num">${nf(a.active)}</td><td>${expDelta(a.d7," ")||"–"}</td><td>${r?spark(r.series,96,22):""}</td><td>${expDets(a.detections,3)||"–"}</td></tr>`}).join("")}</tbody></table></div>`;
}
/* AOF quadrant: reporting breadth x confirmed hosts, built by scripts/build_aof_quadrant.py from data/ (site/aof-quadrant.json) */
function expQuadrant(Q){
  if(!Q?.rows?.length)return"";const lang=I18N.lang==="pt"?"pt":"en",A=Q.agreement,rho=v=>v==null?"–":(v>0?"+":"")+nf(v,{minimumFractionDigits:2,maximumFractionDigits:2});
  const rows=Q.rows.map(r=>`<tr><td>${r.rank}</td><td>${r.slug&&SP.dos?.has(r.slug)?`<a href="${esc(dosHref(r.slug))}" data-nav>${esc(r.name)}</a>`:esc(r.name)}</td><td>${nf(r.domains)}</td><td>${nf(r.hosts)}${r.host_basis==="cluster"?"*":""}</td><td>${esc(Q.quadrants[r.quadrant][lang])}</td><td>${r.oa_entries==null?"–":nf(r.oa_entries)+" / "+nf(r.oa_domains)}</td><td>${r.ext_domains==null?"–":nf(r.ext_domains)+" / "+nf(r.ext_hosts)}</td></tr>`).join("");
  return`<section class="xgrp" aria-labelledby="exp-q-h"><h3 class="sect" id="exp-q-h">${esc(t("exp.q.h"))}</h3>
    <p class="note">${esc(t("exp.q.sub",{n:nf(Q.meta.top),u:nf(Q.meta.universe),day:Q.meta.hosts_snapshot}))}</p>
    <div class="xquad" style="overflow-x:auto">${Q.svg[lang]}</div>
    <p class="note">${esc(t("exp.q.read"))}</p>
    <details class="xtail"><summary>${esc(t("exp.q.table"))}</summary><div class="table-wrap" tabindex="0"><table class="tbl"><thead><tr><th>#</th><th>${esc(t("exp.q.c.fw"))}</th><th>${esc(t("exp.q.c.dom"))}</th><th>${esc(t("exp.q.c.hosts"))}</th><th>${esc(t("exp.q.c.quad"))}</th><th>OpenAttacks</th><th>${esc(t("exp.q.c.ext"))}</th></tr></thead><tbody>${rows}</tbody></table></div></details>
    <p class="note">${esc(t("exp.q.val",{k:nf(A.external_overlap),n:nf(Q.meta.top),rd:rho(A.rho_domains_external),rh:rho(A.rho_hosts_external),ko:nf(A.openattacks_overlap),ro:rho(A.rho_domains_openattacks)}))}</p>
    <p class="links"><a class="hl" href="${esc((state.translations?.base||"https://github.com/Ridd1kulusC0d3r/LLmInjection/blob/main/")+"docs/"+(lang==="pt"?"pt-BR/QUADRANTE-AOF.md":"AOF-QUADRANT.md"))}" rel="noopener">${esc(t("exp.q.doc"))} →</a></p></section>`;
}
function renderExposureTI(){
  const box=$("#expBody");if(!box)return;const d=SP.exp,B=SP.expb;
  if(!d){box.innerHTML=`<p class="note">${esc(t("exp.none"))}</p>`;return}
  if(!B){box.innerHTML=`<p class="note">${esc(t("exp.none"))}</p>`;return}
  const T=d.totals,M=d.meta,F=B.bluf,S=B.meta.source,raw=Object.fromEntries(d.agents.map(a=>[a.slug,a]));
  EXPV.lead=F.lead;EXPV.leadName=F.lead_name;
  const focus=expFocusSlug(),fg=focus&&B.groups.find(g=>g.agents.includes(focus))?.key;
  const G=Object.fromEntries(B.groups.map(g=>[g.key,g.agents]));
  const down=G.confirmed.filter(s=>s!==F.lead&&B.agents[s].d7?.pct<0).length;
  const bars=(rows,max,lab)=>`<div class="bars sm">${rows.map(([k,n])=>`<div class="bar"><span>${lab?lab(k):esc(k)}</span><i style="width:${(100*n/max).toFixed(1)}%"></i><b>${nf(n)}</b></div>`).join("")}</div>`;
  const cm=Math.max(1,...d.countries.map(c=>c[1])),lt=new Set(d.latam.countries.map(c=>c[0]));
  const adm=S?`${S.reliability}${S.credibility}`:"–";
  const kpi=(v,lab,mean,delta)=>`<div class="stat xstat"><b>${v}</b><span>${esc(lab)}</span>${delta||""}<small>${esc(mean)}</small></div>`;
  const act=x=>x.kind==="detect"?`<li><a href="#" class="tchip" data-id="${esc(x.id)}">${esc(x.id)}</a> ${esc(t("exp.act.detect",{name:x.name,n:nf(x.agents),ips:nf(x.ips)}))}${x.hunts.length?` <span class="id">${esc(t("exp.hunt.packs"))}</span> ${x.hunts.map(h=>{const hh=Object.values(B.agents).flatMap(a=>a.hunts).find(y=>y.id===h);return`<a class="tchip" href="#tab=pirs${hh?.pir?"&pir="+encodeURIComponent(hh.pir):""}" data-nav${hh?` title="${esc(hh.title)}" lang="pt"`:""}>${esc(h)}</a>`}).join(" ")}`:""}</li>`
    :x.kind==="c2"?`<li>${esc(t("exp.act.c2",{n:nf(x.ips),list:x.top.map(([k,n])=>k+" "+nf(n)).join(", ")}))}</li>`
    :x.kind==="cdn"?`<li>${esc(t("exp.act.cdn",{n:nf(x.ips)}))}</li>`:"";
  box.innerHTML=`<div class="xmast" role="note"><span><b>${esc(t("exp.m.ref"))}</b> ${esc(M.ref_day)} · ${esc(t("exp.m.window",{since:M.active_since}))}</span>
      <span title="${esc(S?tOr("method.adm.rel"+S.reliability+".v","")+" · "+tOr("method.adm.cred"+S.credibility+".v",""):"")}"><b>${esc(t("exp.m.source"))}</b> ${esc(S?.publisher||"offensive.agency")} · Admiralty <span class="xadm">${esc(adm)}</span></span>
      <span><b>${esc(t("exp.m.method"))}</b> ${esc(t("exp.m.passive"))}</span><span class="xtlp">TLP:CLEAR</span></div>
    <section class="bluf-box xbluf" aria-labelledby="exp-bluf-h"><h3 id="exp-bluf-h" class="lh">BLUF</h3><div class="bluf-t">
      <p>${esc(t("exp.bluf.lead",{name:F.lead_name,share:expPct(F.lead_share,false),total:nf(T.active_ips),d7:expPct(F.lead_d7?.pct)}))}${down?" "+esc(t("exp.bluf.down",{n:nf(down)})):""}</p>
      <p>${esc(t("exp.bluf.conf",{n:nf(F.confirmed_agents),agents:nf(F.agents),pct:expPct(F.confirmed_pct,false),pairs:nf(F.pairs)}))}</p>
      ${F.panel?`<p>${esc(t("exp.bluf.trend",{k:nf(F.panel.agents),from:F.panel.from,pct:expPct(F.panel.pct),days:nf(F.panel.days),a:nf(B.meta.history.tracked_first),b:nf(B.meta.history.tracked_last)}))}</p>`:""}
      <p>${esc(t("exp.bluf.c2",{c2:nf(F.c2),latam:nf(F.latam),br:nf(F.br)}))}</p></div>
      <p class="note xsowhat">${esc(t("exp.bluf.caveat"))}</p></section>
    <div class="strip xstrip">${kpi(nf(T.active_ips),t("exp.active"),t("exp.k.active"),expDelta(B.kpi.active,t("exp.d.7")))}${kpi(nf(T.all_time_ips),t("exp.alltime"),t("exp.k.alltime"))}${kpi(nf(T.new_ips),t("exp.new"),t("exp.k.new"),expDelta(B.kpi.new,t("exp.d.7")))}${kpi(nf(T.multi_agent_ips),t("exp.multi"),t("exp.k.multi"))}${kpi(nf(T.ips_with_c2),t("exp.c2"),t("exp.k.c2"))}${kpi(nf(d.latam.total),t("exp.latam"),t("exp.k.latam"))}</div>
    <p class="note xkn">${esc(t("exp.k.note"))}</p>
    <div class="dash two xtop"><div class="dp"><h3 id="exp-tr-h">${esc(t("exp.tr.h"))}</h3><p class="note">${esc(t("exp.tr.sub",{a:nf(B.meta.history.tracked_first),b:nf(B.meta.history.tracked_last)}))}</p><div class="xchart" data-xchart></div>
      <ul class="xleg"><li><i class="s-total"></i>${esc(t("exp.tr.total"))}</li><li><i class="s-lead"></i>${esc(F.lead_name)}</li><li><i class="s-panel"></i>${esc(t("exp.tr.panel",{n:nf(B.trend.panel_agents),from:B.meta.history.first}))}</li></ul></div>
      <div class="dp xact"><h3>${esc(t("exp.act.h"))}</h3><ol class="xactl">${B.actions.map(act).join("")}</ol><p class="note">${esc(t("exp.act.note"))}</p></div></div>
    <section class="xgrp" aria-labelledby="exp-g1"><h3 class="xg-h" id="exp-g1">${esc(t("exp.g.confirmed"))} <span>${nf(G.confirmed.length)}</span></h3><p class="note">${esc(t("exp.g.confirmed.sub"))}</p>
      <div class="xcards">${G.confirmed.map(s=>expCard(s,B.agents[s],raw[s],focus===s)).join("")}</div></section>
    <section class="xgrp" aria-labelledby="exp-g2"><h3 class="xg-h" id="exp-g2">${esc(t("exp.g.documented"))} <span>${nf(G.documented.length)}</span></h3><p class="note">${esc(t("exp.g.documented.sub",{n:nf(B.meta.tail_max)}))}</p>${expRows(G.documented,B,raw,focus)}</section>
    <section class="xgrp" aria-labelledby="exp-g3"><details class="xtail"${fg==="tail"?" open":""}><summary><h3 class="xg-h" id="exp-g3">${esc(t("exp.g.tail"))} <span>${nf(G.tail.length)}</span></h3> <span class="note">${esc(t("exp.g.tail.sub",{n:nf(B.meta.tail_max),ips:nf(G.tail.reduce((s,x)=>s+B.agents[x].active,0))}))}</span></summary>${expRows(G.tail,B,raw,focus)}</details></section>
    ${expQuadrant(SP.aofq)}
    <h3 class="sect">${esc(t("exp.infra"))}</h3>
    <div class="dash two"><div class="dp"><h3>${esc(t("exp.countries"))}</h3>${bars(d.countries.slice(0,15),cm,k=>lt.has(k)?`<b>${esc(k)}</b> · LATAM`:esc(k))}<p class="note" style="margin-top:12px">${esc(t("exp.latam.line",{list:d.latam.countries.map(([c,n])=>c+" "+n).join(", ")||"–"}))}</p></div>
    <div class="dp"><h3>${esc(t("exp.c2same"))}</h3>${bars(d.c2_same_ip,Math.max(1,...d.c2_same_ip.map(x=>x[1])))}<h3 style="margin-top:18px">${esc(t("exp.pairs"))}</h3>${bars(d.agent_pairs.slice(0,8),Math.max(1,...d.agent_pairs.map(x=>x[1])))}</div></div>
    <div class="dash two"><div class="dp"><h3>${esc(t("exp.network"))}</h3>${bars(Object.entries(T.network).sort((a,b)=>b[1]-a[1]),T.active_ips||1,k=>esc(tOr("exp.net."+k,k)))}<p class="note" style="margin-top:12px">${esc(t("exp.cdn"))}</p></div>
    <div class="dp"><h3>${esc(t("exp.clusters"))}</h3><ul class="plain">${d.clusters.map(c=>`<li><a class="out" href="${esc(c.tracker_url)}" rel="noopener">${esc(c.slug)}</a> · ${nf(c.hosts)} ${c.tool_id?chipLink(c.tool_id):""}</li>`).join("")}</ul><p class="note">${esc(t("exp.cluster.note"))}</p></div></div>
    ${SP.dos?.size?`<p class="links"><a class="hl" href="#tab=dossiers" data-nav>${esc(t("exp.dossiers"))} (${SP.dos.size}) →</a></p>`:""}<h3 class="sect">${esc(t("exp.use"))}</h3><p class="note">${esc(t("exp.use.body"))}</p><p class="links">${Object.entries(M.exports).map(([k,u])=>`<a class="out" href="${esc(u)}" rel="noopener">${esc(k)}</a>`).join("")}</p>
    <p class="note" style="margin-top:18px">${esc(t("exp.caveat"))} ${esc(t("exp.ref"))}</p>`;
  const ch=box.querySelector("[data-xchart]");if(ch)ch.innerHTML=expTrendSvg(B.trend,Math.max(280,Math.min(760,Math.floor(ch.clientWidth||600))));
  if(focus&&EXPV.scrolled!==focus){EXPV.scrolled=focus;const el=document.getElementById("exp-"+focus);if(el)setTimeout(()=>{el.scrollIntoView({block:"start",behavior:"auto"});el.focus({preventScroll:true})},60)}
}
