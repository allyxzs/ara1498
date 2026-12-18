"""Trilingual web page: spectrum-fingerprint hero, gas toggles, verdict.
English is the default; the EN/PT/ES selector saves the preference."""

I18N = {
 "en": {"title": "Search for Life Lab", "sub": "Biosignature evidence, weighed honestly - locally",
   "spectrum": "Spectrum fingerprint", "toggle": "Toggle gases to rescore the target",
   "probability": "Posterior probability", "verdict": "Verdict", "logodds": "log10 odds",
   "contributions": "Evidence contributions", "next": "Next steps", "demoCases": "Demo targets",
   "loading": "Loading demo cases...", "factor": "Factor", "weight": "log10 odds",
   "no-credible-signal": "no credible signal", "intriguing": "intriguing",
   "strong-candidate": "strong candidate", "compelling": "compelling",
   "extraordinary-verify-independently": "extraordinary - verify independently",
   "disclaimer": "A teaching model with a sceptical prior: a high probability is not a discovery of life. Real claims need abiotic channels excluded and independent replication."},
 "pt": {"title": "Laboratório de Busca por Vida", "sub": "Evidências de biossinaturas, pesadas com honestidade - localmente",
   "spectrum": "Impressão digital do espectro", "toggle": "Alterne os gases para repontuar o alvo",
   "probability": "Probabilidade posterior", "verdict": "Veredito", "logodds": "log10 das chances",
   "contributions": "Contribuições das evidências", "next": "Próximos passos", "demoCases": "Alvos da demo",
   "loading": "Carregando casos da demo...", "factor": "Fator", "weight": "log10 chances",
   "no-credible-signal": "sem sinal crível", "intriguing": "intrigante",
   "strong-candidate": "candidato forte", "compelling": "convincente",
   "extraordinary-verify-independently": "extraordinário - verificar independentemente",
   "disclaimer": "Modelo didático com prior cético: probabilidade alta não é descoberta de vida. Alegações reais exigem canais abióticos excluídos e replicação independente."},
 "es": {"title": "Laboratorio de Búsqueda de Vida", "sub": "Evidencia de biofirmas, ponderada con honestidad - localmente",
   "spectrum": "Huella dactilar del espectro", "toggle": "Activa gases para repuntuar el objetivo",
   "probability": "Probabilidad posterior", "verdict": "Veredicto", "logodds": "log10 de probabilidades",
   "contributions": "Contribuciones de la evidencia", "next": "Próximos pasos", "demoCases": "Objetivos de la demo",
   "loading": "Cargando casos de la demo...", "factor": "Factor", "weight": "log10 prob.",
   "no-credible-signal": "sin señal creíble", "intriguing": "intrigante",
   "strong-candidate": "candidato fuerte", "compelling": "convincente",
   "extraordinary-verify-independently": "extraordinario: verificar independientemente",
   "disclaimer": "Modelo didáctico con prior escéptico: una probabilidad alta no es un descubrimiento de vida. Las afirmaciones reales exigen excluir canales abióticos y replicación independiente."},
}

import json as _json

