import json,datetime as dt
A=json.load(open('alloc.json'))
D=dt.date;iso=lambda d:d.isoformat()
days=A['days']
ev={}
def add(s,kind,txt): ev.setdefault(s,[]).append([kind,txt])
for k,s in A['testpre'].items(): add(s,'test','Test '+k+' PRE')
for k,s in A['testpost'].items(): add(s,'testpost','Test '+k+' POST')
for k,t,s in A['classes']:
    add(s,'clase',t+' · 10:00 Lima')
    a=iso(D.fromisoformat(s)+dt.timedelta(3)); add(a,'degr','📼 Llega degrabada '+t.replace('Clase ','clase ').replace('Masterclass','masterclass')+' → bloque de clase')
for s,n in A['sm'].items(): add(s,'sm','SM '+n+' online · 08:00-12:30')
for s,n in A['vts'].items(): add(s,'vts','VTS '+n+' + corrección SM '+n)
add('2027-05-01','fest','Festivo'); add('2027-05-29','fin','Fin de fase')
# Plan items before HM (from Plan de Estudio)
pre={'2027-01-04':[['PQ','Psiquiatría · express T1+T5',1]],'2027-01-05':[['DG','Digestivo · 3 express',3]],'2027-01-06':[['DG','Digestivo · 3 express',3]],'2027-01-07':[['DG','Digestivo · 5 express',5]],'2027-01-08':[['DG','Digestivo · express T4 y T40+T51',2]]}
rep={'2027-01-09':'Repaso DG con el Libro Gordo: Top 01-06','2027-01-11':'Repaso DG con el Libro Gordo: Top 07-17 y express','2027-01-12':'Repaso DG: cirugía'}
for s,t in rep.items(): add(s,'rep',t)
add('2027-04-01','anki','Colchón · Anki al día: vencidas + tarjetas que más fallas')
for s,t in [('2027-04-06','Digestivo (Top 1)'),('2027-04-07','Cardiología (Top 3) + Neumología (Top 6)'),('2027-04-08','Infecciosas (Top 4) + Miscelánea (Top 2)'),('2027-04-09','Endocrino (Top 7)')]:
    add(s,'rep','Colchón · repaso de Top altos con Banco MIR + Libro Gordo: '+t)
add('2027-03-18','rep','Colchón de Endocrino: si vas al día, repaso de ED para el test de mañana')
for s in ['2027-03-27','2027-03-28','2027-04-02']: add(s,'fest','Descanso')
add('2027-01-04','anki','21:30 · Anki directo PQ T6-T8 (Claude)')
# banco
banco=set(['2027-01-04','2027-01-06','2027-01-10','2027-01-13','2027-01-14','2027-01-17'])
d=D(2027,1,18)
posts=set(A['testpost'].values())
while d<=D(2027,5,27):
    if d.weekday() in (1,3,6):
        s=iso(d); x=d
        while iso(x) in posts or iso(x)=='2027-05-29': x+=dt.timedelta(1)
        banco.add(iso(x))
    d+=dt.timedelta(1)
for s in banco:
    if s in ('2027-03-27','2027-03-28','2027-04-01','2027-04-02','2027-03-18'): continue
    add(s,'banco','Banco MIR mixto · 25-30 preguntas')
out=[]
d=D(2027,1,4)
while d<=D(2027,5,30):
    s=iso(d); v=days.get(s,dict(cap=0,items=[],used=0))
    items=[]
    for p in pre.get(s,[]): items.append(dict(s=p[0],label=p[1],n=p[2],plan=1))
    for it in v['items']:
        t='+'.join('T%d'%x for x in it['t'])
        items.append(dict(s=it['s'],t=t,name=it['name'],top=it['top'],kind=it['kind'],a=it['a'],b=it['b'],n=it['n'],q=it['q']))
    an=[]
    for a in v.get('anki',[]): an.append(a['s']+' '+', '.join('T%d'%x for x in a['t']))
    vac= (D(2027,3,22)<=d<=D(2027,4,4))
    used=v['used']+sum(p[2] for p in pre.get(s,[]))
    out.append(dict(d=s,wd=d.weekday(),cap=v['cap'],used=used,items=items,ev=ev.get(s,[]),anki=an,vac=vac))
    d+=dt.timedelta(1)
summ=A['summary']
json.dump(dict(days=out,summary=summ),open('data.json','w'),ensure_ascii=False)
print(len(out), sum(x['used'] for x in out if x['d']>='2027-01-08'))
