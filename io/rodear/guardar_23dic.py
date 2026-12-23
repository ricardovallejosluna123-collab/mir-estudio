# 23 dic: guarda cada resultado (db «intentos», 1 documento por intento; copia local si falla) + botón Finalizar + pantalla de resultado.
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read()
def u(a,b):
    global h;assert h.count(a)==1,(h.count(a),a[:80]);h=h.replace(a,b)
u('<button id="s">Siguiente caso ▶</button></div>','<button id="s">Siguiente caso ▶</button><button id="f">Finalizar</button></div>')
u('</div></main>','</div><section id="fin" hidden></section><p class="ley" id="gu" role="status"></p></main>')
u('.res{font-weight:700','#fin table{width:100%;border-collapse:collapse;margin:14px 0;font-size:15px}#fin th,#fin td{text-align:left;padding:8px 6px;border-bottom:1px solid var(--ln)}#fin th{color:var(--mu);font-weight:600}#fin h2{font-size:21px;margin:8px 0}.caja{border-radius:10px;padding:12px 14px;margin:12px 0;font-weight:600}.caja.si{background:var(--okb);color:var(--ok)}.caja.no{background:var(--nob);color:var(--no)}#gu{min-height:1.5em;margin:10px 0}\n.res{font-weight:700')
u('<h1>Entrenamiento de imágenes · rodea el hallazgo</h1><div class="t" id="n">','<h1>Entrenamiento de imágenes · rodea el hallazgo</h1><div id="ej"><div class="t" id="n">')
u('</div><section id="fin" hidden>','</div></div><section id="fin" hidden>')
u("document.getElementById('s').hidden=C.length<2;let i=0,","let i=0,")
# primer intento de zona + guardado al acabar el paso 3
u("draw(true);pasos(fb,c)};","draw(true);if(!Z1[c.id])Z1[c.id]={zona:r.cub>=.5&&r.pre>=.3?2:r.cub>.1?1:0,cub:Math.round(r.cub*100),pre:Math.round(r.pre*100)};pasos(fb,c)};")
u("sigue(o.si)};g.append(b)})}","sigue(o.si,o.t)};g.append(b)})}")
u("test(fb,2,c.sg,a=>test(fb,3,c.dx,b=>{","test(fb,2,c.sg,(a,am)=>test(fb,3,c.dx,(b,bm)=>{")
u("+c.ok+'<br><br>👀 '+c.como;fb.append(f)}))}","+c.ok+'<br><br>👀 '+c.como;fb.append(f);if(!R[c.id]){R[c.id]={caso:c.id,t:c.t,dia,ts:Date.now(),...Z1[c.id],sg:a,sgMarco:am,dx:b,dxMarco:bm};guarda(R[c.id])}botones()}))}")
u("document.getElementById('s').onclick=()=>{i=(i+1)%C.length;load()};load();","""const $=x=>document.getElementById(x);
const otro=()=>{for(let d=1;d<C.length;d++){const j=(i+d)%C.length;if(!R[C[j].id])return j}return -1};
$('s').onclick=()=>{const j=otro();if(j>=0){i=j;load();scrollTo(0,0)}};$('f').onclick=()=>final();
function botones(){const u=otro()<0,h=!!R[C[i].id];$('s').hidden=u;$('s').className=h&&!u?'p':'';$('f').className=h&&u?'p':'';$('k').className=h?'':'p'}
/* Guardado: un documento por intento, así nunca se pisa nada. Lo que no suba queda en este dispositivo y se reintenta al abrir. */
const LS='entrenamiento_pend',lee=()=>{try{return JSON.parse(localStorage.getItem(LS)||'[]')}catch(e){return[]}},pon=a=>{try{localStorage.setItem(LS,JSON.stringify(a));return true}catch(e){return false}};
let db=null,subiendo=0,pend=lee(),HECHO={};const did=r=>r.caso+'_'+r.ts;
const lis=(async()=>{try{db=window.claude?await claude.use('db'):null}catch(e){db=null}})();
function estado(){const g=$('gu'),n=pend.length,caja=$('cg');let t,ok=!n;if(subiendo)t='Guardando…';else if(!n)t=Object.keys(R).length?'✅ Guardado en la nube':'';else t='⚠️ '+n+(n===1?' resultado sigue':' resultados siguen')+' solo en este dispositivo. No cierres la página y pulsa «Reintentar».';
 g.textContent=caja?'':t;if(caja){caja.textContent=subiendo?'Guardando…':ok?'✅ Todo guardado en la nube. Ya puedes cerrar la página.':t;caja.className='caja '+(ok||subiendo?'si':'no');$('re').hidden=ok||!!subiendo}}
async function sube(){subiendo++;estado();await Promise.race([lis,new Promise(r=>setTimeout(r,10000))]);
 if(db)for(const r of pend.slice()){try{await db.doc('intentos/'+did(r)).set(JSON.parse(JSON.stringify(r)));pend=pend.filter(x=>did(x)!==did(r));pon(pend)}catch(e){}}
 subiendo--;estado()}
let cadena=Promise.resolve();const enc=()=>cadena=cadena.then(sube);
function guarda(r){pend.push(r);pon(pend);enc()}
function final(){$('ej').hidden=true;const F=$('fin');F.hidden=false;const H=C.filter(c=>R[c.id]),el=(t,x,c)=>{const e=document.createElement(t);if(x!=null)e.textContent=x;if(c)e.className=c;return e};
 const tb=el('table'),fila=(x,t)=>{const r=el('tr');x.forEach(v=>r.append(el(t,v)));tb.append(r)};fila(['Caso','Zona','Signo','Diagnóstico'],'th');
 C.forEach(c=>{const r=R[c.id];fila([c.t.split(' · ')[0]+' · '+(r?c.dx.o[c.dx.ok][0]:c.t.split(' · ')[1])].concat(r?[['❌ Fuera','⚠️ Cerca','✅ Bien'][r.zona],r.sg?'✅':'❌',r.dx?'✅':'❌']:['Sin hacer','—','—']),'td')});
 const cg=el('div','','caja si');cg.id='cg';cg.setAttribute('role','status');const re=el('button','Reintentar');re.id='re';re.hidden=true;re.onclick=enc;const b=el('div',null,'bar');
 const falta=C.findIndex(c=>!R[c.id]);if(falta>=0){const v=el('button','Seguir con lo que falta','p');v.onclick=()=>{i=falta;abre()};b.append(v)}
 const o=el('button','Repetir todo');o.onclick=()=>{R={};Z1={};i=0;abre()};b.append(re,o);
 F.replaceChildren(el('h2',H.length===C.length?'🏁 Entrenamiento terminado':'Hiciste '+H.length+' de '+C.length),...(H.length||pend.length?[cg]:[]),tb,el('p','Cuenta tu primer intento de cada imagen.','ley'),b);estado();scrollTo(0,0)}
function abre(){$('fin').hidden=true;$('fin').replaceChildren();$('ej').hidden=false;load();estado();scrollTo(0,0)}
load();
(async()=>{if(pend.length)enc();await lis;if(!db)return;try{const s=await db.collection('intentos').get(),m={};s.docs.forEach(d=>{const x=d.data();if(x.caso&&(!m[x.caso]||x.ts>m[x.caso].ts))m[x.caso]=x});
 if(Object.keys(R).length||pts.length)return;C.forEach(c=>{if(m[c.id])R[c.id]=m[c.id]});if(!Object.keys(R).length)return;const f=C.findIndex(c=>!R[c.id]);if(f<0)final();else{i=f;load()}}catch(e){}})();""")
u("let i=0,pts=[]","let R={},Z1={},i=0,pts=[]")
u("style.display='none';draw()}\nfunction P(e)","style.display='none';draw();botones()}\nfunction P(e)")
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
