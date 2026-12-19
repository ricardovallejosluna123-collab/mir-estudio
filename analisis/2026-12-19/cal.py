from f import *
print([round(x,3) for x in W],'x ivl .85',ivl(100,.85)/100,' .80',ivl(100,.8)/100,' .90',ivl(100,.9)/100)
rows=collections.defaultdict(list)
for cid,rid,e,ty,tm,did,odid in c.execute('select r.cid,r.id,r.ease,r.type,r.time,c.did,c.odid from revlog r join cards c on c.id=r.cid order by r.id'):
    s=subj(odid or did)
    if s and e>0: rows[cid].append((rid,e,ty,tm,s))
day=lambda ms:int((ms/1000-5*3600-6*3600)//86400)
bins=collections.defaultdict(lambda:[0,0,0.]);sb=collections.defaultdict(lambda:[0,0,0.]);G=collections.Counter();late=collections.defaultdict(lambda:[0,0,0.])
fi=collections.defaultdict(collections.Counter)
first=collections.defaultdict(lambda:[0,0])
for cid,L in rows.items():
    s=d=None;ld=None;nth=0
    for rid,e,ty,tm,sj in L:
        dd=day(rid)
        if s is None: s=W[e-1];d=D0(e);ld=dd;continue
        if dd==ld: s=max(.001,short(s,e));d=nextD(d,e);continue
        t=dd-ld;r=R(t,s);nth+=1
        if rid>(datetime.datetime(2026,12,5).timestamp()*1000):
            b=bins[int(r*20)/20];b[0]+=1;b[1]+=e>1;b[2]+=r
            q=sb[sj];q[0]+=1;q[1]+=e>1;q[2]+=r;G[e]+=1
            sp='rápida<2s' if tm<2000 else '2-5' if tm<5000 else '5+'
            z=late[sp];z[0]+=1;z[1]+=e>1;z[2]+=r
            if nth==1: first[sj][0]+=1;first[sj][1]+=e>1
        s=nextS(s,d,r,e);d=nextD(d,e);ld=dd
for k in sorted(bins):b=bins[k];print(k,b[0],'real',round(b[1]/b[0],3),'pred',round(b[2]/b[0],3))
for X in(sb,late):
    for k,b in X.items():print(k,b[0],'real',round(b[1]/b[0],3),'pred',round(b[2]/b[0],3))
print(G);print({k:(v[0],round(v[1]/v[0],2)) for k,v in first.items()})
# s from data check
