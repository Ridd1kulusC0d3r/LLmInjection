/* Key assumptions check (data/key-assumptions.json): the premises each key judgment rests on and the test that would break them. */
const KA_SOL={"sólida":()=>t("cti.sol.solid"),"com ressalvas":()=>t("cti.sol.caveats"),"frágil":()=>t("cti.sol.fragile")};
function renderKa(){
  const box=$("#kaBody");if(!box)return;const D=SP.cti?.ka;
  if(!D){box.innerHTML=`<p class="empty">${esc(t("an.none"))}</p>`;return}
  const f=CTI.f.ka,all=D.assumptions;
  const rows=all.filter(r=>(!f.kj||r.kj===f.kj)&&(!f.sol||r.solidity===f.sol));
  const kjs=[...new Set(rows.map(r=>r.kj))];
  box.innerHTML=ctiHead(D.meta,"Checagem de premissas-chave")+
    `<div class="kpis cti-kpis"><div><b>${nf(all.length)}</b><span>${esc(t("cti.ka.total"))}</span></div>${Object.keys(KA_SOL).map(k=>`<div><b>${nf(all.filter(r=>r.solidity===k).length)}</b><span>${esc(KA_SOL[k]())}</span></div>`).join("")}</div>
    ${ctiChips("ka","kj",t("cti.kj"),ctiKjOpts())}${ctiChips("ka","sol",t("cti.solidity"),Object.keys(KA_SOL).map(k=>[k,KA_SOL[k]()]))}
    ${kjs.length?kjs.map(id=>{const kj=ctiKj(id);return `<section class="cti-group"><h3 class="sect">${esc(id)}${kj?` · ${esc(kj.text)}`:""}</h3>
      ${kj?`<p class="id">${esc(kj.probability)} · ${esc(t("cti.conf"))}: ${esc(ctiConf(kj.confidence))}</p>`:""}
      <div class="table-wrap"><table class="tbl cti-tbl"><thead><tr><th>${esc(t("cti.ka.assumption"))}</th><th>${esc(t("cti.solidity"))}</th><th>${esc(t("cti.ka.iffails"))}</th><th>${esc(t("cti.ka.test"))}</th></tr></thead><tbody>
      ${rows.filter(r=>r.kj===id).map(r=>`<tr id="${esc(r.id)}"><td><span class="id">${esc(r.id)}</span> ${esc(r.assumption)}<div class="cti-basis">${ctiRefs(r.basis)}</div></td>
        <td><span class="tlb sol-${r.solidity==="sólida"?"ok":r.solidity==="frágil"?"weak":"mid"}">${esc(KA_SOL[r.solidity]?.()||r.solidity)}</span></td><td>${esc(r.if_fails)}</td><td>${esc(r.test)}</td></tr>`).join("")}
      </tbody></table></div></section>`}).join(""):`<p class="empty">${esc(t("common.nothing"))}</p>`}`;
}
