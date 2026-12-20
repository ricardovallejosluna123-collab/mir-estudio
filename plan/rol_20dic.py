import re,json,copy
src='plan/plan_v99_live.html';h=open(src).read();dec=json.JSONDecoder();D={}
for m in re.finditer(r'\{"k": "(20\d\d-\d\d-\d\d)"',h):
    if '2026-12-19'<=m.group(1)<='2027-01-06':
        o,e=dec.raw_decode(h[m.start():]);raw=h[m.start():m.start()+e];assert json.dumps(o,ensure_ascii=False)==raw;D[m.group(1)]=[raw,o]
old={k:copy.deepcopy(v[1]) for k,v in D.items()}
T=lambda k:D[k][1]['tasks']
def get(k,i): return next(t for t in T(k) if t['id']==k+'-'+i)
def rm(k,i): t=get(k,i);T(k).remove(t);return t
def add(k,t,before='cierre1'):
    L=T(k);p=next((n for n,x in enumerate(L) if x['id']==k+'-'+before),len(L));L.insert(p,t)
def dg(k,i,tx,sub,n): return {"id":f"{k}-{i}","t":"dg","time":"Tarde","tx":"Libro Gordo DG + Estudio DG: "+tx,"sub":sub,"bn":n,"bl":f"{n} bloque"+("s" if n>1 else ""),"opt":0}
S19,S20,S21,S22,S23,S25,S26,S27,S28,S31=[f'2026-12-{x}' for x in (19,20,21,22,23,25,26,27,28,31)]
T12='T12 · Abscesos y tumores hepáticos (Top 10)';ori='Rol aprobado el 20 dic. '
rm(S19,'dg-v0')
c=get(S19,'clasedg');c['sub']='Clase del lunes 14. Sin fecha: se le busca día cuando llegue la degrabada (1 bloque).';c['bl']='No suma hasta tener fecha';c.pop('bn')
# 20
u=get(S20,'dg-v0');u['id']=S20+'-dg-t12';u['tx']='Libro Gordo DG + Estudio DG: '+T12+' B1-B2';u['sub']=ori+'Preguntas MIR en el Libro Gordo: T12 7. Si sobra tiempo, T12 B3 (3 bloques) y el lunes baja a 4.'
sm=rm(S20,'sm');D[S20][1]['badge']='Vacaciones AMIR'
add(S21,dg(S21,'dg-t12',T12+' B3 (fin)',ori+'Preguntas MIR en el Libro Gordo: T12 7.',1),'car1')
add(S22,dg(S22,'dg-t48','T48 · Complicaciones de la cirugía (Top 11) B1 (fin)',ori+'Preguntas MIR en el Libro Gordo: T48 6.',1),'car1')
us='Preguntas MIR en el Libro Gordo: T19 5. Incluye el esquema de H. pylori (T20: 0 preguntas propias, pero sus preguntas caen dentro de la úlcera): diagnóstico y tratamiento erradicador.'
add(S23,dg(S23,'dg-t19','T19 · Úlcera péptica (Top 12) B1',ori+us,1),'car1')
# 25
D[S25][1].update(badge='1-2 bloques',pausa=0)
T(S25).append(dg(S25,'dg-t19','T19 · Úlcera péptica (Top 12) B2 (fin)',ori+us,1))
car=rm(S27,'car');car.update(id=S25+'-car',time='Tarde');car['sub']=ori+car['sub']+' Si hoy solo haces 1 bloque, este pasa al sábado 26.';T(S25).append(car)
# 26
t50=rm(S26,'dg-v1');D[S26][1]['badge']='Vacaciones AMIR · Sales: 2-3 bloques'
# 27
sm['id']=S27+'-sm';sm['sub']='Movido del 20 al 27 dic (aprobado el 20 dic). La corrección va mañana. Hoy 2 bloques; si sobra tiempo, 3 (se decide ese día).';T(S27).insert(0,sm);D[S27][1]['badge']='Vacaciones AMIR · Simulacro'
# 28
v=rm(S21,'vts');v['id']=S28+'-vts';add(S28,v)
# 31
D[S31][1].update(badge='1-2 bloques',pausa=0)
t50['id']=S31+'-dg-t50';t50['sub']=ori+t50['sub']+' Si hoy solo haces 1 bloque, T50 B2 pasa al domingo 3 ene.';T(S31).append(t50)
# cierres 25 y 31
for k in(S25,S31):
    for n in('1','2'):
        z=copy.deepcopy(get(S26,'cierre'+n));z['id']=f'{k}-cierre{n}';T(k).append(z)
get(S31,'anki')['sub']=get(S31,'anki')['sub'].replace('Pausa sin bloques, pero el Anki sigue normal','Día de 1-2 bloques. El Anki sigue normal')
new=h
for k,(raw,o) in D.items():
    n=json.dumps(o,ensure_ascii=False)
    if n!=raw: assert new.count(raw)==1;new=new.replace(raw,n)
def sub(a,b):
    global new
    assert new.count(a)==1,(a,new.count(a));new=new.replace(a,b)
sub('En domingo: 20 dic · 10 y 24 ene','En domingo: 27 dic · 10 y 24 ene')
sub('repaso de Cardiología y Psiquiatría a 2-4 bloques al día.','repaso de Cardiología y Psiquiatría a 2-5 bloques al día.')
sub('<small>24, 25, 30, 31 dic y 1 ene</small>','<small>24 y 30 dic y 1 ene</small>')
sub('Sin bloques. Anki normal:','Sin bloques (el 25 y el 31 dic, 1-2 bloques). Anki normal:')
open('plan/plan_v100_live.html','w').write(new)
def tot(x): return {k:sum(t.get('bn',0) for t in o['tasks']) for k,o in x.items()}
a,b=tot(old),tot({k:v[1] for k,v in D.items()})
for k in b: print(k,a[k],'→',b[k],'|',' · '.join(re.sub(r'Libro Gordo DG \+ Estudio DG: |Estudio PQ: ','',t['tx'])[:48] for t in D[k][1]['tasks'] if t.get('bn')))
print('total antes',sum(a.values()),'ahora',sum(b.values()),'| 20-31 dic:',sum(v for k,v in b.items() if S20<=k<=S31))
ids=re.findall(r'"id": "([^"]+)"',new);assert len(ids)==len(set(ids));print('ids unicos',len(ids))
