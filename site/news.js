/* News: short curated items from data/news.json (scripts/build_news.py --json), newest activity first.
   Each card keeps its dated updates, so a story grows as correlated sources are registered. Item text exists in
   English and Portuguese; other languages read the English text, like the rest of the records. */
const NEWS={data:null,tag:""};
async function loadNews(){try{NEWS.data=await fetch("news.json").then(r=>r.ok?r.json():null)}catch(_){NEWS.data=null}}
const newsText=o=>(o&&(I18N.lang==="pt"?o.pt:o.en))||(o&&o.en)||"";
function newsRef(id){
  const n=typeof nodeById==="function"&&state.graph?nodeById(id):null;
  return n?`<a href="#" class="tchip" data-id="${esc(id)}" title="${esc(n.label)}">${esc(id)}</a>`:`<code class="id">${esc(id)}</code>`;
}
const newsSrc=s=>`<li><a class="out" href="${esc(s.url)}" rel="noopener">${esc(s.name)}</a> <span class="id">${esc(s.publisher)} · ${esc(grade(s.grade))}</span></li>`;
function renderNews(){
  const box=$("#newsBody");if(!box)return;
  const d=NEWS.data;if(!d||!d.items||!d.items.length){box.innerHTML=`<p class="empty">${esc(t("news.empty"))}</p>`;return}
  const tags=[...new Set(d.items.flatMap(i=>i.tags||[]))].sort();
  const rows=d.items.filter(i=>!NEWS.tag||(i.tags||[]).includes(NEWS.tag));
  const nsrc=new Set(d.items.flatMap(i=>[...i.sources,...i.updates.flatMap(u=>u.sources)].map(s=>s.id))).size;
  const nupd=d.items.reduce((a,i)=>a+i.updates.length,0);
  const want=new URLSearchParams(location.hash.slice(1)).get("news");
  box.innerHTML=`<div class="strip" style="grid-template-columns:repeat(4,1fr)">${stat(nf(d.items.length),t("news.stat.items"))}${stat(nf(nupd),t("news.stat.updates"))}${stat(nf(nsrc),t("news.stat.sources"))}${stat(esc(d.items[0].last_activity),t("news.stat.latest"))}</div>
    <div class="chips filters ntags" role="group" aria-label="${esc(t("news.filter"))}"><button type="button" class="chip${NEWS.tag?"":" on"}" data-newstag="" aria-pressed="${!NEWS.tag}">${esc(t("news.all"))}</button>${tags.map(g=>`<button type="button" class="chip${NEWS.tag===g?" on":""}" data-newstag="${esc(g)}" aria-pressed="${NEWS.tag===g}">${esc(g)}</button>`).join("")}</div>
    <div class="tl news" style="margin-top:18px">${rows.map(i=>`<div class="d">${esc(i.last_activity)}</div><article class="e nitem" id="${esc(i.id)}"${want===i.id?' data-open="1"':""}>
      <div class="kind">${esc(tOr("news.status."+i.status,i.status))} · ${esc(t("news.event"))} ${esc(i.event_date)} · <a href="#tab=news&news=${esc(i.id)}" class="id">${esc(i.id)}</a></div>
      <h3>${esc(newsText(i.title))}</h3><p>${esc(newsText(i.summary))}</p>
      <p class="note">${esc(t("news.region"))}: ${esc(i.regional_note)}</p>
      ${i.related&&i.related.length?`<div class="chips" style="margin-top:8px">${i.related.map(newsRef).join("")}</div>`:""}
      <details${want===i.id||i.updates.length?" open":""}><summary>${esc(t("news.sources"))} (${i.sources.length})${i.updates.length?` · ${esc(t("news.updates"))} (${i.updates.length})`:""}</summary>
        <ul>${i.sources.map(newsSrc).join("")}</ul>
        ${i.updates.length?`<h4>${esc(t("news.updates"))}</h4><ol class="nupd">${i.updates.map(u=>`<li><b>${esc(u.date)}</b> ${esc(newsText(u.note))}${u.related&&u.related.length?` <span class="chips">${u.related.map(newsRef).join("")}</span>`:""}<ul>${u.sources.map(newsSrc).join("")}</ul></li>`).join("")}</ol>`:""}
      </details></article>`).join("")}</div>
    <p class="note" style="margin-top:18px">${esc(t("news.rule"))}</p>`;
  box.querySelectorAll("[data-newstag]").forEach(b=>b.onclick=()=>{NEWS.tag=b.dataset.newstag;renderNews()});
  if(want){const el=document.getElementById(want);if(el&&$("#news").classList.contains("active"))el.scrollIntoView({block:"start"})}
}
