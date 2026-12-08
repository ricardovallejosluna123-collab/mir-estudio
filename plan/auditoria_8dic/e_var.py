exec(open('d_anki.py').read().split("A=scen(")[0])
import builtins
def mk(base,vac=90):
    def limit2(d):
        if d==D0(2026,12,25): return 0
        if d==D0(2027,1,1): return 55
        if D0(2026,12,20)<=d<=D0(2027,1,6): return vac
        if d==D0(2027,3,12): return 0
        return base
    return limit2
SB=dict(top=15,normal=12,express=10,clase=6,repaso=4)
for base in (55,60,65,70):
    globals()['limit']=mk(base); scen(SB,'B con %d nuevas/día'%base)
globals()['limit']=mk(60,110); scen(SB,'B con 60/día y 110 en vacaciones')
