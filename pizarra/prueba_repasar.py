import subprocess,time,re
from playwright.sync_api import sync_playwright
FAKE=re.search(r"FAKE='''(.*?)'''",open('/home/claude/mir-estudio/pizarra/prueba_repaso.py',encoding='utf8').read(),re.S).group(1)
mal=0
def ok(n,c,x=''):
    global mal;mal+=not c;print('✅' if c else '❌',n,str(x)[:300])
sv=subprocess.Popen(['python3','-m','http.server','8802','-d','/home/claude/pub/piz'],stdout=-3,stderr=-3);time.sleep(1)
H="{asig:'Cardiología',dia:'2026-12-28',hist:[{dia:'2026-12-28',dx:false,marco:'Absceso del psoas',zona:2}],nota:1,racha:0,veces:1}"
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);cx=b.new_context(viewport={'width':1100,'height':900},timezone_id='America/Lima',color_scheme='dark');err=[]
    g=cx.new_page();g.on('pageerror',lambda e:err.append(str(e)));g.add_init_script(FAKE+"__db['imagenes/aaaroto']="+H+";");g.clock.install(time='2026-12-28T21:05:00-05:00');g.goto('http://localhost:8802/');g.wait_for_timeout(500)
    ok('botón de hoy','(1)' in g.inner_text('#hoyb'),g.inner_text('#hoyb'));g.click('#hoyb');ok('lista de hoy','Lo de hoy' in g.inner_text('#fin') and 'Aneurisma' in g.inner_text('#fin'))
    g.locator('.ir').first.click();g.wait_for_timeout(400);t=g.inner_text('#g');ok('abre el aneurisma: explicación y lo que marcó','retroperitoneo' in t and 'marcaste esta' in t and 'Volver al resumen' in t and 'era «Aneurisma' in t,t[:200])
    ok('trae los botones nuevos y la caja',g.locator('.rp .bar button').count()==5 and g.locator('.pq textarea').count()==1);g.screenshot(path='/tmp/w/rep.png');n=g.evaluate('__n')
    g.locator('.rp .bar button').first.click();g.wait_for_timeout(100);ok('puede pedir que vuelva mañana',g.evaluate("__db['imagenes/aaaroto'].vuelve")=='2026-12-29' and g.evaluate("__db['imagenes/aaaroto'].veces")==1)
    g.click('#sg');ok('vuelve al resumen',g.locator('.ir').count()==1);g.locator('#fin .pri').click();g.wait_for_timeout(100)
    # tanda real con círculo
    for i in range(5):
        g.locator('#ops button').first.click()
        if g.locator('#ns').is_visible():
            if i==0:
                q=g.locator('#cv').bounding_box();g.mouse.move(q['x']+q['width']*.4,q['y']+q['height']*.4);g.mouse.down()
                for a in range(30):g.mouse.move(q['x']+q['width']*(.4+a/200),q['y']+q['height']*(.4+(a%15)/60))
                g.mouse.up()
            else:g.click('#ns')
            if i==0:g.click('#sg')
        g.wait_for_timeout(80);g.click('#sg');g.wait_for_timeout(60)
    ok('resumen de 5 con enlaces',g.locator('.ir').count()==5);v=g.evaluate("JSON.stringify(Object.entries(__db).filter(([k])=>k.startsWith('imagenes/')).map(([k,x])=>[k,x.veces,(x.tr||[]).length]))");ok('círculo guardado y plano',re.search(r',\d\d+\]',v),v)
    for i in range(5):
        x=g.locator('.ir').nth(i);nom=x.inner_text();x.click();g.wait_for_timeout(80);bien=[y for y in g.locator('#ops .bien').all_inner_texts()];ok('repasa '+nom,len(bien)==1 and nom in bien[0]);g.click('#sg');g.wait_for_timeout(40)
    ok('repasar no suma veces',g.evaluate("JSON.stringify(Object.entries(__db).filter(([k])=>k.startsWith('imagenes/')).map(([k,x])=>[k,x.veces,(x.tr||[]).length]))")==v)
    g.wait_for_timeout(200);ok('hoy = 6 en total','(6)' in g.inner_text('#hoyb'),g.inner_text('#hoyb'));g.click('#hoyb');ok('lista completa',g.locator('.ir').count()==6)
    g.set_viewport_size({'width':380,'height':800});ok('móvil sin desborde (resumen)',g.evaluate('document.documentElement.scrollWidth')<=380);g.locator('.ir').first.click();g.wait_for_timeout(100);ok('móvil sin desborde (repaso)',g.evaluate('document.documentElement.scrollWidth')<=380);g.click('#sg');g.locator('#fin .pri').click();ok('otra tanda funciona','Paso 1' in g.inner_text('#ps'))
    ok('sin errores JS',not err,err[:3]);b.close()
finally: sv.kill()
print('FALLOS:',mal)
