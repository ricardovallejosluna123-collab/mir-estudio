# esquemas.py: dibuja cuadros comparativos, flujogramas y esquemas propios (HTML → PNG en media/).
# from esquemas import *;  tabla(...); flujo(...); tarjetas(...); svg(...); dibuja('DG_T43_B2')
# En los textos, **x** sale en rojo y negrita.
import os,re,html
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
CSS='''*{box-sizing:border-box}body{margin:0;background:#fff;font-family:'DejaVu Sans',Arial;color:#13201f;width:1340px}.x{padding:6px 24px 22px;width:1340px;background:#fff}
h2{font-size:29px;margin:12px 0 14px;line-height:1.2}table{border-collapse:collapse;width:100%;font-size:20px}th{background:#13201f;color:#fff;padding:10px 12px;text-align:left;vertical-align:middle}
td{border:2px solid #cbd5e1;padding:10px 12px;line-height:1.35;vertical-align:middle}td:first-child{font-weight:700;background:#f1f5f9}b{color:#b91c1c}
.f{display:flex;flex-direction:column;align-items:center;gap:0}.c{border:3px solid #94a3b8;border-radius:12px;padding:10px 16px;font-size:21px;text-align:center;line-height:1.35;background:#fff}
.a{font-size:26px;line-height:32px;color:#475569}.r{display:flex;gap:18px;width:100%;align-items:stretch}.r>.k{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center}.r>.k>.c{width:100%}
.g{display:grid;gap:14px}.g>.c{text-align:left}.g h3{margin:0 0 5px;font-size:22px}.n{font-size:18px;color:#475569;margin:10px 0 0}'''
COL={'r':'#ef4444;background:#fef2f2','v':'#16a34a;background:#f0fdf4','a':'#2563eb;background:#eff6ff','n':'#f59e0b;background:#fffbeb','g':'#94a3b8;background:#f8fafc','m':'#7c3aed;background:#f5f3ff'}
P=[]
def T(s): return re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',html.escape(s,quote=False)).replace('\n','<br>')
def caja(s):
    m=re.match(r'^\[([rvangm])\]',s);c=COL[m.group(1)] if m else COL['g'];return f'<div class="c" style="border-color:{c}">{T(s[3:] if m else s)}</div>'
def _p(n,t,h,nota=''): P.append((n,f'<div class="x" id="e{len(P)}"><h2>{T(t)}</h2>{h}'+(f'<p class="n">{T(nota)}</p>' if nota else '')+'</div>'))
def tabla(n,t,cab,filas,nota=''): _p(n,t,'<table><tr>'+''.join(f'<th>{T(c)}</th>' for c in cab)+'</tr>'+''.join('<tr>'+''.join(f'<td>{T(c)}</td>' for c in f)+'</tr>' for f in filas)+'</table>',nota)
def _f(L):
    o=[]
    for i,s in enumerate(L):
        if i and not (isinstance(s,str) and s.startswith('~')) : o.append('<div class="a">↓</div>')
        if isinstance(s,str): o.append(f'<div class="a" style="font-size:20px">{T(s[1:])}</div>' if s.startswith('~') else caja(s))
        else: o.append('<div class="r">'+''.join(f'<div class="k">{_f(k)}</div>' for k in s)+'</div>')
    return ''.join(o)
def flujo(n,t,L,nota=''): _p(n,t,'<div class="f">'+_f(L)+'</div>',nota)   # L: textos «[r]…» o listas de ramas
def tarjetas(n,t,L,cols=2,nota=''): _p(n,t,f'<div class="g" style="grid-template-columns:repeat({cols},1fr)">'+''.join(f'<div class="c" style="border-color:{COL[c]}"><h3>{T(a)}</h3>{T(b)}</div>' for c,a,b in L)+'</div>',nota)
def svg(n,t,s,nota=''): _p(n,t,s,nota)
def dibuja(nombre=None):
    from playwright.sync_api import sync_playwright
    s=f'<html><head><meta charset="utf8"><style>{CSS}</style></head><body>'+''.join(h for _,h in P)+'</body></html>'
    with sync_playwright() as p:
        b=p.chromium.launch();g=b.new_page(viewport={'width':1340,'height':900});g.set_content(s)
        for i,(n,_) in enumerate(P): g.locator(f'#e{i}').screenshot(path=f'{R}/media/{n}.png')
    P.clear()
def lado(n,nombres,h=800):
    from PIL import Image
    I=[Image.open(f'{R}/media/{x}.png').convert('RGB') for x in nombres];I=[i.resize((i.width*h//i.height,h),Image.LANCZOS) for i in I]
    o=Image.new('RGB',(sum(i.width for i in I)+24*(len(I)-1),h),'white');x=0
    for i in I: o.paste(i,(x,0));x+=i.width+24
    o.save(f'/tmp/w/{n}.png');return f'/tmp/w/{n}.png'
def lamina(salida,titulo,pares):
    import subprocess
    a=['python3',R+'/herramientas/lamina.py',salida,titulo]
    for f,e in pares: a+=[f if f.startswith('/') else f'{R}/media/{f}.png',e]
    subprocess.run(a,check=True)
