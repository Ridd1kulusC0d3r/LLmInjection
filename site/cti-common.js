/* Shared by the analytic registers (Análise): indicators and warnings, key assumptions, collection gaps and victimology.
   Data comes from cti-views.json and victimology.json (scripts/build_site.py); every text is the analyst's pt-BR note. */
const CTI={f:{iw:{},ka:{},cg:{},vic:{focus:"all"}}};
/* the page modules load in parallel with this file, so their renderers are looked up by name when a chip is clicked */
const CTI_RENDER={iw:"renderIw",ka:"renderKa",cg:"renderGaps",vic:"renderVictims"};
const ctiConf=c=>(({alta:()=>t("conf.high"),"média":()=>t("conf.medium"),baixa:()=>t("conf.low")})[c]||(()=>c||"–"))();
const ctiPrio=c=>(({alta:()=>t("cti.pr.high"),"média":()=>t("cti.pr.medium"),baixa:()=>t("cti.pr.low")})[c]||(()=>c||"–"))();
/* KJ, PIR, repository paths and record ids each get the right link; anything unknown stays a plain id */
function ctiRef(id){
  if(/^KJ\d+$/.test(id))return `<span class="tlb">${esc(id)}</span>`;
  if(/^PIR-\d+$/.test(id))return `<a class="tlb" href="#tab=pirs&pir=${esc(id)}" data-nav>${esc(id)}</a>`;
  if(/^(data|docs|scripts|reports|detections|references)\//.test(id))return `<a class="out" href="${esc(REPO_BLOB+id.split("#")[0])}" rel="noopener">${esc(id)}</a>`;
  if(/^IW-\d+$/.test(id))return `<a class="tlb" href="#tab=iw" data-nav>${esc(id)}</a>`;
  if(/^KA-\d+$/.test(id))return `<a class="tlb" href="#tab=assumptions" data-nav>${esc(id)}</a>`;
  if(/^CG-\d+$/.test(id))return `<a class="tlb" href="#tab=gaps" data-nav>${esc(id)}</a>`;
  return nodeChip(id);
}
const ctiRefs=ids=>(ids||[]).length?(ids||[]).map(ctiRef).join(" "):"–";
const ctiKj=id=>(SP.cti?.kjs||[]).find(k=>k.id===id);
/* one row of toggle chips; data-ctif="view:key:value" (an empty value clears the filter) */
function ctiChips(view,key,label,opts){
  const cur=CTI.f[view][key]||"";
  return `<div class="chips seg" role="group" aria-label="${esc(label)}"><span class="id">${esc(label)}</span>${[["",t("cti.all")],...opts].map(([v,l])=>`<button type="button" class="chip${cur===v?" on":""}" data-ctif="${esc(view)}:${esc(key)}:${esc(v)}" aria-pressed="${cur===v}">${esc(l)}</button>`).join("")}</div>`;
}
const ctiKjOpts=()=>(SP.cti?.kjs||[]).map(k=>[k.id,k.id]);
const ctiPirOpts=()=>(SP.cti?.pirs||[]).map(p=>[p.id,p.id]);
const ctiFb=page=>`<a class="out fb-link" href="${esc(fbHref(page))}" rel="noopener">${esc(t("fb.link"))}</a>`;
function ctiHead(meta,page){
  return `${ptOnly()}<p class="note">${esc(t("cti.asof",{date:meta?.as_of||"–",review:meta?.review||"–"}))} · TLP:${esc(meta?.tlp||"CLEAR")} · <a class="out" href="${esc(REPO_BLOB+"docs/pt-BR/INDICADORES-PREMISSAS-LACUNAS.md")}" rel="noopener">${esc(t("cti.doc"))}</a> · ${ctiFb(page)}</p>
    ${meta?.method_pt?`<details class="cti-method"><summary>${esc(t("cti.method"))}</summary><p>${esc(meta.method_pt)}</p></details>`:""}`;
}
document.addEventListener("click",e=>{
  const b=e.target.closest("[data-ctif]");if(!b)return;
  const [view,key,...rest]=b.dataset.ctif.split(":"),v=rest.join(":");
  CTI.f[view][key]=v;if(key!=="lim")delete CTI.f[view].lim;window[CTI_RENDER[view]]?.();
});
