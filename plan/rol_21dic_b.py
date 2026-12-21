# 21 dic 14:39 (aprobado por Ricardo): ED T8 11→9 bloques; fuera PQ T4 B4 (el tema se cierra en 3); express DG T5+T7 del dom 27 (simulacro) al lun 28.
import re,json
h=open('plan/plan_v104_live.html',encoding='utf8').read();dec=json.JSONDecoder();D={}
for k in ('2026-12-27','2026-12-28','2027-03-15','2027-03-16','2027-03-18'):
    i=h.index('{"k": "%s"'%k);o,e=dec.raw_decode(h[i:]);D[k]=[h[i:i+e],o]
T=lambda k:D[k][1]['tasks'];g=lambda k,i:next(t for t in T(k) if t['id']==i)
def bl(t,n): t['bn']=n;t['bl']=f'{n} bloque'+('s' if n>1 else '')
x=g('2026-12-27','2026-12-27-dg-v1');T('2026-12-27').remove(x)
g('2026-12-27','2026-12-27-psq-v0')['tx']='Estudio PQ: T4 · Trastornos de ansiedad (Top 03) B3 (fin)'
s=g('2026-12-27','2026-12-27-sm');assert 'Hoy 2 bloques; si sobra tiempo, 3 (se decide ese día).' in s['sub'];s['sub']=s['sub'].replace('Hoy 2 bloques; si sobra tiempo, 3 (se decide ese día).','Hoy solo 1 bloque.')
p=g('2026-12-28','2026-12-28-psq-v0');p['tx']='Estudio PQ: T11 · Trastornos mentales orgánicos (Top 04) B1 (fin)';p['sub']='Preguntas MIR en el Libro Gordo: T11 9.';bl(p,1)
x=dict(x,id='2026-12-28-dg-t5t7');L=T('2026-12-28');L.insert(L.index(p),x)
b='Libro Gordo ED + Estudio ED: T8 · Metabolismo y errores congénitos del metabolismo (Top 04) '
for k,v in (('2027-03-15','B2-B4'),('2027-03-16','B5-B7')):
    t=g(k,k+'-ed-v0');t['tx']=b+v;bl(t,3)
t=g('2027-03-18','2027-03-18-ed-v0');assert 'B10-B11 (fin)' in t['tx'];t['tx']=t['tx'].replace('B10-B11 (fin)','B8-B9 (fin)')
new=h
for raw,o in D.values(): assert new.count(raw)==1;new=new.replace(raw,json.dumps(o,ensure_ascii=False))
for a,c in (('<p>57 bloques en 20 días. Test POST el 1 abr','<p>55 bloques en 20 días. Test POST el 1 abr'),('<p>12 bloques: T4, T11, T9, T10','<p>11 bloques: T4, T11, T9, T10')): assert new.count(a)==1;new=new.replace(a,c)
open('plan/plan_v105_live.html','w',encoding='utf8').write(new)
ids=re.findall(r'"id": "([^"]+)"',new);assert len(ids)==len(set(ids))
tot=lambda s:sum(int(x) for x in re.findall(r'"bn": (\d+)',s));print('total',tot(h),'→',tot(new))
for k in D: print(k,sum(t.get('bn',0) for t in T(k)),[t['tx'] for t in T(k) if t.get('bn')])
n=lambda p:sum(int(t['bn']) for m in re.finditer(r'\{"k": "202',new) for t in dec.raw_decode(new[m.start():])[0]['tasks'] if t.get('bn') and re.search(p,t['tx']))
print('PQ',n('Estudio PQ'),'ED',n('Estudio ED'))
