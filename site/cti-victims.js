/* Victimology (data/victimology.json): campaigns, incidents and tool diamonds by victim sector × region, with a Brazil/LATAM focus.
   Missing sector or region stays "não informado"; nothing is inferred. A cell click lists the records behind it. */
const VIC_NS="não informado";
const VIC_MACRO={GLOBAL:()=>t("vic.r.global"),LATAM:()=>t("vic.r.latam"),"SOUTH-AMERICA":()=>t("vic.r.southamerica"),"NORTH-AMERICA":()=>t("vic.r.northamerica"),
  EUROPE:()=>t("vic.r.europe"),AFRICA:()=>t("vic.r.africa"),"WEST-AFRICA":()=>t("vic.r.westafrica"),"MIDDLE-EAST":()=>t("vic.r.middleeast"),
  "ASIA-PACIFIC":()=>t("vic.r.asiapacific"),"EAST-ASIA":()=>t("vic.r.eastasia"),"SOUTHEAST-ASIA":()=>t("vic.r.southeastasia")};
const vicRegion=c=>c===VIC_NS?t("vic.ns"):VIC_MACRO[c]?VIC_MACRO[c]():/^[A-Z]{2}$/.test(c)?ccName(c):c;
const vicSector=s=>s===VIC_NS?t("vic.ns"):s;
const vicHeat=c=>c?Math.min(4,1+Math.floor(Math.log2(c)/2)):0;
const VIC_FOCUS={all:()=>t("vic.f.all"),latam:()=>t("vic.f.latam"),br:()=>t("vic.f.br")};
function renderVictims(){
  const box=$("#vicBody");if(!box)return;const V=SP.vic;
  if(!V){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const f=CTI.f.vic,focus=f.focus||"all",M=V.meta,C=M.counts||{};
  const inFocus=r=>focus==="all"?true:focus==="br"?r==="BR":(M.latam_focus||[]).includes(r);
  const cells=V.cells.filter(c=>inFocus(c.region));
  const regions=[...new Set(cells.map(c=>c.region))].sort((a,b)=>(a===VIC_NS)-(b===VIC_NS)||cells.filter(c=>c.region===b).reduce((s,c)=>s+c.count,0)-cells.filter(c=>c.region===a).reduce((s,c)=>s+c.count,0));
  const sectors=[...new Set(cells.map(c=>c.sector))].sort((a,b)=>(a===VIC_NS)-(b===VIC_NS)||a.localeCompare(b));
  const at=(s,r)=>cells.find(c=>c.sector===s&&c.region===r);
  const sel=f.cell&&V.cells.find(c=>`${c.sector}|${c.region}`===f.cell);
  const recs=Object.fromEntries(V.records.map(r=>[r.id,r]));
  const recLink=r=>r.kind==="tool"&&r.diamond?`<a href="#tab=diamond&dm=${esc(r.diamond)}" data-nav>${esc(r.name)}</a>`:nodeChip(r.record,r.name);
  box.innerHTML=ctiHead(M,"Vitimologia")+
    `<div class="kpis cti-kpis"><div><b>${nf(C.entries||0)}</b><span>${esc(t("vic.k.records"))}</span></div><div><b>${nf(C.with_sector_and_region||0)}</b><span>${esc(t("vic.k.both"))}</span></div>
      <div><b>${nf(C.sector_not_stated||0)}</b><span>${esc(t("vic.k.nosector"))}</span></div><div><b>${nf(C.region_not_stated||0)}</b><span>${esc(t("vic.k.noregion"))}</span></div>
      <div><b>${nf(C.latam||0)}</b><span>${esc(t("vic.f.latam"))}</span></div><div><b>${nf(C.brazil||0)}</b><span>${esc(t("vic.f.br"))}</span></div></div>
    <p class="note">${esc(t("vic.note"))}</p>
    <div class="chips seg" role="group" aria-label="${esc(t("vic.focus"))}"><span class="id">${esc(t("vic.focus"))}</span>${Object.keys(VIC_FOCUS).map(k=>`<button type="button" class="chip${focus===k?" on":""}" data-ctif="vic:focus:${k}" aria-pressed="${focus===k}">${esc(VIC_FOCUS[k]())}</button>`).join("")}</div>
    ${cells.length?`<div class="table-wrap vic-wrap"><table class="tbl vic-tbl"><caption class="id">${esc(t("vic.caption"))}</caption><thead><tr><th scope="col">${esc(t("vic.region"))} \\ ${esc(t("vic.sector"))}</th>${sectors.map(s=>`<th scope="col">${esc(vicSector(s))}</th>`).join("")}</tr></thead><tbody>
      ${regions.map(r=>`<tr><th scope="row">${esc(vicRegion(r))} <span class="id">${esc(r===VIC_NS?"":r)}</span></th>${sectors.map(s=>{const c=at(s,r),n=c?c.count:0,k=`${s}|${r}`;
        return `<td class="num">${n?`<button type="button" class="heat h${vicHeat(n)}${f.cell===k?" on":""}" data-ctif="vic:cell:${esc(k)}" aria-pressed="${f.cell===k}" aria-label="${esc(t("vic.cell",{n,sector:vicSector(s),region:vicRegion(r)}))}">${nf(n)}</button>`:`<span class="heat h0">0</span>`}</td>`}).join("")}</tr>`).join("")}
      </tbody></table></div>`:`<p class="empty">${esc(M.no_regional_evidence||t("common.nothing"))}</p>`}
    ${sel?`<section class="dp vic-sel"><h3>${esc(vicSector(sel.sector))} × ${esc(vicRegion(sel.region))} · ${nf(sel.count)}</h3><ul class="ent-src">${sel.records.map(id=>{const r=recs[id];return r?`<li>${recLink(r)} <span class="id">${esc(typeLabel(r.kind))} · ${esc(r.date||t("common.undated"))}${r.pairing==="marginal"?` · ${esc(t("vic.marginal"))}`:""}</span></li>`:`<li>${ctiRef(id)}</li>`}).join("")}</ul></section>`:`<p class="id">${esc(t("vic.pick"))}</p>`}`;
}
