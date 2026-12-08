exec(open('d_anki.py').read().split("A=scen(")[0])
def limit3(d):
    if d==D0(2026,12,25): return 0
    if d==D0(2027,1,1): return 55
    if D0(2026,12,20)<=d<=D0(2027,1,6): return 90
    if d==D0(2027,3,12): return 0
    if d<D0(2026,12,20): return 60
    return 65
globals()['limit']=limit3
SB=dict(top=15,normal=12,express=10,clase=6,repaso=4)
st=scen(SB,'NUEVO: 60 (8-19 dic), 90 vacaciones (25 dic 0, 1 ene 55), 65 desde el 7 ene')
scen(dict(top=18,normal=14,express=10,clase=8,repaso=5),'mismo, si las tarjetas suben a media 15/bloque')
scen(dict(top=12,normal=12,express=12,clase=12,repaso=12),'mismo, con 12 exactas')
