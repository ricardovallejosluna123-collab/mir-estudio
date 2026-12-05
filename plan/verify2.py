# 2.ª revisión independiente: lee SOLO el texto del Plan final y comprueba que cada tema tiene todos sus bloques, una vez
import json,re,collections,datetime as dt
S='/tmp/claude-0/-home-claude/4f750254-5a5c-582c-8f01-fc0d9a89d5e0/scratchpad/'
h=open(S+'plan/plan_final.html').read(); R=json.load(open(S+'man/exact.json'))
W=json.loads(re.search(r'var WEEKS\s*=\s*(\[.*?\]);\s*\n',h,re.S).group(1))
cov=collections.defaultdict(list); bnsum=collections.Counter(); err=[]
SUB={'hm':'HM','if':'IF','ur':'UR','mc':'MC','im':'IM','ed':'ED','nr':'NR','of':'OF','tm':'TM','pd':'PD','rm':'RM','et':'ET'}
for w in W:
  for d in w['days']:
    for t in d['tasks']:
      if t['t'] not in SUB: continue
      s=SUB[t['t']]; body=t['tx'].split(': ',1)[1]; n=0
      for part in body.split(' + T') if False else re.split(r' \+ (?=T\d|express)',body):
        m=re.match(r'express T(\d+)',part)
        if m: cov[(s,int(m.group(1)))].append(('E',d['k'])); n+=1; continue
        m=re.match(r'T(\d+) · .*\(Top \d+\) B(\d+)(?:-B(\d+))?',part)
        if not m: err.append('no entiendo: '+part); continue
        a=int(m.group(2)); b=int(m.group(3) or a)
        for x in range(a,b+1): cov[(s,int(m.group(1)))].append((x,d['k']))
        n+=b-a+1
      if n!=t['bn']: err.append('bn %s %s %d vs %d'%(d['k'],t['tx'][:40],n,t['bn']))
      bnsum[s]+=t['bn']
for k,v in R.items():
    for x in v['full']:
        L=[b for b,_ in cov[(k,x[0])]]
        if L!=list(range(1,x[4]+1)): err.append('%s T%d bloques %s (debían ser 1-%d)'%(k,x[0],L,x[4]))
    for g in v['groups']:
        L=cov[(k,g[0][0])]
        if len(L)!=1 or L[0][0]!='E': err.append('%s express T%d %s'%(k,g[0][0],L))
    if bnsum[k]!=v['total']: err.append('%s suma %d vs %d'%(k,bnsum[k],v['total']))
    print('%s: %d bloques en el Plan · %d esperados · temas completos %d · express %d'%(k,bnsum[k],v['total'],len(v['full']),len(v['groups'])))
print('total',sum(bnsum.values()))
# días hábiles (con bloques) contados desde el Plan
cnt=collections.Counter(); bl=collections.Counter()
for w in W:
  for d in w['days']:
    n=sum(t.get('bn') or 0 for t in d['tasks'])
    if d['k']>='2026-12-02': bl[d['k'][:7]]+=n; cnt[d['k'][:7]]+= 1 if n else 0
print({m:(bl[m],cnt[m]) for m in sorted(bl)}, 'total', sum(bl.values()), 'días con bloques', sum(cnt.values()))
print('ERRORES',len(err)); [print(' ',e) for e in err]
