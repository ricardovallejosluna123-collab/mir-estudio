import s5
from s5 import *
import s5 as S
de={k:2 for k in ('2026-12-22','2026-12-23','2026-12-25','2026-12-26','2026-12-27','2026-12-28','2026-12-29','2026-12-31','2027-01-02','2027-01-03','2027-01-04','2027-01-05','2027-01-06')}
N=S.NEW
def T(name,new,deuda,f,cpb=7,dr=.80):
    S.NEW=new;S.deu.clear();S.deu.update(deuda);go(name,f,dr,cpb)
print('nuevas hoy',N)
T('1 aprobado ayer (20/40/50), sin tocar nada',N,{},stp(20,40,50))
T('2 con deuda, sin reserva',N,de,stp(20,40,50))
T('3 AHORA: deuda + reserva 266',N-266,de,stp(20,40,50))
T('4 igual pero 20 fijas siempre',N-266,de,stp(20,20,20))
T('5 igual 20/30/40',N-266,de,stp(20,30,40))
