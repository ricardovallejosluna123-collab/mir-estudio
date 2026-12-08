import re,json,collections
s=open('plan.html').read()
W=json.loads(re.search(r'var WEEKS = (\[.*?\]);\n',s,re.S).group(1))
ALL=[d for w in W for d in w['days']]
MW=json.load(open('manuales.json'))
LGT=json.load(open('/home/claude/mir-estudio/plan/lg_por_tema.json'))
NM2={'Digestivo y Cirugía General':'DG','Endocrinología':'ED','Estadística y Epidemiología':'ET','Ginecología y Obstetricia':'GC','Hematología':'HM','Infecciosas y Microbiología':'IF','Inmunología':'IM','Miscelánea y Ciencias Básicas':'MC','Neumología y Cirugía Torácica':'NM','Neurología y Neurocirugía':'NR','Oftalmología':'OF','Pediatría':'PD','Psiquiatría':'PQ','Reumatología':'RM','Traumatología y Cirugía Ortopédica':'TM','Urología':'UR'}
lg={(NM2[k],int(t)):v for k,d in LGT.items() if k in NM2 for t,v in d.items()}
TT={'dg':'DG','hm':'HM','if':'IF','ur':'UR','mc':'MC','im':'IM','ed':'ED','nr':'NR','of':'OF','tm':'TM','pd':'PD','rm':'RM','et':'ET','gc':'GC','neu':'NM','psq':'PQ'}
ABBR={v:v for v in TT.values()}; ABBR.update({'NM':'NM','PQ':'PQ'})
seen=collections.defaultdict(list)
for d in ALL:
    for t in d['tasks']:
        tx=t['tx']+' '+(t.get('sub') or '')
        A=TT.get(t['t'])
        cands=[]
        if A: cands.append((A,tx))
        # menciones con sigla explícita (Anki directo, deudas, repasos)
        for m in re.finditer(r'\b(DG|HM|IF|UR|MC|IM|ED|NR|OF|TM|PD|RM|ET|GC|NM|PQ|Gine|Neumo|Psiq|Psiquiatría)\b([^|]*?)(?=\b(?:DG|HM|IF|UR|MC|IM|ED|NR|OF|TM|PD|RM|ET|GC|NM|PQ|Gine|Neumo|Psiq)\b|$)',tx):
            a={'Gine':'GC','Neumo':'NM','Psiq':'PQ','Psiquiatría':'PQ'}.get(m.group(1),m.group(1)); cands.append((a,m.group(2)))
        for A,txt in cands:
            for n in re.findall(r'\bT(\d+)\b',txt):
                kind='bloque' if t.get('bn') else ('anki' if re.search(r'[Aa]nki|directo|tarjetas',tx) else 'otro')
                seen[(A,int(n))].append((d['k'],kind,t['tx'][:70]))
print('TEMAS CON PREGUNTAS MIR (Libro Gordo) QUE NO APARECEN EN NINGUNA PARTE DEL PLAN (9 nov → 30 may):')
falta=0
for A,L in MW.items():
    for r in L:
        q=lg.get((A,r['t']),0)
        if (A,r['t']) not in seen:
            print('  %s T%d %s — %d preguntas LG — %d palabras'%(A,r['t'],r['name'][:50],q,r['words'])); falta+=1
print('total',falta)
print('\nTEMAS QUE SOLO APARECEN COMO ANKI/OTRO (sin bloque):')
for A,L in MW.items():
    for r in L:
        v=seen.get((A,r['t']))
        if v and not any(k=='bloque' for _,k,_ in v):
            print('  %s T%d %-45s LG %2d | %s'%(A,r['t'],r['name'][:45],lg.get((A,r['t']),0),'; '.join('%s %s'%(a,c) for a,b,c in v[:2])))
