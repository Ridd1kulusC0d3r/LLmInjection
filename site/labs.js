/* Labs and third-party repositories page, from third-party.json (built by scripts/build_third_party.py from
   data/ecosystem.json, data/tool-dossiers and the exposure tracker). Three tables: practice labs, agentic pentest and
   red-team frameworks, LLM red-team and evaluation tools. A filter narrows all three. Loaded on first visit. */
const LB={data:null};
const lbRepo=r=>r.url?`<a class="out" href="${esc(r.url)}" rel="noopener">${esc(r.url.replace("https://github.com/",""))}</a>`:`<span class="note">${esc(t("lb.norepo"))}</span>`;
const lbRec=r=>r.dossier?`<a href="#tab=dossiers&dossier=${encodeURIComponent(r.dossier)}"><code>${esc(r.ref)}</code></a>`:`<code>${esc(r.ref)}</code>`;
const lbMatch=(r,q)=>!q||norm([r.name,r.url,r.license,r.ref,r.dossier||""].join(" ")).includes(q);
function lbTable(head,rows,cell){
  return rows.length?`<div class="table-wrap"><table class="tbl"><thead><tr>${head.map(h=>`<th scope="col">${esc(t(h))}</th>`).join("")}</tr></thead><tbody>${rows.map(r=>`<tr>${cell(r).map(c=>`<td>${c}</td>`).join("")}</tr>`).join("")}</tbody></table></div>`:`<p class="empty">${esc(t("common.nothing"))}</p>`;
}
function renderLabs(){
  const box=$("#labsBody");if(!box)return;const D=SP.labs;
  if(!D){box.innerHTML=`<p class="empty">${esc(t("common.nothing"))}</p>`;return}
  const q=norm($("#lbFilter")?.value||""),c=D.counts,dash="–";
  const labs=D.labs.filter(r=>lbMatch(r,q)),agents=D.agents.filter(r=>lbMatch(r,q)),evals=D.evals.filter(r=>lbMatch(r,q));
  box.innerHTML=`<p class="note">${esc(t("lb.summary",{labs:nf(c.labs),agents:nf(c.agents),dossiers:nf(c.agents_with_dossier),evals:nf(c.evals),misuse:nf(c.agents_misuse_confirmed),exposed:nf(c.agents_exposed),date:D.as_of}))}</p>
    <div class="warn"><h3>${esc(t("lb.before"))}</h3><ul>${["lb.r1","lb.r2","lb.r3","lb.r4","lb.r5"].map(k=>`<li>${esc(t(k))}</li>`).join("")}</ul>
    <p><a class="out" href="${esc(REPO_BLOB)}docs/GUARDRAILS-AGENTIC-SELF-TEST.md" rel="noopener">GUARDRAILS-AGENTIC-SELF-TEST.md</a></p></div>
    <h3>${esc(t("lb.labs"))} <span class="id">${nf(labs.length)}</span></h3>
    ${lbTable(["lb.c.lab","lb.c.repo","lb.c.licence","lb.c.last","lb.c.tech","lb.c.rec"],labs,r=>[esc(r.name),lbRepo(r),esc(r.license||dash),esc(r.last_commit||dash),r.techniques.map(x=>`<code>${esc(x)}</code>`).join(" ")||dash,lbRec(r)])}
    <h3>${esc(t("lb.agents"))} <span class="id">${nf(agents.length)}</span></h3><p class="note">${esc(t("lb.agents.note"))}</p>
    ${lbTable(["lb.c.tool","lb.c.repo","lb.c.licence","lb.c.activity","lb.c.tier","lb.c.misuse","lb.c.exposed","lb.c.rec"],agents,r=>[esc(r.name),lbRepo(r),esc(r.license||dash),esc(r.last_activity||dash),esc(r.tier||dash),esc(t("lb.ev."+(r.evidence||"none"))),r.active?nf(r.active):dash,lbRec(r)])}
    <h3>${esc(t("lb.evals"))} <span class="id">${nf(evals.length)}</span></h3>
    ${lbTable(["lb.c.tool","lb.c.repo","lb.c.licence","lb.c.last","lb.c.rec"],evals,r=>[esc(r.name),lbRepo(r),esc(r.license||dash),esc(r.last_commit||dash),lbRec(r)])}`;
}
document.addEventListener("input",e=>{if(e.target.id==="lbFilter")renderLabs()});
