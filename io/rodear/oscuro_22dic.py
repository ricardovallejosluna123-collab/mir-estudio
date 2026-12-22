import re
P='/home/claude/mir-estudio/io/rodear/index.html';h=open(P,encoding='utf8').read()
i=h.index('<style>');j=h.index('</head>')
css='''<style>
/* Mismos colores que la Pizarra MIR (siempre oscuro, a petición de Ricardo) */
:root{color-scheme:dark;--bg:#0f1514;--card:#182120;--tx:#e8efee;--mu:#9db0ad;--ln:#2d3a38;--ac:#4cc0ae;--act:#07211d;--ok:#6fd590;--okb:#12301d;--no:#ff9d94;--nob:#3a1715}
*{box-sizing:border-box}[hidden]{display:none!important}
html,body{background:var(--bg)!important}body{margin:0;color:var(--tx)!important;font:17px/1.5 system-ui,"Segoe UI",Roboto,sans-serif}
main{max-width:860px;margin:auto;padding:14px 14px 60px}h1{font-size:21px;margin:0 0 4px}
.t{font-size:15px;color:var(--mu);margin:4px 0}.q{margin:10px 0}
.wrap{position:relative;width:100%;touch-action:none;user-select:none;background:#0a0d0d;border-radius:10px;padding:0;overflow:hidden}
.wrap img{width:100%;display:block}canvas{position:absolute;left:0;top:0;width:100%;height:100%;cursor:crosshair}
.bar{display:flex;gap:8px;flex-wrap:wrap;margin:12px 0}
main button{font:inherit;color:var(--tx)!important;background:var(--card)!important;border:1px solid #4a5b58;border-radius:8px;padding:9px 16px;min-height:44px;cursor:pointer}
main button.p{background:var(--ac)!important;color:var(--act)!important;border-color:var(--ac);font-weight:600}
main button:focus-visible{outline:3px solid var(--ac);outline-offset:2px}main button:disabled{opacity:1;cursor:default}
.fb{background:var(--card);border:1px solid var(--ln);border-radius:10px;padding:16px;display:none}.fb small{color:var(--mu)}
.ok{color:var(--ok);font-weight:700}.ko{color:var(--no);font-weight:700}.ley{font-size:14px;color:var(--mu)}
.pas{font-weight:600;margin:16px 0 8px}.ops{display:grid;gap:8px}.ops button{text-align:left;width:100%}
main .ops .bi{background:var(--okb)!important;border-color:var(--ok);color:var(--ok)!important}main .ops .ma{background:var(--nob)!important;border-color:var(--no);color:var(--no)!important}
.des{margin:8px 0 0;padding-left:20px}.des li{margin:5px 0}.res{font-weight:700;margin:14px 0 6px}
</style>'''
h=h[:i]+css+h[j:]
def u(a,b):
    global h;assert h.count(a)==1,(a,h.count(a));h=h.replace(a,b)
u("ctx.strokeStyle='#1565c0'","ctx.strokeStyle='#ffd21f'");u("rgba(21,101,192,.15)","rgba(255,210,31,.12)");u('Tu trazo en <b style="color:#1565c0">azul</b>','Tu trazo en <b style="color:#ffd21f">amarillo</b>');u('style="color:#1d6f42">verde','style="color:#35e08a">verde');u("'#2ecc71'","'#35e08a'")
open(P,'w',encoding='utf8').write(h);open('/home/claude/pub/rodear/index.html','w',encoding='utf8').write(h)
