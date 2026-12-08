import re,json,collections,math
D=json.load(open('days.json'))
MW=json.load(open('manuales.json'))
LG=json.load(open('/home/claude/mir-estudio/plan/recount.json'))
lg={(A,r['t']):r['lg'] for A,L in LG.items() for r in L}
words={(A,r['t']):r['words'] for A,L in MW.items() for r in L}
names={(A,r['t']):r['name'] for A,L in MW.items() for r in L}
CODE={'dg':'DG','hm':'HM','if':'IF','ur':'UR','mc':'MC','im':'IM','ed':'ED','nr':'NR','of':'OF','tm':'TM','pd':'PD','rm':'RM','et':'ET','gc':'GC','neu':'NM','psq':'PQ','car':'CD'}
units=[]; problems=[]
for d in D:
    for t in d['tasks']:
        if not t.get('bn') or t.get('opt'): continue
        tx=t['tx']; A=CODE.get(t['t'])
        body=tx.split(': ',1)[1] if ': ' in tx else re.sub(r'^\w+ (?=T\d)','',tx)
        U=[]
        if t['t']=='rep':
            U=[('REP',None,'REP',None)]*t['bn']
        elif t['t']=='car':
            m=re.match(r'Cardiología T(\d+) · .*repaso híbrido',tx)
            if m: U=[('CD',int(m.group(1)),'repaso',None)]*t['bn']
            else:
                m=re.search(r'express T(\d+) y T(\d+)',tx); U=[('CD',(int(m.group(1)),int(m.group(2))),'express',None)]
        else:
            segs=[]
            for a in re.split(r' \+ (?=(?:T\d|express))',body): segs+=re.split(r' · (?=express)',a)
            for sg in segs:
                sg=sg.strip()
                if sg.startswith('express'):
                    ts=tuple(int(x) for x in re.findall(r'T(\d+)',sg.split(' · ')[0] if ' · ' in sg else sg)[:4])
                    ts=tuple(int(x) for x in re.match(r'express ((?:T\d+\+?)+)',sg).group(1).replace('T','').split('+') if x)
                    part=re.search(r'\(parte (\d)/(\d)\)',sg)
                    U.append((A,ts,'express',part.group(1) if part else None)); continue
                m=re.match(r'T(\d+) · .*?B(\d+)(?:-B(\d+))?\s*(\(fin\))?$',sg)
                if not m: problems.append(('NO PARSE',d['k'],sg)); continue
                a,b=int(m.group(2)),int(m.group(3) or m.group(2))
                for i in range(a,b+1): U.append((A,int(m.group(1)),'B%d'%i,'fin' if (m.group(4) and i==b) else None))
        if len(U)!=t['bn']: problems.append(('bn distinto',d['k'],t['bn'],len(U),tx))
        for u in U: units.append(dict(k=d['k'],A=u[0],t=u[1],kind=u[2],x=u[3],tx=tx))
json.dump(units,open('units.json','w'),ensure_ascii=False)
print('unidades (bloques) desde el 8 dic:',len(units)); print('problemas:',problems)
# ---- temas normales: B1..Bn consecutivos, fin en el último, orden de fechas
T=collections.defaultdict(list)
for u in units:
    if re.match(r'B\d+$',u['kind']): T[(u['A'],u['t'])].append(u)
rows=[]
for (A,n),L in sorted(T.items()):
    bs=[int(u['kind'][1:]) for u in L]; N=max(bs)
    if sorted(bs)!=list(range(1,N+1)) and not (A=='GC' and n==21) and not (A=='NM' and n==6): problems.append(('huecos',A,n,bs))
    if [u['kind'] for u in L]!=sorted([u['kind'] for u in L],key=lambda x:int(x[1:])): problems.append(('orden',A,n))
    fins=[u for u in L if u['x']=='fin']
    if len(fins)!=1 or int(fins[0]['kind'][1:])!=N: problems.append(('fin',A,n,[u['kind'] for u in fins],N))
    w=words.get((A,n)); exp=max(1,round(w/1300)) if w else None
    rows.append((A,n,N,w,exp,(w/N if w else None),lg.get((A,n)),L[0]['k'],L[-1]['k']))
print('\nTEMAS NORMALES: asig, tema, bloques plan, palabras, esperado(≈1300/bloque), palabras/bloque, preguntas LG, fechas')
for r in rows:
    flag='' if r[4] in (None,r[2]) else '  <<< DIFERENTE'
    if r[5] and r[5]>1650: flag+='  <<< bloque largo'
    print('%-3s T%-2s plan %2d | %6s pal | esp %s | %5s pal/bl | LG %s | %s→%s%s'%(r[0],r[1],r[2],r[3],r[4],int(r[5]) if r[5] else '-',r[6],r[7],r[8],flag))
print('\nEXPRESS:')
E2=collections.defaultdict(list)
for u in units:
    if u['kind']=='express': E2[(u['A'],u['t'])].append(u)
for (A,ts),L in E2.items():
    tt=ts if isinstance(ts,tuple) else (ts,)
    w=sum(words.get((A,x),0) for x in tt); q=[lg.get((A,x)) for x in tt]
    print('%-3s express %-14s bloques %d | %6d pal total | LG %s | %s'%(A,'+'.join('T%d'%x for x in tt),len(L),w,q,L[0]['k']))
print('\nPROBLEMAS:',problems)
