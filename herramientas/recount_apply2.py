import re,json,sys
sys.argv=['x','live_new6.html','/dev/null']
exec(open('reflow.py').read().split("# Colchones que se usan")[0])
R=json.load(open('/home/claude/w/recount.json'))
words={(A.lower(),r['t']):r['words'] for A,L in R.items() for r in L}
SUBJ={'hm','if','mc','im','ed','nr','et','ur','of','tm','pd','rm'}
def tid(key):
    m2=re.match(r'T(\d+)\b',key); return int(m2.group(1)) if m2 else None
ORIG={d['k']:sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt')) for d in days}
def transform(U):
    out=[]; done=set()
    for u in U:
        n=None if u['express'] else tid(u['key']); k=(u['t'],n)
        if n is None or k not in words: out.append(u); continue
        if k in done: continue
        done.add(k); nb=max(1,round(words[k]/1300))
        key=max([x['key'] for x in U if x['t']==u['t'] and not x['express'] and tid(x['key'])==n],key=len)
        for i in range(1,nb+1):
            v=dict(u); v.update(key=key,lab=key,b=i,fin=(i==nb)); out.append(v)
    return out
NOTA2="Bloques contados el 7 dic con el manual (≈1.300 palabras por bloque)."
def reflow2(subjs,start,end,cap):
    ks=[d['k'] for d in days if start<=d['k']<=end]; U=[]
    for k in ks:
        d=byk[k]; keep=[]
        for t in d['tasks']:
            if t.get('t') in subjs and (t.get('bn') or 0)>0 and not t.get('opt'): U+=units_of(t)
            else: keep.append(t)
        d['tasks']=keep
    U=transform(U); i=0
    for k in ks:
        d=byk[k]; c=max(0,cap(d)-bn_day(d)); take=U[i:i+c]; i+=len(take)
        if not take: continue
        grp=[]
        for u in take:
            if grp and grp[-1][0]['t']==u['t'] and grp[-1][0]['pre']==u['pre']: grp[-1].append(u)
            else: grp.append([u])
        idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini','deuda0'))),len(d['tasks']))
        for gi,g in enumerate(grp):
            subs=[]
            for u in g:
                x=re.sub(r'^((Repartido el 7 dic|Bloques recontados el 7 dic|Bloques contados el 7 dic)[^.]*\.\s*)+','',u['sub'])
                if x and x not in subs: subs.append(x)
            tx=(g[0]['pre']+': ' if g[0]['pre'] else '')+label(g)
            d['tasks'].insert(idx+gi,{"id":"%s-%s-r%d"%(k,g[0]['t'],gi),"t":g[0]['t'],"time":"Tarde","tx":tx,"sub":(NOTA+' '+NOTA2+' '+' '.join(subs)).strip(),"bn":len(g),"bl":"%d bloque%s"%(len(g),'' if len(g)==1 else 's'),"opt":0})
    if i<len(U): raise SystemExit('NO CABE %s faltan %d'%(subjs,len(U)-i))
    return len(U)
def cap2(d):
    b=d.get('badge') or ''
    if 'Semana Santa' in b: return ORIG[d['k']]
    if 'Libre' in b or ('Colchón' in b and not '2027-05-21'<=d['k']<='2027-05-25') or d['k']=='2027-01-09': return 0
    if d['k'] in ('2027-02-13',): return 2
    if d['k'] in ('2027-01-23','2027-02-04'): return 3
    return cap_std(d)
log=[]
log.append(('HM+IF+UR+MC',reflow2({'hm','if','ur','mc'},'2027-01-08','2027-02-27',cap2)))
log.append(('IM+ED+NR',reflow2({'im','ed','nr'},'2027-02-28','2027-04-07',cap2)))
log.append(('OF',reflow2({'of'},'2027-04-10','2027-04-12',cap2)))
log.append(('TM',reflow2({'tm'},'2027-04-16','2027-04-25',cap2)))
log.append(('PD+RM+ET',reflow2({'pd','rm','et'},'2027-04-27','2027-05-25',cap2)))
print(log)
REST=('Pausa','Semana Santa','Libre','Fin de fase','Simulacro')
for d in days:
    if d['k']<'2026-12-08': continue
    b=sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt'))
    if b==0 and not any(r in (d.get('badge') or '') for r in REST) and d['k']!='2027-01-09':
        if not any(t['tx'].startswith(('Colchón','Repaso')) for t in d['tasks']):
            idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini'))),len(d['tasks']))
            d['tasks'].insert(idx,{"id":d['k']+"-colchon","t":"libre","time":"Tarde","tx":"Colchón: recuperar lo atrasado (si no hay nada, descanso o adelantar lo siguiente)","sub":"Colchón del recuento del 7 dic.","opt":0})
        if not (d.get('badge') or ''): d['badge']='Colchón'
    if b>0 and (d.get('badge') or '')=='Colchón':
        d['badge']=''; d['tasks']=[t for t in d['tasks'] if not t['tx'].startswith('Colchón')]
open('live_new7.html','w').write(s[:m.start(1)]+json.dumps(W,ensure_ascii=False)+s[m.end(1):])
