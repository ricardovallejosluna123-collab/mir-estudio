# Uso: python3 prueba_v9.py <mazo.json> <carpeta de trabajo>. GitHub simulado.
import subprocess,time,shutil,json,sys,os,base64
from playwright.sync_api import sync_playwright
V=os.path.dirname(os.path.abspath(__file__))+'/';M,W=sys.argv[1],sys.argv[2];os.makedirs(W+'/srv',exist_ok=True)
for f in os.listdir(V+'../repo'): shutil.copy(V+'../repo/'+f,W+'/srv/')
shutil.copy(V+'../v8/index.html',W+'/srv/index.html')
sv=subprocess.Popen(['python3','-m','http.server','8766','-d',W+'/srv'],stdout=-3,stderr=-3);time.sleep(1)
mal=0
def ok(n,c,x=''):
    global mal;mal+=not c;print('✅' if c else '❌',n,x)
red={'ok':True,'puts':[],'sha':None,'cod':200};info={'v':None}
def gh(rt):
    q=rt.request;u=q.url;H={'access-control-allow-origin':'*','access-control-allow-headers':'*','access-control-allow-methods':'*'}
    if q.method=='OPTIONS': return rt.fulfill(status=204,headers=H)
    if not red['ok']: return rt.abort()
    J=lambda s,o:rt.fulfill(status=s,headers=H,content_type='application/json',body=json.dumps(o))
    if 'info.json' in u: return J(200,info['v']) if info['v'] else J(404,{})
    if red['cod']!=200: return J(red['cod'],{})
    if q.method=='PUT':
        d=json.loads(base64.b64decode(json.loads(q.post_data)['content']));red['puts'].append(d);red['sha']='x%d'%len(red['puts']);return J(200,{})
    return J(200,{'sha':red['sha']}) if red['sha'] else J(404,{})
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':375,'height':760},device_scale_factor=2,service_workers='block',locale='es-PE',timezone_id='America/Lima',permissions=['clipboard-read','clipboard-write'])
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));cx.route('https://api.github.com/**',gh);pg.clock.install(time='2026-12-27T22:10:00-05:00')
    U='http://localhost:8766/index.html';pg.goto(U);pg.set_input_files('#file',M);pg.wait_for_selector('#decks .dk')
    T=lambda s:pg.inner_text(s)
    def resp(n):
      for _ in range(n): pg.clock.run_for(6000);pg.evaluate('showAnswer()');pg.evaluate('answer(3)');pg.wait_for_timeout(30)
    esp=lambda c:pg.wait_for_function(c,timeout=9000)
    # Reproduce lo del 27 dic en la v8: respuestas marcadas como enviadas sin estar en la nube
    pg.evaluate("study('Neumologia')");resp(20);pg.evaluate("go('home')");pg.wait_for_timeout(100)
    pg.evaluate('S.sent=S.answers.length;saveSession()');pg.evaluate("cloud={repo:'a/b',key:'k'};DB.set('cloud',cloud)");pg.evaluate("go('home')");pg.wait_for_timeout(300)
    ok('la v8 reproduce el fallo',len(red['puts'])==0 and 'todo enviado' in T('#answeredInfo') and 'Se guardará cuando haya internet' in T('#cloudInfo'),T('#cloudInfo'))
    # actualizar a la v9: conserva y sube solo
    shutil.copy(V+'index.html',W+'/srv/index.html');pg.goto(U);pg.wait_for_selector('#decks .dk');esp('!cloudBusy && S.nubeAt');pg.wait_for_timeout(200)
    ok('v8→v9 conserva las 20 y las sube sola',pg.evaluate('S.answers.length')==20 and red['puts'] and len(red['puts'][-1]['answers'])==20,T('#answeredInfo').split('\n')[0]+' | '+T('#cloudInfo'))
    n=len(red['puts']);pg.click('#btnSync');pg.wait_for_selector('#modal.on');ok('botón: vuelve a subir aunque ya esté',len(red['puts'])==n+1,T('#mText').replace('\n',' '));pg.screenshot(path=W+'/ok.png');pg.click('#mOk')
    pg.screenshot(path=W+'/home.png')
    # copiar como texto ya no engaña a la nube
    red['ok']=False;pg.evaluate("study('Neumologia')");resp(4);pg.evaluate("go('home')");esp('!cloudBusy');pg.click('#btnCopy');pg.wait_for_selector('#modal.on');pg.click('#mOk');pg.wait_for_timeout(100)
    ok('sin red y copiado como texto: sigue pendiente','4 sin subir' in T('#answeredInfo'),T('#answeredInfo').split('\n')[0]+' | '+T('#cloudInfo'))
    pg.click('#btnSync');pg.wait_for_selector('#modal.on');ok('botón sin red: avisa',T('#mText').startswith('❌') and '24 respuestas' in T('#mText'),T('#mText').replace('\n',' '));pg.click('#mOk')
    red['ok']=True;n=len(red['puts']);pg.clock.run_for(61000);pg.wait_for_timeout(500);ok('reintento al minuto',len(red['puts'])>n and len(red['puts'][-1]['answers'])==24,T('#cloudInfo'))
    n=len(red['puts']);pg.clock.run_for(180000);pg.wait_for_timeout(300);ok('sin nada pendiente no gasta datos',len(red['puts'])==n)
    red['cod']=401;pg.click('#btnSync');pg.wait_for_selector('#modal.on');ok('clave caducada: lo dice','caducó' in T('#mText'),T('#mText').replace('\n',' ')[:90]);pg.click('#mOk');red['cod']=200
    ok('tras fallar no marca como subido de más',pg.evaluate('S.nube')==24 and pg.evaluate('S.subidas')==24)
    # solo una nota
    n=len(red['puts']);pg.evaluate("S.notas={[S.answers[0].cid]:{t:'prueba',at:1}};S.notasDirty=true;saveSession()");pg.evaluate("go('home')");pg.wait_for_timeout(500);ok('una nota sola también sube',len(red['puts'])==n+1 and len(red['puts'][-1]['notas'])==1)
    # mazo nuevo que ya incluye lo respondido
    E=pg.evaluate('S.exportId');info['v']={'export_id':'nuevo','created':int(time.time()*1000)+10**10,'deck':'MIR','n':340,'mb':9,'aplicadas':{E:24}}
    pg.click('#btnSync');pg.wait_for_selector('#modal.on');ok('botón: avisa del mazo nuevo','Actualizar mazo' in T('#mText'));pg.click('#mOk')
    info['v']['aplicadas']={E:10};pg.click('#btnSync');pg.wait_for_selector('#modal.on');ok('mazo sin sus repasos: no lo ofrece','Actualizar mazo' not in T('#mText'));pg.click('#mOk')
    # deshacer durante el estudio
    pg.evaluate("study('Neumologia')");resp(1);pg.evaluate('undo()');pg.wait_for_timeout(100);ok('deshacer la última sigue funcionando',pg.evaluate('S.answers.length')==24)
    json.dump(red['puts'][-1],open(W+'/repasos.json','w'))
    ok('sin errores JS',not [e for e in err if 'sandboxed' not in e],err[:3]);ok('sin desborde',pg.evaluate('document.documentElement.scrollWidth')<=375)
    b.close()
finally: sv.kill()
print('FALLOS:',mal)
