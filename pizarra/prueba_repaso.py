import subprocess,time
from playwright.sync_api import sync_playwright
FAKE='''window.__db=JSON.parse(sessionStorage.x||'{}');window.__n=0;const mk=c=>({get:async()=>({docs:Object.entries(__db).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.split('/')[1],data:()=>v}))})});
window.claude={use:async n=>n==='db'?{collection:mk,doc:p=>({set:async v=>{if(window.__mal)throw 1;await new Promise(r=>setTimeout(r,30));__db[p]=v;__n++}})}:null};'''
mal=0
def ok(n,c,x=''):
    global mal;mal+=not c;print('✅' if c else '❌',n,str(x)[:260])
sv=subprocess.Popen(['python3','-m','http.server','8802','-d','/home/claude/pub/piz'],stdout=-3,stderr=-3);time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);cx=b.new_context(viewport={'width':1100,'height':900},timezone_id='America/Lima',color_scheme='dark');err=[]
    def pag(t,ini=''):
        g=cx.new_page();g.on('pageerror',lambda e:err.append(str(e)));g.add_init_script(FAKE+ini);g.clock.install(time=t);g.goto('http://localhost:8802/');g.wait_for_timeout(400);return g
    # 1) polipo elegido para hoy: debe salir; mosaico elegido para el 5 ene: no debe salir
    D="{dia:'2026-12-27',veces:1,nota:2,racha:1,hist:[],asig:'X',vuelve:'%s'}"
    g=pag('2026-12-28T21:30:00-05:00',"__db['imagenes/polipo']="+D%'2026-12-28'+";__db['imagenes/mosaico']="+D%'2027-01-05'+";__db['imagenes/polipo'].luego=['2026-12-29'];__db['pedidos/polipo']={caso:'polipo',estado:'hecha',hecha:'2026-12-27'};")
    ids=[];hecha=False
    for i in range(5):
        ids.append(g.get_attribute('#im','src').split('/')[1][:-4]);g.locator('#ops button').first.click()
        if g.locator('#ns').is_visible():g.click('#ns')
        g.wait_for_timeout(80)
        if ids[-1]=='polipo':hecha='Ya tienes tarjeta' in g.inner_text('.rp')
        if i==0:
            B=g.locator('.rp .bar button');ok('5 plazos',B.count()==5,B.all_inner_texts());ok('texto automático','vuelve sola' in g.inner_text('.rp'),g.inner_text('.rp'))
            B.nth(0).click();g.wait_for_timeout(120);k='imagenes/'+ids[0];ok('mañana = 29 dic',g.evaluate(f"__db['{k}'].vuelve")=='2026-12-29','' );ok('se ve la fecha','martes, 29 de diciembre' in g.inner_text('.rp'),g.locator('.rp p').first.inner_text())
            B.nth(1).click();g.wait_for_timeout(120);ok('mañana y pasado',g.evaluate(f"JSON.stringify([__db['{k}'].vuelve,__db['{k}'].luego])")=='["2026-12-29",["2026-12-30"]]' and B.nth(0).get_attribute('aria-pressed')=='false',g.locator('.rp p').first.inner_text());B.nth(3).click();g.wait_for_timeout(120);ok('cambia a 1 semana',g.evaluate(f"__db['{k}'].vuelve")=='2027-01-04' and g.evaluate(f"'luego' in __db['{k}']")==False);B.nth(3).click();g.wait_for_timeout(120);ok('se puede quitar',g.evaluate(f"'vuelve' in __db['{k}']")==False);B.nth(2).click()
            g.locator('.rp input').fill('explícame la zona');g.locator('.rp > button').click();g.wait_for_timeout(200);x=g.evaluate(f"__db['pedidos/{ids[0]}']");ok('pedido guardado',x and x['estado']=='pendiente' and x['nota']=='explícame la zona',x)
            g.locator('.rp').screenshot(path='/tmp/w/rp.png');g.locator('.rp > button').click();g.wait_for_timeout(200);ok('pedido anulado',g.evaluate(f"__db['pedidos/{ids[0]}'].estado")=='anulada')
            g.set_viewport_size({'width':380,'height':800});ok('móvil sin desborde',g.evaluate('document.documentElement.scrollWidth')<=380);g.set_viewport_size({'width':1100,'height':900})
        g.click('#sg');g.wait_for_timeout(60)
    ok('la elegida para hoy sale','polipo' in ids and hecha,ids);ok('la elegida para el 5 ene no sale','mosaico' not in ids);ok('al responderla queda solo la segunda fecha',g.evaluate("__db['imagenes/polipo'].vuelve")=='2026-12-29' and g.evaluate("'luego' in __db['imagenes/polipo']")==False)
    g.wait_for_timeout(300);ok('todo guardado','Todo guardado' in g.inner_text('#gu'),g.inner_text('#gu'))
    g=pag('2026-12-28T21:30:00-05:00');g.locator('#ops button').first.click()
    if g.locator('#ns').is_visible():g.click('#ns')
    g.wait_for_timeout(100);g.evaluate('window.__mal=1');g.locator('.rp > button').click();g.wait_for_timeout(200);ok('si falla la nube, avisa','No se guardó' in g.inner_text('.rp'))
    ok('sin errores JS',not err,err[:3]);b.close()
finally: sv.kill()
print('FALLOS:',mal)
