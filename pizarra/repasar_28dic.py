# 28 dic (pedido por Ricardo): desde el resumen se abre cada imagen para repasarla; y «Repasar lo de hoy» arriba. Se ejecuta UNA vez.
p='/home/claude/mir-estudio/pizarra/plantilla.html';h=open(p,encoding='utf8').read();assert 'function repasa' not in h
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:90]);h=h.replace(a,b)
r('/* repaso y tarjeta (28 dic) */','''/* abrir una imagen desde el resumen (28 dic) */
.ir{width:100%;text-align:left;border:0;background:none;color:var(--ac);text-decoration:underline;text-underline-offset:3px;padding:8px 0}#hoyb{margin-left:auto}td{vertical-align:middle}
/* repaso y tarjeta (28 dic) */''')
import re
m=re.search(r'<header>.*?</header>',h,re.S);print(m.group(0))
h=h.replace(m.group(0),m.group(0).replace('</header>','<button id="hoyb" type="button" hidden></button></header>'))
# acaba = nota + guardar; pie = lo que se ve (sirve también para repasar)
r("function acaba(sinZona,z){fase=3;const nota=z===null?sinZona:(dx&&z===2?2:dx||z===2?1:0);$('lz').classList.remove('dib')",
  "function acaba(sinZona,z){const nota=z===null?sinZona:(dx&&z===2?2:dx||z===2?1:0),re={c,dx,z,nota,e:c._e,tr};fase=3;res.push(re);tira();guarda(dx,z,nota);pie(re);$('hoyb').hidden=true;\n $('sg').textContent=k+1<cola.length?'Siguiente imagen':'Finalizar y ver resultado';$('sg').onclick=()=>{k++;if(k<cola.length){pon();scrollTo(0,0)}else final()}}\nfunction pie({z,nota},rep){$('lz').classList.remove('dib')")
r("$('ps').textContent='Imagen '+(k+1)+' de '+cola.length+' · Paso 3: así se lee';","$('ps').textContent=rep?'Repaso':'Imagen '+(k+1)+' de '+cola.length+' · Paso 3: así se lee';")
r("$('an').hidden=false;res.push({c,dx,z,nota});tira();pinta();guarda(dx,z,nota);const cc=c","$('an').hidden=false;pinta();const cc=c")
r("""$('sg').hidden=false;$('sg').disabled=false;$('sg').textContent=k+1<cola.length?'Siguiente imagen':'Finalizar y ver resultado';$('sg').onclick=()=>{k++;if(k<cola.length){pon();scrollTo(0,0)}else final()}}""",
"""$('sg').hidden=false;$('sg').disabled=false}
/* repasar una imagen ya hecha: no cambia la nota */
function repasa(re){c=re.c;c._e=re.e;dx=re.dx;fase=3;tr=re.tr||[];zoom=1;mover=false;$('fin').hidden=true;$('g').hidden=false;$('hoyb').hidden=true;$('im').src='img/'+c.id+'.jpg';$('ca').textContent=c.caso;op=c.ops.map((t,i)=>({t,i}));
 $('ops').replaceChildren(...op.map((o,j)=>{const b=document.createElement('button');b.textContent='ABCD'[j]+') '+o.t+(o.i===re.e?'  ← marcaste esta':'');b.disabled=true;return b}));pie(re,true);ancho();$('sg').textContent='Volver al resumen';$('sg').onclick=()=>final();scrollTo(0,0)}
const deHoy=()=>TODOS.filter(x=>H[x.id]&&H[x.id].dia===dia&&(H[x.id].hist||[]).length).map(x=>{const h=H[x.id],u=h.hist[h.hist.length-1],t=[];for(let i=0;i+1<(h.tr||[]).length;i+=2)t.push([h.tr[i],h.tr[i+1]]);return{c:x,dx:u.dx,z:u.zona,nota:h.nota,e:x.ops.indexOf(u.marco),tr:t}});
let todo=false;function boton(){const n=deHoy().length;$('hoyb').hidden=!n;$('hoyb').textContent='📖 Repasar lo de hoy ('+n+')'}
$('hoyb').onclick=()=>{res=deHoy();todo=true;final()};""")
# el círculo se guarda (plano y resumido) para volver a verlo
r("asig:c.asig},lu=","asig:c.asig},pa=Math.ceil(tr.length/60)||1,lu=")
r("H[c.id]=n;\n","if(tr.length)n.tr=tr.filter((_,i)=>i%pa===0).flatMap(q=>[+q[0].toFixed(3),+q[1].toFixed(3)]);H[c.id]=n;\n")
r("h.textContent='Diagnóstico '+a","h.textContent=(todo?'Lo de hoy · ':'')+'Diagnóstico '+a")
r("p.textContent='Las que no","p.textContent='Toca una imagen para volver a verla con su explicación. Las que no")
r("res.forEach(r=>fila([r.c.ops[r.c.ok],r.dx?'Bien':'Fallo',r.z===null?'—':['Fuera','Cerca','Bien'][r.z]],'td'));","res.forEach(r=>{const b=document.createElement('button');b.type='button';b.className='ir';b.textContent=r.c.ops[r.c.ok];b.onclick=()=>repasa(r);fila([b,r.dx?'Bien':'Fallo',r.z===null?'—':['Fuera','Cerca','Bien'][r.z]],'td')});")
r("d.textContent=s;r.append(d)","d.append(s);r.append(d)")
r("F.replaceChildren(h,gu,p,t,bt);estado();tira();","F.replaceChildren(h,gu,p,t,bt);estado();if(todo)$('tira').replaceChildren();else tira();if(todo)$('hoyb').hidden=true;else boton();")
r("cola=mez(a);k=0;res=[];","cola=mez(a);k=0;res=[];todo=false;boton();")
open(p,'w',encoding='utf8').write(h)
