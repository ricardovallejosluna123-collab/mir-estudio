# v110 (aprobado por Ricardo 22 dic 13:16): 23 dic-9 ene por Top + deuda de 26 bloques por Top (2/día, no en pausas) + NR abril.
import json,re,runpy
exec(open('plan/rol_22dic_e.py',encoding='utf8').read().split("Q={}")[0])
SUB={}
for k,_ in R:
    for t in DAY[k]['tasks']:
        if t.get('bn'):
            for n in re.findall(r'\bT(\d+)',re.sub(r'\([^)]*Top[^)]*\)','',t['tx'])): SUB[('CD' if t['t']=='car' else 'PQ' if t['t']=='psq' else 'DG',n)]=t['sub']
TOP={('CD','10'):'Top 03',('CD','6'):'Top 04',('PQ','4'):'Top 03',('PQ','11'):'Top 04',('PQ','9'):'Top 05',('PQ','10'):'Top 06',('DG','50'):'Top 14',('DG','19'):'Top 12'}
for k,L in R:
    T=DAY[k]['tasks'];p=min(i for i,t in enumerate(T) if t.get('bn'));T[:]=[t for t in T if not t.get('bn')]
    N=[]
    for j,(a,tx,n,q) in enumerate(L):
        f=re.search(r'T(\d+)',tx).group(1);top=TOP.get((a,f))
        name={'CD':'Cardiología ','PQ':'Estudio PQ: ','DG':'Libro Gordo DG + Estudio DG: '}[a]+tx+(f' ({top})' if top else '')
        s=f'{q} preguntas MIR en el Libro Gordo. Orden por Top (22 dic).'
        if a=='CD' and 'repaso' in tx: s+=' Repaso híbrido: recuerdo de ≈15 min, preguntas y re-explicar solo lo fallado.'+(' Con ECG para interpretar.' if f=='6' else '')
        if (a,f)==('DG','19'): s+=' Incluye el esquema de H. pylori (diagnóstico y tratamiento erradicador).'
        N.append({"id":f'{k}-top{j+1}',"t":{'CD':'car','PQ':'psq','DG':'dg'}[a],"time":"16:00" if j==0 else "Tarde","tx":name,"sub":s,"bn":n,"bl":f'{n} bloque'+('s' if n>1 else ''),"opt":0})
    T[p:p]=N
# deuda
for d in DAY.values():
    if d['k'] in('2026-12-20','2026-12-21','2026-12-22','2026-12-23'): d['tasks']=[t for t in d['tasks'] if not t['id'].endswith('-deudaB')]
DE=[('2026-12-22','GC T19 · Amenorreas B1-B2 (10 preguntas)'),('2026-12-23','NM T6 · Tromboembolismo B1-B2 (9)'),('2026-12-25','GC T10 · Hipertensión del embarazo B1-B2 (6)'),('2026-12-26','GC T5 · 1.er trimestre B1-B2 (6)'),('2026-12-27','GC T5 · 1.er trimestre B3 (6) + T30 · Ovario B1 (5)'),('2026-12-28','GC T30 · Ovario B2 (5) + T2 · Diagnóstico prenatal B1 (5)'),('2026-12-29','GC T2 · Diagnóstico prenatal B2 (5) + T12 · Parto pretérmino B1 (5)'),('2026-12-31','GC T12 · Parto pretérmino B2-B3 (5)'),('2027-01-02','GC T32 · Climaterio B1-B2 (5)'),('2027-01-03','GC express T22+T24 (6) + T28 · Cérvix B1 (4)'),('2027-01-04','GC T28 · Cérvix B2-B3 (4)'),('2027-01-05','GC T20 · Ovario poliquístico (4) + T23 · Endometriosis (4)'),('2027-01-06','GC express T25 (3) + express T11+T13 (4) · fin de la deuda')]
assert len(DE)==13
for i,(k,x) in enumerate(DE):
    assert not DAY[k]['pausa'];DAY[k]['tasks'].insert(0,{"id":k+'-deudaT',"t":"rep","time":"Lo hace Claude","tx":f'Tarjetas que te debo {i+1}/13: {x}',"sub":"No cuenta como bloque. 2 bloques al día en orden de Top: 7 tarjetas activas por bloque y el resto en reserva. Solo se marca cuando se comprueba que están en tu Anki.","opt":0})
# Neurología: Top 13 después de los Top 09-12
a=DAY['2027-04-12'];b=DAY['2027-04-16'];print([ (t['tx'],t['bn']) for t in a['tasks']+b['tasks']+DAY['2027-04-17']['tasks'] if t.get('bn')])
ta=next(t for t in a['tasks'] if t['id'].endswith('nr-v0'));tb=next(t for t in b['tasks'] if t['id'].endswith('nr-v0'))
x=' + T14 · Miopatías (Top 13) B1 (fin)';assert ta['tx'].endswith(x)
m=re.search(r'express T6 · Enfermedades de la placa motora(?: \(Top \d+\))? · ',tb['tx']);assert m,tb['tx']
ta['tx']=ta['tx'][:-len(x)]+' + '+m.group(0).rstrip(' ·');tb['tx']=tb['tx'].replace(m.group(0),'')+x
h=h[:i0]+json.dumps(W,ensure_ascii=False)+h[i0+e:] if 'i0' in globals() else None
a0='Faltan tarjetas que te debe Claude de varios temas.';assert h.count(a0)==1
h=h.replace(a0,'Claude te debe tarjetas de 24 bloques: 2 al día, por Top, hasta el 6 ene.')
ids=[t['id'] for w in W for d in w['days'] for t in d['tasks']];assert len(ids)==len(set(ids))
open('plan/plan_v110_live.html','w',encoding='utf8').write(h);print('bloques',sum(int(x) for x in re.findall(r'"bn": (\d+)',h)))
print(ta['tx']);print(tb['tx'])
for k in ('2026-12-22','2026-12-23','2026-12-28'): print(k,[t['tx'] for t in DAY[k]['tasks']])
