import json,random,datetime as dt,collections,sys
random.seed(1)
intro={dt.date.fromisoformat(k):v for k,v in json.load(open('intro.json')).items()}
D0=dt.date(2026,10,5); T0=dt.date(2026,12,8); END=dt.date(2027,6,30)
def run(G, plan, cap_rev=None, verbose=False):
    # plan: function(day)-> new to introduce (for future days); history from intro
    due=collections.defaultdict(list)  # day -> list of intervals
    out={}
    d=D0; backlog_info={}
    while d<=END:
        n = intro.get(d,0) if d<T0 else plan(d)
        todays=due.pop(d,[])
        revs=len(todays); fails=0
        for I in todays:
            p=0.72 if I<21 else 0.86
            if random.random()<p: J=max(I+1,round(I*G*(1 if I<21 else 0.9)))
            else: J=max(1,round(I*0.2)); fails+=1
            due[d+dt.timedelta(days=J)].append(J)
        for _ in range(n): due[d+dt.timedelta(days=1)].append(1)
        out[d]=(n,revs,fails, revs+1.8*n+fails)
        d+=dt.timedelta(days=1)
    return out
if __name__=='__main__':
    for G in (2.2,2.5,2.8,3.2):
        o=run(G,lambda d:35)
        obs=[o[dt.date(2026,12,i)] for i in (3,4,5,6,7)]
        print(G,[ (x[1],x[2]) for x in obs], 'fallos obs ~110-150, rep obs 450 (tope)')
