# v115 (28 dic, OK de Ricardo): el 6 ene por la noche, al subir a 60, Derma y Otorrino pasan de 0 a 5 cada una.
import json
h=open('plan/plan_v114_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i0:]);DAY={d['k']:d for w in W for d in w['days']}
t=[t for t in DAY['2027-01-06']['tasks'] if t['id']=='2027-01-06-cupo'][0];print('antes:',t)
t['tx']='Anki: 60 nuevas desde mañana, con Dermatología 5 y Otorrino 5'
t['sub']='Lo cambia Claude contigo (acordado el 28 dic). Reparto: Digestivo 15 · Ginecología 13 · Cardiología 12 · Dermatología 5 · Otorrino 5 · Neumología 4 · Nefrología 3 · Psiquiatría 3 = 60.'
print('ahora:',t)
h=h[:i0]+json.dumps(W,ensure_ascii=False)+h[i0+e:]
for p in('plan/plan_v115_live.html','/home/claude/pub/index.html'): open(p,'w',encoding='utf8').write(h)
p='deudas/registro.json';R=json.load(open(p,encoding='utf8'))
for o in R['otras']:
    if o['id']=='DM-OR': o['fecha']='2027-01-06';o['quien']='Claude';o['nota']='APROBADO por Ricardo el 28 dic: DM 5 + OR 5 al subir a 60 (6 ene, noche). DG 15, GC 13, CD 12, DM 5, OR 5, NM 4, NF 3, PQ 3.'
json.dump(R,open(p,'w',encoding='utf8'),ensure_ascii=False,indent=1)
p='estado.md';s=open(p,encoding='utf8').read();x='propuesto darles 5 + 5 el 7 ene, al subir a 60; FALTA su OK.';assert x in s
s=s.replace(x,'✅ APROBADO darles 5 + 5 desde el 7 ene (cambiar el MIÉ 6 ENE por la noche: MIR 60; DG 15 · GC 13 · CD 12 · DM 5 · OR 5 · NM 4 · NF 3 · PQ 3); está en el Plan (v115, tarea 2027-01-06-cupo).')
open(p,'w',encoding='utf8').write(s)
