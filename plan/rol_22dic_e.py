# PROPUESTA v110 (22 dic, FALTA OK de Ricardo): del 23 dic al 9 ene, bloques por nº de preguntas (Top), sin cambiar cuántos hay cada día.
import json,re
h=open('plan/plan_v109_live.html',encoding='utf8').read();dec=json.JSONDecoder()
i0=i=h.index("var WEEKS = ")+12;W,e=dec.raw_decode(h[i:]);DAY={d['k']:d for w in W for d in w['days']}
R=[('2026-12-23',[('CD','T10 · Aorta: repaso',1,20),('CD','T6 · Taquicardias: repaso',2,15),('PQ','T4 · Trastornos de ansiedad B1',1,13)]),
('2026-12-25',[('PQ','T4 · Trastornos de ansiedad B2-B3 (fin)',2,13)]),
('2026-12-26',[('PQ','T11 · Trastornos mentales orgánicos',1,9),('PQ','T9 · Conducta alimentaria',1,7)]),
('2026-12-27',[('CD','express T14+T17 · Venas y tumores cardiacos',1,6)]),
('2026-12-28',[('PQ','T10 · Sustancias y adicciones B1-B4 (fin)',4,7)]),
('2026-12-29',[('DG','T50 · Patología anal B1-B2 (fin)',2,6),('DG','T19 · Úlcera péptica B1-B2 (fin)',2,5)]),
('2026-12-31',[('DG','T14 · Hepatopatías metabólicas B1-B2 (fin)',2,5)]),
('2027-01-02',[('DG','T33 · Pancreatitis crónica',1,5),('DG','express T41+T42 · Apendicitis y divertículos',1,8),('DG','express T24+T22+T23 · Tumores de estómago y gastritis',1,7),('DG','express T44+T45 · Vólvulos y vascular',1,7)]),
('2027-01-03',[('PQ','express T13+T12+T14 · Personalidad, sueño e infancia',1,8),('DG','express T37 · Disfagia',1,4),('DG','express T39 · Otras del esófago',1,4)]),
('2027-01-04',[('DG','express T25+T29 · Intestino',1,6),('DG','express T27+T26 · Diarrea y malabsorción',1,5),('DG','T32 · Pancreatitis aguda (2 partes)',2,3)]),
('2027-01-05',[('DG','express T10+T13+T6 · Hígado',1,5),('DG','express T2+T1 · Técnicas y anatomía hepática',1,4),('DG','express T46 · Trasplante hepático',1,3),('DG','express T9 · Hígado graso',1,3)]),
('2027-01-06',[('DG','express T18+T17 · Hemorragia digestiva',1,4),('DG','express T38+T35 · Cáncer de esófago',1,2),('DG','express T4 · Hepatitis aguda',1,2),('PQ','express T1+T5 · Introducción y somatomorfos',1,2)]),
('2027-01-09',[('DG','express T5+T7 · Hepatitis crónica',1,2),('DG','express T40+T51 · Lo mínimo',1,1)])]
Q={}
for q in json.load(open('predictor/preguntas.json')): Q[q['asig'][:4],q['tema']]=Q.get((q['asig'][:4],q['tema']),0)+1
A={'CD':'Card','PQ':'Psiq','DG':'Dige'};old=new=0;OT=[];NT=[]
def tem(s,a): return [(a,int(x)) for x in re.findall(r'\bT(\d+)',s)]
for k,L in R:
    o=[t for t in DAY[k]['tasks'] if t.get('bn')];a=sum(t['bn'] for t in o);b=sum(x[2] for x in L);assert a==b,(k,a,b);old+=a;new+=b
    for t in o:
        s=re.sub(r'\([^)]*Top[^)]*\)','',t['tx']);OT+=tem(s,'CD' if t['t']=='car' else 'PQ' if t['t']=='psq' else 'DG')
    for x in L:
        n=sum(Q.get((A[x[0]],t),0) for _,t in tem(x[1],x[0]));assert n==x[3],(x,n);NT+=tem(x[1],x[0])
print(old,new,'faltan',set(OT)-set(NT),'sobran',set(NT)-set(OT))
for k,L in R: print(k,' · '.join(f'{a} {t} [{n}b,{p}p]' for a,t,n,p in L))
json.dump(R,open('plan/propuesta_v110.json','w'),ensure_ascii=False)
