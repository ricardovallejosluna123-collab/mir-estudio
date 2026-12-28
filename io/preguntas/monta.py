# 28 dic: mete la caja de preguntas y el mapa «qué es cada parte» en el Entrenamiento y la Pizarra. Se ejecuta UNA vez.
import json,os
R='/home/claude/mir-estudio/';css=open(R+'io/preguntas/caja.css',encoding='utf8').read();js=open(R+'io/preguntas/caja.js',encoding='utf8').read()
def r(h,a,b,n=1):
    assert h.count(a)==n,(h.count(a),a[:80]);return h.replace(a,b)
# ---- Entrenamiento
P=R+'io/rodear/index.html';h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:]);a,z=h[:i],h[i+e:]
assert 'pqCaja' not in z
a=r(a,'</style>',css+'''.par{list-style:none;padding:0;margin:8px 0}.par li{display:flex;gap:10px;margin:7px 0}.par b.nu{flex:none;width:26px;height:26px;border-radius:50%;background:#ffd21f;color:#14201f;display:grid;place-items:center;font-size:14px}
</style>''')
z=r(z,'ctx.setLineDash([8,6]);ctx.strokeStyle=\'#35e08a\';ctx.lineWidth=4;ctx.stroke();ctx.setLineDash([])}}','''ctx.setLineDash([8,6]);ctx.strokeStyle='#35e08a';ctx.lineWidth=4;ctx.stroke();ctx.setLineDash([])}
if(mapa&&C[i].partes){const u=C[i].W/860;C[i].partes.forEach((p,j)=>{ctx.beginPath();ctx.arc(p[0],p[1],15*u,0,7);ctx.fillStyle='#ffd21f';ctx.fill();ctx.lineWidth=2*u;ctx.strokeStyle='#14201f';ctx.stroke();ctx.fillStyle='#14201f';ctx.font='700 '+18*u+'px system-ui,sans-serif';ctx.textAlign='center';ctx.textBaseline='middle';ctx.fillText(j+1,p[0],p[1]+u)})}}''')
z=r(z,'let R={},Z1={}','let mapa=false,R={},Z1={}')
z=r(z,'pts=[];done=false;document.getElementById(\'n\')','pts=[];done=false;mapa=false;document.getElementById(\'n\')')
z=r(z,"cv.setPointerCapture(e.pointerId);drawing=true;done=false;pts=[P(e)];","cv.setPointerCapture(e.pointerId);drawing=true;done=false;mapa=false;pts=[P(e)];")
z=r(z,"'<br><br>👀 '+c.como;fb.append(f);","""'<br><br>👀 '+c.como;fb.append(f);extra(fb,c,{sg:am,sgOk:a,dx:bm,dxOk:b});""")
z=r(z,"document.getElementById('b').onclick=()=>{pts=[];","""/* mapa de la imagen (si el caso trae «partes») y caja de preguntas */
function extra(fb,c,r){if(c.partes){const d=document.createElement('div'),h=document.createElement('div'),b=document.createElement('button'),u=document.createElement('ol');h.className='pas';h.textContent='🗺️ Qué es cada parte';u.className='par';
  c.partes.forEach((p,j)=>{const l=document.createElement('li'),n=document.createElement('b'),t=document.createElement('span'),s=document.createElement('strong');n.className='nu';n.textContent=j+1;s.textContent=p[2]+': ';t.append(s,p[3]);l.append(n,t);u.append(l)});
  const pon=v=>{mapa=v;b.textContent=v?'Quitar los números de la imagen':'Ver los números en la imagen';draw(true);if(v)$('w').scrollIntoView({block:'start'})};b.onclick=()=>pon(!mapa);d.append(h,b,u);fb.append(d);mapa=true;b.textContent='Quitar los números de la imagen';draw(true)}
 const q=s=>s.p+' Correcta: '+s.o[s.ok][0]+'. Otras: '+s.o.filter((_,k)=>k!==s.ok).map(o=>o[0]+' ('+o[1]+')').join(' | '),lim=t=>{const d=document.createElement('div');d.innerHTML=t;return d.textContent};
 fb.append(pqCaja({id:c.id,dia,getDb:async()=>{await lis;return db},ctx:()=>[c.t,'Se le pidió: '+lim(c.q),'Explicación: '+lim(c.ok),lim(c.como),q(c.sg),q(c.dx),c.partes?'Partes (posición en % desde la izquierda y desde arriba): '+c.partes.map(p=>p[2]+' ['+Math.round(p[0]/c.W*100)+' %, '+Math.round(p[1]/c.H*100)+' %]: '+p[3]).join(' | '):'','Ricardo marcó: signo «'+r.sg+'» ('+(r.sgOk?'bien':'mal')+'), diagnóstico «'+r.dx+'» ('+(r.dxOk?'bien':'mal')+').'].filter(Boolean).join('\\n'),
  imagenes:async()=>{const hz=m=>new Promise(s=>{const o=document.createElement('canvas');o.width=c.W;o.height=c.H;const x=o.getContext('2d');x.drawImage(im,0,0,c.W,c.H);if(m){x.beginPath();c.e.forEach((p,k)=>k?x.lineTo(...p):x.moveTo(...p));x.closePath();x.strokeStyle='#35e08a';x.lineWidth=4;x.stroke()}o.toBlob(s,'image/jpeg',.9)});return[await hz(false),await hz(true)]}}))}
document.getElementById('b').onclick=()=>{pts=[];mapa=false;""")
z=r(z,'load();\n(async()=>{if(pend.length)enc();await lis;if(!db)return;try{',js+'\nload();\n(async()=>{if(pend.length)enc();await lis;if(!db)return;await pqCarga(db);try{')
# repasar un caso ya hecho desde el resumen final
z=r(z,"'✅':'❌',r.dx?'✅':'❌']:['Sin hacer','—','—']),'td')});","'✅':'❌',r.dx?'✅':'❌']:['Sin hacer','—','—']),'td');if(r){const b=el('button','Ver y preguntar');b.onclick=()=>repasa(c);const d=el('td');d.append(b);tb.lastChild.append(d)}});")
z=r(z,"['Caso','Zona','Signo','Diagnóstico'],'th'","['Caso','Zona','Signo','Diagnóstico',''],'th'")
z=r(z,'function abre(){','''function repasa(c){i=C.indexOf(c);abre();const fb=$('fb'),r=R[c.id];fb.style.display='block';fb.innerHTML='<div class="pas" style="margin-top:0">📌 Repaso · '+c.dx.o[c.dx.ok][0]+'</div>'+c.ok+'<br><br>👀 '+c.como;const l=(s,m)=>{const p=document.createElement('p'),o=s.o.find(x=>x[0]===m),u=s.o[s.ok][0];p.textContent=m===u?'✅ '+s.p+' '+u:'❌ '+s.p+' Marcaste «'+m+'»'+(o&&o[1]?': '+o[1]:'')+' Era «'+u+'».';fb.append(p)};l(c.sg,r.sgMarco);l(c.dx,r.dxMarco);draw(true);extra(fb,c,{sg:r.sgMarco,sgOk:r.sg,dx:r.dxMarco,dxOk:r.dx});scrollTo(0,0)}
function abre(){''')
# partes del mixoma (coordenadas de la imagen original → recorte)
s=860/520;f=lambda x,y:[round((x-140)*s),round((y-50)*s)]
for c in C:
    if c['id']=='mixoma':
        c['partes']=[f(449,371)+['Mixoma','la bola blanca. Es tejido sólido, y por eso rebota el ultrasonido y se ve claro.'],
         f(462,438)+['Aurícula izquierda','la cavidad negra que rodea la bola por abajo. Está debajo de la válvula mitral.'],
         f(421,296)+['Válvula mitral','la línea blanca fina. Es la frontera: encima, ventrículo; debajo, aurícula.'],
         f(405,215)+['Ventrículo izquierdo','la cavidad negra grande de arriba. Negro = sangre. Está limpia, sin trombos.'],
         f(377,130)+['Punta del corazón','está arriba porque el ecógrafo se apoya en el pecho, justo sobre la punta.'],
         f(352,250)+['Tabique entre los ventrículos','la banda blanca gruesa que baja en diagonal: separa el lado derecho del izquierdo.'],
         f(401,392)+['Tabique entre las aurículas','la zona blanca pegada a la bola. De aquí cuelga el mixoma: es su sitio típico.'],
         f(350,420)+['Aurícula derecha','la cavidad negra de abajo a la izquierda. Está vacía, normal.']]
