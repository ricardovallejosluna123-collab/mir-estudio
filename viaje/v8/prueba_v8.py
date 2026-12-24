import subprocess,time,shutil,json
from playwright.sync_api import sync_playwright
V='/home/claude/mir-estudio/viaje/v8/'
sv=subprocess.Popen(['python3','-m','http.server','8765','-d','srv'],stdout=-3,stderr=-3);time.sleep(1)
ok=lambda n,c,x='':print('✅' if c else '❌',n,x)
try:
  with sync_playwright() as p:
    b=p.chromium.launch();cx=b.new_context(viewport={'width':375,'height':667},device_scale_factor=2,service_workers='block',locale='es-PE',timezone_id='America/Lima')
    pg=cx.new_page();err=[];pg.on('pageerror',lambda e:err.append(str(e)));pg.clock.install(time='2026-12-27T11:00:00-05:00')
    U='http://localhost:8765/index.html';pg.goto(U);pg.set_input_files('#file','mazo.json');pg.wait_for_selector('#decks .dk')
    T=lambda s:pg.inner_text(s)
    def resp(n,e=3,seg=8):
      for _ in range(n):
        pg.clock.run_for(seg*1000);pg.evaluate('showAnswer()');pg.evaluate(f'answer({e})');pg.evaluate('new Promise(r=>{const t=DB.db.transaction("kv").objectStore("kv").get("cloud");t.onsuccess=r})')
    # v7 a medias
    pg.click('#decks .dk:has-text("Cardiologia")');resp(12);n7=pg.evaluate('S.answers.length')
    # actualizar a v8 conservando el progreso
    shutil.copy(V+'index.html','srv/index.html');pg.goto(U);pg.wait_for_selector('#decks .dk')
    ok('v7→v8 conserva respuestas',n7==12 and pg.evaluate('S.answers.length')==12)
    pg.screenshot(path='shots/home.png',full_page=True)
    print('   ',T('#btnStudy'))
    pg.click('#decks .dk:has-text("Cardiologia")')
    a=T('#cLeft');ok('quedan/hechas',a=='quedan 105 · 12 hechas',a+' | '+T('#cAsig'))
    resp(1,1);ok('la fallada no se descuenta',T('#cLeft')=='quedan 105 · 12 hechas',T('#cLeft'))
    resp(1);ok('la acertada sí',T('#cLeft')=='quedan 104 · 13 hechas',T('#cLeft'))
    pg.evaluate('undo()');pg.wait_for_timeout(50);ok('al deshacer vuelve',T('#cLeft')=='quedan 105 · 12 hechas',T('#cLeft'))
    resp(6);pg.clock.run_for(5000);pg.screenshot(path='shots/estudio.png')
    # pausa
    t0=pg.evaluate('cDay().total_s');s0=T('#timer');pg.click('#btnPause');pg.clock.run_for(100000);pg.screenshot(path='shots/pausa.png')
    ok('cuenta atrás de la pausa',T('#pTime') in('3:20','3:21'),T('#pTime'));print('   ',T('#pInfo').replace('\n',' | '))
    pg.click('#pMore');ok('+5 min',T('#pTime')=='8:20',T('#pTime'));pg.clock.run_for(530000);ok('pasada',T('#pTime') in('+0:30','+0:29') and T('#pTitle')=='Se acabó la pausa',T('#pTime'))
    pg.keyboard.press('Enter') if False else None
    pg.click('#pGo');ok('el reloj no contó la pausa',pg.evaluate('cDay().total_s')-t0<2 and abs(int(T('#timer'))-int(s0))<=1,f"{pg.evaluate('cDay().total_s')-t0:.1f}s timer {s0}->{T('#timer')}")
    ok('pausa ≥ 10 min: tramo nuevo y racha a 0',pg.evaluate('C.ses')<2 and pg.evaluate('racha().n')==0)
    # app en segundo plano durante la pausa
    pg.click('#btnPause');x=pg.evaluate('current.shownAt');pg.evaluate("Object.defineProperty(document,'hidden',{get:()=>window._h,configurable:true});window._h=true;document.dispatchEvent(new Event('visibilitychange'))");pg.clock.run_for(60000);pg.evaluate("window._h=false;document.dispatchEvent(new Event('visibilitychange'))");pg.clock.run_for(1000);pg.click('#pGo')
    d=pg.evaluate('current.shownAt')-x;ok('bloquear el iPhone en pausa no descuenta doble',60000<=d<=62500,d)
    # aviso cada 100
    pg.evaluate("$('cada').value='100';$('cada').onchange();study(null)");resp(99,3,3);ok('99: sin aviso',not pg.evaluate("$('modal').classList.contains('on')"))
    n0=pg.evaluate('S.answers.length');resp(1,3,3);pg.wait_for_timeout(50);ok('100: aviso',pg.evaluate("$('modal').classList.contains('on')"),T('#mText')[:40]);pg.screenshot(path='shots/aviso.png')
    pg.evaluate('answer(3)');ok('con el aviso no se responde sola',pg.evaluate('S.answers.length')==n0+1)
    pg.click('#mCancel');pg.wait_for_timeout(50);resp(49,3,3);q1=pg.evaluate("$('modal').classList.contains('on')")
    if not pg.evaluate('!!current'):pg.evaluate('study(null)')
    resp(1,3,3);pg.wait_for_timeout(50);ok('sigo: avisa 50 después',not q1 and pg.evaluate("$('modal').classList.contains('on')"),pg.evaluate('racha().n'))
    pg.click('#mOk');pg.wait_for_timeout(50);ok('acepta: 12 min',pg.evaluate('!!P') and T('#pTime') in('12:00','11:59'),T('#pTime'));pg.click('#pOut');ok('salir a mazos',pg.evaluate("$('home').classList.contains('on')") and not pg.evaluate('!!P'))
    # terminar todo: resto con fallos
    pg.evaluate("$('cada').value='0';$('cada').onchange();study(null)")
    i=0
    while pg.evaluate('!!current') and i<1500:
      i+=1;resp(1,1 if i%9==0 else 3,2)
      if pg.evaluate("$('modal').classList.contains('on')"):pg.click('#mCancel');pg.wait_for_timeout(20)
    ok('termina el mazo',pg.evaluate("$('finished').classList.contains('on') && cuenta().q===0"),f"{pg.evaluate('S.answers.length')} respuestas");pg.screenshot(path='shots/fin.png')
    json.dump(pg.evaluate('resultsPayload()'),open('repasos.json','w'));print('errores JS:',[e for e in err if 'sandboxed' not in e])
    ov=pg.evaluate('document.documentElement.scrollWidth');ok('sin desborde a 375 px',ov<=375,ov)
    b.close()
finally: sv.kill()
