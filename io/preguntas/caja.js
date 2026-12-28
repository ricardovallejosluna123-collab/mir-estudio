/* Caja «Pregunta sobre esta imagen»: Claude responde aquí mismo; cada pregunta queda en la colección «preguntas». */
const PQ={ant:{},sample:undefined};
async function pqCarga(db){try{const s=await db.collection('preguntas').get();s.docs.map(d=>d.data()).filter(x=>x&&x.caso&&x.pregunta).sort((a,b)=>a.ts-b.ts).forEach(x=>(PQ.ant[x.caso]=PQ.ant[x.caso]||[]).push(x))}catch(e){}}
function pqCaja({id,dia,ctx,imagenes,getDb}){
 const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e};
 const D=el('section','pq'),hil=el('div','hil'),ta=el('textarea'),es=el('p','es'),chs=el('div','chs'),bar=el('div','bar'),en=el('button','p pri','Preguntar'),st=el('button','','Parar');
 const lista=PQ.ant[id]=PQ.ant[id]||[],pinta=x=>{const y=el('div','yo','Tú: '+x.pregunta),c=el('div','cl',x.respuesta||'Guardada para verla con Claude en el chat.');hil.append(y,c);return c};
 lista.forEach(pinta);ta.placeholder='Escribe lo que no te queda claro de esta imagen…';ta.setAttribute('aria-label','Tu pregunta sobre esta imagen');ta.maxLength=1500;es.setAttribute('role','status');st.hidden=true;
 ['¿Qué es cada parte de la imagen?','¿Por qué el hallazgo está en esa zona?','¿Cómo lo distingo de otros parecidos?'].forEach(t=>{const b=el('button','',t);b.type='button';b.onclick=()=>{ta.value=(ta.value.trim()?ta.value.trim()+' ':'')+t;ta.focus()};chs.append(b)});
 bar.append(en,st);D.append(el('h3','','✍️ Pregunta sobre esta imagen'),el('p','pm','Claude te responde aquí. Todo queda guardado para repasarlo en el chat y hacer tarjetas.'),hil,chs,ta,bar,es);
 let ctl=null;
 en.onclick=async()=>{const p=ta.value.trim();if(!p){es.textContent='Escribe primero tu pregunta.';ta.focus();return}if(ctl)return;
  ctl=new AbortController();en.disabled=true;es.textContent='';const x={caso:id,dia,ts:Date.now(),pregunta:p,respuesta:''},prev=lista.slice(-4).filter(y=>y.respuesta);lista.push(x);const c=pinta(x);c.textContent='Pensando…';ta.value='';st.hidden=false;
  const db=await getDb(),guarda=async()=>{if(!db)return false;try{await db.doc('preguntas/'+id+'_'+x.ts).set(JSON.parse(JSON.stringify(x)));return true}catch(e){return false}};
  let g=await guarda(),fallo='';
  try{if(PQ.sample===undefined)PQ.sample=window.claude?await claude.use('sample'):null;if(!PQ.sample)throw{code:'no'};
   const lim=await PQ.sample.limits().catch(()=>null);let ims=[];if(lim&&lim.images)try{ims=(await imagenes()).filter(Boolean).slice(0,lim.images.maxCount)}catch(e){}
   const T=[{role:'user',content:PQREG+'\n\nDATOS REVISADOS DEL CASO:\n'+ctx()+'\n\n'+(ims.length?'Te adjunto '+(ims.length>1?'dos imágenes: la original y la misma con el hallazgo marcado.':'la imagen del caso.'):'No puedes ver la imagen: responde solo con los datos revisados y dilo.')}];
   prev.forEach(y=>T.push({role:'user',content:y.pregunta},{role:'assistant',content:y.respuesta}));T.push({role:'user',content:p});
   const o={cache:false,signal:ctl.signal,onText:({text})=>{c.textContent=text}};if(ims.length)o.images=ims;
   const r=await PQ.sample(T,o);x.respuesta=r.text;c.textContent=r.text+(r.truncated?'\n\n(Se cortó: pregunta algo más concreto.)':'')}
  catch(e){const k=e&&e.code;x.respuesta=k==='refused'?'':(e&&e.text)||'';c.textContent=x.respuesta||'Sin respuesta por ahora.';
   fallo=k==='cancelled'?'Parado.':k==='rate_limited'?'Llegaste al límite de uso por ahora.':k==='not_granted'?'No diste permiso para usar Claude en esta página.':k==='no'||k==='not_declared'||k==='sampling_disabled'||k==='capability_disabled'?'Claude no está disponible aquí.':'No se pudo responder. Vuelve a intentarlo.'}
  g=await guarda()||(!x.respuesta&&g);es.textContent=(fallo?fallo+' ':'')+(g?(fallo?'Tu pregunta quedó guardada: dile a Claude en el chat que la mire.':'Guardado.'):'⚠️ No se guardó en la nube: copia tu pregunta en el chat.');
  ctl=null;en.disabled=false;st.hidden=true};
 st.onclick=()=>ctl&&ctl.abort();return D}
const PQREG=`Eres el profesor de Ricardo, médico de Perú que prepara el examen MIR. Acaba de hacer un ejercicio: rodear un hallazgo en una imagen médica y elegir el diagnóstico. Responde a su pregunta sobre ESA imagen.
Reglas:
- Español sencillo, frases cortas, como máximo 200 palabras. Una idea por línea, empezando por «- ». Sin asteriscos, almohadillas ni tablas.
- Sitúa cada estructura con referencias de la propia imagen (arriba, abajo, a la derecha, junto a qué, de qué color se ve) para que pueda encontrarla.
- Explica el porqué: qué es, por qué se ve así y qué detalle descarta las otras opciones.
- Los DATOS REVISADOS mandan. Si la imagen no permite asegurar algo, dilo; no inventes estructuras ni hallazgos.
- Define cada sigla la primera vez. Di «tipo de cáncer», nunca «estirpe».
- Acaba con una línea que empiece por «Truco: » para reconocerlo en el examen.
- Es material de estudio, no un paciente real.`;