def pagina_html():
    return """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 1498 Search for Life Lab</title>
<style>
:root{--acc:#4ade80;--bg:#04150a;--panel:rgba(8,40,22,.72);--line:#166534;--txt:#f0fdf4;--mut:#a7c9b2}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;background:radial-gradient(900px 500px at 15% -10%,#0b3d20,var(--bg));color:var(--txt)}
.wrap{max-width:1180px;margin:auto;padding:22px}header{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between}
h1{margin:0;font-size:clamp(28px,5vw,46px)}.sub{color:var(--mut);margin-top:4px}
.langs{display:flex;gap:8px}.langs button{border:1px solid var(--acc);background:transparent;color:var(--txt);border-radius:999px;padding:8px 16px;cursor:pointer;font-weight:700}
.langs button.on{background:var(--acc);color:#052e16}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:18px;margin-top:20px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:24px;padding:20px;backdrop-filter:blur(8px)}
.big{font-size:56px;font-weight:800;color:var(--acc);line-height:1}
.pills{display:flex;flex-wrap:wrap;gap:8px;margin:12px 0}.pills button{border-radius:999px;border:1px solid var(--line);background:#052e16;color:var(--txt);padding:8px 14px;cursor:pointer}
.pills button.on{background:var(--acc);color:#052e16;font-weight:700}
table{width:100%;border-collapse:collapse}td,th{padding:7px 6px;border-bottom:1px solid var(--line);text-align:left}
.mut{color:var(--mut)}.disc{color:var(--mut);font-size:13px;margin-top:18px}
.stats{display:flex;flex-wrap:wrap;gap:22px}.bar{transition:height .4s,y .4s}
</style></head><body><div class="wrap">
<header><div><h1 data-i="title"></h1><div class="sub" data-i="sub"></div></div>
<nav class="langs" aria-label="Language">
<button data-lang="en">EN</button><button data-lang="pt">PT</button><button data-lang="es">ES</button></nav></header>
<div class="grid">
<section class="card"><h2 data-i="spectrum"></h2>
<svg id="spec" viewBox="0 0 460 300" width="100%" role="img" aria-label="Spectrum fingerprint"></svg>
<div class="mut" data-i="toggle"></div><div class="pills" id="gasPills"></div>
<div class="stats">
<div><div class="mut" data-i="probability"></div><div class="big" id="prob">-</div></div>
<div><div class="mut" data-i="logodds"></div><div class="big" id="lo" style="font-size:36px">-</div></div>
</div><p><span class="mut" data-i="verdict"></span>: <b id="verdict">-</b></p></section>
<section class="card"><h2 data-i="demoCases"></h2><div id="cases" class="mut"></div>
<h2 data-i="contributions"></h2><div id="contrib" class="mut"></div>
<h2 data-i="next"></h2><ul id="next"></ul></section>
</div><p class="disc" data-i="disclaimer"></p></div>
<script>
const I18N=__I18N__;
let lang=localStorage.getItem("ara1498-lang")||"en"; if(!I18N[lang])lang="en";
const GASES=["O2","O3","CH4","N2O","DMS","PH3","H2O","CO2","NH3","CH3Cl"];
let active=new Set(["O2","CH4","H2O","N2O"]), cases=[];
const $=id=>document.getElementById(id);
function t(k){return I18N[lang][k]||k}
function applyLang(){document.documentElement.lang=lang==="pt"?"pt-BR":lang;
 document.querySelectorAll("[data-i]").forEach(e=>e.textContent=t(e.dataset.i));
 document.querySelectorAll("[data-lang]").forEach(b=>b.classList.toggle("on",b.dataset.lang===lang));
 renderCases();rescore();}
document.querySelectorAll("[data-lang]").forEach(b=>b.onclick=()=>{lang=b.dataset.lang;localStorage.setItem("ara1498-lang",lang);applyLang()});
function drawSpectrum(){const base=250,bw=40;let s="";
 GASES.forEach((g,i)=>{const on=active.has(g);const h=on?60+((g.charCodeAt(0)*37+i*53)%170):14;
  s+='<rect class="bar" x="'+(18+i*bw)+'" y="'+(base-h)+'" width="26" height="'+h+'" rx="7" fill="'+(on?"#4ade80":"#14532d")+'"/>';
  s+='<text x="'+(20+i*bw)+'" y="'+(base+24)+'" fill="#a7c9b2" font-size="13">'+g+"</text>";});
 s+='<line x1="8" y1="'+base+'" x2="452" y2="'+base+'" stroke="#f0fdf4" stroke-width="3"/>';
 $("spec").innerHTML=s;}
function renderCases(){if(!cases.length){$("cases").textContent=t("loading");return}
 $("cases").innerHTML="<table>"+cases.map(c=>"<tr><td><b>"+c.target+"</b></td><td>P="+c.probability.toFixed(3)+"</td><td>"+t(c.verdict)+"</td></tr>").join("")+"</table>"}
async function rescore(){drawSpectrum();
 document.querySelectorAll("[data-gas]").forEach(b=>b.classList.toggle("on",active.has(b.dataset.gas)));
 if(!active.size){$("prob").textContent="-";$("verdict").textContent="-";return}
 const body={target:"Custom target",observations:[...active].map(g=>({gas:g,snr:6,repeats:2})),
   context:{liquid_water_evidence:active.has("H2O"),habitable_zone:true,rocky_planet:true,abiotic_ruled_out:0.5},
   false_positives:{}};
 const r=await fetch("/api/assess",{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(body)});
 const d=await r.json();if(!d.probability&&d.probability!==0)return;
 $("prob").textContent=(d.probability*100).toFixed(1)+"%";
 $("lo").textContent=(d.log10_odds>=0?"+":"")+d.log10_odds.toFixed(2);
 $("verdict").textContent=t(d.verdict);
 $("contrib").innerHTML="<table><tr><th>"+t("factor")+"</th><th>"+t("weight")+"</th></tr>"+
  d.contributions.map(c=>"<tr><td>"+c.factor+"</td><td>"+(c.log10_odds>=0?"+":"")+c.log10_odds.toFixed(2)+"</td></tr>").join("")+"</table>";
 $("next").innerHTML=d.next_steps.map(s=>"<li>"+s+"</li>").join("");}
$("gasPills").innerHTML=GASES.map(g=>'<button data-gas="'+g+'">'+g+"</button>").join("");
document.querySelectorAll("[data-gas]").forEach(b=>b.onclick=()=>{active.has(b.dataset.gas)?active.delete(b.dataset.gas):active.add(b.dataset.gas);rescore()});
fetch("/api/demo").then(r=>r.json()).then(d=>{cases=d.cases;applyLang()});
applyLang();
</script></body></html>""".replace("__I18N__", _json.dumps(I18N, ensure_ascii=False))
