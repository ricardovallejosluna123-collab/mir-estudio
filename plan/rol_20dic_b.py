# 20 dic 21:40 (pedido de Ricardo): T12 B3 y T43 B1 pasan a hoy; T43 B2 al lun 21 y T43 B3 al mar 22 → 4/4/5/4
import re,json,copy
h=open('plan/plan_v101_live.html',encoding='utf8').read();dec=json.JSONDecoder();D={}
for m in re.finditer(r'\{"k": "(2026-12-2[0-7])"',h):
    o,e=dec.raw_decode(h[m.start():]);raw=h[m.start():m.start()+e];assert json.dumps(o,ensure_ascii=False)==raw;D[m.group(1)[-2:]]=[raw,o]
ant={k:copy.deepcopy(v[1]) for k,v in D.items()}
T=lambda d:D[d][1]['tasks']
def rm(d,i): t=next(t for t in T(d) if t['id']==f'2026-12-{d}-{i}');T(d).remove(t);return t
def add(d,t,i,sub): 
    t=dict(t,id=f'2026-12-{d}-{i}',sub=sub+t['sub']);L=T(d);p=next(n for n,x in enumerate(L) if x['id'].endswith('-cierre1'));L.insert(p,t)
b3=rm('21','dg-t12');b3['sub']=b3['sub'].replace('Rol aprobado el 20 dic. ','')
t1,t2,t3=rm('21','dg-v0'),rm('22','dg-v0'),rm('23','dg-v0')
x=next(t for t in T('20') if t['id'].endswith('dg-t12'));x['sub']=x['sub'].replace(' Si sobra tiempo, T12 B3 (3 bloques) y el lunes baja a 4.',' Hechos de madrugada.')
add('20',b3,'dg-t12b3','Adelantado del lunes. ');add('20',t1,'dg-t43','Adelantado del lunes. Si no da tiempo, vuelve al lunes. ')
add('21',t2,'dg-t43','Adelantado del martes. ')
t3=dict(t3,id='2026-12-22-dg-t43',sub='Adelantado del miércoles. '+t3['sub']);L=T('22');L.insert(next(n for n,z in enumerate(L) if z['id'].endswith('-mini')),t3)
new=h
for raw,o in D.values():
    n=json.dumps(o,ensure_ascii=False)
    if n!=raw: assert new.count(raw)==1;new=new.replace(raw,n)
if 'claude:search' not in new:
    i=new.index('</title>')+8;new=new[:i]+'\n<meta name="claude:search" content="Calendario de estudio por días y semanas para preparar el MIR, con bloques por tema, Anki, simulacros y casillas para marcar cada tarea como lograda o no lograda. Plan de estudio, cronograma, horario, checklist.">'+new[i:]
open('plan/plan_v102_live.html','w',encoding='utf8').write(new)
tot=lambda o:sum(t.get('bn',0) for t in o['tasks'])
for k in sorted(D): print(k,tot(ant[k]),'→',tot(D[k][1]),'|',' · '.join(t['tx'].replace('Libro Gordo DG + Estudio DG: ','')[:58]+f" ({t['bn']})" for t in D[k][1]['tasks'] if t.get('bn')))
print(sum(map(tot,ant.values())),sum(tot(v[1]) for v in D.values()))
ids=re.findall(r'"id": "([^"]+)"',new);assert len(ids)==len(set(ids));print('ids únicos')
