# v114 (28 dic 13:45, pedido por Ricardo): mini simulacro del 28 -> mar 29, FIJO; fuera la correccion del SM 06; 60 nuevas solo el 28 y 50 desde el 29.
import json
h=open('plan/plan_v113_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i0:]);DAY={d['k']:d for w in W for d in w['days']}
old=json.loads(json.dumps(DAY));b0=sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
a,b=DAY['2026-12-28'],DAY['2026-12-29']
a['tasks']=[t for t in a['tasks'] if t['id'] not in('2026-12-28-banco','2026-12-28-vts')]
[t for t in a['tasks'] if t['id']=='2026-12-28-anki'][0]['tx']='Anki · todas las vencidas + 60 nuevas (solo hoy)'
m18=[t for t in DAY['2026-12-18']['tasks'] if t['id']=='2026-12-18-mini'][0]; print('modelo 18:',m18)
m=[t for t in b['tasks'] if t['id']=='2026-12-29-banco'][0]
m['time']=m18['time'];m['tx']='Mini simulacro 3 · 25 preguntas · FIJO, no se aplaza'
m['sub']='Viene del lunes 28 y NO se mueve más. En el artefacto «Banco MIR mixto», con su cronómetro (≈1,5 min por pregunta): 25 preguntas de asignaturas ya vistas, 5 de ellas con imagen. Marca cada una: S (seguro), D (dudo) o A (al azar). Claude corrige las falladas y las dudosas o al azar con el DESCARTE de cada opción, y solo eso va a Anki.'
b['tasks'].remove(m); j=[t['id'] for t in b['tasks']].index('2026-12-29-top1'); b['tasks'].insert(j,m)
for t in b['tasks']:
    if t['id']=='2026-12-29-top1': t['time']='Después del mini'
h=h[:i0]+json.dumps(W,ensure_ascii=False)+h[i0+e:]
x='50 desde el 26 dic';assert h.count(x)==1;h=h.replace(x,'50 desde el 29 dic')
ids=[t['id'] for d in DAY.values() for t in d['tasks']];assert len(ids)==len(set(ids))
assert b0==sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
print('cambian:',[k for k in DAY if DAY[k]!=old[k]])
for k in('2026-12-28','2026-12-29'): print(k,[(t['time'],t['tx']) for t in DAY[k]['tasks']])
import os;os.makedirs('/home/claude/pub',exist_ok=True)
for p in('plan/plan_v114_live.html','/home/claude/pub/index.html'): open(p,'w',encoding='utf8').write(h)
