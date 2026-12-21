/* "Histórico de atribuição" on actor pages, from data/attribution-history.json (git history of data/actors.json and the
   intelligence changelog). Shown only for records that have entries; values are as written in the record. */
const ATTR_F={attribution_confidence:()=>t("attr.f.confidence"),nexus_country:()=>t("attr.f.country"),nexus:()=>t("attr.f.nexus"),nexus_type:()=>t("attr.f.type"),aliases:()=>t("attr.f.aliases"),changelog:()=>t("attr.f.changelog")};
const attrVal=v=>v===null||v===undefined||(Array.isArray(v)&&!v.length)?`<span class="id">–</span>`:esc(Array.isArray(v)?v.join(", "):v);
const attrWhy=r=>!r?"–":r.length>200?`<details><summary>${esc(r.slice(0,140))}…</summary>${esc(r)}</details>`:esc(r);
function ctiAttrib(id){
  const rows=(SP.attrib?.changes||[]).filter(c=>c.actor===id);
  if(!rows.length)return "";
  const repo="https://github.com/Ridd1kulusC0d3r/LLmInjection/commit/";
  const src=c=>c.commit?`<a class="out" href="${esc(repo+c.commit)}" rel="noopener"><code>${esc(c.commit.slice(0,7))}</code></a>`:`<a class="out" href="${esc(REPO_BLOB+c.source.split("#")[0])}" rel="noopener">${esc(c.source)}</a>`;
  const list=[...rows].sort((a,b)=>(b.date||"").localeCompare(a.date||""));
  return `<section class="dp ent-attr"><h3>${esc(t("attr.title"))}</h3><p class="note">${esc(t("attr.sub",{n:nf(rows.length)}))}</p>${ptOnly()}
    <div class="table-wrap"><table class="tbl"><thead><tr><th>${esc(t("attr.date"))}</th><th>${esc(t("attr.field"))}</th><th>${esc(t("attr.from"))}</th><th>${esc(t("attr.to"))}</th><th>${esc(t("attr.reason"))}</th><th>${esc(t("attr.source"))}</th></tr></thead><tbody>
    ${list.map(c=>`<tr><td><time datetime="${esc(c.date)}">${esc(c.date||"–")}</time></td><td>${esc(ATTR_F[c.field]?.()||c.field)}</td><td>${attrVal(c.from)}</td><td>${attrVal(c.to)}</td><td>${attrWhy(c.reason)}</td><td>${src(c)}</td></tr>`).join("")}
    </tbody></table></div></section>`;
}
