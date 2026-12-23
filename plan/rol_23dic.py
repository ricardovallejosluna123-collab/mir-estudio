# v112 (23 dic 02:26, pedido por Ricardo): CD express T1+T2 pasa del 22 al JUE 24 como único bloque.
import json,re
h=open('plan/plan_v111_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i0:]);DAY={d['k']:d for w in W for d in w['days']}
b0=sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
a,b=DAY['2026-12-22'],DAY['2026-12-24']
x=[t for t in a['tasks'] if t['id']=='2026-12-22-car3'][0];a['tasks'].remove(x)
x=dict(x,id='2026-12-24-car1',time='Tarde',sub=x['sub'].replace('Viene del lunes 21.','Único bloque del día.'));b['tasks'].append(x)
for s in('piz','cierre1','cierre2'):
    t=[t for t in a['tasks'] if t['id']=='2026-12-22-'+s][0];b['tasks'].append(dict(t,id='2026-12-24-'+s))
b['badge']='1 bloque';b['pausa']=0
h=h[:i0]+json.dumps(W,ensure_ascii=False)+h[i0+e:]
ids=[t['id'] for d in DAY.values() for t in d['tasks']];assert len(ids)==len(set(ids))
assert b0==sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
for p in('plan/plan_v112_live.html','/home/claude/pub/index.html'): open(p,'w',encoding='utf8').write(h)
print('ok',b0)
