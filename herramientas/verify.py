import re,json,sys,collections
sys.path.insert(0,'.')
def load(f):
    s=open(f).read(); W=json.loads(re.search(r'var WEEKS = (\[.*?\]);\n',s,re.S).group(1))
    return [d for w in W for d in w['days'] if d['k']>='2026-12-08']
import importlib.util
def units(t):
    tx=t['tx']; body=tx.split(': ',1)[1] if ': ' in tx else tx
    n=0; seq=[]
    for a in re.split(r' \+ (?=(?:T\d|express))',body):
        for sg in re.split(r' · (?=express)',a):
            sg=sg.strip()
            if sg.startswith('express'): n+=1; seq.append(sg); continue
            mm=re.match(r'(.*?)\s*B(\d+)(?:-B(\d+))?\s*(\(fin\)|fin)?\s*$',sg)
            if not mm: return None,None
            a1,b1=int(mm.group(2)),int(mm.group(3) or mm.group(2)); n+=b1-a1+1
            seq+=['%s B%d'%(mm.group(1).strip(),i) for i in range(a1,b1+1)]
    return n,seq
for f in sys.argv[1:]:
    D=load(f); tot=0; M=collections.OrderedDict(); bad=[]; seqs=collections.defaultdict(list)
    for d in D:
        b=0
        for t in d['tasks']:
            if t.get('opt') or not (t.get('bn') or 0): continue
            b+=t['bn']
            if 'Estudio' in t['tx']:
                n,seq=units(t)
                if n is None or n!=t['bn']: bad.append((d['k'],t['bn'],n,t['tx'][:70]))
                else: seqs[t['t']]+=seq
            m=re.search(r'(\d+) bloque',t.get('bl','')) 
            if m and int(m.group(1))!=t['bn'] and '≈' not in t.get('bl',''): bad.append((d['k'],'bl',t['bl'],t['bn']))
        tot+=b; c=M.setdefault(d['k'][:7],collections.Counter()); c[min(b,6)]+=1
    print(f,'TOTAL',tot,'incoherencias',len(bad)); [print('  ',x) for x in bad[:10]]
    for k,c in M.items(): print('  ',k,'sin bloques',c[0],'| de 5',c[5],'| de 6+',c[6],'| reparto',{i:c[i] for i in range(1,5)})
    globals()['S_'+f.split('.')[0][-1]]=seqs
a,b=load(sys.argv[1]),load(sys.argv[2])
