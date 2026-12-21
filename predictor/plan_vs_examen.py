"""Compara bloques del Plan con lo que pregunta el MIR.  python3 plan_vs_examen.py ../plan/plan_vNNN_live.html"""
import re,json,collections,sys
M={'if':'Infecciosas','mc':'Miscel','dg':'Digestivo','ed':'Endocrino','rm':'Reumat','gc':'Gineco','nr':'Neurolog','tm':'Traumat','pd':'Pediat','et':'Estad','hm':'Hemato','psq':'Psiq','ur':'Urolog','im':'Inmuno','of':'Oftalmo'}
s=open(sys.argv[1]).read();D={}
for m in re.finditer(r'\{"k": "(20\d\d-\d\d-\d\d)"',s):
    d,_=json.JSONDecoder().raw_decode(s[m.start():]);D[d['k']]=d
Q=json.load(open('preguntas.json'));P=json.load(open('prediccion_2027.json'))
esp={(x['asig'],x['tema']):x for x in P['temas']};n10=collections.Counter((q['asig'],q['tema']) for q in Q);u5=collections.Counter((q['asig'],q['tema']) for q in Q if q['ano']>2021)
B=collections.Counter();tot=collections.Counter()
for k in sorted(D):
    for t in D[k]['tasks']:
        if t['t'] not in M or not t.get('bn'): continue
        tot[t['t']]+=t['bn']
        for p in re.split(r' \+ | · express | · (?=T\d)',t['tx']):
            m=re.search(r'T(\d+) ·? ?.*?B(\d+)(?:-B(\d+))?',p)
            if m: B[t['t'],int(m[1])]+=int(m[3] or m[2])-int(m[2])+1
pa={a:next(x for x in P['asignaturas'] if x.startswith(M[a])) for a in M}
print(f"{'asignatura':14s} bloques  preg/examen  bloques por pregunta")
for a,b in sorted(tot.items(),key=lambda x:-x[1]/P['asignaturas'][pa[x[0]]]): e=P['asignaturas'][pa[a]];print(f'{M[a]:14s} {b:4d} {e:9.1f} {b/e:9.1f}')
print('\nTemas con más bloques de lo que rinden (>= 4 bloques)');R=[]
for (a,t),b in B.items():
    x=esp.get((pa[a],t)); R.append((b/(x['esperadas'] if x else .2),M[a],t,x['nombre'][:44] if x else '(0 preguntas)',b,n10[pa[a],t],u5[pa[a],t]))
for r in sorted(R,reverse=True):
    if r[4]>=4: print(f'{r[0]:5.1f} {r[1]:10s} T{r[2]:<3} {r[3]:45s} {r[4]:2d} bloques | {r[5]:2d} preg. en 10 años, {r[6]} en los 5 últimos')
