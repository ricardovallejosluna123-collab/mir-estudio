"""Predictor MIR: prueba honesta con el pasado. Para cada año Y (2020-2026) predice con los años anteriores y compara."""
import json,collections,math,random,sys
import numpy as np
Q=json.load(open('preguntas.json'));Y=list(range(2017,2027))
nom={}
for q in Q: nom.setdefault((q['asig'],q['tema']),q['nombre'])
T=sorted(nom,key=str);ix={t:i for i,t in enumerate(T)}
C=np.zeros((len(T),10))
for q in Q: C[ix[(q['asig'],q['tema'])],q['ano']-2017]+=1
N=C.sum(0);S=C/N   # cuota de cada tema
A=np.array([t[0] for t in T])
def pred(y,h,k,gap=0,sel=None):
    """y=indice del año a predecir; h=vida media en años (inf=todo igual); k=encogimiento hacia la media de su asignatura; gap=empuje a los que no cayeron el ultimo año"""
    w=np.array([0.5**((y-1-j)/h) if h<99 else 1. for j in range(y)]);w/=w.sum()
    s=(S[:,:y]*w).sum(1);n=y
    pr=np.zeros(len(T))
    for a in set(A): m=A==a;pr[m]=s[m].mean()
    p=(n*s+k*pr)/(n+k)
    if gap: p=p*np.where(C[:,y-1]==0,1+gap,1)
    return p/p.sum()
def ev(p,y,m=None):
    m=np.ones(len(T),bool) if m is None else m
    pp=p[m]/p[m].sum();c=C[m,y];n=c.sum();mu=pp*n+1e-9
    ll=(c*np.log(mu)-mu).sum()/n
    o=np.argsort(-pp);top=lambda f:c[o[:max(1,round(f*len(c)))]].sum()/n
    return ll,top(.2),top(.33),np.corrcoef(pp,c)[0,1]
M={'Al azar (todos iguales)':None,'Solo el último año':(.01,1),'Media de todos los años':(999,.0001),'Media + corrección':(999,2),'Recientes pesan más (3 años)':(3,2),'Recientes pesan más (5 años)':(5,2),'«Le toca»: +50 % si no cayó el año pasado':(999,2,.5)}
def tabla(m=None):
    print(f"{'modelo':46s} verosim  top20%  top33%  corr")
    for n,a in M.items():
        r=[ev(np.ones(len(T))/len(T) if a is None else pred(y,*a),y,m) for y in range(3,10)]
        print(f'{n:46s}',*(f'{v:7.3f}' for v in np.mean(r,0)))
print(len(T),'temas');print('TODO EL MIR');tabla();cd=A=='Cardiología y Cirugía Cardiovascular';print('\nCARDIO');tabla(cd)
print('\nCada año (media+corrección), todo / cardio: cuota que cae en el 33% de temas mas probables')
for y in range(3,10): print(Y[y],*(f'{ev(pred(y,999,2),y,m)[2]:.2f}' for m in (None,cd)))
# mito «le toca»
a=b=c=d=0
for y in range(3,10):
    p=pred(y,999,2)*N[y]
    z=C[:,y-1]==0;a+=C[z,y].sum();b+=p[z].sum();c+=C[~z,y].sum();d+=p[~z].sum()
print(f'\n«Le toca»: temas que NO cayeron el año anterior: caen {a:.0f}, esperadas {b:.0f} ({a/b:.2f}); los que SI cayeron: {c:.0f} de {d:.0f} ({c/d:.2f})')
print('\nCARDIO por tema y año');print(' '*42,*(str(y)[2:] for y in Y),'tot')
for t in [t for t in T if cd[ix[t]]]: r=C[ix[t]];print(f'T{t[1]:<3}{t[1] and nom[t][:37]:38s}',*(f'{int(x):2d}' for x in r),int(r.sum()))
print(' '*42,*(f'{int(x):2d}' for x in C[cd].sum(0)))
print('\nASIGNATURAS (preguntas por año)')
for a in sorted(set(A),key=lambda a:-C[A==a].sum()): r=C[A==a].sum(0);print(f'{a[:36]:37s}',*(f'{int(x):3d}' for x in r),int(r.sum()))
