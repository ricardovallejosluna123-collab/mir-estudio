import run,random
from run import *
def alt(nombre,quita,ab,r):
    o=run.NEW;run.NEW=o-quita;b=dict(BN);
    # ab activas por bloque desde el 24 dic
    for k in BN:
        if k>='2026-12-24':BN[k]=b[k]*ab/7
    go(nombre,st(30,50,60),lambda d:r,seeds=5);run.NEW=o;BN.update(b)
for r in (750,850):
    alt('%d: tal cual'%r,0,7,r);alt('%d: Derma+OR a reserva'%r,226,7,r);alt('%d: 5 por bloque'%r,0,5,r);alt('%d: las dos'%r,226,5,r)
