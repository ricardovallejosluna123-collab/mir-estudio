import re,json,sys,datetime as dt
SRC,DST=sys.argv[1],sys.argv[2]
s=open(SRC).read()
m=re.search(r'var WEEKS = (\[.*?\]);\n',s,re.S)
W=json.loads(m.group(1))
days=[d for w in W for d in w['days']]
byk={d['k']:d for d in days}
NOTA="Repartido el 7 dic para dejar los días en 4 bloques como máximo."

def units_of(t):
    tx=t['tx']; pre,body=(tx.split(': ',1)+[''])[:2] if ': ' in tx else ('',tx)
    if not body: pre,body='',tx
    segs=[]
    for a in re.split(r' \+ (?=(?:T\d|express))',body):
        segs+= re.split(r' · (?=express)',a)
    U=[]
    for sg in segs:
        sg=sg.strip()
        if sg.startswith('express'):
            U.append(dict(key=sg,lab=sg,b=None,fin=False,express=True)); continue
        mm=re.match(r'(.*?)\s*B(\d+)(?:-B(\d+))?\s*(\(fin\)|fin)?\s*$',sg)
        if not mm: return None
        key,a,b,fin=mm.group(1).strip(),int(mm.group(2)),int(mm.group(3) or mm.group(2)),bool(mm.group(4))
        for i in range(a,b+1): U.append(dict(key=key,lab=key,b=i,fin=fin and i==b,express=False))
    if len(U)!=t['bn']: return None
    for u in U: u['pre']=pre; u['sub']=t.get('sub',''); u['t']=t['t']
    return U

def short(key):  # «T11 · Cirrosis y complicaciones (Top 06)» -> igual (se mantiene completo)
    return key

def label(units):
    parts=[]; i=0
    while i<len(units):
        u=units[i]
        if u['express']: parts.append(u['lab']); i+=1; continue
        j=i
        tid=lambda x: (re.match(r'(T\d+)',x['key']) or re.match(r'(.*)',x['key'])).group(1)
        while j+1<len(units) and not units[j+1]['express'] and tid(units[j+1])==tid(u) and units[j+1]['b']==units[j]['b']+1: j+=1
        a,b=u['b'],units[j]['b']
        rng='B%d'%a if a==b else 'B%d-B%d'%(a,b)
        key=max((x['key'] for x in units[i:j+1]),key=len)
        parts.append('%s %s%s'%(key,rng,' (fin)' if units[j]['fin'] else ''))
        i=j+1
    out=[]; 
    for p in parts:
        if out and p.startswith('express') and out[-1].startswith('express'): out[-1]+=' · '+p
        else: out.append(p)
    return ' + '.join(out)

def bn_day(d,excl=None):
    return sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt') and t.get('t') not in (excl or ()))

def reflow(subjs,start,end,cap):
    ks=[d['k'] for d in days if start<=d['k']<=end]
    U=[]; 
    for k in ks:
        d=byk[k]; keep=[]
        for t in d['tasks']:
            if t.get('t') in subjs and (t.get('bn') or 0)>0 and not t.get('opt'):
                u=units_of(t)
                if u is None: raise SystemExit('NO PARSE %s %s'%(k,t['tx']))
                U+=u
            else: keep.append(t)
        d['tasks']=keep
    total=len(U); i=0; res={}
    for k in ks:
        d=byk[k]; c=cap(d)-bn_day(d)
        c=max(0,c); take=U[i:i+c]; i+=len(take)
        if take:
            # agrupar por asignatura consecutiva
            grp=[]
            for u in take:
                if grp and grp[-1][0]['t']==u['t'] and grp[-1][0]['pre']==u['pre']: grp[-1].append(u)
                else: grp.append([u])
            idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini','deuda0'))),len(d['tasks']))
            for gi,g in enumerate(grp):
                subs=[]
                for u in g:
                    if u['sub'] and u['sub'] not in subs: subs.append(u['sub'])
                sub=' '.join(re.sub(r'\s*(Festivo AMIR: )?[Dd]ía de \d+ bloques[^.]*\.','',x) for x in subs).strip()
                tx=(g[0]['pre']+': ' if g[0]['pre'] else '')+label(g)
                d['tasks'].insert(idx+gi,{"id":"%s-%s-r%d"%(k,g[0]['t'],gi),"t":g[0]['t'],"time":"Tarde","tx":tx,"sub":(NOTA+' '+sub).strip(),"bn":len(g),"bl":"%d bloque%s"%(len(g),'' if len(g)==1 else 's'),"opt":0})
        res[k]=len(take)
    if i<total: raise SystemExit('NO CABE %s: faltan %d'%(subjs,total-i))
    return total

def cap_std(d,c_lab=4,c_sat=4,c_sun=2):
    b=d.get('badge') or ''
    if 'Pausa' in b: return 0
    if any(re.match(r'(Simulacro SM)',t['tx']) for t in d['tasks']): return 2
    if d['wd']=='Dom': return c_sun
    if d['wd']=='Sáb': return c_sat
    return c_lab

# Colchones que se usan: quitar su tarea de colchón
def quitar_colchon(k):
    d=byk[k]; d['tasks']=[t for t in d['tasks'] if not (t['tx'].startswith('Colchón') )]; d['badge']=''
log=[]
# 1) Digestivo
log.append(('DG',reflow({'dg'},'2026-12-10','2027-01-08',lambda d: 0 if d['k']=='2027-01-09' else cap_std(d))))
# 2) Hemato
log.append(('HM',reflow({'hm'},'2027-01-08','2027-01-14',lambda d: 0 if d['k']=='2027-01-09' else cap_std(d))))
# 3) Infecciosas + colchones 4-5 feb
for k in ('2027-02-04','2027-02-05'): quitar_colchon(k)
log.append(('IF',reflow({'if'},'2027-01-15','2027-02-05',lambda d: 3 if d['k'] in ('2027-02-04','2027-01-23') else cap_std(d))))
# 4) Urología + Medicina Crítica + colchones 26-27 feb
for k in ('2027-02-26','2027-02-27'): quitar_colchon(k)
log.append(('UR+MC',reflow({'ur','mc'},'2027-02-06','2027-02-27',lambda d: 2 if d['k']=='2027-02-13' else cap_std(d))))
# 5) Inmunología
log.append(('IM',reflow({'im'},'2027-02-28','2027-03-02',cap_std)))
# 6) Pediatría + Reuma + Estadística + colchones 21-25 may
for k in ('2027-05-21','2027-05-22','2027-05-23','2027-05-24','2027-05-25'): quitar_colchon(k)
log.append(('PD+RM+ET',reflow({'pd','rm','et'},'2027-04-27','2027-05-25',cap_std)))
print(log)
REST=('Pausa','Semana Santa','Libre','Fin de fase','Simulacro')
for d in days:
    if d['k']<'2026-12-08': continue
    b=sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt'))
    if b==0 and not any(r in (d.get('badge') or '') for r in REST) and d['k']!='2027-01-09':
        if not any(t['tx'].startswith(('Colchón','Repaso')) for t in d['tasks']):
            idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini'))),len(d['tasks']))
            d['tasks'].insert(idx,{"id":d['k']+"-colchon","t":"libre","time":"Tarde","tx":"Colchón: recuperar lo atrasado (si no hay nada, descanso o adelantar lo siguiente)","sub":"Colchón nuevo del reparto del 7 dic.","opt":0})
        if not (d.get('badge') or ''): d['badge']='Colchón'
        print('colchón',d['k'],d['wd'])
open(DST,'w').write(s[:m.start(1)]+json.dumps(W,ensure_ascii=False)+s[m.end(1):])
