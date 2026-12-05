import json,datetime as dt,collections
S='/tmp/claude-0/-home-claude/4f750254-5a5c-582c-8f01-fc0d9a89d5e0/scratchpad/'
R=json.load(open(S+'man/exact.json'))
D=dt.date; iso=lambda d:d.isoformat()
order=['HM','IF','UR','MC','IM','ED','NR','OF','TM','PD','RM','ET']
NAME={'HM':'Hematología','IF':'Infecciosas','UR':'Urología','MC':'Miscelánea','IM':'Inmunología','ED':'Endocrino','NR':'Neurología','OF':'Oftalmología','TM':'Traumatología','PD':'Pediatría','RM':'Reumatología','ET':'Estadística y Epidemiología'}
STOP={'DG':1,'MC':2,'CD':3,'IF':4,'NR':5,'NM':6,'ED':7,'GC':8,'ET':9,'TM':10,'RM':11,'PD':12,'NF':13,'PQ':14,'HM':15,'OR':16,'DM':17,'UR':18,'IM':19,'OF':20}
amirstart={'UR':'2027-02-10','MC':'2027-02-13','IM':'2027-03-04','ED':'2027-03-09','NR':'2027-03-20','OF':'2027-04-17','TM':'2027-04-23','PD':'2027-05-04','RM':'2027-05-13','ET':'2027-05-22'}
allowed={k:D.fromisoformat(v)-dt.timedelta(7 if k in ('ED','OF','TM','PD','RM','ET') else 4) for k,v in amirstart.items()}
allowed['HM']=D(2027,1,8); allowed['IF']=D(2027,1,8)
testpost={'DG':'2027-01-15','HM':'2027-01-23','IF':'2027-02-08','UR':'2027-02-13','MC':'2027-03-02','IM':'2027-03-06','ED':'2027-03-19','NR':'2027-04-16','OF':'2027-04-21','TM':'2027-04-30','PD':'2027-05-11','RM':'2027-05-21','ET':'2027-05-29'}
testpre={'HM':'2027-01-16','IF':'2027-01-26','UR':'2027-02-09','MC':'2027-02-13','IM':'2027-03-03','ED':'2027-03-08','NR':'2027-03-20','OF':'2027-04-17','TM':'2027-04-22','PD':'2027-05-03','RM':'2027-05-12','ET':'2027-05-22'}
classes=[('HM','Clase HM 1','2027-01-18'),('HM','Clase HM 2','2027-01-25'),('IF','Clase IF 1','2027-01-26'),('IF','Clase IF 2','2027-02-01'),('UR','Masterclass UR','2027-02-09'),('MC','Masterclass MC','2027-02-15'),('IM','Masterclass IM','2027-03-03'),('ED','Clase ED 1','2027-03-08'),('ED','Clase ED 2','2027-03-15'),('NR','Clase NR 1','2027-04-05'),('NR','Clase NR 2','2027-04-12'),('OF','Masterclass OF','2027-04-19'),('TM','Masterclass TM','2027-04-22'),('PD','Clase PD 1','2027-05-03'),('PD','Clase PD 2','2027-05-10'),('RM','Clase RM 1','2027-05-12'),('RM','Clase RM 2','2027-05-17'),('ET','Masterclass ET','2027-05-24')]
sm={'2027-01-09':'07','2027-01-16':'08','2027-01-23':'09','2027-02-20':'10','2027-03-06':'11','2027-04-10':'12','2027-04-17':'13','2027-05-15':'14','2027-05-22':'15'}
vts={'2027-01-11':'07','2027-01-18':'08','2027-01-25':'09','2027-02-22':'10','2027-03-08':'11','2027-04-12':'12','2027-04-19':'13','2027-05-17':'14','2027-05-24':'15'}
easter=(D(2027,3,22),D(2027,4,4))
special={'2027-03-12':0,'2027-03-14':3,'2027-03-18':3,'2027-04-08':0,'2027-04-09':0,'2027-04-13':0,'2027-04-14':0,'2027-01-08':3,'2027-01-09':0,'2027-01-10':2,'2027-01-11':2,'2027-01-12':3,'2027-01-13':5,'2027-01-14':5,'2027-01-15':3}
posts=set(testpost.values())
def cap(d):
    s=iso(d)
    if s in special: return special[s]
    if D(2027,3,22)<=d<=D(2027,3,26): return 2
    if D(2027,3,29)<=d<=D(2027,3,31): return 2
    if D(2027,3,3)<=d<=D(2027,3,17) and d.weekday()<5 and s not in posts: return 4
    if D(2027,4,5)<=d<=D(2027,4,7): return 4
    if D(2027,1,26)<=d<=D(2027,1,29): return 4
    if D(2027,2,22)<=d<=D(2027,2,25): return 4
    if D(2027,5,17)<=d<=D(2027,5,21) and d.weekday()<5 and s not in posts: return 4
    if s=='2027-04-03': return 3
    if s=='2027-04-04': return 2
    if easter[0]<=d<=easter[1]: return 0
    if s=='2027-05-29': return 0
    wd=d.weekday()
    if wd==6: c=2
    elif wd==5: c=4  # 2 dic: los SM se hacen el domingo
    else: c=5
    if s in posts: c=min(c,3 if wd<5 else 2)
    return c
