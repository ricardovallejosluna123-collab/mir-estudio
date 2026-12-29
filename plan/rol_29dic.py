# v117 (29 dic 16:00, OK de Ricardo): rescate de Nefrología el dom 3 ene (3 → 4 bloques) + fallos del mini 3 el mié 30 y el sáb 2.
import json
h=open('plan/plan_v116_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i0:]);DAY={d['k']:d for w in W for d in w['days']}
old=json.loads(json.dumps(DAY));b0=sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
def antes(k,idref,t):
    L=DAY[k]['tasks'];L.insert([x['id'] for x in L].index(idref),t)
antes('2027-01-03','2027-01-03-top1',{"id":"2027-01-03-rescNF","t":"nf","time":"16:00","tx":"Rescate de Nefrología · B1 (T1 + T2 + T4)","sub":"Nefrología: 0/5 en el mini 3 y 1/4 en el mini 2. Solo lo que fallas: sodio (SIADH), potasio y ECG, prerrenal / necrosis tubular / obstructivo, y nefrótico contra nefrítico con sus anticuerpos.","bn":1,"bl":"1 bloque","opt":0})
[t for t in DAY['2027-01-03']['tasks'] if t['id']=='2027-01-03-top1'][0]['time']='Tarde'
antes('2026-12-30','2026-12-30-anki',{"id":"2026-12-30-fallos3","t":"ank","time":"Antes de los repasos","tx":"Fallos del mini simulacro 3 · 1.ª vuelta (12 tarjetas)","sub":"Mazo temporal en Anki: Herramientas → Repesca de fallos. Al terminar, cada tarjeta vuelve sola a su tema.","bl":"≈ 5 min","opt":0})
antes('2027-01-02','2027-01-02-anki',{"id":"2027-01-02-fallos3","t":"ank","time":"Antes de los repasos","tx":"Repesca de fallos · 2.ª vuelta del mini simulacro 3 (12 tarjetas)","sub":"Herramientas → Repesca de fallos. Las que vuelvan a fallar se explican de otra forma.","bl":"≈ 5 min","opt":0})
h=h[:i0]+json.dumps(W,ensure_ascii=False)+h[i0+e:]
ids=[t['id'] for d in DAY.values() for t in d['tasks']];assert len(ids)==len(set(ids))
assert b0+1==sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
print('cambian:',[k for k in DAY if DAY[k]!=old[k]],'dom 3 =',sum(t.get('bn',0) for t in DAY['2027-01-03']['tasks']))
import os;os.makedirs('/home/claude/pub/plan',exist_ok=True)
for p in('plan/plan_v117_live.html','/home/claude/pub/plan/index.html'): open(p,'w',encoding='utf8').write(h)
