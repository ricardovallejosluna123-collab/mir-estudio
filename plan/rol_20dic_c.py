# 20 dic 23:37 (pedido de Ricardo): T43 B3 del mar 22 al lun 21, para cerrar el T43 → 5/4/4
import re,json
h=open('plan/plan_v102_live.html',encoding='utf8').read();dec=json.JSONDecoder();D={}
for m in re.finditer(r'\{"k": "(2026-12-2[0-7])"',h):
    o,e=dec.raw_decode(h[m.start():]);D[m.group(1)[-2:]]=[h[m.start():m.start()+e],o]
T=lambda d:D[d][1]['tasks']
t=next(x for x in T('22') if x['id']=='2026-12-22-dg-t43');T('22').remove(t)
t=dict(t,id='2026-12-21-dg-t43b3',sub=t['sub'].replace('Adelantado del miércoles.','Para cerrar el T43 hoy.'))
L=T('21');L.insert(next(n for n,x in enumerate(L) if x['id']=='2026-12-21-dg-t43')+1,t)
new=h
for raw,o in D.values():
    n=json.dumps(o,ensure_ascii=False)
    if n!=raw: assert new.count(raw)==1;new=new.replace(raw,n)
open('plan/plan_v103_live.html','w',encoding='utf8').write(new)
for k in sorted(D): print(k,sum(t.get('bn',0) for t in T(k)),' · '.join(t['tx'].replace('Libro Gordo DG + Estudio DG: ','')[:52] for t in T(k) if t.get('bn')))
ids=re.findall(r'"id": "([^"]+)"',new);assert len(ids)==len(set(ids))
