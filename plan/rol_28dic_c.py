# v116 (28 dic 20:00, pedido por Ricardo): lo del jue 31 pasa al mie 30, con el PQ T10 B4 delante; el 31 queda en pausa.
import json
h=open('plan/plan_v115_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i0:]);DAY={d['k']:d for w in W for d in w['days']}
old=json.loads(json.dumps(DAY));b0=sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
A,B,C=DAY['2026-12-28'],DAY['2026-12-30'],DAY['2026-12-31']
t=[t for t in A['tasks'] if t['id']=='2026-12-28-top1'][0]
pq=dict(t);t.update(tx='Estudio PQ: T10 · Sustancias y adicciones B1-B3 (Top 06)',bn=3,bl='3 bloques',sub='7 preguntas MIR en el Libro Gordo (5 en estos 3 bloques). El B4 va el miércoles 30.')
pq.update(id='2026-12-30-pqt10',time='16:00',tx='Estudio PQ: T10 · Sustancias y adicciones B4 (fin) (Top 06)',bn=1,bl='1 bloque',sub='Viene del lunes 28. Tabaco y opiáceos (2 preguntas MIR en el Libro Gordo: 2024 #192 y 2024 #87) + cuadro rápido de cocaína y otras drogas.')
c={t['id'][11:]:dict(t,id='2026-12-30-'+t['id'][11:]) for t in C['tasks']}
c['top1']['time']='Después del PQ T10';c['top1']['sub']='Viene del jueves 31. '+c['top1']['sub']
ank=B['tasks'][0];ank['opt']=0;ank['time']='11:00-13:30 y 19:30-21:00'
B['tasks']=[c['deudaT'],ank,pq,c['top1'],c['piz'],c['cierre1'],c['cierre2']]
B['badge']='3 bloques';B['pausa']=0
C['tasks']=[t for t in C['tasks'] if t['id']=='2026-12-31-anki'];C['badge']='Pausa';C['pausa']=1
h=h[:i0]+json.dumps(W,ensure_ascii=False)+h[i0+e:]
ids=[t['id'] for d in DAY.values() for t in d['tasks']];assert len(ids)==len(set(ids))
assert b0==sum(t.get('bn',0) for d in DAY.values() for t in d['tasks'])
print('cambian:',[k for k in DAY if DAY[k]!=old[k]])
for k in('2026-12-28','2026-12-29','2026-12-30','2026-12-31','2027-01-01'): print(k,DAY[k]['badge'],sum(t.get('bn',0) for t in DAY[k]['tasks']),[t['tx'] for t in DAY[k]['tasks'] if t.get('bn') or 'debo' in t['tx']])
for p in('plan/plan_v116_live.html','/home/claude/pub/index.html'): open(p,'w',encoding='utf8').write(h)
p='deudas/registro.json';R=json.load(open(p,encoding='utf8'))
for o in R['tarjetas']:
    if o['id']=='GC-T12b': o['fecha']='2026-12-30'
json.dump(R,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
p='estado.md';s=open(p,encoding='utf8').read();x='PROPUESTO pasar el B4 al dom 3 ene; FALTA su OK.';assert x in s
s=s.replace(x,'✅ PLAN v116 (OK de Ricardo, 20:00; plan/rol_28dic_c.py): MIÉ 30 = 3 bloques (PQ T10 B4 + DG T14 B1-B2, que venía del 31) + deuda GC T12 B2-B3; JUE 31 = PAUSA (solo Anki). HOY = 3 bloques (B1-B3). El B4 (págs. 64-69, denso): en bloque tabaco y opiáceos (2024 #192 y #87); cocaína, otras drogas y adicciones sin sustancia (0 preguntas propias) como cuadro breve + directo a Anki.')
open(p,'w',encoding='utf8').write(s)
