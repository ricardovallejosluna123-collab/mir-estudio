"""Compara un bloque con su parte del manual. Uso: python3 control/comparar_manual.py ASIG pag_ini pag_fin bloque.md
Imprime: 1) marcas (MIR aa, nn) del manual ausentes del bloque; 2) frases con «(MIR» y sus palabras poco cubiertas; 3) recuadros Recuerda / Regla mnemotécnica."""
import sys,re,glob,unicodedata,warnings;warnings.filterwarnings('ignore')
import pymupdf as fitz
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if unicodedata.category(c)!='Mn')
def texto(asig,a,b):
    d=fitz.open(glob.glob(f'pdfs/manuales/*{asig}*')[0]);o=''
    for p in range(a,b+1):
        g=d[p-1];W=g.rect.width/2
        for x in(0,W): o+=g.get_text('text',clip=fitz.Rect(x,30,x+W,g.rect.height-30)).replace('-\n','').replace('\n',' ')+' '
    return re.sub(r'\s+',' ',o)
VAC=set('para como pero este esta esto estos estas puede pueden suele suelen sobre entre cuando desde hasta tambien siendo donde tiene tienen otros otras mayor menor forma casos caso pacientes paciente mediante debe deben sido segun generalmente frecuente frecuentes tratamiento'.split())
if __name__=='__main__':
    asig,a,b,f=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4:]
    t=texto(asig,a,b);k=norm(' '.join(open(x,encoding='utf8').read() for x in f))
    fr=re.split(r'(?<=[.:;])\s+(?=[A-ZÁÉÍÓÚ¿\-])|\s\sy\s',t);R=[]
    for s in fr:
        w=[x for x in re.findall(r'[a-z]{5,}',norm(s)) if x not in VAC]
        if len(w)<3: continue
        m=[x for x in w if x[:6] not in k];R.append((len(m)/len(w),'MIR' in s,s,m))
    print('palabras manual',len(t.split()),'frases',len(R),'con marca MIR',sum(r[1] for r in R))
    for c,mi,s,m in R:
        if (mi and c>=.4) or c>=.65: print(('⭐' if mi else ' -'),f'{c:.0%}',s.strip()[:260])
