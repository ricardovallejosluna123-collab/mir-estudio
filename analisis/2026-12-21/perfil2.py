import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): exec(open('/home/claude/mir-estudio/analisis/2026-12-21/perfil.py').read())
def tab(f,rows=rows):
    g=collections.defaultdict(list);[g[f(r)].append(r[1]) for r in rows];return {k:(len(v),round(100*np.mean(v))) for k,v in sorted(g.items())}
print('posición en el día',tab(lambda r:int(r[3]['pos']*300)//150*150))
# efecto fijo de tarjeta: misma tarjeta, antes/después de las 300 primeras del día
g=collections.defaultdict(lambda:([],[]))
for r in rows: g[r[0]][int(r[3]['pos']>1)].append(r[1])
d=[(np.mean(b)-np.mean(a),min(len(a),len(b))) for a,b in g.values() if a and b];w=np.array([x[1] for x in d]);x=np.array([x[0] for x in d]);m=(w*x).sum()/w.sum()
rng=np.random.default_rng(1);bs=[(lambda i:(w[i]*x[i]).sum()/w[i].sum())(rng.integers(0,len(x),len(x))) for _ in range(500)];print('misma tarjeta, tras las 300 primeras: %.1f puntos'%(100*m),'IC',np.percentile(bs,[2.5,97.5])*100,'tarjetas',len(x))
g=collections.defaultdict(lambda:([],[]))
for r in rows: g[r[0]][int(r[3]['noche'])].append(r[1])
d=[(np.mean(b)-np.mean(a),min(len(a),len(b))) for a,b in g.values() if a and b];w=np.array([x[1] for x in d]);x=np.array([x[0] for x in d]);print('misma tarjeta, noche-resto %.1f'%(100*(w*x).sum()/w.sum()))
print('asignatura',{k:(v,F2) for k,v,F2 in []},tab(lambda r:r[4]))
u=[dia[k] for k in sorted(dia)[-14:]];print('tarjetas/día últimos 14',u)
# ¿descansar recupera? posición dentro de la sesión (una pausa > 60 min empieza sesión nueva)
ses=0;ult=None;pd=0;dd=None;S=[];vis=collections.defaultdict(int)
for i,cid,e,li,t,ty in c.execute('select id,cid,ease,lastIvl,time,type from revlog where ease>0 order by id'):
    d=int((i/1000+L-6*3600)//86400)
    if d!=dd: dd=d;pd=0
    if ult is None or i-ult>3600e3: ses=0
    ses+=1;pd+=1;ult=i
    if cid in C and ty==1 and li>=1: S.append((cid,e>1,ses,pd))
print('en la sesión',{k:(len(v),round(100*np.mean(v))) for k,v in sorted({b:[x[1] for x in S if min(x[2]//100*100,600)==b] for b in range(0,601,100)}.items())})
for a,b in ((0,300),(300,600),(600,1500)):
    x=[r for r in S if a<=r[3]<b];print('en el día',a,b,'· recién empezada la sesión (<100):',len([r for r in x if r[2]<100]),round(100*np.mean([r[1] for r in x if r[2]<100])),'· sesión larga (>=200):',len([r for r in x if r[2]>=200]),round(100*np.mean([r[1] for r in x if r[2]>=200] or [0])))
