# 22 dic: el express CD T1+T2 no se hizo el 21 → pasa al 22 (decidido por Ricardo en el cierre del 21).
import json,re
h=open('plan/plan_v105_live.html',encoding='utf8').read();dec=json.JSONDecoder();D={}
for k in ('2026-12-21','2026-12-22'):
    i=h.index('{"k": "%s"'%k);o,e=dec.raw_decode(h[i:]);D[k]=[h[i:i+e],o]
a=D['2026-12-21'][1]['tasks'];b=D['2026-12-22'][1]['tasks']
x=next(t for t in a if t['id']=='2026-12-21-car2');a.remove(x)
x=dict(x,id='2026-12-22-car3',sub=x['sub']+' Viene del lunes 21.')
j=next(i for i,t in enumerate(b) if t['id']=='2026-12-22-car2');b.insert(j+1,x)
new=h
for raw,o in D.values(): assert new.count(raw)==1;new=new.replace(raw,json.dumps(o,ensure_ascii=False))
open('plan/plan_v106_live.html','w',encoding='utf8').write(new)
tot=lambda s:sum(int(n) for n in re.findall(r'"bn": (\d+)',s));print(tot(h),tot(new),{k:sum(t.get('bn',0) for t in D[k][1]['tasks']) for k in D})
i=new.index('{"k": "2026-12-26"');o,_=dec.raw_decode(new[i:]);print([(t['tx'],t.get('bn')) for t in o['tasks']])
