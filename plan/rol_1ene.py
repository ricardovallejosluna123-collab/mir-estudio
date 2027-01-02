"""Plan v118 (1 ene 2027, OK de Ricardo): controles de domingo del atraso, 2 ene sin nuevas, 60 nuevas hasta acabar el atraso (18-22 feb)."""
import json
s=open('plan/plan_v117_live.html',encoding='utf8').read();i=s.index('var WEEKS = ')+12;W,e=json.JSONDecoder().raw_decode(s[i:])
H={'2027-01-10':850,'2027-01-17':670,'2027-01-24':545,'2027-01-31':420,'2027-02-07':260,'2027-02-14':200,'2027-02-21':65,'2027-02-28':0}
n=h=0
for w in W:
    for d in w['days']:
        k=d['k']
        if k<'2027-01-02':continue
        for t in d['tasks']:
            x=t.get('sub') or ''
            if t['id']==k+'-anki' or t['tx'].startswith('Anki · todas las vencidas'):
                if k=='2027-01-02':t['tx']='Anki · solo repasos (≈ 580), 0 nuevas';t['sub']='528 repasos + las nuevas del 1 ene que vuelven. 137 repasos pasados al 5-8 ene. Por especialidad, empezando por el mazo más pesado. Las nuevas siguen el domingo 3 (50).'
                elif '25 ene' in x:
                    if k<='2027-01-25':t['sub']=x.replace('hacia el 25 ene','18-22 feb')
                    elif k<='2027-02-28':t['tx']='Anki · todas las vencidas + 60 nuevas';t['sub']='Primero las vencidas; si no las terminas, ese día no metes nuevas.  Retención 80 %, sin tope de repasos, por especialidad empezando por el mazo más pesado. Fin del atraso previsto: 18-22 feb; cuando acabe, solo las activas del día anterior.'
                    else:t['sub']=x.replace('terminado hacia el 25 ene si se cumple cada día','terminado antes del 28 feb si se cumple el plan')
                n+=1
            if k in H and t['id']==k+'-analisis':
                t['sub']=('🎯 Control del atraso: 0 nuevas sin ver.' if H[k]==0 else f'🎯 Control del atraso: como máximo {H[k]} nuevas sin ver; si te pasas por más de 80, se ajusta hoy.')+' '+x;h+=1
r=s[:i]+json.dumps(W,ensure_ascii=False)+s[i+e:]
r=r.replace('hasta quitar el atraso (hacia el 25 ene)','hasta quitar el atraso (18-22 feb; control cada domingo)')
open('plan/plan_v118_live.html','w',encoding='utf8').write(r);print('anki',n,'hitos',h,'quedan 25 ene:',r.count('25 ene'))
