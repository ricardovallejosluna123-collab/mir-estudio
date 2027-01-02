"""Plan v119: recordatorio el día antes de cada colchón y aviso del plan B en los controles de domingo."""
import json
s=open('plan/plan_v118_live.html',encoding='utf8').read();i=s.index('var WEEKS = ')+12;W,e=json.JSONDecoder().raw_decode(s[i:]);n=m=0
R={'2027-02-10':'jue 11','2027-02-17':'jue 18','2027-02-23':'mié 24','2027-02-26':'sáb 27'}
for w in W:
    for d in w['days']:
        k=d['k']
        if k in R:
            j=next(x for x,t in enumerate(d['tasks']) if 'vencidas' in t['tx'])
            d['tasks'].insert(j,{"id":k+"-avisocolchon","t":"ank","time":"Al empezar","tx":"🔔 Mañana, "+R[k]+" feb, es colchón: decidir si lo usamos","sub":"¿Tienes algo importante ese día? Si está libre: 100 nuevas en vez de 60 y unas 5 h de Anki, con los repasos a 0. Se decide contigo; si no, sigue en 60.","opt":0});n+=1
        for t in d['tasks']:
            if (t.get('sub')or'').startswith('🎯 Control del atraso'):
                t['sub']=t['sub'].replace('sin ver; si te pasas por más de 80, se ajusta hoy.','sin ver. Si te pasas por más de 80, o hubo menos de 5 días con 3 h de Anki, vemos hoy el plan B.').replace('atraso: 0 nuevas sin ver.','atraso: 0 nuevas sin ver; si no, vemos hoy el plan B.');m+=1
open('plan/plan_v119_live.html','w',encoding='utf8').write(s[:i]+json.dumps(W,ensure_ascii=False)+s[i+e:]);print(n,m,[t['sub'][:170] for w in W for d in w['days'] for t in d['tasks'] if d['k'] in('2027-01-10','2027-02-28') and 'Control del' in (t.get('sub')or'')])
for w in W:
    for d in w['days']:
        if d['k'] in('2027-02-11','2027-02-18','2027-02-24','2027-02-27'):print(d['k'],d['wd'],[t['tx'][:60] for t in d['tasks']])
