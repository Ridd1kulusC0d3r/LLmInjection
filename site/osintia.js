/* OsintIA page, from osintia.json (built by scripts/build_osintia.py from data/agent-signatures.json, the exposure
   tracker and data/tools.json). Tracks agentic offensive frameworks through three lenses: target-side attribution of
   their traffic, consoles exposed on the internet, and confirmed malicious use. A 2x2 grid crosses the first two; a
   cell or a lens card filters the table. Loaded on first visit. */
const OI={lens:""};
const OI_LENS=["both","traffic","infra","blind"];
const oiRec=r=>r.dossier?`<a href="#tab=dossiers&dossier=${encodeURIComponent(r.dossier)}"><code>${esc(r.ref)}</code></a>`:r.repo?`<a href="${esc(r.repo)}" target="_blank" rel="noopener"><code>${esc(r.ref)}</code></a>`:r.ref?`<code>${esc(r.ref)}</code>`:"–";
const oiAlt=r=>{const a=[];if(r.study_name)a.push(t("oi.study_as",{n:r.study_name}));if((r.aka||[]).length)a.push(t("oi.aka",{n:r.aka.slice(0,4).join(", ")}));return a.length?`<div class="note">${esc(a.join(" · "))}</div>`:""};
const oiMatch=(r,q)=>(!OI.lens||r.lens===OI.lens)&&(!q||norm([r.name,r.study_name,...(r.aka||[]),r.ref,r.stack,r.note].join(" ")).includes(q));
const oiYN=v=>v==="yes"||v==="no"?t("oi.att."+v):v;
const oiDot=v=>`<span class="oi-dot oi-dot-${v}" aria-hidden="true"></span>`;
function oiStages(S){
  if(!S)return"";const cols=S.stages,groups=["built-for-intrusion","used-for-intrusion","harness-or-web-tool"];
  const name=r=>r.dossier?`<a href="#tab=dossiers&dossier=${encodeURIComponent(r.dossier)}">${esc(r.name)}</a>`:r.repo?`<a href="${esc(r.repo)}" target="_blank" rel="noopener">${esc(r.name)}</a>`:esc(r.name);
  const cell=(r,s)=>`<td class="oi-st oi-${r.stages[s]}" title="${esc(t("oi.stg.v."+r.stages[s]))}">${oiDot(r.stages[s])}<span class="vh">${esc(t("oi.stg.v."+r.stages[s]))}</span>${r.qualified.includes(s)?"*":""}</td>`;
  return `<h3>${esc(t("oi.stg"))}</h3><p class="note">${esc(t("oi.stg.note"))}</p><p class="note oi-legend">${["code","wrapped","model","absent"].map(v=>`${oiDot(v)} ${esc(t("oi.stg.v."+v))}`).join(" &nbsp; ")} &nbsp; * ${esc(t("oi.stg.q"))}</p>
    <div class="table-wrap"><table class="tbl"><thead><tr><th scope="col">Framework</th>${cols.map(s=>`<th scope="col">${esc(t("oi.stg.c."+s))}</th>`).join("")}<th scope="col">${esc(t("oi.stg.c.use"))}</th></tr></thead>
    <tbody>${groups.map(g=>`<tr><th scope="rowgroup" colspan="${cols.length+2}">${esc(t("oi.stg.g."+g))}</th></tr>`+S.rows.filter(r=>r.group===g).map(r=>`<tr><td>${name(r)} <code>${esc(r.ref)}</code>${r.note?`<div class="note" lang="en">${esc(r.note)}</div>`:""}</td>${cols.map(s=>cell(r,s)).join("")}<td lang="en">${esc(r.reported_use)}</td></tr>`).join("")).join("")}
    <tr><td><b>${esc(t("oi.stg.totals",{n:nf(S.rows.length)}))}</b></td>${cols.map(s=>`<td class="oi-st"><b>${nf(S.totals[s])}</b></td>`).join("")}<td></td></tr></tbody></table></div>
    <p class="note">${esc(t("oi.stg.take"))}</p><p class="note">${esc(t("oi.stg.src",{date:S.read_on}))} <a class="out" href="https://procyon.sh/2026/where-the-capability-lives/" rel="noopener">procyon.sh</a> · <a class="out" href="https://github.com/RedTeamRaccoon/ai-pentest-framework-indicators" rel="noopener">ai-pentest-framework-indicators</a> · <code>${esc(S.indicator_pack)}</code></p>`;
}
const oiEv=e=>e==="confirmed"?`<span class="tcb ev-observed">${esc(t("oi.ev.confirmed"))}</span>`:esc(t("oi.ev."+(e||"none")));
function oiCell(rows,lens,head){
  const on=OI.lens===lens;
  const chips=rows.filter(r=>r.lens===lens).slice(0,18).map(r=>`<span class="oi-chip${r.evidence==="confirmed"?" hot":""}" title="${esc([r.name,r.study_name,...(r.aka||[])].filter(Boolean).join(" / "))}">${esc(r.name)}</span>`).join("");
  const n=rows.filter(r=>r.lens===lens).length;
  return `<button type="button" class="oi-q${on?" on":""}" data-oilens="${lens}" aria-pressed="${on}"><span class="oi-qh"><b>${nf(n)}</b> ${esc(t("oi.lens."+lens))}</span><span class="oi-qn">${esc(head)}</span><span class="oi-chips">${chips}${n>18?`<span class="oi-more">+${nf(n-18)}</span>`:""}</span></button>`;
}
function renderOsintia(){
  const box=$("#oiBody");if(!box)return;const D=SP.osintia;
  if(!D){box.innerHTML=`<p class="empty">${esc(t("common.nothing"))}</p>`;return}
  const q=norm($("#oiFilter")?.value||""),c=D.counts,h=D.headline,s=D.study;
  const rows=D.rows.filter(r=>oiMatch(r,q));
  box.innerHTML=`<div class="callout"><span class="k">BLUF</span><p>${esc(t("oi.bluf",{audited:nf(h.audited),yes:nf(h.attributable_yes),confirmed:nf(c.confirmed),traffic:nf(c.confirmed_traffic_attributable),exposed:nf(c.confirmed_exposed)}))}</p>
    <p class="note">${esc(t("oi.regional"))}</p></div>
    <h3>${esc(t("oi.grid"))}</h3><p class="note">${esc(t("oi.grid.note",{hosts:nf(c.active_hosts),date:D.exposure_as_of}))}</p>
    <div class="oi-grid">
      <span></span><span class="oi-ax">${esc(t("oi.ax.exposed"))}</span><span class="oi-ax">${esc(t("oi.ax.notexposed"))}</span>
      <span class="oi-ay">${esc(t("oi.ax.traffic"))}</span>${oiCell(D.rows,"both",t("oi.q.both"))}${oiCell(D.rows,"traffic",t("oi.q.traffic"))}
      <span class="oi-ay">${esc(t("oi.ax.notraffic"))}</span>${oiCell(D.rows,"infra",t("oi.q.infra"))}${oiCell(D.rows,"blind",t("oi.q.blind"))}
    </div>
    <p class="note"><span class="oi-chip hot">${esc(t("oi.ev.confirmed"))}</span> ${esc(t("oi.legend"))}</p>
    <h3>${esc(t("oi.beh"))}</h3><p class="note">${esc(t("oi.beh.note"))}</p>
    <div class="table-wrap"><table class="tbl"><thead><tr>${["oi.beh.c.what","oi.beh.c.agent","oi.beh.c.scanner","oi.beh.c.attacker"].map(k=>`<th scope="col">${esc(t(k))}</th>`).join("")}</tr></thead>
    <tbody>${D.behaviour.map(b=>`<tr><td>${esc(t("oi.beh."+b.key))}</td><td><b>${esc(oiYN(b.agent))}</b></td><td>${esc(oiYN(b.scanner))}</td><td>${esc(oiYN(b.attacker)||"–")}</td></tr>`).join("")}</tbody></table></div>
    ${oiStages(D.stages)}
    <h3>${esc(t("oi.table"))} <span class="id">${nf(rows.length)}</span>${OI.lens?` <button type="button" class="chip on" data-oilens="">${esc(t("oi.lens."+OI.lens))} ×</button>`:""}</h3>
    <p class="note">${esc(t("oi.table.note",{audited:nf(c.audited),incat:nf(c.audited_in_catalogue),outcat:nf(c.audited_not_in_catalogue),extra:nf(c.not_audited)}))} ${esc(t("oi.names",{n:nf(c.audited_named_differently)}))}</p>
    ${rows.length?`<div class="table-wrap"><table class="tbl"><thead><tr>${["oi.c.name","oi.c.rec","oi.c.misuse","oi.c.hosts","oi.c.att","oi.c.val","oi.c.lens"].map(k=>`<th scope="col">${esc(t(k))}</th>`).join("")}</tr></thead>
    <tbody>${rows.map(r=>`<tr><td>${esc(r.name)}${oiAlt(r)}${r.stack?`<div class="note">${esc(r.stack)}</div>`:""}</td><td>${oiRec(r)}</td><td>${oiEv(r.evidence)}</td><td>${r.active?nf(r.active):"–"}</td>
      <td title="${esc(r.note)}">${esc(t("oi.att."+r.attribution))}</td><td>${esc(t("oi.val."+(r.validation||"none")))}</td><td>${esc(t("oi.lens."+r.lens))}</td></tr>`).join("")}</tbody></table></div>`:`<p class="empty">${esc(t("common.nothing"))}</p>`}
    <div class="warn"><h3>${esc(t("oi.lim"))}</h3><ul>${["oi.lim.1","oi.lim.2","oi.lim.3","oi.lim.4"].map(k=>`<li>${esc(t(k))}</li>`).join("")}</ul>
    <h3>${esc(t("oi.inc"))}</h3><ul>${D.inconsistencies.map(x=>`<li lang="en">${esc(x)}</li>`).join("")}</ul></div>
    <p class="note">${esc(t("oi.src",{date:s.read_on,commit:s.commit,cdate:s.commit_date}))} <a class="out" href="${esc(s.repository)}" rel="noopener">${esc(s.repository.replace("https://github.com/",""))}</a> · <code>${esc(s.source_id)}</code> · ${esc(s.license)} · <a class="out" href="${esc(REPO_BLOB)}docs/pt-BR/OSINTIA.md" rel="noopener">OSINTIA.md</a></p>`;
}
document.addEventListener("input",e=>{if(e.target.id==="oiFilter")renderOsintia()});
document.addEventListener("click",e=>{const b=e.target.closest("[data-oilens]");if(!b||!b.closest("#osintia"))return;const v=b.dataset.oilens;OI.lens=OI.lens===v?"":v;renderOsintia()});
