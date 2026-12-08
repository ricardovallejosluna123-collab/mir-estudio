import re,json
h=open('live_v81.html').read()
m=re.search(r'var WEEKS = (\[.*?\]);\n',h,re.S)
W=json.loads(m.group(1))
T={t['id']:t for w in W for d in w['days'] for t in d['tasks']}
s="Revisión del 8 dic: T10 completo (sin comprimir), a petición tuya. Top 06 (7 preguntas, págs. 59-70)."
t=T['2027-01-02-psq-v0']; t.update(tx="Estudio PQ: T10 · Trastornos por sustancias y adicciones (Top 06) B1-B3", sub=s, bn=3, bl="3 bloques")
t=T['2027-01-03-psq-v1']; t.update(tx="Estudio PQ: T10 · Trastornos por sustancias y adicciones (Top 06) B4 (fin)", sub=s, bn=1, bl="1 bloque")
t=T['2027-01-04-psq-v0']; t.update(tx="Estudio PQ: express T13+T12+T14 · personalidad, sueño e infancia", sub="Revisión del 8 dic: comprimido a 1 bloque, a petición tuya. Top 07, 08 y 09 (2-3 preguntas cada uno). Express = solo lo preguntable: lo que sale en el Libro Gordo y las líneas (MIR) del manual.", bn=1, bl="1 bloque")
h=h[:m.start(1)]+json.dumps(W,ensure_ascii=False)+h[m.end(1):]
open('live_v82.html','w').write(h)
