# -*- coding: utf-8 -*-
"""Casos antiguos con «(A …; B …; C …; D …)» pegado -> cada opción en su línea. SOLO prepara (no toca Anki).
Salida: opciones.json {nid: {antes, despues}}"""
import sys,re,json,html;sys.path.insert(0,'/home/claude')
from ver import abre
T=lambda s:re.sub(r'\s+',' ',html.unescape(re.sub('<[^>]+>',' ',s))).strip()
def parte(q):
    m=re.search(r'\(\s*(?:<b>)?A\)?[\s.:](?=.+?;\s*(?:<b>)?B\)?[\s.:])',q,re.S)
    if not m:return None
    ini=m.start();prof=0;fin=None
    # paréntesis de cierre que casa con el de apertura (ignora los de «A)»)
    for k in range(ini,len(q)):
        if q[k]=='(':prof+=1
        elif q[k]==')' and not re.search(r'(?:\(|;)\s*(?:<b>)?[A-E]$',q[:k][-8:]):
            prof-=1
            if prof==0:fin=k;break
    if fin is None:return None
    dentro=q[ini+1:fin]
    tr=re.split(r'(?:^|;)\s*(?:<b>)?([A-E])\)?[\s.:]+(?:</b>)?',dentro)
    if tr[0].strip():return None
    ops=list(zip(tr[1::2],[x.strip().rstrip(';') for x in tr[2::2]]))
    if [l for l,_ in ops]!=list('ABCDE')[:len(ops)] or len(ops)<3 or not all(x for _,x in ops):return None
    cab=q[:ini].rstrip();cola=q[fin+1:].strip()
    if cola in('.','?',':'):cab+=cola if cab[-1] not in '.?:' else '';cola=''
    li=''.join(f'<div style="margin:5px 0"><b>{l})</b> {x}</div>' for l,x in ops)
    return cab+'<div style="text-align:left;margin-top:12px">'+li+'</div>'+cola,ops,cola
if __name__=='__main__':
    c=abre();R={};mal=[]
    for i,f,tg in c.execute('select id,flds,tags from notes'):
        q=f.split('\x1f')[0]
        if not re.search(r'\(\s*A\)?\s.+;\s*B\)?\s.+;\s*C\)?\s',T(q)):continue
        r=parte(q)
        if not r:mal.append((i,T(q)));continue
        # nada perdido: mismas palabras
        w=lambda s:re.findall(r'[\wáéíóúüñ]+',T(s).lower())
        if w(q)!=w(r[0]) or q.count('<img')!=r[0].count('<img'):mal.append((i,T(q)));continue
        R[i]={'antes':q,'despues':r[0],'n':len(r[1]),'cola':r[2],'nota':'auditoria::pendiente' in tg}
    json.dump(R,open('opciones.json','w'),ensure_ascii=False,indent=0)
    import collections
    print('listas',len(R),'opciones',collections.Counter(v['n'] for v in R.values()),'con cola',[v['cola'][:80] for v in R.values() if v['cola']],'con nota',sum(v['nota'] for v in R.values()))
    print('a mano',len(mal));[print(i,q[-420:]) for i,q in mal]
