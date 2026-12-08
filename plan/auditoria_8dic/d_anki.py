import json,datetime as dt,collections,random,sys
sys.path.insert(0,'/home/claude/mir-estudio/herramientas/anki_sim')
import os; os.chdir('/home/claude/mir-estudio/herramientas/anki_sim')
from sim import run, T0
os.chdir('/home/claude/audit')
U=json.load(open('units.json')); D=json.load(open('days.json'))
D0=dt.date
TOPS={}  # top altos: primeros 3 temas de cada asignatura (por orden en el plan)
order=collections.defaultdict(list)
for u in U:
    if u['kind'][0]=='B' and u['kind'][1:].isdigit() and (u['A'],u['t']) not in order[u['A']]: order[u['A']].append((u['A'],u['t']))
top=set(x for L in order.values() for x in L[:3])
def cards(u,S):
    if u['A']=='REP':
        return S['clase'] if ('degrabada' in u['tx'] or 'clase' in u['tx']) else S['repaso']
    if u['kind']=='repaso': return S['repaso']
    if u['kind']=='express': return S['express']
    return S['top'] if (u['A'],u['t']) in top else S['normal']
DIRECTO={D0(2027,1,14):50,D0(2027,2,9):25,D0(2027,3,2):5,D0(2027,4,12):20,D0(2027,5,5):15,D0(2027,5,15):15}
DEBT={D0(2026,12,8):12,D0(2026,12,9):12,D0(2026,12,10):12}  # bloques de deuda por día (los hace Claude)
def limit(d):
    if d==D0(2026,12,25): return 0
    if d==D0(2027,1,1): return 55
    if D0(2026,12,20)<=d<=D0(2027,1,6): return 90
    if d==D0(2027,3,12): return 0
    return 55
def scen(S,label,B0=1381,debt_cpb=12,verbose=False):
    gen=collections.Counter()
    for u in U: gen[dt.date.fromisoformat(u['k'])]+=cards(u,S)
    for k,v in DEBT.items(): gen[k]+=v*debt_cpb
    for k,v in DIRECTO.items(): gen[k]+=v
    st={'pend':B0,'cl':None,'re':None,'hist':{}}
    def plan(d):
        st['pend']+=gen.get(d-dt.timedelta(days=1),0)   # se importan por la noche: disponibles al día siguiente
        lim=limit(d) if st['cl'] is None else 9999
        n=min(int(st['pend']),lim); st['pend']-=n
        if st['cl'] is None and st['pend']<=0 and d>D0(2027,1,7): st['cl']=d
        st['hist'][d]=st['pend']
        return n
    random.seed(1); o=run(2.3,plan)
    M=collections.defaultdict(list)
    for d,(n,r,f,t) in o.items():
        if T0<=d<=D0(2027,5,31): M[d.strftime('%Y-%m')].append((n,r,t))
    totgen=sum(v for k,v in gen.items() if k<=D0(2027,5,31)); ndays=(D0(2027,2,28)-T0).days+1
    g_to_feb=sum(v for k,v in gen.items() if k<=D0(2027,2,28))/ndays
    print('\n'+label,'| tarjetas medias por bloque: %.1f'%(sum(cards(u,S) for u in U)/len(U)),'| generadas/día hasta feb: %.0f'%g_to_feb)
    print('   ATRASO A CERO:',st['cl'] or 'NO SE ALCANZA antes del 31 may', '| pendientes 31 ene: %d · 28 feb: %d · 31 mar: %d · 31 may: %d'%tuple(round(st['hist'][x]) for x in (D0(2027,1,31),D0(2027,2,28),D0(2027,3,31),D0(2027,5,31))))
    print('   tiempo Anki/día:',' '.join('%s %dh%02d'%(m[5:],*divmod(round(sum(x[2] for x in v)/len(v)*15/60),60)) for m,v in sorted(M.items())),
          '| máx', '%dh%02d'%divmod(round(max(x[2] for v in M.values() for x in v)*15/60),60))
    return st
A=scen(dict(top=12,normal=12,express=12,clase=12,repaso=12),'A) Lo que supuso el plan del 8 dic: 12 tarjetas en TODO bloque')
B=scen(dict(top=15,normal=12,express=10,clase=6,repaso=4),'B) Regla real del 8 dic: Top altos 15, resto 12, express 10, bloque de clase 6, repasos 4')
C=scen(dict(top=18,normal=14,express=10,clase=8,repaso=5),'C) Algo por encima: Top altos 18, resto 14, express 10')
E=scen(dict(top=20,normal=18,express=15,clase=8,repaso=6),'D) Como hasta ahora (6-8 dic: 17-27 por bloque)',debt_cpb=18)
# punto de equilibrio
bd=collections.Counter(u['k'] for u in U)
days=[d['k'] for d in D if '2027-01-07'<=d['k']<='2027-05-30']
print('\nbloques/día medio (7 ene-30 may, contando días sin bloques): %.2f → con 55 nuevas, equilibrio = %.1f tarjetas por bloque'%(sum(bd[k] for k in days)/len(days),55/(sum(bd[k] for k in days)/len(days))))
