import re,subprocess,json,unicodedata
M='/home/claude/mir-estudio/pdfs/manuales/Mn%sMIR20aED_Int.pdf'
R=json.load(open('/home/claude/mir-estudio/plan/recount.json'))
def txt(f,a,b,layout=True):
    return subprocess.run(['pdftotext']+(['-layout'] if layout else [])+['-f',str(a),'-l',str(b),f,'-'],capture_output=True,text=True).stdout
def norm(s): return unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
out={}; bad=[]
for A in R:
    f=M%A
    npag=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout).group(1))
    idx=txt(f,1,14)
    T={}
    for l in idx.split('\n'):
        m=re.search(r'Tema\s+(\d+)\.?\s+(.+?)\s*\.{5,}\s*(\d+)\s*$',l) if A!='MC' else re.search(r'BLOQUE\s+(\d+)\s+(.+?)\s*\.{5,}\s*(\d+)\s*$',l)
        if m and int(m.group(1)) not in T: T[int(m.group(1))]=(m.group(2).strip(),int(m.group(3)))
    order=sorted(T.items(),key=lambda x:x[1][1])
    res=[]
    for i,(n,(name,p)) in enumerate(order):
        q=order[i+1][1][1]-1 if i+1<len(order) else npag
        body=txt(f,p,q)
        w=len(re.findall(r'\w+',body))
        # comprobar que la página p es el inicio del tema
        first=norm(txt(f,p,p,False)[:1500])
        ok=('tema %d'%n in first) or norm(name)[:18] in first
        res.append(dict(t=n,name=name,p=p,q=q,words=w,startok=ok))
    out[A]=res
    old={r['t']:r for r in R[A]}
    for r in res:
        o=old.get(r['t'])
        if not o: bad.append((A,r['t'],'no estaba en recount')); continue
        if (o['p'],o['q'])!=(r['p'],r['q']) or abs(o['words']-r['words'])>30: bad.append((A,r['t'],'distinto',o['p'],o['q'],o['words'],r['p'],r['q'],r['words']))
        if not r['startok']: bad.append((A,r['t'],'inicio de tema no confirmado en pág',r['p']))
    for t in old:
        if t not in {r['t'] for r in res}: bad.append((A,t,'falta en índice nuevo'))
    print(A,'págs',npag,'temas',len(res),'palabras',sum(r['words'] for r in res))
json.dump(out,open('manuales.json','w'),ensure_ascii=False)
print('DIFERENCIAS:',len(bad))
for b in bad: print(' ',b)
