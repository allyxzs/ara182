"""Página: quadro de circuitos escuro, disjuntores-pílula, amarelo elétrico."""

PAGINA = """<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ARA 182 · Eletricidade Segura</title>
<style>
:root{--acc:#facc15;--bg:#0d0f14;--card:rgba(255,255,255,.06);--line:rgba(255,255,255,.12);--txt:#f8fafc;--mut:#94a3b8}
*{box-sizing:border-box}body{margin:0;font-family:system-ui,sans-serif;color:var(--txt);
background:radial-gradient(900px 520px at 85% -10%,rgba(250,204,21,.22),transparent),var(--bg)}
main{max-width:1080px;margin:0 auto;padding:28px 20px 60px}
h1{font-size:44px;margin:6px 0 4px}h1 b{color:var(--acc)}
.sub{color:var(--mut);font-size:18px;margin:0 0 18px}
.aviso{border:1px solid rgba(250,204,21,.6);background:rgba(250,204,21,.1);border-radius:18px;padding:16px 20px;line-height:1.55}
.quadro{margin-top:22px;background:linear-gradient(180deg,#171c28,#10141f);border:1px solid var(--line);
border-radius:26px;padding:22px;box-shadow:inset 0 0 0 6px rgba(255,255,255,.03)}
.quadro h2{margin:0 0 14px;font-size:18px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
.disjuntores{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:12px}
.disj{border:1px solid var(--line);background:#0b0f1a;color:var(--txt);border-radius:16px;padding:14px;cursor:pointer;text-align:left}
.disj .alavanca{display:block;width:26px;height:44px;border-radius:8px;background:#334155;margin:0 auto 10px;position:relative}
.disj .alavanca::after{content:"";position:absolute;left:3px;right:3px;top:3px;height:18px;border-radius:6px;background:#64748b}
.disj.on{border-color:var(--acc);box-shadow:0 0 20px rgba(250,204,21,.35)}
.disj.on .alavanca{background:rgba(250,204,21,.25)}
.disj.on .alavanca::after{background:var(--acc)}
.disj span{display:block;text-align:center;font-size:15px}
.disj small{display:block;text-align:center;color:var(--mut)}
.painel{margin-top:22px;background:var(--card);border:1px solid var(--line);border-radius:26px;padding:24px;backdrop-filter:blur(12px)}
label{display:block;color:var(--mut);font-size:14px;margin:12px 0 6px}
select,input{width:100%;padding:12px 14px;border-radius:14px;border:1px solid var(--line);background:#12161f;color:var(--txt);font-size:16px}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:16px}
button.go{margin-top:20px;background:var(--acc);color:#1a1503;border:0;padding:14px 30px;border-radius:999px;font-size:17px;font-weight:800;cursor:pointer;box-shadow:0 0 28px rgba(250,204,21,.45)}
.nums{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:16px;margin:20px 0}
.num{background:rgba(255,255,255,.05);border:1px solid var(--line);border-radius:20px;padding:18px}
.num small{color:var(--acc);font-weight:800;letter-spacing:.08em;text-transform:uppercase}
.num strong{display:block;font-size:42px;margin-top:4px}
ul{line-height:1.65}footer{color:#64748b;margin-top:34px}
</style></head><body>
<main>
<h1>ARA 182 · <b>Eletricidade Segura</b></h1>
<p class="sub">Circuitos básicos e prevenção de acidentes — entender antes de tocar.</p>
<div class="aviso"><b>⚠️ Ressalva de segurança:</b> conteúdo educacional para entender e prevenir
acidentes. Não é projeto elétrico, não substitui eletricista habilitado nem a norma ABNT NBR 5410.
Nunca abra o quadro de distribuição nem trabalhe em circuito energizado: em qualquer dúvida,
desligue o disjuntor geral e chame um profissional.</div>
<section class="quadro"><h2>Quadro de circuitos — escolha o circuito</h2>
<div class="disjuntores" id="disjuntores"></div></section>
<section class="painel">
 <h2>Analise a carga do circuito</h2>
 <div class="cols">
  <div><label for="tensao">Tensão (V)</label><select id="tensao">
   <option value="127">127</option><option value="220" selected>220</option><option value="380">380</option></select></div>
  <div><label for="corrente">Corrente da carga (A)</label><input id="corrente" type="number" value="32" min="0.1" max="100" step="0.5"></div>
  <div><label for="disjuntor">Disjuntor instalado (A)</label><input id="disjuntor" type="number" value="40" min="1" max="100"></div>
  <div><label for="ambiente">Ambiente</label><select id="ambiente">
   <option value="seco">Seco</option><option value="umido" selected>Úmido (banheiro/cozinha)</option></select></div>
  <div><label for="dr">Tem proteção DR?</label><select id="dr">
   <option value="true" selected>Sim</option><option value="false">Não / não sei</option></select></div>
 </div>
 <button class="go" id="go">Analisar circuito</button>
 <div id="saida"></div>
</section>
<footer>127.0.0.1:1820 · local e privado · educacional, não é projeto elétrico</footer>
</main>
<script>
const circuitos=[["iluminacao","Iluminação","10 A típico"],["tomadas","Tomadas","uso geral"],
["chuveiro","Chuveiro","dedicado"],["cozinha","Cozinha","área úmida"]];
let atual="chuveiro";
const caixa=document.getElementById("disjuntores");
circuitos.forEach(([v,n,s])=>{const b=document.createElement("button");
 b.className="disj"+(v===atual?" on":"");
 b.innerHTML='<i class="alavanca"></i><span>'+n+"</span><small>"+s+"</small>";
 b.onclick=()=>{atual=v;document.querySelectorAll(".disj").forEach(p=>p.classList.remove("on"));b.classList.add("on")};
 caixa.appendChild(b)});
async function analisar(){
 const corpo={circuito:atual,tensao_v:Number(document.getElementById("tensao").value),
  corrente_a:Number(document.getElementById("corrente").value),
  disjuntor_a:Number(document.getElementById("disjuntor").value),
  ambiente:document.getElementById("ambiente").value,
  tem_dr:document.getElementById("dr").value==="true"};
 const r=await fetch("/api/analisar",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(corpo)});
 const d=await r.json();const s=document.getElementById("saida");
 if(!r.ok){s.innerHTML="<p>"+d.erro+"</p>";return}
 s.innerHTML='<div class="nums">'
  +'<div class="num"><small>Potência</small><strong>'+d.potencia_w.toLocaleString("pt-BR")+' W</strong></div>'
  +'<div class="num"><small>Carga do disjuntor</small><strong>'+d.carga_disjuntor_pct+'%</strong></div>'
  +'<div class="num"><small>Risco</small><strong style="font-size:30px">'+d.risco+"</strong></div>"
  +'<div class="num"><small>Bitola (referência)</small><strong>'+(d.bitola_referencia_mm2?String(d.bitola_referencia_mm2).replace(".",",")+" mm²":"—")+"</strong></div></div>"
  +"<h3>Alertas</h3><ul>"+d.alertas.map(x=>"<li>"+x+"</li>").join("")+"</ul>"
  +"<h3>Checklist de prevenção</h3><ul>"+d.checklist.map(x=>"<li>☐ "+x+"</li>").join("")+"</ul>"
  +'<div class="aviso">⚠️ '+d.ressalva+"</div>";
}
document.getElementById("go").onclick=analisar;analisar();
</script></body></html>
"""
