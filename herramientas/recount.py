import re,subprocess,math,json,sys
M='/home/claude/mir-estudio/pdfs/manuales/Mn%sMIR20aED_Int.pdf'
LGF='/home/claude/mir-estudio/pdfs/libro_gordo/LIBRO_GORDO_PREGUNTAS.pdf'
LGR={'UR':(649,676),'OF':(505,517),'TM':(619,649),'PD':(535,561),'RM':(585,619)}
def txt(f,a=None,b=None):
    cmd=['pdftotext','-layout']+(['-f',str(a),'-l',str(b)] if a else [])+[f,'-']
    return subprocess.run(cmd,capture_output=True,text=True).stdout
lgpages=txt(LGF).split('\f')
out={}
for A in ['UR','OF','TM','PD','RM']:
    f=M%A
    npag=int(re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f],capture_output=True,text=True).stdout).group(1))
    idx=txt(f,1,12)
    T=[]
    for l in idx.split('\n'):
        m=re.match(r'^\s*Tema\s+(\d+)\s+(.+?)\s*\.{3,}\s*(\d+)\s*$',l)
        if m: T.append([int(m.group(1)),m.group(2).strip(),int(m.group(3))])
    # dedupe by tema keeping first
    seen=set(); T=[t for t in T if not (t[0] in seen or seen.add(t[0]))]
    T.sort(key=lambda x:x[2])
    # LG counts per tema
    a,b=LGR[A]; lg='\n'.join(lgpages[a+9:b+9])
    cols=[]
    for pg in lgpages[a+9:b+9]:
        ls=pg.split('\n'); cols.append('\n'.join(l[:66] for l in ls)); cols.append('\n'.join(l[66:] for l in ls))
    lgt='\n'.join(cols)
    parts=re.split(r'\n\s*Tema (\d+)\. ',lgt)
    cnt={}
    for i in range(1,len(parts),2):
        cnt[int(parts[i])]=cnt.get(int(parts[i]),0)+len(re.findall(r'Respuesta:\s*\d',parts[i+1]))
    res=[]
    for i,(n,name,p) in enumerate(T):
        q=T[i+1][2]-1 if i+1<len(T) else npag
        w=len(re.findall(r'\w+',txt(f,p,q)))
        res.append(dict(t=n,name=name,p=p,q=q,words=w,lg=cnt.get(n,0)))
    out[A]=res
    print('==',A,'págs',npag,'LG total',sum(cnt.values()))
    for r in sorted(res,key=lambda r:-r['lg']): print('  T%-2d %-55s pp %3d-%3d  %6d palabras  LG %2d'%(r['t'],r['name'][:55],r['p'],r['q'],r['words'],r['lg']))
json.dump(out,open('recount.json','w'),ensure_ascii=False)
