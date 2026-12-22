import sqlite3,collections,json,datetime,struct,math,random
c=sqlite3.connect('collection.anki2'); c.create_collation('unicase',lambda a,b:(a.lower()>b.lower())-(a.lower()<b.lower()))
h=c.execute('select config from deck_config where id=1').fetchone()[0]
i=h.index(b'\x32\x54'); W=struct.unpack('<21f',h[i+2:i+86])
DEC=-W[20];FAC=0.9**(1/DEC)-1
def R(t,s): return (1+FAC*t/s)**DEC
def ivl(s,dr): return max(1,round(s/FAC*(dr**(1/DEC)-1)))
def clampd(d): return min(10,max(1,d))
def D0(g): return clampd(W[4]-math.exp(W[5]*(g-1))+1)
def nextD(d,g):
    d2=d+(-W[6]*(g-3))*(10-d)/9
    d4=W[4]-math.exp(W[5]*3)+1
    return clampd(W[7]*d4+(1-W[7])*d2)
def nextS(s,d,r,g):
    if g==1: return min(W[11]*d**-W[12]*((s+1)**W[13]-1)*math.exp(W[14]*(1-r)), s/math.exp(W[17]*W[18]))
    return s*(1+math.exp(W[8])*(11-d)*s**-W[9]*(math.exp(W[10]*(1-r))-1)*(W[15] if g==2 else 1)*(W[16] if g==4 else 1))
def short(s,g):
    x=math.exp(W[17]*(g-3+W[18]))*s**-W[19]
    if g>=3:x=max(1,x)
    return s*x
decks={r[0]:r[1].replace('\x1f','::') for r in c.execute('select id,name from decks')}
def subj(d):
    n=decks.get(d,'?').split('::'); return n[1] if n[0]=='MIR' and len(n)>1 else None
