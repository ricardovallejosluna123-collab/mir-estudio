import json,math,re,datetime as dt,collections
S='/tmp/claude-0/-home-claude/4f750254-5a5c-582c-8f01-fc0d9a89d5e0/scratchpad/'
D=dt.date
toc=json.load(open(S+'man/tocpages.json')); inv=json.load(open(S+'man/inv.json')); R=json.load(open(S+'man/exact.json'))
A=json.load(open(S+'cal/alloc.json')); CAL={x['d']:x for x in json.load(open(S+'cal/data.json'))['days']}
h=open(S+'plan/plan_final.html').read()
W=json.loads(re.search(r'var WEEKS\s*=\s*(\[.*?\]);\s*\n',h,re.S).group(1))
P={d['k']:d for w in W for d in w['days']}
err=[]
def ok(c,msg):
    if not c: err.append(msg)
print('=== V1 recuento de bloques desde el índice de páginas (regla: ≤8 pág → ⌈p/2⌉; >8 → redondeo p/2,5) ===')
nb=lambda p: math.ceil(p/2) if p<=8 else round(p/2.5)
tiers={'IF':(6,1),'NR':(6,1),'ED':(6,1),'ET':(6,1),'HM':(6,4),'TM':(6,4),'RM':(6,4),'PD':(6,4),'UR':(8,4),'IM':(8,4),'OF':(8,4)}
tot=0
for k,(fmin,emin) in tiers.items():
    d={int(a):b for a,b in inv[k]['dist'].items()}
    full=0;exp=[]
    for t,(n,p) in toc[k].items():
        q=d.get(int(t),0)
        if q>=fmin: full+=nb(p)
        elif q>=emin: exp.append(p)
    exp_sorted=[ (p) for t,(n,p) in sorted(toc[k].items(),key=lambda x:(-d.get(int(x[0]),0),int(x[0]))) if emin<=d.get(int(t),0)<fmin]
    g=0;cur=0;pp=0
    for p in exp_sorted:
        if cur and (cur==3 or pp+p>8): g+=1;cur=0;pp=0
        cur+=1;pp+=p
    g+= 1 if cur else 0
    t_=full+g; tot+=t_
    ok(t_==R[k]['total'],'recuento %s %d != exact %d'%(k,t_,R[k]['total']))
    print(' ',k,'completos',full,'+ express',g,'=',t_,'| exact.json',R[k]['total'])
mc=sum(x[4] for x in R['MC']['full']); tot+=mc; print('  MC (8 bloques del manual por páginas)',mc)
print('  TOTAL ene-may',tot)
print('=== V2 asignación: cada bloque una vez, en orden, antes del test POST ===')
seen=collections.defaultdict(list)
for s,v in sorted(A['days'].items()):
    for it in v['items']:
        for b in range(it['a'],it['b']+1): seen[(it['s'],tuple(it['t']),it['n'])].append((b,s))
persub=collections.Counter()
for (sub,t,n),L in seen.items():
    bs=[b for b,_ in L]; persub[sub]+=len(bs)
    ok(bs==list(range(1,n+1)),'unidad %s %s bloques %s'%(sub,t,bs))
    ok([s for _,s in L]==sorted(s for _,s in L),'orden %s %s'%(sub,t))
for k,v in A['summary'].items():
    ok(persub[k]==R[k]['total']==v['blocks'],'total %s %d %d'%(k,persub[k],R[k]['total']))
    ok(v['last']<v['test'],'%s termina %s después del test %s'%(k,v['last'],v['test']))
    print('  %s %2d bloques · %s→%s · test POST %s · margen %d días'%(k,persub[k],v['first'],v['last'],v['test'],v['margin']))
print('  suma',sum(persub.values()))
# orden por Top dentro de cada asignatura
for k in A['summary']:
    tops=[]
    for s,v in sorted(A['days'].items()):
        for it in v['items']:
            if it['s']==k and it['a']==1: tops.append(it['q'])
    ok(tops==sorted(tops,reverse=True),'orden por preguntas %s %s'%(k,tops))
