"""Revisa bloques antes de enviarlos.  Uso: python3 revisa.py ../bloques/2026-12-2*/   (o archivos .md)
Avisa de: mas de 14 preguntas, teoricas mezcladas, casos sin 4 opciones, clave que no cuadra con el LEEME,
letra correcta muy repetida, la correcta siempre la mas larga, [n] citados que no estan en la lamina, siglas sin definir, 'estirpe'."""
import re,sys,glob,os
OK=set('MIR AMIR II III IV IX VI VII VIII ST PR QT QRS TC RM NO SI DII DIII AV pH LG EE UU TODO SIN CON DE DEL LARGO WHITE WOLFF FALSA PARTE TODAS AGUDO EDEMA SHOCK FUGA BRAZO FOBIA FALLO UI FINAL'.split())
def fig(d,n):
    for p in glob.glob(os.path.dirname(os.path.abspath(d))+'/20[0-9][0-9]-*/*.py'):
        for l in re.split(r"(?=Lamina_\w+\.png)",open(p).read())[1:]:
            if f'Lamina_{n}.png' in l[:160]: return set(re.findall(r"'\[(\d+)\]",l.split("')])")[0].split("')]),")[0]))
def rev(f):
    d,n=os.path.dirname(f),os.path.basename(f)[:-3];t=open(f).read();a=[]
    if '## Preguntas' not in t: return ['sin sección Preguntas']
    ex,pr=t.split('## Preguntas',1);qs=re.split(r'\n(?=\d+\) )',pr)[1:]
    if [int(q.split(')')[0]) for q in qs]!=list(range(1,len(qs)+1)): a.append('numeración')
    if len(qs)>14: a.append(f'{len(qs)} preguntas')
    m=re.search(r'\((\d+)\)',pr[:30])
    if m and int(m[1])!=len(qs): a.append(f'dice {m[1]} y hay {len(qs)}')
    cs=[('- A)' in q) for q in qs]
    if cs!=sorted(cs): a.append('teóricas y casos mezclados')
    cl={}
    L=f[:-3]+'_LEEME.md'
    if os.path.exists(L):
        for k,v in re.findall(r'(\d+) ([A-D])\b',re.search(r'\*\*(\d+ [A-D].*?)\*\*',open(L).read(),re.S)[1]): cl[int(k)]=v
    else: a.append('sin LEEME')
    lar=0
    for i,q in enumerate(qs,1):
        if not re.search(r'\*\(|\*\*MIR',q[:14]): a.append(f'{i}: sin origen')
        if not cs[i-1]: continue
        o=dict(re.findall(r'- ([A-D])\) (.*)',q))
        if len(o)!=4: a.append(f'{i}: {len(o)} opciones')
        if i not in cl: a.append(f'{i}: sin clave');continue
        lar+=len(o[cl[i]])==max(map(len,o.values()))
    if cl and set(cl)!={i for i,c in enumerate(cs,1) if c}: a.append('clave ≠ casos')
    n_c=sum(cs)
    if n_c and max(list(cl.values()).count(x) for x in 'ABCD')>n_c/2: a.append('letra repetida: '+''.join(cl.values()))
    if n_c and lar>n_c*.6: a.append(f'la correcta es la más larga en {lar}/{n_c}')
    c=set(re.findall(r'\[(\d+)\]',t));F=fig(d,n)
    if F is None: a.append('no encuentro su lámina')
    else:
        if c-F: a.append(f'cita {c-F} y no está en la lámina')
        if F-c: a.append(f'figura {F-c} sin citar')
    s=(re.search(r'\*\*Siglas del bloque\*\*(.*?)\n\n',t,re.S) or ['',''])[1]
    us=set(re.findall(r'\b[A-ZÁÉ]{2,5}\b',re.sub(r'\*\*[^*]*\*\*','',t.split(s,1)[1] if s else t)))
    df=set(re.findall(r'\b[A-ZÁÉ]{2,5}\b',s))|OK
    u=[x for x in sorted(us-df) if not re.search(r'\b'+x+r'\*{0,2} ?\(|\('+x+r'\)',t) and x.lower() not in t.lower().replace(x.lower()+' ','',0).split()[:0]]
    if u: a.append('siglas ¿?: '+' '.join(u))
    if 'estirpe' in t.lower(): a.append('«estirpe»')
    return a
for x in sys.argv[1:]:
    for f in sorted(glob.glob(x.rstrip('/')+'/*.md') if os.path.isdir(x) else [x]):
        if f.endswith('_LEEME.md') or 'LEEME' in f: continue
        a=rev(f);print(('✅ ' if not a else '⚠️ ')+f.split('bloques/')[-1],*a,sep='\n     ' if a else '')
