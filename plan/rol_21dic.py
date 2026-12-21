# 21 dic 13:49 (aprobado por Ricardo): Infecciosas de 88 a 74 bloques. Mismo inicio (13 ene) y mismo fin (6 feb); 14 días bajan de 4 a 3.
import re,json
h=open('plan/plan_v103_live.html',encoding='utf8').read();dec=json.JSONDecoder();D={}
for m in re.finditer(r'\{"k": "(2027-0[12]-\d\d)"',h):
    if '2027-01-13'<=m[1]<='2027-02-06': o,e=dec.raw_decode(h[m.start():]);D[m[1]]=[h[m.start():m.start()+e],o]
assert len(D)==25
nom={};lg={}
for _,o in D.values():
    for t in o['tasks']:
        if t.get('bn') and t['t']=='if':
            for a,b,c in re.findall(r'(T\d+) · ([^·+]*?) \((Top \d+)\)',t['tx']): nom[a]=f'{a} · {b} ({c})'
            for a,b in re.findall(r'(T\d+) (\d+)',t['sub'].split(':')[1].split('. ')[0]): lg[a]=b
N=[('T8',9),('T11',8),('T12',8),('T10',5),('T2',5),('T4',4),('T14',8),('T1',5),('T3',5),('T5',4),('T9',4),('T7',4),('T13',3),('T6',2)]
cola=[(t,i,n) for t,n in N for i in range(1,n+1)]
baja={'01-14','01-16','01-19','01-21','01-22','01-23','01-26','01-28','01-29','01-30','02-02','02-04','02-05','02-06'}
assert len(cola)==74 and len(baja)==14 and set(nom)=={t for t,_ in N},(nom,)
a=b=0
for k in sorted(D):
    o=D[k][1];L=[t for t in o['tasks'] if t.get('bn') and t['t']=='if'];assert len(L)==1,(k,len(L));t=L[0];a+=t['bn']
    n=t['bn']-(k[5:] in baja);b+=n;g={}
    for x,i,m in [cola.pop(0) for _ in range(n)]: g.setdefault((x,m),[]).append(i)
    P=[]
    for (x,m),v in g.items():
        if x=='T6': P+=[f'express {nom[x]} (parte {i}/2)' for i in v]
        else: P.append(f'{nom[x]} B{v[0]}'+(f'-B{v[-1]}' if len(v)>1 else '')+(' (fin)' if v[-1]==m else ''))
    t['tx']='Libro Gordo IF + Estudio IF: '+' + '.join(P)
    t['sub']='Preguntas MIR en el Libro Gordo: '+' · '.join(f'{x} {lg[x]}' for x,_ in g)+'.'+(' Express: solo lo preguntable (Libro Gordo y marcas MIR del manual).' if any(x=='T6' for x,_ in g) else '')+(' Un bloque menos que antes: más tiempo para cada uno. Mismo contenido.' if k[5:] in baja else '')
    t['bn']=n;t['bl']=f'{n} bloque'+('s' if n>1 else '')
assert not cola
new=h
for raw,o in D.values():
    n=json.dumps(o,ensure_ascii=False)
    if n!=raw: assert new.count(raw)==1;new=new.replace(raw,n)
assert new.count('88 bloques en 25 días')==1;new=new.replace('88 bloques en 25 días','74 bloques en 25 días')
open('plan/plan_v104_live.html','w',encoding='utf8').write(new)
ids=re.findall(r'"id": "([^"]+)"',new);assert ids==re.findall(r'"id": "([^"]+)"',h) and len(ids)==len(set(ids))
tot=lambda s:sum(int(x) for x in re.findall(r'"bn": (\d+)',s));print('IF',a,'→',b,'· todo el Plan',tot(h),'→',tot(new))
for k in sorted(D): print(k,sum(t.get('bn',0) for t in D[k][1]['tasks']),next(t['tx'][29:] for t in D[k][1]['tasks'] if t.get('bn') and t['t']=='if'))
