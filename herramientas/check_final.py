import re,json,collections,sys
sys.argv=['x']; exec(open('verify.py').read().split('for f in sys.argv')[0])
def days(f):
    W=json.loads(re.search(r'var WEEKS = (\[.*?\]);\n',open(f).read(),re.S).group(1))
    return [d for w in W for d in w['days']]
def seq(f,start='2026-12-07'):
    S=collections.Counter(); where=collections.defaultdict(list)
    for d in days(f):
        if d['k']<start: continue
        for t in d['tasks']:
            if t.get('opt') or not t.get('bn') or 'Estudio' not in t['tx']: continue
            n,s=units(t)
            for u in s: S[(t['t'],u)]+=1; where[(t['t'],u)].append(d['k'])
    return S,where
A,_=seq('live_v81.html'); B,wB=seq('live_v87.html')
print('Solo en v81:',sorted(set(A)-set(B))); print('Solo en v84:',sorted(set(B)-set(A)))
print('Duplicados v84:',[(k,v,wB[k]) for k,v in B.items() if v>1])
# orden de bloques por tema
D=days('live_v87.html'); ids=collections.Counter(t['id'] for d in D for t in d['tasks'])
print('IDs repetidos:',[k for k,v in ids.items() if v>1])
bad=[]
for (s,u),ks in wB.items():
    m=re.match(r'(.*) B(\d+)$',u)
    if m and int(m.group(2))>1:
        prev=(s,'%s B%d'%(m.group(1),int(m.group(2))-1))
        if prev not in wB: bad.append(('falta anterior',s,u))
        elif wB[prev][0]>ks[0]: bad.append(('orden',s,u,ks[0],wB[prev][0]))
print('Orden/huecos:',bad[:20])
# pausas y colchones con bloques
for d in D:
    if d['k']<'2026-12-08': continue
    b=sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt'))
    pa='Pausa' in (d.get('badge') or '') ; col=any(t['tx'].startswith('Colchón') for t in d['tasks'])
    if (pa or col) and b>0: print('⚠ bloques en pausa/colchón',d['k'],b)
    if b>4: print('⚠ >4',d['k'],b)
    if d['wd']=='Dom' and b>2: print('⚠ domingo >2',d['k'],b)
    for t in d['tasks']:
        if re.search(r'ya está enviado|Ya está enviado',t.get('sub','')) and d['k']>'2026-12-08': print('⚠ sub viejo',d['k'],t['tx'][:50])
# POST test después del último bloque de la asignatura
last=collections.defaultdict(str); MAP={}
for d in D:
    for t in d['tasks']:
        if t.get('bn') and not t.get('opt') and t['t'] not in ('rep','bq','ank'): last[t['t']]=max(last[t['t']],d['k'])
for d in D:
    for t in d['tasks']:
        m=re.match(r'Test (\w+): POST',t['tx'])
        if m and d['k']>='2026-12-08': print('POST',m.group(1),d['k'])
print({k:v for k,v in sorted(last.items(),key=lambda x:x[1])})
cols=[d['k'] for d in D if d['k']>='2026-12-08' and any(t['tx'].startswith('Colchón') for t in d['tasks'])]
print('Colchones:',cols)
print('Días sin bloques (no pausa):',[d['k'] for d in D if d['k']>='2026-12-08' and 'Pausa' not in (d.get('badge') or '') and sum((t.get('bn') or 0) for t in d['tasks'] if not t.get('opt'))==0])
