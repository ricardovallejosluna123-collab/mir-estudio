"""Entrenamiento de imágenes: rodea → ¿qué signo es? → ¿qué diagnóstico es? → explicación con descarte. Cada caso: sg y dx = {p, o:[[texto, por qué se descarta]], ok}. La correcta lleva '' en el descarte."""
import json
R='/home/claude/mir-estudio/';P=R+'io/rodear/index.html'
h=open(P,encoding='utf8').read();i=h.index('const C=')+8;C,e=json.JSONDecoder().raw_decode(h[i:])
S={0:dict(id='eap',desde='2026-12-22',
 sg=dict(p='¿Qué signo has rodeado?',ok=0,o=[['Alas de mariposa',''],['Joroba de Hampton','es una mancha pequeña en la periferia, con la base en la pleura (infarto pulmonar).'],['Patrón en panal','son quistes pequeños pegados a la pleura (fibrosis avanzada).'],['Broncograma aéreo en un lóbulo','la mancha ocuparía un lóbulo de un solo lado (neumonía).']]),
 dx=dict(p='Con ese signo y su historia, ¿cuál es el diagnóstico?',ok=0,o=[['Edema agudo de pulmón',''],['Neumonía lobar','daría fiebre y una mancha en un solo lado; aquí hay en los dos.'],['Tromboembolismo pulmonar','la radiografía suele ser casi normal.'],['Fibrosis pulmonar','es lenta, de meses o años; él se despierta ahogándose de golpe.']])),
1:dict(id='pcronica',desde='2026-12-29',
 sg=dict(p='¿Qué hallazgo has rodeado?',ok=0,o=[['Calcificaciones del páncreas',''],['Gas dentro del páncreas','el gas se ve negro, no blanco.'],['Zona sin captar contraste','se vería más oscura que el resto del páncreas.'],['Cálculo en el colédoco','estaría dentro de la vía biliar, no repartido por el páncreas.']]),
 dx=dict(p='¿Cuál es el diagnóstico?',ok=0,o=[['Pancreatitis crónica',''],['Pancreatitis aguda edematosa','la aguda no calcifica.'],['Cáncer de páncreas','sería una masa que capta poco contraste, sin puntos blancos repartidos.'],['Pancreatitis autoinmune','da un páncreas grande, «en salchicha», sin calcificar.']])),
2:dict(id='necrosis',desde='2026-12-29',
 sg=dict(p='¿Qué significa esa zona que no capta contraste?',ok=0,o=[['Tejido muerto (necrosis)',''],['Pseudoquiste','es una bolsa de líquido con pared, y aparece pasadas unas 4 semanas.'],['Calcificación','se vería muy blanca.'],['Páncreas sano','el sano capta contraste y se ve gris claro.']]),
 dx=dict(p='¿Cuál es el diagnóstico?',ok=0,o=[['Pancreatitis necrotizante',''],['Pancreatitis edematosa','todo el páncreas captaría contraste.'],['Pancreatitis crónica','tendría calcificaciones.'],['Cáncer de páncreas','no debuta como un cuadro agudo grave de 5 días.']]))}
assert len(C)==3
for k,v in S.items(): C[k].update(v)
CSS='''<style>:root{color-scheme:light}button{color:#222}button.p{color:#fff}button:disabled{opacity:1;cursor:default}.pas{font-weight:600;margin:14px 0 6px}.ops{display:grid;gap:8px}.ops button{text-align:left;font-size:15px}.ops .bi{border:2px solid #1d6f42;background:#e3f3e9}.ops .ma{border:2px solid #b3261e;background:#fbe6e4}.des{margin:8px 0 0;padding-left:18px}.res{font-weight:700;margin:14px 0 6px}</style>'''
j=h.index('let i=0,pts=[]');k=h.index('</script>',j);js=h[j:k]

def u(x,y):
    global js; assert js.count(x)==1,(js.count(x),x[:50]); js=js.replace(x,y)
u("fb.innerHTML=v+'<br><small>","fb.innerHTML='<div class=\"pas\" style=\"margin-top:0\">Paso 1 · Dónde está</div>'+v+'<br><small>")
u("cae sobre él.</small><br><br>'+c.ok+'<br><br>👀 '+c.como;draw(true)};","cae sobre él.</small>';draw(true);pasos(fb,c)};\n"
"""const mez=a=>{a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a};
function test(fb,n,d,sigue){const p=document.createElement('div');p.className='pas';p.textContent='Paso '+n+' · '+d.p;const g=document.createElement('div');g.className='ops';const r=document.createElement('div');fb.append(p,g,r);
const O=mez(d.o.map((o,i)=>({t:o[0],x:o[1],si:i===d.ok})));O.forEach((o,j)=>{const b=document.createElement('button');b.textContent='ABCD'[j]+') '+o.t;b.onclick=()=>{[...g.children].forEach((q,k)=>{q.disabled=true;if(O[k].si)q.classList.add('bi')});if(!o.si)b.classList.add('ma');
const bien=O.find(q=>q.si);const s=document.createElement('div');s.className='res '+(o.si?'ok':'ko');s.textContent=o.si?'✅ Correcto':'❌ Marcaste «'+o.t+'». Era «'+bien.t+'»';const ul=document.createElement('ul');ul.className='des';O.filter(q=>!q.si).forEach(q=>{const l=document.createElement('li'),e=document.createElement('b');e.textContent=q.t+': ';l.append(e,q.x);ul.append(l)});const h=document.createElement('div');h.className='ley';h.style.marginTop='6px';h.textContent='Por qué no las otras:';r.append(s,h,ul);sigue(o.si)};g.append(b)})}
function pasos(fb,c){test(fb,2,c.sg,a=>test(fb,3,c.dx,b=>{const f=document.createElement('div');f.innerHTML='<div class="pas">📌 Resumen · signo '+(a?'✅':'❌')+' · diagnóstico '+(b?'✅':'❌')+'</div>'+c.ok+'<br><br>👀 '+c.como;fb.append(f)}))}
""")
u("let i=0,pts=[]","const hoy=new Date(),dia=new Date(hoy-hoy.getTimezoneOffset()*6e4).toISOString().slice(0,10),TODOS=C.slice();C.splice(0,C.length,...TODOS.filter(c=>c.desde<=dia));document.getElementById('s').hidden=C.length<2;let i=0,pts=[]")
h=h[:i]+json.dumps(C,ensure_ascii=False)+h[i+e:]
j=h.index('let i=0,pts=[]');k=h.index('</script>',j)
h=h[:j]+js+h[k:]
assert '.pas{' not in h;h=h.replace('</head>',CSS+'</head>',1)
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
