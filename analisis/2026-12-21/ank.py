import sqlite3,datetime as dt,collections,re
c=sqlite3.connect('/tmp/w/col.db');c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
L=dt.timedelta(hours=-5);day=lambda ms:(dt.datetime.utcfromtimestamp(ms/1000)+L-dt.timedelta(hours=6)).date()
R=c.execute('select id,cid,ease,ivl,lastIvl,time,type from revlog order by id').fetchall();print('rev',len(R),day(R[0][0]),day(R[-1][0]))
D=collections.defaultdict(list)
for r in R:
    if r[2]>0: D[day(r[0])].append(r)
print('día n min seg/tarj %<2s ret(maduras+jov)')
for d in sorted(D)[-24:]:
    x=D[d];rv=[r for r in x if r[6]==1];t=sum(r[5] for r in x)/6e4
    print(d,len(x),round(t),round(t*60/len(x),1),f'{sum(r[5]<2000 for r in x)/len(x):.0%}',f'{sum(r[2]>1 for r in rv)/max(1,len(rv)):.0%}',len(rv))
dk=dict(c.execute('select id,name from decks'));cd={i:(d,q,du,iv,rp,lp,ty,od) for i,d,q,du,iv,rp,lp,ty,od in c.execute('select id,did,queue,due,ivl,reps,lapses,type,odid from cards')}
nm=lambda i:dk[cd[i][7] or cd[i][0]].replace('\x1f','::')
S=collections.Counter(v[1] for v in cd.values());print('colas',S,'total',len(cd))
A=collections.defaultdict(lambda:[0,0,0,0]);tm=collections.Counter()
ini=int(dt.datetime(2026,12,1,11).timestamp()*1000)
for r in R:
    if r[0]>ini and r[1] in cd and r[2]>0:
        n=nm(r[1]);p=n.split('::');k=p[1] if len(p)>1 else p[0];tm[k]+=r[5]/6e4
        if r[6]==1: A[k][0]+=1;A[k][1]+=r[2]>1
for k,v in sorted(A.items(),key=lambda x:-x[1][0]): print(f'{k[:26]:27s} repasos {v[0]:5d} ret {v[1]/v[0]:.0%} min {tm[k]:.0f}')
# velocidad vs retencion: ¿la tarjeta contestada en <2s falla mas la siguiente vez?
P=collections.defaultdict(list)
for r in R:
    if r[2]>0:P[r[1]].append(r)
H={'<2s':[0,0],'2-5s':[0,0],'5-12s':[0,0],'>12s':[0,0]}
for v in P.values():
    for a,b in zip(v,v[1:]):
        if a[2]>1 and b[6]==1 and a[6]==1 and (b[0]-a[0])>864e5:
            s=a[5]/1000;k='<2s' if s<2 else '2-5s' if s<5 else '5-12s' if s<12 else '>12s';H[k][0]+=1;H[k][1]+=b[2]>1