print('=== V3 topes por día ===')
SMS={'2026-12-06','2026-12-20','2027-01-10','2027-01-24','2027-02-07','2027-02-21','2027-03-07','2027-04-11','2027-04-25','2027-05-16','2027-05-30'}
posts=set(A['testpost'].values())|{'2026-12-05','2026-12-08'}
cnt=collections.Counter(); hab=collections.Counter(); five=collections.Counter(); blocks=collections.Counter()
for k,x in sorted(CAL.items()):
    d=D.fromisoformat(k); u=x['used']; wd=d.weekday(); m=k[:7]
    blocks[m]+=u
    if u: hab[m]+=1
    if u>=5: five[m]+=1
    ok(u<=5,'%s %d bloques'%(k,u))
    if wd==5: ok(u<=4,'sábado %s %d'%(k,u))
    if wd==6: ok(u<=(3 if k=='2027-03-14' else 2),'domingo %s %d'%(k,u))
    if k in SMS: ok(u<=2,'simulacro %s %d'%(k,u))
    if k in posts and k>='2027-01-01': ok(u<=3,'test POST %s %d'%(k,u))
    if k in ('2026-12-24','2026-12-25','2026-12-30','2026-12-31','2027-01-01','2027-03-12','2027-03-27','2027-03-28','2027-04-02'): ok(u==0,'pausa %s %d'%(k,u))
for m in sorted(blocks): print('  %s: %3d bloques · %2d días con bloques · %2d días de 5 · media %.1f/día con bloques'%(m,blocks[m],hab[m],five[m],blocks[m]/max(hab[m],1)))
print('  total dic-may',sum(blocks.values()))
print('=== V4 Plan (artefacto) = calendario, día a día ===')
diff=[k for k in CAL if sum(t.get('bn') or 0 for t in P[k]['tasks'])!=CAL[k]['used']]
ok(not diff,'plan≠calendario '+str(diff)); print('  días distintos:',len(diff))
live=open(S+'plan/plan_live.html').read()
WL=json.loads(re.search(r'var WEEKS\s*=\s*(\[.*?\]);\s*\n',live,re.S).group(1))
old_ids={t['id']:d['k'] for w in WL for d in w['days'] for t in d['tasks']}
new_ids={t['id'] for w in W for d in w['days'] for t in d['tasks']}
lost=sorted(i for i in old_ids if i not in new_ids)
ok(all(old_ids[i]>='2026-12-03' for i in lost),'se pierde un id de un día pasado')
print('  ids antiguos que ya no están (todos de días futuros):',lost)
print('  tareas antes de hoy conservadas:',sum(1 for i,k in old_ids.items() if k<='2026-12-02' and i in new_ids),'de',sum(1 for i,k in old_ids.items() if k<='2026-12-02'))
# DG / OR en el plan
dg=sum(t.get('bn') or 0 for k,d in P.items() for t in d['tasks'] if t['t']=='dg' and '2026-12-09'<=k<='2027-01-14')
orr=sum(t.get('bn') or 0 for k,d in P.items() for t in d['tasks'] if t['t']=='or' and '2026-11-30'<=k<='2026-12-05')
print('  Digestivo en el plan:',dg,'bloques · Otorrino:',orr)
ok(dg==58,'DG %d'%dg); ok(orr==18,'OR %d'%orr)
print('=== degrabadas (bloque de clase, no cuentan en los 5) ===')
for k,x in sorted(CAL.items()):
    for kind,t in x['ev']:
        if kind=='degr': print('  ',k,['L','M','X','J','V','S','D'][D.fromisoformat(k).weekday()],x['used'],'bl ·',t[2:60])
print('\nERRORES:',len(err)); [print('  ',e) for e in err]
