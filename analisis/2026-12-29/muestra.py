import json
from playwright.sync_api import sync_playwright
import os,base64,re
O=json.load(open('opciones.json'));R=json.load(open('rehechas.json'));M='/home/claude/mir-estudio/media/'
b64=lambda h:re.sub(r'src="([^"]+)"',lambda m:'src="data:image/png;base64,'+base64.b64encode(open(M+m.group(1),'rb').read()).decode()+'"',h)
a=O['1794968579998'];z=R[3]
box=lambda t,h,c:f'<div class="k"><h3 style="color:{c}">{t}</h3><div class="c">{b64(h)}</div></div>'
h='<style>body{background:#12181b;font:19px Arial;padding:18px;width:1500px;margin:0;color:#eee}.g{display:grid;grid-template-columns:1fr 1fr;gap:18px}.c{background:#fff;color:#111;border-radius:10px;padding:18px;text-align:center;line-height:1.4}h2{margin:14px 0 4px}h3{margin:6px 0}.c img{max-height:520px}</style><div id="x"><h2>1 · Las 106 con opciones pegadas (misma tarjeta, mismo texto)</h2><div class="g">'+box('ANTES',a['antes'],'#fca5a5')+box('DESPUÉS',a['despues'],'#86efac')+'</div><h2>2 · Tu nota «señalar la imagen, no entiendo lo de la eco» (amiloidosis)</h2><div class="g">'+box('PREGUNTA NUEVA',z['frente'],'#86efac')+box('RESPUESTA NUEVA',z['dorso'],'#86efac')+'</div></div>'
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page(viewport={'width':1540,'height':900});g.set_content(h);g.screenshot(path='/mnt/user-data/outputs/Auditoria_muestra.png',full_page=True)
