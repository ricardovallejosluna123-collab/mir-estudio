import sim
from sim import run
sh=(1,4,7,10,14,28,43)
run('E400 20',20,.80,400,show=sh,done_today=150)
run('R recomendada: 400 (todo incl), 10 nuevas mientras atraso>150, luego 25',0,.80,390,show=(1,2,3,4,5,6,7,8,9,10,11,14,21,28,35,43),done_today=150,newf=lambda k,b:10 if b>540 else 25)
run('R2 0 nuevas hasta el 2 ene aprox, luego 30',0,.80,400,show=sh,done_today=150,newf=lambda k,b:0 if k<10 else 30)
run('85 tope400 20 nuevas',20,.85,400,show=sh,done_today=150)
run('80 sin tope 20',20,.80,9999,show=sh,done_today=150)
low=lambda b: .80 if b[4][:2] in('03','06','13','08','01','ne') else .75
run('DR .80 y .75 DM/OR/PQ',20,.80,400,show=sh,done_today=150,drf=low)
