"""Propuesta v104 (sin publicar): recorte revisado con el predictor. Solo calcula y comprueba el calendario."""
import json
D={d['k']:d for d in json.load(open('/tmp/w/dias.json'))}
IF=[('T8 Problemas especiales',9),('T11 Virus',8),('T12 VIH',8),('T10 Micobacterias',5),('T2 Cocos y endocarditis',5),('T4 Respiratorias',4),('T14 Parásitos',8),('T1 Generalidades',5),('T3 Sistema nervioso',5),('T5 ITS',4),('T9 Zoonosis',4),('T7 Abdominales',4),('T13 Hongos',3),('T6 Piel y anaerobios (express)',2)]
cola=[(t,i,n) for t,n in IF for i in range(1,n+1)];assert len(cola)==74
baja={'01-14','01-16','01-19','01-21','01-22','01-23','01-26','01-28','01-29','01-30','02-02','02-04','02-05','02-06'};assert len(baja)==14
import datetime as dt
d=dt.date(2027,1,13);S=[]
while d<=dt.date(2027,2,6):
    k=d.isoformat();T=[t for t in D[k]['tasks'] if t.get('bn')];tot=sum(t['bn'] for t in T)
    fijo=sum(t['bn'] for t in T if 'Estudio IF' not in t['tx']);n=tot-fijo-(k[5:] in baja);h=[cola.pop(0) for _ in range(n)]
    g={};[g.setdefault((t,m),[]).append(i) for t,i,m in h]
    tx=' + '.join(f'{t} B{v[0]}'+(f'-B{v[-1]}' if len(v)>1 else '')+(' (fin)' if v[-1]==m else '') for (t,m),v in g.items())
    S.append((k,D[k]['wd'],tot,fijo+n,tx,[t['tx'][:60] for t in T if 'Estudio IF' not in t['tx']]));d+=dt.timedelta(1)
assert not cola,cola
for s in S: print(*s)
print('antes',sum(s[2] for s in S),'ahora',sum(s[3] for s in S))
json.dump(S,open('/tmp/w/cal.json','w'),ensure_ascii=False)
