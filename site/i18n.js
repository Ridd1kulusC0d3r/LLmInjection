/* Minimal i18n runtime: JSON dictionaries in i18n/<code>.json, English as the fallback. */
const LANGS=[
  {code:"en",name:"English",htmlLang:"en",locale:"en"},
  {code:"pt",name:"Português",htmlLang:"pt-BR",locale:"pt-BR"},
  {code:"es",name:"Español",htmlLang:"es",locale:"es"},
  {code:"zh",name:"中文(简体)",htmlLang:"zh-Hans",locale:"zh-CN"},
  {code:"ru",name:"Русский",htmlLang:"ru",locale:"ru"}
];
const I18N={lang:"en",locale:"en",dict:{},fallback:{}};

/* ---------- one build at a time. GitHub Pages serves every file with max-age=600, so after a deploy a returning visitor
   could run new JavaScript against old JSON or dictionaries (or the reverse). scripts/build_site.py writes the build id
   below, into build.json and as ?v=<id> on every script and stylesheet in the HTML; every same-origin fetch here gets the
   same ?v=, so one build's files are only ever read together. If the live build.json names another build, the cached
   HTML and scripts are stale: they are refetched once with cache:"reload" and the page reloads. */
const LLMI_BUILD="dev";
const vurl=u=>{
  if(LLMI_BUILD==="dev"||typeof u!=="string"||/^(?:[a-z][a-z0-9+.-]*:|\/\/|#)/i.test(u)||/[?&]v=/.test(u))return u;
  const i=u.indexOf("#"),p=i<0?u:u.slice(0,i),h=i<0?"":u.slice(i);
  return p+(p.includes("?")?"&":"?")+"v="+LLMI_BUILD+h;
};
const rawFetch=window.fetch.bind(window);
window.fetch=(u,o)=>rawFetch(typeof u==="string"?vurl(u):u,o);
const buildCheck=(async()=>{
  if(LLMI_BUILD==="dev")return true;
  let live=null;try{live=(await rawFetch("build.json?t="+Date.now(),{cache:"no-store"}).then(r=>r.ok?r.json():null))?.build}catch(_){}
  if(!live||live===LLMI_BUILD)return true;
  const k="llmi-build-reload";try{if(sessionStorage.getItem(k)===live)return false;sessionStorage.setItem(k,live)}catch(_){return false}
  const own=[location.pathname,...[...document.querySelectorAll("script[src],link[rel=stylesheet][href]")].map(x=>x.getAttribute("src")||x.getAttribute("href"))];
  await Promise.all(own.map(u=>rawFetch(u,{cache:"reload"}).catch(()=>null)));
  location.reload();return false;
})();

/* Plurals: a key may have variants "key#one", "key#few", "key#many" chosen by Intl.PluralRules for the number in {n};
   "other" is the key itself. Zero reads as "other" (no "0 resultado" in Portuguese). */
const plural=(key,vars)=>{
  if(!vars||vars.n==null)return key;
  const n=typeof vars.n==="number"?vars.n:Number(String(vars.n).replace(/[^\d]/g,""));
  if(!Number.isFinite(n)||n===0)return key;
  let cat="other";try{cat=new Intl.PluralRules(I18N.locale).select(n)}catch(_){}
  return cat!=="other"&&I18N.dict[key+"#"+cat]!=null?key+"#"+cat:key;
};
const t=(key,vars)=>{
  const k=plural(key,vars);
  let s=I18N.dict[k]??I18N.fallback[key]??key;
  if(vars)s=s.replace(/\{(\w+)\}/g,(_,k)=>vars[k]??"");
  return s;
};
/* label lookup with a graceful fallback for values the dictionary does not cover */
const tOr=(key,fallback)=>I18N.dict[key]??I18N.fallback[key]??fallback;
const nf=(n,opts)=>new Intl.NumberFormat(I18N.locale,opts).format(n);
/* accent- and case-insensitive text for search; keeps Cyrillic and CJK intact */
const norm=s=>String(s??"").normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase();

/* regional tags read as the dictionary they use, so pt-BR or zh-CN never costs a 404 before the fallback */
const LANG_ALIAS={"pt-br":"pt","pt-pt":"pt","pt_br":"pt","zh-cn":"zh","zh-hans":"zh","zh-sg":"zh","zh_cn":"zh","es-419":"es","en-us":"en","en-gb":"en","ru-ru":"ru"};
const langCode=c=>{const s=String(c||"").toLowerCase();return LANG_ALIAS[s]||(LANGS.some(l=>l.code===s)?s:LANGS.some(l=>l.code===s.split(/[-_]/)[0])?s.split(/[-_]/)[0]:null)};
async function loadDict(code){
  const r=await fetch(`i18n/${code}.json`);
  if(!r.ok)throw new Error(`i18n/${code}.json ${r.status}`);
  return r.json();
}
function detectLang(){
  const p=new URLSearchParams(location.hash.slice(1)).get("lang")||new URLSearchParams(location.search).get("lang");
  if(langCode(p))return langCode(p);
  try{const s=langCode(localStorage.getItem("llmi-lang"));if(s)return s}catch(_){}
  for(const tag of navigator.languages||[navigator.language||"en"]){
    const c=langCode(tag);
    if(c)return c;
  }
  return "en";
}
function applyStatic(){
  document.querySelectorAll("[data-i18n]").forEach(el=>{el.textContent=t(el.dataset.i18n)});
  document.querySelectorAll("[data-i18n-attr]").forEach(el=>{
    el.dataset.i18nAttr.split(";").forEach(pair=>{const [attr,key]=pair.split(":");if(attr&&key)el.setAttribute(attr.trim(),t(key.trim()))});
  });
  document.title=t("meta.title");
  const m=document.querySelector('meta[name="description"]');if(m)m.content=t("meta.description");
}
async function setLang(code,{persist=true}={}){
  const meta=LANGS.find(l=>l.code===langCode(code))||LANGS[0];
  if(!Object.keys(I18N.fallback).length)I18N.fallback=await loadDict("en");
  I18N.dict=meta.code==="en"?I18N.fallback:await loadDict(meta.code);
  I18N.lang=meta.code;I18N.locale=meta.locale;
  document.documentElement.lang=meta.htmlLang;
  applyStatic();
  if(persist){try{localStorage.setItem("llmi-lang",meta.code)}catch(_){}}
  return meta;
}
