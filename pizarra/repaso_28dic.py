# 28 dic (pedido por Ricardo): al final de cada imagen, «¿cuándo volver a verla?» y «Hazme una tarjeta de Anki». Se ejecuta UNA vez sobre plantilla.html.
p='/home/claude/mir-estudio/pizarra/plantilla.html';h=open(p,encoding='utf8').read();assert 'rpCaja' not in h
def r(a,b):
    global h
    assert h.count(a)==1,(h.count(a),a[:70]);h=h.replace(a,b)
r('/* caja «Pregunta sobre esta imagen» (28 dic) */','''/* repaso y tarjeta (28 dic) */
.rp{border-top:1px solid var(--ln);margin-top:18px;padding-top:14px}.rp h3{font-size:17px;margin:0 0 8px}.rp .bar{margin-top:0}.rp .bar button{flex:1 1 auto;padding:8px 10px}.rp button[aria-pressed=true]{background:var(--ac);color:var(--act);border-color:var(--ac);font-weight:600}
.rp input{width:100%;font:inherit;font-size:16px;color:var(--tx);background:var(--bg);border:1px solid #4a5b58;border-radius:8px;padding:10px;min-height:44px;margin-bottom:8px}.rp input::placeholder{color:var(--mu)}.rp input:focus-visible{outline:3px solid var(--ac);outline-offset:1px}.rp p{color:var(--mu);font-size:14px;margin:6px 0 16px}
/* caja «Pregunta sobre esta imagen» (28 dic) */''')
# prioridad: la fecha que elige Ricardo manda sobre el ritmo automático
r("function prio(x){const h=H[x.id];if(!h)return 1;","function prio(x){const h=H[x.id];if(!h)return 1;if(h.vuelve)return h.vuelve<=dia?-1:10;")
r("p.textContent='Las que no salieron completas vuelven en 2 días. Las acertadas, más adelante.';","p.textContent='Las que no salieron completas vuelven en 2 días. Las acertadas, más adelante. Si elegiste tú la fecha, manda la tuya.';")
r("$('z').append(pqCaja({id:cc.id,","$('z').append(rpCaja(cc,dx,z,nota),pqCaja({id:cc.id,")
r("if(!db){malos++;return estado()}pend++;estado();db.doc('imagenes/'+c.id).set(n).then(()=>{pend--;estado()},()=>{pend--;malos++;estado()})}","sube('imagenes/'+c.id,n)}")
r("let pend=0,malos=0;function estado()","""/* guarda en orden, de una en una */
let cad=Promise.resolve();function sube(ruta,v){if(!db){malos++;estado();return Promise.resolve(false)}const x=JSON.parse(JSON.stringify(v));pend++;estado();return cad=cad.then(()=>db.doc(ruta).set(x)).then(()=>{pend--;estado();return true},()=>{pend--;malos++;estado();return false})}
const suma=n=>new Date(T0+n*864e5).toISOString().slice(0,10),largo=d=>new Date(d+'T12:00:00Z').toLocaleDateString('es',{weekday:'long',day:'numeric',month:'long',timeZone:'UTC'});
let PD={};async function pdCarga(){try{(await db.collection('pedidos').get()).docs.forEach(d=>{PD[d.id]=JSON.parse(JSON.stringify(d.data()))})}catch(e){}}
function rpCaja(x,dx,z,nota){const el=(t,s)=>{const e=document.createElement(t);if(s!=null)e.textContent=s;return e},S=el('section'),b1=el('div'),e1=el('p'),h=H[x.id];S.className='rp';b1.className='bar';e1.setAttribute('role','status');
 const auto=nota===2?(h.racha>=2?30:12):2,bs=[['Mañana',1],['3 días',3],['1 semana',7],['1 mes',30]].map(([t,n])=>{const b=el('button',t);b.type='button';b.onclick=()=>{if(h.vuelve===suma(n))delete h.vuelve;else h.vuelve=suma(n);pin1();try{localStorage.setItem('pizarra',JSON.stringify(H))}catch(e){}sube('imagenes/'+x.id,h)};b._n=n;return b});
 const pin1=()=>{bs.forEach(b=>b.setAttribute('aria-pressed',h.vuelve===suma(b._n)));e1.textContent=h.vuelve?'Volverá el '+largo(h.vuelve)+', la primera de la tanda. Toca otra vez para quitarlo.':'Si no eliges, vuelve sola a partir del '+largo(suma(auto))+'.'};pin1();b1.append(...bs);
 const no=el('input'),bt=el('button'),e2=el('p');no.type='text';no.maxLength=300;no.placeholder='Nota (opcional): qué quieres que explique la tarjeta';no.setAttribute('aria-label','Nota para la tarjeta de Anki');bt.type='button';e2.setAttribute('role','status');
 const pin2=()=>{const d=PD[x.id],s=d&&d.estado;bt.textContent=s==='pendiente'?'Quitar el pedido':s==='hecha'?'Pedir otra tarjeta':'📇 Hazme la tarjeta';bt.className=s==='pendiente'?'':'pri';no.hidden=s==='pendiente';e2.textContent=s==='pendiente'?'📇 Pedida'+(d.nota?' («'+d.nota+'»)':'')+'. Claude la hace en el chat, con la imagen y su explicación, y entra en tu próxima importación.':s==='hecha'?'✅ Ya tienes tarjeta de esta imagen'+(d.hecha?' desde el '+largo(d.hecha):'')+'.':'Claude lee tus pedidos en el chat, en cada corrección y en el cierre del día.'};pin2();
 bt.onclick=async()=>{const s=PD[x.id]&&PD[x.id].estado;PD[x.id]=s==='pendiente'?{...PD[x.id],estado:'anulada'}:{caso:x.id,asig:x.asig,dia,ts:Date.now(),nota:no.value.trim(),estado:'pendiente',marco:x.ops[x._e],bien:dx,zona:z};pin2();bt.disabled=true;const g=await sube('pedidos/'+x.id,PD[x.id]);bt.disabled=false;if(!g)e2.textContent='⚠️ No se guardó en la nube. Dile a Claude en el chat que quieres la tarjeta de esta imagen.'};
 S.append(el('h3','🔁 ¿Cuándo quieres volver a verla?'),b1,e1,el('h3','📇 Tarjeta de Anki de esta imagen'),no,bt,e2);return S}
let pend=0,malos=0;function estado()""")
r("pqCarga(db)}else","pqCarga(db);await pdCarga()}else")
open(p,'w',encoding='utf8').write(h)