h=a+json.dumps(C,ensure_ascii=False)+z;open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
# ---- Pizarra
P=R+'pizarra/plantilla.html';h=open(P,encoding='utf8').read();assert 'pqCaja' not in h
h=r(h,'</style>',css+'</style>')
h=r(h,"tira();pinta();guarda(dx,z,nota);","""tira();pinta();guarda(dx,z,nota);const cc=c,mz=z;$('z').append(pqCaja({id:cc.id,dia,getDb:async()=>db,ctx:()=>[cc.asig+' · '+cc.caso,'Se le pidió: '+cc.pide,'Diagnóstico correcto: '+cc.ops[cc.ok]+'. Otras opciones: '+cc.ops.filter((_,q)=>q!==cc.ok).join(' | '),'Explicación: '+cc.expl.join(' '),cc.zonas.length?'Zona correcta (centro, en % desde la izquierda y desde arriba): '+cc.zonas.map(q=>Math.round(q[0]*100)+' %, '+Math.round(q[1]*100)+' %').join(' | '):'','Ricardo marcó «'+cc.ops[cc._e]+'» y su círculo '+(mz===2?'acertó':mz===1?'quedó cerca':mz===0?'no acertó':'no se pidió')+'.'].filter(Boolean).join('\\n'),
  imagenes:async()=>{const b=q=>new Promise((s,n)=>{const g=()=>{const o=document.createElement('canvas'),m=Math.min(1,1500/q.naturalWidth);o.width=q.naturalWidth*m;o.height=q.naturalHeight*m;o.getContext('2d').drawImage(q,0,0,o.width,o.height);o.toBlob(s,'image/jpeg',.9)};if(q.complete&&q.naturalWidth)g();else{q.onload=g;q.onerror=()=>n(0)}});return[await b($('im')),await b($('ima'))]}}));""")
h=r(h,"let ya=false;const empieza",js+"\nlet ya=false;const empieza")
h=r(h,"H[d.id]=JSON.parse(JSON.stringify(x))})}","H[d.id]=JSON.parse(JSON.stringify(x))});pqCarga(db)}")
open(P,'w',encoding='utf8').write(h)
