"""Páginas del manual por tema (índice) frente a bloques del Plan, desde una fecha.  python3 paginas.py ../plan/plan_vNNN_live.html 2026-12-28"""
import re,json,subprocess,sys,collections,math
M={'if':('IF','Infec'),'mc':('MC','Misc'),'ed':('ED','Endo'),'rm':('RM','Reum'),'nr':('NR','Neurol'),'tm':('TM','Traum'),'pd':('PD','Pedi'),'et':('ET','Estad'),'hm':('HM','Hema'),'ur':('UR','Urol'),'im':('IM','Inmu'),'of':('OF','Oftal'),'dg':('DG','Dig'),'psq':('PQ','Psiq')}
MAN='/home/claude/mir-estudio/pdfs/manuales/Mn%sMIR20aED_Int.pdf'
def pags(a):
    f=MAN%M[a][0];n=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout)[1])
    t=subprocess.run(['pdftotext','-layout','-f','3','-l','14',f,'-'],capture_output=True,text=True).stdout
    S={};u=0
    for x,p in re.findall(r'(?m)^\s*(?:Tema|Bloque|BLOQUE|TEMA)\s*(\d+)\.?\s[^\n]*?\.{4,}\s*(\d+)\s*$',t):
        x,p=int(x),int(p)
        if x not in S and p>=u: S[x]=p;u=p
    k=sorted(S,key=S.get);return {x:(S[k[i+1]] if i+1<len(k) else n-4)-S[x] for i,x in enumerate(k)}
if __name__=='__main__':
    s=open(sys.argv[1]).read();B=collections.Counter()
    for m in re.finditer(r'\{"k": "(20\d\d-\d\d-\d\d)"',s):
        d,_=json.JSONDecoder().raw_decode(s[m.start():])
        if d['k']<sys.argv[2]: continue
        for t in d['tasks']:
            if t['t'] in M and t.get('bn'):
                for p in re.split(r' \+ | · express | · (?=T\d)',t['tx']):
                    m2=re.search(r'T(\d+) ·? ?.*?B(\d+)(?:-B(\d+))?',p)
                    if m2: B[t['t'],int(m2[1])]+=int(m2[3] or m2[2])-int(m2[2])+1
    pre=json.load(open('/home/claude/mir-estudio/predictor/prediccion_2027.json'));Q=json.load(open('/home/claude/mir-estudio/predictor/preguntas.json'));P={a:pags(a) for a in M};R=[]
    for (a,t),b in B.items():
        z=[x for x in pre['temas'] if x['asig'].startswith(M[a][1]) and x['tema']==t];e=z[0]['esperadas'] if z else 0
        n=sum(q['asig'].startswith(M[a][1]) and q['tema']==t for q in Q);p=P[a].get(t);R.append((b/max(e,.2),a.upper(),t,(z[0]['nombre'] if z else '')[:38],p,b,n,e))
    for r in sorted(R,reverse=True):
        if r[5]>=4: print(f'{r[1]:3s} T{r[2]:<3}{r[3]:39s} págs {r[4]} bloques {r[5]} ({(r[4] or 0)/r[5]:.1f}/bl) preg10 {r[6]} esp {r[7]:.1f} · bloques/preg {r[0]:.1f}')
