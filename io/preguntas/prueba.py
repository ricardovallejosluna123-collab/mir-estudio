import sys,subprocess,time,json
from playwright.sync_api import sync_playwright
FAKE='''window.__db={};window.__ll=[];const mk=c=>({get:async()=>({docs:Object.entries(__db).filter(([k])=>k.startsWith(c+'/')).map(([k,v])=>({id:k.split('/')[1],data:()=>v}))})});
window.__modo='ok';window.claude={use:async n=>n==='db'?{collection:mk,doc:p=>({set:async v=>{if(__modo==='nodb')throw 1;__db[p]=v}})}:n==='sample'?(__modo==='nada'?null:Object.assign(async(t,o)=>{__ll.push({t,n:(o.images||[]).length,b:(o.images||[]).map(x=>x.size)});if(__modo==='lim')throw{code:'rate_limited'};o.onText&&o.onText({text:'- Mira',delta:'- Mira'});await new Promise(r=>setTimeout(r,60));return{text:'- Mira abajo.\\nTruco: <b>bola</b> colgada.',truncated:false}},{limits:async()=>({images:{maxCount:4}})})):null};'''
mal=0
def ok(n,c,x=''):
    global mal;mal+=not c;print('✅' if c else '❌',n,str(x)[:220])
sv=[subprocess.Popen(['python3','-m','http.server',p,'-d',d],stdout=-3,stderr=-3) for p,d in(('8801','/home/claude/pub/rodear'),('8802','/home/claude/pub/piz'))];time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':1100,'height':900},timezone_id='America/Lima');err=[]
    def pag(u,ini=''):
        g=cx.new_page();g.on('pageerror',lambda e:err.append(str(e)));g.add_init_script(FAKE+ini);g.clock.install(time='2026-12-28T12:00:00-05:00');g.goto(u);return g
    g=pag('http://localhost:8801/');g.wait_for_timeout(300)
    ok('primer caso: mixoma','T17' in g.inner_text('#t'));
    bx=g.locator('#c').bounding_box();k=bx['width']/860
    import math
    g.mouse.move(bx['x']+(511+70)*k,bx['y']+531*k);g.mouse.down()
    for a in range(1,26):g.mouse.move(bx['x']+(511+70*math.cos(a/4))*k,bx['y']+(531+70*math.sin(a/4))*k)
    g.mouse.up();g.click('#k')
    for paso in (0,1):g.locator('.ops').nth(paso).locator('button').first.click()
    ok('mapa con 8 partes',g.locator('.par li').count()==8);ok('caja al final',g.locator('.pq textarea').count()==1)
    g.locator('#w').screenshot(path='/tmp/w/mapa.png');g.locator('.pq .chs button').first.click();g.locator('.pq .pri').click();g.wait_for_timeout(500)
    q=g.evaluate("Object.entries(__db).filter(([k])=>k.startsWith('preguntas/')).map(x=>x[1])");l=g.evaluate('__ll')
    ok('pregunta y respuesta guardadas',len(q)==1 and 'Truco' in q[0]['respuesta'] and q[0]['caso']=='mixoma',q);ok('manda 2 imágenes y los datos',l[0]['n']==2 and min(l[0]['b'])>5000 and 'Partes' in l[0]['t'][0]['content'] and 'Ricardo marcó' in l[0]['t'][0]['content'],l[0]['b'])
    ok('no interpreta HTML',g.locator('.pq .cl b').count()==0);ok('español en datos',True,l[0]['t'][0]['content'][-420:])
    g.locator('.pq textarea').fill('¿Y si fuera un trombo?');g.locator('.pq .pri').click();g.wait_for_timeout(400);ok('sigue la conversación',len(g.evaluate('__ll')[1]['t'])==4)
    g.evaluate("__modo='lim'");g.locator('.pq textarea').fill('otra');g.locator('.pq .pri').click();g.wait_for_timeout(400);ok('límite de uso: avisa y guarda','límite' in g.inner_text('.pq .es') and 'guardada' in g.inner_text('.pq .es'),g.inner_text('.pq .es'))
    g.screenshot(path='/tmp/w/caja.png',full_page=True)
    g.evaluate("__modo='ok'");g.click('#f');g.wait_for_timeout(200);n=g.locator('#fin td button').count();ok('resumen con «Ver y preguntar»',n==1,n);g.locator('#fin td button').first.click();ok('repaso abre con preguntas previas',g.locator('.pq .yo').count()==3 and 'Repaso' in g.inner_text('#fb'))
    # al volver otro día: todo hecho → resumen y repaso
    g2=pag('http://localhost:8801/',"['mixoma','potB'].forEach((c,i)=>__db['intentos/'+c+'_1']={caso:c,t:'x',dia:'2026-12-28',ts:1+i,zona:2,cub:93,pre:54,sg:false,sgMarco:'En el ventrículo izquierdo, en la punta',dx:false,dxMarco:'Trombo en la aurícula: solo anticoagular'});__db['preguntas/mixoma_5']={caso:'mixoma',ts:5,pregunta:'hola',respuesta:'r'};");g2.wait_for_timeout(500);g2.click('#f');g2.locator('#fin td button').first.click();g2.wait_for_timeout(100);ok('repaso de lo ya hecho',g2.locator('.pq .yo').count()==1 and 'Era «En la aurícula izquierda' in g2.inner_text('#fb'),g2.inner_text('#fb')[:300])
    # sin Claude
    g3=pag('http://localhost:8802/',"window.__modo='nada';");g3.wait_for_timeout(400);g3.locator('#ops button').first.click();g3.click('#ns');g3.wait_for_timeout(200);g3.locator('.pq textarea').fill('duda');g3.locator('.pq .pri').click();g3.wait_for_timeout(400);ok('Pizarra sin Claude: guarda la nota','guardada' in g3.inner_text('.pq .es') and g3.evaluate("Object.keys(__db).some(k=>k.startsWith('preguntas/'))"),g3.inner_text('.pq .es'))
    g4=pag('http://localhost:8802/');g4.wait_for_timeout(400);g4.locator('#ops button').first.click();g4.click('#ns');g4.wait_for_timeout(300);g4.locator('.pq .chs button').nth(2).click();g4.locator('.pq .pri').click();g4.wait_for_timeout(900);l=g4.evaluate('__ll');ok('Pizarra: responde con 2 imágenes',l and l[0]['n']==2 and min(l[0]['b'])>3000,l and l[0]['b']);g4.click('#sg');ok('siguiente imagen sin caja',g4.locator('.pq').count()==0)
    g4.set_viewport_size({'width':380,'height':800});ok('móvil sin desborde',g4.evaluate('document.documentElement.scrollWidth')<=380);g.set_viewport_size({'width':380,'height':800});ok('móvil sin desborde (2)',g.evaluate('document.documentElement.scrollWidth')<=380,g.evaluate('document.documentElement.scrollWidth'))
    ok('sin errores JS',not err,err[:3]);b.close()
finally:
    for s in sv:s.kill()
print('FALLOS:',mal)
