exec(open('/home/claude/mir-estudio/analisis/2027-01-01/capacidad.py').read().split("for h in(2.25")[0])
for c in(.965,1.0):
    F,P,B,U,av=sim(nv(50,60),tope=T(3.75),malos=.125,CAL=c,fin=75,seeds=60)
    G=sorted(x if x!='NO' else '9' for x in F);print(c,G[12],G[30],G[48],sum(x<='2027-02-28' for x in G)/60)
    print([(d,[sorted(x[0] for x in B[d])[i] for i in(12,30,48)]) for d in('2027-01-10','2027-01-17','2027-01-24','2027-01-31','2027-02-07','2027-02-14','2027-02-21','2027-02-28')])
    for a,b in(('2027-01-03','2027-01-09'),('2027-01-10','2027-01-31'),('2027-02-01','2027-02-28')):print(a,round(av(U,a,b)),round(av(P,a,b)),round(av(P,a,b)*13/3600,2),'h')
    hi=[];
for s in(13,15):
  for h in(3.5,3.75,4):
    F,*_=sim(nv(50,60),tope=lambda D,h=h,s=s:T(h)(D)*13/s,malos=.125,CAL=1.0,fin=75,seeds=40);print('seg',s,h,sum(x<='2027-02-28' for x in F)/40)
