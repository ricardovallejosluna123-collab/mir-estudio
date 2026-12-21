"""Saca todas las preguntas del Libro Gordo (2017-2026) con asignatura, tema, año, número, texto y comentario -> preguntas.json"""
import re,json,subprocess,collections
PDF='/home/claude/mir-estudio/pdfs/libro_gordo/LIBRO_GORDO_PREGUNTAS.pdf'
P=subprocess.run(['pdftotext','-layout',PDF,'-'],capture_output=True,text=True).stdout.split('\f')
ind='\n'.join(P[:11]);AS=[]
for l in ind.split('\n'):
    m=re.match(r'\s*([A-ZÁÉÍÓÚ][^.]*?)\.{5,}\s*(\d+)',l)
    if m and not m[1].strip().startswith('Tema'): AS.append((m[1].strip(),int(m[2])+10))
print(AS)
def cols(p):
    L=p.split('\n');W=[l for l in L if len(l)>80]
    c=max(range(56,78),key=lambda k:(sum(l[k-1:k+1]=='  ' for l in W),-abs(k-66))) if W else 66
    return [l[:c].strip() for l in L]+[l[c:].strip() for l in L]
Q=[];asg=tema=None;cur=None;pend=None
for n,p in enumerate(P,1):
    if n<AS[0][1]: continue
    a=[x for x,y in AS if y<=n][-1]
    if a!=asg: asg=a;tema=None
    L=[l for l in cols(p) if l]
    i=0
    while i<len(L):
        l=L[i]
        m=re.match(r'(?:Tema|Bloque) (\d+)\. ?(.*)',l)
        if m and len(l)<110 and not re.search(r'\d\)$',l): tema=(int(m[1]),m[2]);cur=None;pend=None
        elif re.fullmatch(r'MIR ?20(1[7-9]|2[0-6])\.?',l): pend=int(l.rstrip('.')[-4:]);cur=None
        elif pend and re.match(r'\d{1,3}\.\s*\S',l):
            k,t=re.match(r'(\d{1,3})\.\s*(.*)',l).groups();cur=dict(asig=asg,tema=tema[0] if tema else None,nombre=tema[1] if tema else '',ano=pend,num=int(k),pag=n,txt=t);Q.append(cur);pend=None
        elif cur is not None: cur['txt']+='\n'+l
        i+=1
json.dump(Q,open('preguntas.json','w'),ensure_ascii=False)
c=collections.Counter(q['ano'] for q in Q);print(len(Q),sorted(c.items()))
for y in c:
    s={q['num'] for q in Q if q['ano']==y};mx=max(s);print(y,'faltan',len(set(range(1,mx+1))-s),'de',mx,sorted(set(range(1,mx+1))-s)[:14],'rep',c[y]-len(s))
print(sum(q['tema'] is None for q in Q))