print({k:(v[0],f'{v[1]/max(1,v[0]):.0%}') for k,v in H.items()})
le=sorted(((v[5],i) for i,v in cd.items() if v[5]>=6),reverse=True);print('sanguijuelas >=6 lapsos',len(le),'tiempo total min',round(sum(r[5] for l,i in le for r in P[i])/6e4),'de',round(sum(r[5] for r in R)/6e4))
# por hora
hh=collections.defaultdict(lambda:[0,0])
for r in R:
    if r[6]==1 and r[0]>ini:
        h=(dt.datetime.utcfromtimestamp(r[0]/1000)+L).hour;hh[h//3*3][0]+=1;hh[h//3*3][1]+=r[2]>1
print({h:(v[0],f'{v[1]/v[0]:.0%}') for h,v in sorted(hh.items())})
# posicion en la sesion del dia
pp=collections.defaultdict(lambda:[0,0])
for d,x in D.items():
    if d<dt.date(2026,12,1): continue
    for i,r in enumerate(x):
        if r[6]==1: k=min(i//150*150,900);pp[k][0]+=1;pp[k][1]+=r[2]>1
print('nº de tarjeta en el día',{k:(v[0],f'{v[1]/v[0]:.0%}') for k,v in sorted(pp.items())})
print('=====MIR')
mir={i for i in cd if nm(i).startswith('MIR')};act=[i for i in mir if cd[i][1]!=-1]
print('MIR tarjetas',len(mir),'nuevas',sum(cd[i][1]==0 for i in mir),'susp',sum(cd[i][1]==-1 for i in mir))
rm=[r for r in R if r[1] in mir];tt=sum(r[5] for r in rm)/6e4
print('min MIR',round(tt),'h',round(tt/60),'repasos',len(rm))
le=[i for i in act if cd[i][5]>=4];print('MIR >=4 fallos',len(le),'min',round(sum(r[5] for i in le for r in P[i])/6e4),'; >=6',sum(cd[i][5]>=6 for i in act))
lec=collections.Counter(nm(i).split('::')[1] for i in le);print(lec)
nid=dict(c.execute('select id,nid from cards'));fl=dict(c.execute('select id,flds from notes'))
# longitud y retencion/tiempo en MIR
B=collections.defaultdict(lambda:[0,0,0,0])
for i in act:
    t=fl[nid[i]].split('\x1f');b=len(re.sub('<[^>]+>',' ',' '.join(t[1:])));k='<400' if b<400 else '400-900' if b<900 else '900-1500' if b<1500 else '>1500'
    v=[r for r in P[i] if r[6]==1]
    B[k][0]+=len(v);B[k][1]+=sum(r[2]>1 for r in v);B[k][2]+=sum(r[5] for r in v)/1000;B[k][3]+=1
for k,v in B.items(): print('largo respuesta',k,'tarjetas',v[3],'repasos',v[0],f'ret {v[1]/max(1,v[0]):.0%} seg {v[2]/max(1,v[0]):.1f}')
cr=c.execute('select crt from col').fetchone()[0];hoy=(dt.datetime(2026,12,21,18).timestamp()-cr)//86400
F=collections.Counter(max(0,int(cd[i][2]-hoy)) for i in mir if cd[i][1]==2);print('vencen MIR prox dias',[F[k] for k in range(10)])
print('todas (no MIR) activas en revision',sum(cd[i][1]==2 for i in cd if i not in mir))
import json;json.dump([[i,nid[i],nm(i),cd[i][5],cd[i][4]] for i in sorted(le,key=lambda i:-cd[i][5])],open('/tmp/w/leech.json','w'))
for i in sorted(le,key=lambda i:-cd[i][5])[:25]: print(cd[i][5],cd[i][4],nm(i)[8:60],'|',re.sub('<[^>]+>|&nbsp;',' ',fl[nid[i]].split('\x1f')[0])[:110])
print('=====VEL')
H=collections.defaultdict(lambda:[0,0])
for i in mir:
    v=P[i]
    for a,b in zip(v,v[1:]):
        if a[2]>1 and b[6]==1 and a[6]==1 and b[0]-a[0]>864e5 and 3<=a[3]<=40:
            s=a[5]/1000;k='a<2s' if s<2 else 'b2-6s' if s<6 else 'c6-15s' if s<15 else 'd>15s';H[k][0]+=1;H[k][1]+=b[2]>1
print({k:(v[0],f'{v[1]/v[0]:.0%}') for k,v in sorted(H.items())})
z=[sum(r[5] for r in D.get(dt.date(2026,12,7)+dt.timedelta(k),[]))/6e4 for k in range(14)];print('min/día 7-20 dic',round(sum(z)/14),'tarj/día',round(sum(len(D.get(dt.date(2026,12,7)+dt.timedelta(k),[])) for k in range(14))/14))
rr=[r for k in range(14) for r in D.get(dt.date(2026,12,7)+dt.timedelta(k),[])];print('<2s',f'{sum(r[5]<2000 for r in rr)/len(rr):.0%}','seg de lectura',round(sum(r[5] for r in rr if r[5]>=2000)/1000/max(1,sum(r[5]>=2000 for r in rr)),1))
lp=[i for i in act if P[i]];print('activas ya vistas',len(lp),'pegajosas',len(le),f'{len(le)/len(lp):.0%}', 'tiempo',f'{sum(r[5] for i in le for r in P[i])/6e4/tt:.0%}')
print('=====PREG')
lim=lambda t:re.sub(r'\s+',' ',re.sub('<[^>]+>|&nbsp;',' ',t)).strip()
def npre(t):
    f=lim(t.split('\x1f')[0]);z=' '.join(re.findall(r'¿[^?]*\?',f)) or f
    n=len(re.findall(r'(?i)\b(qué|cuál(?:es)?|cuánt[oa]s?|cómo|quién|dónde|cuándo|por qué)\b',z));caso=bool(re.search(r'(?i)A\) .*B\) ',f));return caso,n
G=collections.defaultdict(lambda:[0,0,0,0,0])
for i in act:
    v=[r for r in P[i] if r[6]==1]
    if not v: continue
    ca,n=npre(fl[nid[i]]);k='caso A-D' if ca else f'pide {min(max(n,1),4)}{"+" if n>=4 else ""} cosa(s)'
    g=G[k];g[0]+=1;g[1]+=len(v);g[2]+=sum(r[2]>1 for r in v);g[3]+=sum(r[5] for r in v)/1000;g[4]+=cd[i][5]>=4
for k,g in sorted(G.items()): print(f'{k:16s} tarjetas {g[0]:4d} repasos {g[1]:5d} ret {g[2]/g[1]:.0%} seg/repaso {g[3]/g[1]:.0f} pegajosas {g[4]/g[0]:.0%}')
im=[0,0,0,0]
for i in act:
    v=[r for r in P[i] if r[6]==1];f='<img' in fl[nid[i]].split('\x1f')[0]
    im[f*2]+=len(v);im[f*2+1]+=sum(r[2]>1 for r in v)
print('imagen en la pregunta: ret',im[3]/max(1,im[2]),im[2],'sin',im[1]/im[0])
L=json.load(open('/tmp/w/leech.json'))
out=[]
for cid,n,dn,lp,rp in L[:40]:
    a=[lim(x) for x in fl[n].split('\x1f')];out.append(dict(cid=cid,nid=n,mazo=dn,fallos=lp,preg=a[0],resp=(a[1] if len(a)>1 else '')[:900]))
json.dump(out,open('/tmp/w/top40.json','w'),ensure_ascii=False)
for k,o in enumerate(out[:30]): print(k,o['fallos'],o['mazo'][8:40],'\n P:',o['preg'][:330],'\n R:',o['resp'][:330])
