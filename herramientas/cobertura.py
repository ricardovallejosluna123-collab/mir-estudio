"""¿Están en el bloque (o su LEEME/tarjetas) todas las preguntas del Libro Gordo de su tema? Uso: python3 herramientas/cobertura.py bloques/2026-12-2*"""
import json,re,glob,sys,os,collections
q=json.load(open(os.path.join(os.path.dirname(__file__),'..','predictor','preguntas.json')))
AS={'CD':'Cardiología y Cirugía Cardiovascular','DG':'Digestivo y Cirugía General','PQ':'Psiquiatría'}
por=collections.defaultdict(list)
for x in q: por[(x['asig'],x['tema'])].append(x)
def citas(t):
    s=set()
    for a,n in re.findall(r'\b(20[12]\d)\s*#\s*(\d+)',t): s.add((int(a),int(n)))
    for a,n in re.findall(r'MIR\s+(\d\d)\s*,\s*(\d+)',t): s.add((2000+int(a),int(n)))
    for a,ns in re.findall(r'\b(20[12]\d)\s*#(\d+(?:\s*(?:,|y)\s*#?\d+)+)',t):
        for n in re.findall(r'\d+',ns): s.add((int(a),int(n)))
    return s
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d+'/*.md')):
        if f.endswith('_LEEME.md'): continue
        b=os.path.basename(f)[:-3];m=re.match(r'([A-Z]{2})_T(\d+)(?:T(\d+))?',b)
        if not m or m[1] not in AS: continue
        temas=[int(m[2])]+([int(m[3])] if m[3] else [])
        t=open(f).read()+''.join(open(g).read() for g in glob.glob(os.path.join(os.path.dirname(f),b+'_LEEME.md'))+glob.glob(os.path.join(os.path.dirname(f),'*.py')) if os.path.exists(g))
        c=citas(t)
        for te in temas:
            L=[x for x in por[(AS[m[1]],te)] if x['ano']>=2017]
            falt=[x for x in L if (x['ano'],x['num']) not in c]
            print(f'{b:22s} T{te}: {len(L)-len(falt)}/{len(L)}', ' faltan: '+', '.join(f"{x['ano']} #{x['num']}" for x in falt) if falt else '')
