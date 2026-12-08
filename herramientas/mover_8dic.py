import re,json,sys
sys.argv=['x','live_v79.html','/dev/null']
exec(open('reflow.py').read().split("# Colchones que se usan")[0])
K=lambda i:byk['2026-12-%02d'%i]
d7,d8,d9,d10,d11,d12,d13=[K(i) for i in range(7,14)]
def take(d,id_):
    t=next(t for t in d['tasks'] if t['id']==id_); d['tasks'].remove(t); return t
def put(d,t,note,pos=None):
    t=dict(t); t['id']=d['k']+'-'+t['id'].split('-')[-1]; t['sub']=(note+' '+t.get('sub','')).strip()
    i=pos if pos is not None else next((n for n,x in enumerate(d['tasks']) if x['id'].endswith(('cierre1','-mini','deuda0'))),len(d['tasks']))
    d['tasks'].insert(i,t)
g=next(t for t in d7['tasks'] if t['id']=='2026-12-07-gcex')
g['tx']="Libro Gordo GC + Estudio GC: express T8+T9"; g['bn']=1; g['bl']="1 bloque express"
g['sub']="Hecho (respondido el 8 dic de madrugada). Los express T3+T6 y T26+T27 se movieron: T3+T6 al mar 8 y T26+T27 al sáb 12."
N="Movido el 8 dic: Ricardo hace 3 bloques el martes 8 y el viernes 11 viaja."
t1416=take(d8,'2026-12-08-t14t16'); t17=take(d8,'2026-12-08-t17'); e31=take(d8,'2026-12-08-esq31'); esp=take(d9,'2026-12-09-espiro')
put(d8,{"id":"gc36","t":"gc","time":"Tarde","tx":"Libro Gordo GC + Estudio GC: express T3+T6 (CIR y hemorragias del 3.er trimestre)","sub":"Pasa del lunes 7.","bn":1,"bl":"1 bloque express","opt":0},N,pos=0)
# jueves 10 = 5 (pedido por Ricardo): repaso espirometría + express T14+T16 + 3 de DG
put(d10,esp,N+" El miércoles queda en 4 (asma)."); put(d10,t1416,N)
put(d11,t17,N); put(d12,{"id":"gc2627","t":"gc","time":"Tarde","tx":"Libro Gordo GC + Estudio GC: express T26+T27 (prolapso y patología vulvar/vaginal)","sub":"Pasa del lunes 7.","bn":1,"bl":"1 bloque express","opt":0},N)
put(d13,e31,N)
def cap(d):
    if d['k']=='2026-12-10': return 5
    if 'Pausa' in (d.get('badge') or '') or d['k']=='2027-01-09': return 0
    return cap_std(d)
n=reflow({'dg'},'2026-12-10','2027-01-08',cap)
for k in ('2027-01-06','2027-01-07'):
    d=byk[k]; b=bn_day(d)
    if b>0:
        d['tasks']=[t for t in d['tasks'] if not t['tx'].startswith('Colchón')]; d['badge']=(d.get('badge') or '').replace(' · Colchón','').replace('Colchón','')
print('DG',n)
open('live_v80.html','w').write(s[:m.start(1)]+json.dumps(W,ensure_ascii=False)+s[m.end(1):])
