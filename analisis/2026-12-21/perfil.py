"""¿Qué hace que Ricardo recuerde más? Regresión logística sobre sus repasos MIR (errores agrupados por tarjeta)."""
import sqlite3,re,collections,datetime as dt,numpy as np
c=sqlite3.connect('/tmp/w/col.db')
dk={i:n.replace('\x1f','::') for i,n in c.execute('select id,name from decks')}
C={i:(dk[od or d],f,t) for i,d,od,f,t in c.execute('select k.id,k.did,k.odid,n.flds,n.tags from cards k join notes n on n.id=k.nid')}
C={i:v for i,v in C.items() if v[0].startswith('MIR')}
st=lambda x:re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',x))
def feat(f):
    q,a=(f.split('\x1f')+[''])[:2];ta=st(a)
    caso=bool(re.search(r'\bA\)',st(q)) and re.search(r'\bC\)',st(q)))
    n=a.count('margin:2px 0')
    pides=len(re.findall(r'[,;]| y |\+',st(q).split('¿')[-1])) if '¿' in q else len(re.findall(r'[,;]| y |\+',st(q)))
    return dict(caso=caso,viñeta=bool(re.search(r'(varón|hombre|mujer|niñ[oa]|paciente|años)',st(q),re.I)) and not caso,img_preg='<img' in q,img_resp='<img' in a,mnemo='🧠' in a or 'nemotecnia' in a,porque=bool(re.search(r'[Pp]or qué|porque|💡|Cómo actúa|→ por eso',ta)),pista='🔑' in a or '⚡' in a,varias=n>=3 or pides>=4,larga=len(ta)>900)
F={i:feat(v[1]) for i,v in C.items()}
L=-5*3600
P=collections.defaultdict(list);dia=collections.Counter();rows=[]
for i,cid,e,iv,li,t,ty in c.execute('select id,cid,ease,ivl,lastIvl,time,type from revlog where ease>0 order by id'):
    d=int((i/1000+L-6*3600)//86400);dia[d]+=1
    if cid not in C: continue
    h=int((i/1000+L)%86400//3600);pr=P[cid]
    if ty==1 and li>=1:
        f=F[cid];ant=[x for x in pr];ult=ant[-1] if ant else None
        rows.append((cid,e>1,dict(f),dict(li=np.log(li),n=np.log1p(len(ant)),noche=h<6 or h>=22,tarde=14<=h<22,pos=dia[d]/300,prev=(np.log(max(.5,ult[1]/1000)) if ult else 0),fall=np.log1p(sum(x[0]==1 for x in ant)),rapida=(ult is not None and ult[1]<2000)),(C[cid][0]+'::x').split('::')[1]))
    pr.append((e,t))
print('repasos',len(rows),'tarjetas',len({r[0] for r in rows}),'recuerdo %.1f%%'%(100*np.mean([r[1] for r in rows])))
fk=list(rows[0][2]);ck=list(rows[0][3]);sj=sorted({r[4] for r in rows})[1:]
def ajusta(rows,conhist=True):
    k2=ck if conhist else [k for k in ck if k not in('fall','n','prev','rapida')]
    X=np.array([[1.]+[float(r[2][k]) for k in fk]+[float(r[3][k]) for k in k2]+[float(r[4]==s) for s in sj] for r in rows]);y=np.array([float(r[1]) for r in rows])
    X[:,1:]-=X[:,1:].mean(0);b=np.zeros(X.shape[1])
    for _ in range(30):
        p=1/(1+np.exp(-X@b));H=X.T@(X*(p*(1-p))[:,None])+1e-3*np.eye(X.shape[1]);s=np.linalg.solve(H,X.T@(y-p)-1e-3*b);b+=s
        if abs(s).max()<1e-7: break
    p=1/(1+np.exp(-X@b));g=collections.defaultdict(lambda:np.zeros(X.shape[1]))
    for r,x,u in zip(rows,X,y-p): g[r[0]]+=x*u
    G=np.array(list(g.values()));V=np.linalg.inv(H)@(G.T@G)@np.linalg.inv(H);m=y.mean()*(1-y.mean())
    for n,bb,se in list(zip(['.']+fk+k2,b,np.sqrt(np.diag(V))))[1:]: print(f'  {n:10s} {100*bb*m:+5.1f} puntos  [{100*(bb-1.96*se)*m:+5.1f}, {100*(bb+1.96*se)*m:+5.1f}]',('*' if abs(bb)>1.96*se else ''))
print('\nTODOS los repasos, sin mirar el historial de fallos (efecto del tipo de tarjeta)');ajusta(rows,False)
print('\nCon historial (momento, rapidez, cansancio)');ajusta(rows,True)
pri=[];v=set()
for r in rows:
    if r[0] not in v: v.add(r[0]);pri.append(r)
print('\nSOLO el primer repaso de cada tarjeta',len(pri),'%.1f%%'%(100*np.mean([r[1] for r in pri])));ajusta(pri,False)
for k in fk:
    a=[r for r in pri if r[2][k]];b=[r for r in pri if not r[2][k]];print(f'{k:9s} sí n={len(a)} {np.mean([x[1] for x in a]):.0%} · no {np.mean([x[1] for x in b]):.0%}')
