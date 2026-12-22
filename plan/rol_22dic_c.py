# 22 dic 12:46 (aprobado por Ricardo): 5 imágenes de la Pizarra cada día (no en pausas) y preguntas con imagen en los mini simulacros.
import json
h=open('plan/plan_v107_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i:]);n=m=0
for w in W:
  for d in w['days']:
    if d['k']<'2026-12-22':continue
    for t in d['tasks']:
      if t['tx'].startswith('Mini simulacro'):
        t['sub']+=' Incluye '+('4-5' if '25-30' in t['tx'] else '2-3')+' preguntas con imagen (Rx, TC, RM, ecografía, ECG…): respondes y además rodeas el hallazgo.';m+=1
    if d['pausa']:continue
    a=[j for j,t in enumerate(d['tasks']) if t['t']=='ank']
    if not a: print('sin anki',d['k'],[t['tx'][:40] for t in d['tasks']]);continue
    d['tasks'].insert(a[0]+1,{"id":d['k']+"-piz","t":"bq","time":"Entre dos mazos de Anki","tx":"Pizarra MIR · 5 imágenes","sub":"Una tanda: dices qué es y rodeas el hallazgo. Imágenes de los temas que ya estudiaste; las que fallas vuelven a los 2 días.","bl":"≈ 5 min","opt":0});n+=1
new=h[:i]+json.dumps(W,ensure_ascii=False)+h[i+e:];ids=[t['id'] for w in W for d in w['days'] for t in d['tasks']];assert len(ids)==len(set(ids))
assert json.loads(json.dumps(W))==W
open('plan/plan_v108_live.html','w',encoding='utf8').write(new);print('pizarra',n,'minis',m)
