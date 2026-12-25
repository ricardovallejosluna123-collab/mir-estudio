# v113 (25 dic 10:21, pedido por Ricardo): CD express T1+T2 pasa del 24 al VIE 25 (3 bloques con PQ T4 B2-B3).
import json
h=open('plan/plan_v112_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i0:]);DAY={d['k']:d for w in W for d in w['days']}
old=json.loads(json.dumps(DAY))
v111=open('plan/plan_v111_live.html',encoding='utf8').read();j=v111.index('var WEEKS = ')+12
o24=[d for w in dec.raw_decode(v111[j:])[0] for d in w['days'] if d['k']=='2026-12-24'][0]
b0=sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
a,b=DAY['2026-12-24'],DAY['2026-12-25']
x=[t for t in a['tasks'] if t['id']=='2026-12-24-car1'][0]
a['tasks']=[t for t in a['tasks'] if t['id'] not in('2026-12-24-car1','2026-12-24-piz','2026-12-24-cierre1','2026-12-24-cierre2')]
a['badge']=o24['badge'];a['pausa']=o24['pausa']
i=[t['id'] for t in b['tasks']].index('2026-12-25-top1')
b['tasks'].insert(i,dict(x,id='2026-12-25-car1',time='16:00',sub=x['sub'].replace('Único bloque del día.','Viene del jueves 24.')))
b['tasks'][i+1]['time']='Después'
b['badge']='3 bloques'
h=h[:i0]+json.dumps(W,ensure_ascii=False)+h[i0+e:]
ids=[t['id'] for d in DAY.values() for t in d['tasks']];assert len(ids)==len(set(ids))
assert b0==sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
print('cambian:',[k for k in DAY if DAY[k]!=old[k]],'bloques 25:',sum(t.get('bn',0) for t in b['tasks']),'24:',a['badge'],a['pausa'],[t['id'] for t in a['tasks']])
for p in('plan/plan_v113_live.html','/home/claude/pub/index.html'): open(p,'w',encoding='utf8').write(h)
