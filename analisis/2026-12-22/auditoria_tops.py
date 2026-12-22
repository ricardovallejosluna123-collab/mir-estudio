"""Auditoría: temas por nº de preguntas (Libro Gordo) frente a los mazos reales de Anki."""
import sqlite3,collections,json,re,sys
c=sqlite3.connect(sys.argv[1]);c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
D={i:n.replace('\x1f','::') for i,n in c.execute('select id,name from decks')}
A=collections.defaultdict(lambda:[0,0,0,set()])  # vistas, nuevas activas, suspendidas, bloques
for d,o,q,t in c.execute('select did,odid,queue,type from cards'):
    p=D[o or d].split('::')
    if p[0]!='MIR' or len(p)<2: continue
    m=re.search(r'\bT(\d+)\b',p[2]) if len(p)>2 else None
    k=(p[1],int(m.group(1)) if m else (p[2] if len(p)>2 else '-'))
    x=A[k]; x[2 if q==-1 else 1 if t==0 else 0]+=1
    if len(p)>3:x[3].add(p[3].split()[0])
Q=collections.Counter();N={}
for q in json.load(open('predictor/preguntas.json')):
    Q[(q['asig'],q['tema'])]+=1;N[(q['asig'],q['tema'])]=q['nombre']
print(sorted({a for a,_ in Q}))
MAP={'01 Digestivo':'Digestivo','03 Cardiologia':'Cardiolog','06 Neumologia':'Neumolog','08 Ginecologia':'Ginecolog','13 Nefrologia':'Nefrolog','14 Psiquiatria':'Psiquiatr','16 Otorrinolaringologia':'Otorrino','17 Dermatologia':'Dermatolog'}
for dk,s in MAP.items():
    L=sorted([(n,t,N[a,t]) for (a,t),n in Q.items() if a.startswith(s)],key=lambda z:(-z[0],str(z[1])))
    print('\n##',dk,sum(x[0] for x in L))
    seen=set()
    for r,(n,t,nm) in enumerate(L,1):
        x=A.get((dk,t),[0,0,0,set()]);seen.add(t)
        print(f'{r:>2} T{t:<3}{n:>3}p  vistas {x[0]:>3} nuevas {x[1]:>3} reserva {x[2]:>3} {"❌" if not sum(x[:3]) else ""} {nm[:42]} | {",".join(sorted(x[3]))[:70]}')
    for k,x in A.items():
        if k[0]==dk and k[1] not in seen: print('   otro',k[1],x[:3])
