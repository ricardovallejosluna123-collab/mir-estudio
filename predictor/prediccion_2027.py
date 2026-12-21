"""Congela la predicción del MIR 2027 (210 preguntas) con 2017-2026. NO volver a ejecutar después del 23-ene-2027."""
import json,io,contextlib,datetime,numpy as np
with contextlib.redirect_stdout(io.StringIO()): import modelo as m
p=m.pred(10,5,2);o=np.argsort(-p);n=round(len(p)/3)
S={};
for i,t in enumerate(m.T): S[t[0]]=S.get(t[0],0)+p[i]*210
L=[dict(asig=m.T[i][0],tema=m.T[i][1],nombre=m.nom[m.T[i]],esperadas=round(float(p[i]*210),2),puesto=k+1,tercio_alto=k<n) for k,i in enumerate(o)]
r3=[m.ev(m.pred(y,5,2),y)[2] for y in range(3,10)];rc=[m.ev(m.pred(y,5,2),y,m.cd)[2] for y in range(3,10)]
json.dump(dict(hecha=str(datetime.date(2026,12,21)),examen='2027-01-23',apuesta=f'Los {n} temas del tercio alto se llevarán entre el {min(r3):.0%} y el {max(r3):.0%} de las preguntas (azar: 33 %)',asignaturas={k:round(float(v),1) for k,v in S.items()},temas=L),open('prediccion_2027.json','w'),ensure_ascii=False,indent=1)
print(n,min(r3),max(r3),np.mean(r3),'cardio',min(rc),max(rc),np.mean(rc))
for k,v in sorted(S.items(),key=lambda x:-x[1]): print(f'{v:5.1f} {k}')
print('\n30 temas mas probables');[print(f"{x['esperadas']:4.1f} {x['asig'][:12]:12s} T{x['tema']} {x['nombre'][:60]}") for x in L[:30]]
print('\nCARDIO');[print(f"{x['esperadas']:4.1f} T{x['tema']} {x['nombre']}") for x in L if x['asig'][:4]=='Card']
print('\n0 o casi:',sum(x['esperadas']<.35 for x in L),'temas con <0.35 suman',round(sum(x['esperadas'] for x in L if x['esperadas']<.35),1))
