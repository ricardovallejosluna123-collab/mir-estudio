import re,json,sys
sys.argv=['x','live_new7.html','/dev/null']
exec(open('reflow.py').read().split("# Colchones que se usan")[0])
ORIG={d['k']:sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt')) for d in days}
COL=set(sys_col)
NOTA3="Reparto del 7 dic (22:10): colchones extra en febrero y marzo."
def strip_col(d):
    d['tasks']=[t for t in d['tasks'] if not t['tx'].startswith('Colchón')]
    if 'Colchón' in (d.get('badge') or ''): d['badge']=(d.get('badge') or '').replace(' · Colchón','').replace('Colchón','')
def cap3(d):
    k=d['k']; b=d.get('badge') or ''
    if k in COL: return 0
    if 'Semana Santa' in b: return ORIG[k]
    if 'Libre' in b or k=='2027-01-09': return 0
    if k=='2027-02-13': return 2
    if k in ('2027-01-23',): return 3
    return cap_std(d)
ks=[d['k'] for d in days if '2027-01-08'<=d['k']<='2027-05-25']
SUB={'hm','if','ur','mc','im','ed','nr','of','tm','pd','rm','et'}
U=[]
for k in ks:
    d=byk[k]; keep=[]
    for t in d['tasks']:
        if t.get('t') in SUB and (t.get('bn') or 0)>0 and not t.get('opt'): U+=units_of(t)
        else: keep.append(t)
    d['tasks']=keep; strip_col(d)
i=0
for k in ks:
    d=byk[k]; c=max(0,cap3(d)-bn_day(d)); take=U[i:i+c]; i+=len(take)
    if not take: continue
    grp=[]
    for u in take:
        if grp and grp[-1][0]['t']==u['t'] and grp[-1][0]['pre']==u['pre']: grp[-1].append(u)
        else: grp.append([u])
    idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini','deuda0'))),len(d['tasks']))
    for gi,g in enumerate(grp):
        subs=[]
        for u in g:
            x=re.sub(r'^((Repartido el 7 dic|Bloques recontados el 7 dic|Bloques contados el 7 dic|Reparto del 7 dic)[^.]*\.\s*)+','',u['sub'])
            if x and x not in subs: subs.append(x)
        d['tasks'].insert(idx+gi,{"id":"%s-%s-c%d"%(k,g[0]['t'],gi),"t":g[0]['t'],"time":"Tarde","tx":(g[0]['pre']+': ' if g[0]['pre'] else '')+label(g),"sub":(NOTA+" Bloques contados el 7 dic con el manual (≈1.300 palabras por bloque). "+NOTA3+' '+' '.join(subs)).strip(),"bn":len(g),"bl":"%d bloque%s"%(len(g),'' if len(g)==1 else 's'),"opt":0})
print('unidades',len(U),'colocadas',i, 'FALTAN' if i<len(U) else 'ok')
REST=('Pausa','Semana Santa','Libre','Fin de fase','Simulacro')
for d in days:
    if d['k']<'2026-12-08': continue
    b=sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt'))
    if b==0 and not any(r in (d.get('badge') or '') for r in REST) and d['k']!='2027-01-09':
        if not any(t['tx'].startswith(('Colchón','Repaso')) for t in d['tasks']):
            idx=next((n for n,t in enumerate(d['tasks']) if t['id'].endswith(('cierre1','-mini'))),len(d['tasks']))
            d['tasks'].insert(idx,{"id":d['k']+"-colchon","t":"libre","time":"Tarde","tx":"Colchón: recuperar lo atrasado (si no hay nada, descanso o adelantar lo siguiente)","sub":"Colchón del reparto del 7 dic.","opt":0})
        if 'Colchón' not in (d.get('badge') or ''): d['badge']=((d.get('badge') or '')+' · Colchón').strip(' ·')
if i==len(U): open('live_new8.html','w').write(s[:m.start(1)]+json.dumps(W,ensure_ascii=False)+s[m.end(1):])
