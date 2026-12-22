# 22 dic 12:56 (pedido por Ricardo): Pizarra al acabar el último bloque; textos de las fases al día.
import json,re
h=open('plan/plan_v108_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i:]);n=0
for w in W:
  for d in w['days']:
    p=[t for t in d['tasks'] if t['id'].endswith('-piz')]
    if not p or not any(t.get('bn') for t in d['tasks']): continue
    p=p[0];d['tasks'].remove(p);p['time']='Al acabar el último bloque'
    j=max(k for k,t in enumerate(d['tasks']) if t.get('bn'));d['tasks'].insert(j+1,p);n+=1
  
h=h[:i]+json.dumps(W,ensure_ascii=False)+h[i+e:]
def u(a,b):
    global h;assert h.count(a)==1,(h.count(a),a[:50]);h=h.replace(a,b)
u('<b>Ginecología (GC)</b><p>Quedan 6 bloques desde el 8 dic (T21, express y esquemas del T31). Test POST el 15 dic. Tarjetas que te debo: 8, 9 y 10 dic.</p>','<b>✅ Ginecología (GC)</b><p>Bloques terminados el 14 dic y test POST el 15. Faltan tarjetas que te debe Claude de varios temas.</p>')
u('<b>Neumología (NM)</b><p>TEP B4 (8 dic), asma B1-B4 (9 dic) y repaso de espirometría (10 dic).</p>','<b>✅ Neumología (NM)</b><p>Terminada el 10 dic: tromboembolismo, asma y repaso de espirometría.</p>')
u('Falladas y dudosas, con descarte, a Anki.</p></div>','Siempre con preguntas de imagen: 4-5 en los de 25-30 y 2-3 en los de 15-20. Falladas y dudosas, con descarte, a Anki.</p></div>\n   <div class="phase"><small>desde el 22 dic</small><b>Imágenes</b><p><a href="https://claude.ai/artifact/2jPN3wd6hCVwRgr3cSvCbm">Pizarra MIR</a>: 5 imágenes al acabar el último bloque. <a href="https://claude.ai/artifact/GeGagdQCUg2j7uZGph6Gfd">Entrenamiento de imágenes</a>: cuando el bloque trae radiografía, TC, resonancia, ecografía o ECG.</p></div>')
u('Última revisión: 8 dic 2026 (recuento completo con los 16 manuales y el Libro Gordo; plan de Anki nuevo).','Última revisión: 22 dic 2026.')
ids=[t['id'] for w in W for d in w['days'] for t in d['tasks']];assert len(ids)==len(set(ids))
open('plan/plan_v109_live.html','w',encoding='utf8').write(h);print(n,sum(int(x) for x in re.findall(r'"bn": (\d+)',h)))
o=[d for w in W for d in w['days'] if d['k']=='2026-12-22'][0];print([t['tx'][:40] for t in o['tasks']])
