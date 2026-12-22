# v111 (22 dic 16:31, aprobado): nuevas 30 → 50 (26 dic) → 60 (7 ene); mañanas ocupado hasta las 11 → Anki en 2 tandas.
import json,re
h=open('plan/plan_v110_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=h.index('var WEEKS = ')+12;W,e=dec.raw_decode(h[i0:]);DAY={d['k']:d for w in W for d in w['days']};n=0
R={30:'Digestivo 10 · Cardio 8 · Gine 8 · Neumo 2 · Nefro 2.'}
for k,d in DAY.items():
    if k<'2026-12-22':continue
    d['tasks']=[t for t in d['tasks'] if t['tx']!='Anki: desde mañana, 50 nuevas']
    for t in d['tasks']:
        if t['t']!='ank':continue
        m=re.search(r'\+ (\d+) nuevas$',t['tx'])
        if m and k>'2026-12-22' and k<'2027-01-26':
            v=30 if k<'2026-12-26' else 50 if k<'2027-01-07' else 60
            t['tx']=f'Anki · todas las vencidas + {v} nuevas'
            t['sub']='Primero las vencidas; si no las terminas, ese día no metes nuevas. '+R.get(v,'')+' Retención 80 %, sin tope de repasos, por especialidad empezando por el mazo más pesado. Fin del atraso previsto: hacia el 25 ene.';n+=1
        elif k>='2027-01-26' and ('nuevas del día anterior' in t['tx'] or m):
            t['tx']='Anki · todas las vencidas + las nuevas del día anterior'
            t['sub']='Atraso de nuevas terminado hacia el 25 ene si se cumple cada día; si aún quedan, se sigue con 60. Después solo entran las activas del día anterior. Sin tope de repasos. Por especialidad, empezando por el mazo más pesado.'
        if k<='2027-01-07' and t['time'] in('10:00','Mañana') and d['wd']: t['time']='11:00-13:30 y 19:30-21:00'
def add(k,tx): DAY[k]['tasks'].append({"id":k+'-cupo',"t":"ank","time":"Noche","tx":tx,"sub":"Se cambia el límite de nuevas con Claude en el cierre del día.","opt":0})
add('2026-12-22','Anki: dejar puestas 30 nuevas desde mañana');add('2026-12-25','Anki: 50 nuevas desde mañana');add('2027-01-06','Anki: 60 nuevas desde mañana')
h=h[:i0]+json.dumps(W,ensure_ascii=False)+h[i0+e:]
m=re.search(r'>([^<>]*hacia el 19 feb[^<>]*)<',h);print(m.group(1));
new='Nuevas al día: 30 desde el 23 dic, 50 desde el 26 dic y 60 desde el 7 ene, hasta quitar el atraso (hacia el 25 ene); después, solo las del día anterior. Primero siempre las vencidas. 7 tarjetas activas por bloque; el resto queda en reserva hasta junio.'
h=h.replace(m.group(1),new)
ids=[t['id'] for d in DAY.values() for t in d['tasks']];assert len(ids)==len(set(ids))
open('plan/plan_v111_live.html','w',encoding='utf8').write(h);print(n,'bloques',sum(int(x) for x in re.findall(r'"bn": (\d+)',h)),h.count('19 feb'))
