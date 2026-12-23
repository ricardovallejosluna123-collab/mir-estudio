"""Alternativas al plan B: pasar a reserva solo los temas poco preguntados de Derma y Otorrino."""
import run
from run import *
# DM T3 25, T4 23 + OR T2 7, T3 7, T5 6 = 68 ; todo = 226
def alt(n,q,ab,r):
    o=run.NEW;b=dict(BN);run.NEW=o-q
    for k in BN:
        if k>='2026-12-24':BN[k]=b[k]*ab/7
    go(n,st(30,50,60),lambda d:r,seeds=5);run.NEW=o;BN.update(b)
for r in (750,850,900):
    alt(f'{r}: solo 5 por bloque',0,5,r);alt(f'{r}: bajos(68)+5',68,5,r);alt(f'{r}: todo(226)+5',226,5,r)
