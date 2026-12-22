"""Añade debajo del subtítulo de cada bloque una línea con lo que dicen los 10 últimos MIR del tema. Uso: python3 herramientas/predictor_linea.py bloques/FECHA ..."""
import json,re,glob,sys,os,collections,math
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
q=json.load(open(R+'/predictor/preguntas.json'));P={(x['asig'],x['tema']):x for x in json.load(open(R+'/predictor/prediccion_2027.json'))['temas']}
AS={'CD':'Cardiología y Cirugía Cardiovascular','DG':'Digestivo y Cirugía General','PQ':'Psiquiatría'}
anos=collections.defaultdict(collections.Counter)
for x in q: anos[(x['asig'],x['tema'])][x['ano']]+=1
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d+'/*.md')):
        b=os.path.basename(f)[:-3];m=re.match(r'([A-Z]{2})_T(\d+)(?:T(\d+))?',b)
        if b.endswith('_LEEME') or not m or m[1] not in AS: continue
        s=open(f).read()
        if '🔮' in s: continue
        partes=[]
        for te in [int(m[2])]+([int(m[3])] if m[3] else []):
            k=(AS[m[1]],te);c=anos[k];n=sum(1 for a in range(2017,2027) if c[a]);tot=sum(c[a] for a in range(2017,2027))
            e=P[k]['esperadas'] if k in P else tot/10;p=1-math.exp(-e)
            partes.append(f"T{te}: {tot} preguntas en 10 años, cayó en {n} de 10 · probabilidad de al menos 1 en 2027 ≈ {round(p*100)} %"+(" (tercio alto)" if k in P and P[k]['tercio_alto'] else ""))
        L=s.split('\n');i=next(j for j,l in enumerate(L) if l.startswith('**') and j>0)
        L.insert(i+1,'🔮 **Predictor 2027** · '+' · '.join(partes))
        open(f,'w').write('\n'.join(L));print(b,'|',' · '.join(partes))
