import sys;sys.path.insert(0,'/home/claude/mir-estudio/analisis/2027-01-01')
from plan_febrero import *
import plan_febrero
def nv(a,b):
    def g(D):
        if D==dt.date(2027,1,2):return 0
        return a if D<dt.date(2027,1,7) else b
    return g
def T(h,extra=1):
    def g(D):
        bl=BN.get(D.isoformat(),0);x=h+(0 if bl>=3 else .5 if bl else 1.5)*extra
        return x*3600/13
    return g
for h in(2.25,2.75,3,3.25,3.5,3.75,4):
    for c in(.93,1.0):
        info(f'{h} h/día, CAL {c}, malos 1/8, 50->60',nv(50,60),tope=T(h),malos=.125,CAL=c,fin=100)
for h in(3.25,3.5,3.75):info(f'{h} h, malos 1/14',nv(50,60),tope=T(h),malos=1/14,fin=100)
for h in(3.5,3.75):info(f'{h} h, sin dias malos',nv(50,60),tope=T(h),malos=0,fin=100)
