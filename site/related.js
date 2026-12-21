/* "Other projects" strip above the footer, from related.json (data/related-projects.json). Loaded before app.js. */
const REL={data:null};
async function loadRelated(){try{REL.data=await fetch("related.json").then(r=>r.ok?r.json():null)}catch(_){REL.data=null}renderRelated()}
function renderRelated(){
  const box=document.getElementById("related");if(!box)return;const D=REL.data;
  if(!D){box.hidden=true;return}
  box.hidden=false;
  box.innerHTML=`<div class="rel-h"><h2>${esc(t("rel.title"))}</h2><p class="note">${esc(t("rel.sub"))}</p></div><div class="rel-grid">${D.projects.map(p=>{const main=p.site||p.repo;
    return`<article class="rel"><span class="id">${esc(t("rel.topic."+p.topic))}</span><h3><a href="${esc(main)}" rel="noopener">${esc(p.name)}</a></h3><p>${esc(I18N.lang==="pt"?p.desc_pt:p.desc_en)}</p><p class="rel-l">${p.site?`<a href="${esc(p.site)}" rel="noopener">${esc(t("rel.site"))}</a>`:""}${p.repo?`<a href="${esc(p.repo)}" rel="noopener">GitHub</a>`:""}</p></article>`}).join("")}</div>`;
}