# topic units in Top order
def units(k):
    v=R[k]; allt=[]
    for x in v['full']: allt.append(dict(t=[x[0]],name=x[1],q=x[3],n=x[4],kind='full'))
    for g in v['groups']:
        allt.append(dict(t=[y[0] for y in g],name=' + '.join(y[1] for y in g),q=max(y[3] for y in g),n=1,kind='exp'))
    allt.sort(key=lambda u:-u['q'])
    # rank: Top of topic within subject using all topics incl anki
    alltop=[(x[0],x[3]) for x in v['full']]+[(y[0],y[3]) for g in v['groups'] for y in g]+[(x[0],x[3]) for x in v['anki']]
    alltop.sort(key=lambda t:-t[1]); rank={t:i+1 for i,(t,q) in enumerate(alltop)}
    for u in allt: u['top']=min(rank[t] for t in u['t'])
    anki=[dict(t=x[0],name=x[1],q=x[3]) for x in v['anki']]
    return allt,anki
days=collections.OrderedDict()
d=D(2027,1,8)
while d<=D(2027,5,30): days[iso(d)]=dict(cap=cap(d),items=[],used=0); d+=dt.timedelta(1)
summary={}
cur=D(2027,1,8)
for k in order:
    U,anki=units(k)
    if cur<allowed[k]: cur=allowed[k]
    first=None;last=None;nd=set()
    for u in U:
        done=0
        while done<u['n']:
            dd=days[iso(cur)]; free=dd['cap']-dd['used']
            if free<=0: cur+=dt.timedelta(1); continue
            take=min(free,u['n']-done)
            dd['items'].append(dict(s=k,t=u['t'],name=u['name'],top=u['top'],kind=u['kind'],a=done+1,b=done+take,n=u['n'],q=u['q']))
            dd['used']+=take; done+=take; first=first or iso(cur); last=iso(cur); nd.add(iso(cur))
    if anki: days[last].setdefault('anki',[]).append(dict(s=k,t=[a['t'] for a in anki]))
    summary[k]=dict(name=NAME[k],top=STOP[k],blocks=sum(u['n'] for u in U),first=first,last=last,days=len(nd),test=testpost[k],pre=testpre[k],margin=(D.fromisoformat(testpost[k])-D.fromisoformat(last)).days,anki=len(anki))
for k,v in summary.items(): print(k,v)
print('total',sum(v['blocks'] for v in summary.values()))
free=[s for s,v in days.items() if v['used']==0 and v['cap']>0]
print('free with cap',free)
json.dump(dict(days=days,summary=summary,classes=classes,sm=sm,vts=vts,testpost=testpost,testpre=testpre,stop=STOP,name=NAME),open(S+'cal/alloc.json','w'),ensure_ascii=False)
