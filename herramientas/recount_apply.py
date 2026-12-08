import re,json,math,sys
sys.argv=['x','live_new5.html','live_new6.html']
src=open('reflow.py').read()
# reutilizar funciones de reflow.py sin ejecutar su parte final
head=src.split("# Colchones que se usan")[0]
exec(head)
R=json.load(open('/home/claude/w/recount.json'))
words={(A.lower(),r['t']):r['words'] for A,L in R.items() for r in L}
SUBJ={'ur':'UR','of':'OF','tm':'TM','pd':'PD','rm':'RM'}
# 1) unidades actuales por asignatura y bloques viejos por tema
def tid(key):
    m=re.match(r'T(\d+)\b',key); return int(m.group(1)) if m else None
old={}; 
for d in days:
    for t in d['tasks']:
        if t.get('t') in SUBJ and (t.get('bn') or 0)>0 and not t.get('opt'):
            for u in units_of(t):
                if not u['express']: old.setdefault((t['t'],tid(u['key'])),0); old[(t['t'],tid(u['key']))]+=1
new={}
for (sj,n),ob in sorted(old.items()):
    w=words[(sj,n)]; nb=max(1,round(w/1300)); new[(sj,n)]=nb
    print(sj.upper(),'T%d'%n,'palabras',w,'bloques antes',ob,'→ ahora',nb, '' if ob==nb else ('(+%d)'%(nb-ob) if nb>ob else '(%d)'%(nb-ob)))
print('total antes',sum(old.values()),'ahora',sum(new.values()))
json.dump({'%s_T%d'%k:v for k,v in new.items()},open('new_counts.json','w'))

NEW={(k.split('_T')[0],int(k.split('_T')[1])):v for k,v in json.load(open('new_counts.json')).items()}
def transform(U):
    out=[]; done=set()
    for u in U:
        n=None if u['express'] else tid(u['key'])
        k=(u['t'],n)
        if n is None or k not in NEW: out.append(u); continue
        if k in done: continue
        done.add(k); keys=[x['key'] for x in U if x['t']==u['t'] and not x['express'] and tid(x['key'])==n]
        key=max(keys,key=len)
        for i in range(1,NEW[k]+1):
            v=dict(u); v.update(key=key,lab=key,b=i,fin=(i==NEW[k])); out.append(v)
    return out
NOTA2="Bloques recontados el 7 dic con el manual (≈1.300 palabras por bloque)."
def reflow2(subjs,start,end,cap):
    ks=[d['k'] for d in days if start<=d['k']<=end]
    U=[]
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
                x=re.sub(r'^(Repartido el 7 dic[^.]*\.\s*)+','',u['sub'])
                if x and x not in subs: subs.append(x)
            tx=(g[0]['pre']+': ' if g[0]['pre'] else '')+label(g)
            sub=(NOTA+' '+(NOTA2+' ' if g[0]['t'] in SUBJ else '')+' '.join(subs)).strip()
            d['tasks'].insert(idx+gi,{"id":"%s-%s-r%d"%(k,g[0]['t'],gi),"t":g[0]['t'],"time":"Tarde","tx":tx,"sub":sub,"bn":len(g),"bl":"%d bloque%s"%(len(g),'' if len(g)==1 else 's'),"opt":0})
    if i<len(U): raise SystemExit('NO CABE %s faltan %d'%(subjs,len(U)-i))
    return len(U)
TM5={'2027-04-19','2027-04-20','2027-04-22','2027-04-23'}
log=[]
log.append(('UR+MC',reflow2({'ur','mc'},'2027-02-06','2027-02-27',lambda d: 2 if d['k']=='2027-02-13' else cap_std(d))))
log.append(('OF',reflow2({'of'},'2027-04-10','2027-04-12',cap_std)))
log.append(('TM',reflow2({'tm'},'2027-04-16','2027-04-25',cap_std)))
log.append(('PD+RM+ET',reflow2({'pd','rm','et'},'2027-04-27','2027-05-25',cap_std)))
print(log)
# días que quedan vacíos -> colchón
REST=('Pausa','Semana Santa','Libre','Fin de fase','Simulacro')
for d in days:
    if d['k']<'2026-12-08': continue
    b=sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt'))
    if b==0 and not any(r in (d.get('badge') or '') for r in REST) and d['k']!='2027-01-09':
        if not any(t['tx'].startswith(('Colchón','Repaso')) for t in d['tasks']):
            idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini'))),len(d['tasks']))
            d['tasks'].insert(idx,{"id":d['k']+"-colchon","t":"libre","time":"Tarde","tx":"Colchón: recuperar lo atrasado (si no hay nada, descanso o adelantar lo siguiente)","sub":"Colchón nuevo del recuento del 7 dic.","opt":0})
        if not (d.get('badge') or ''): d['badge']='Colchón'
        print('colchón',d['k'],d['wd'])
open('live_new6.html','w').write(s[:m.start(1)]+json.dumps(W,ensure_ascii=False)+s[m.end(1):])
