"""Prueba del envío al widget: Anki real (aqt, sin pantalla) + GitHub simulado.
Uso: xvfb-run -a python3 addons/pruebas/probar_widget.py"""
import base64,json,os,shutil,sys,tempfile,threading,time
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
AQUI=os.path.dirname(os.path.abspath(__file__))
G=dict(refs={},obj={},n=0,log=[])
class H(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def out(self,c,b):
        b=b if isinstance(b,bytes) else json.dumps(b).encode();self.send_response(c);self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b)
    def do_GET(self):
        G['log'].append('GET '+self.path)
        assert self.headers['Authorization']=='Bearer clave'
        if self.path.endswith('pronostico.json?ref=widget'):
            c=G['refs'].get('widget');return self.out(200,G['obj'][G['obj'][c]['tree']]['tree'][0]['content'].encode()) if c else self.out(404,{})
        if '/contents/repasos' in self.path:return self.out(200,[])
        return self.out(200,{'private':True})
    def body(self):return json.loads(self.rfile.read(int(self.headers['Content-Length'])))
    def do_POST(self):
        b=self.body();G['log'].append('POST '+self.path)
        if self.path.endswith('/git/refs'):G['refs'][b['ref'].split('/')[-1]]=b['sha'];return self.out(201,{})
        G['n']+=1;s=f"sha{G['n']}";G['obj'][s]=b;self.out(201,{'sha':s})
    def do_PATCH(self):
        b=self.body();r=self.path.split('/')[-1];G['log'].append('PATCH '+r)
        if r not in G['refs']:return self.out(422,{})
        G['refs'][r]=b['sha'];self.out(200,{})
srv=ThreadingHTTPServer(('127.0.0.1',0),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
def visto():
    c=G['refs'].get('widget');return json.loads(G['obj'][G['obj'][c]['tree']]['tree'][0]['content']) if c else None
base=tempfile.mkdtemp();ad=base+'/addons21/anki_viaje';shutil.copytree(AQUI+'/../anki_viaje',ad)
p=ad+'/nube.py';s=open(p).read().replace('https://api.github.com/repos/',f'http://127.0.0.1:{srv.server_port}/repos/');open(p,'w').write(s)
os.makedirs(ad+'/user_files',exist_ok=True);json.dump({'repo':'x/y','key':'clave','auto':False},open(ad+'/user_files/nube.json','w'))
import aqt
from aqt.profiles import ProfileManager
from pathlib import Path
pm=ProfileManager(Path(base));pm.setupMeta();pm.setLang('es') if hasattr(pm,'setLang') else 0
pm.create('Prueba');pm.openProfile('Prueba') if False else None
app=aqt._run(['anki','-b',base,'-p','Prueba'],exec=False)
from aqt import mw
def espera(f,t=40):
    t0=time.time()
    while time.time()-t0<t:
        app.processEvents();time.sleep(.02)
        if f():return True
    return False
assert espera(lambda:mw.col and mw.state=='deckBrowser'),mw.state
import anki_viaje as V
col=mw.col;d=col.decks.id('MIR::03 Cardio');nt=col.models.current()
for i in range(40):
    n=col.new_note(nt);n.fields[0]=str(i);n.fields[1]='b';col.add_note(n,d)
V.mandar_widget();assert espera(lambda:visto());a=visto();print('1 al abrir   ',a['dias'][:2],a['hecho'])
espera(lambda:not V._widget_ocupado,3)
k=len(G['log']);V.mandar_widget();espera(lambda:False,1);assert len(G['log'])==k;print('2 sin cambios no llama a GitHub')
col.decks.select(d)
for i in range(5):
    q=col.sched.get_queued_cards().cards[0];c=col.get_card(q.card.id);c.start_timer()
    from anki.scheduler.v3 import CardAnswer
    col.sched.answer_card(col.sched.build_answer(card=c,states=q.states,rating=CardAnswer.EASY))
V.mandar_widget();espera(lambda:not V._widget_ocupado,10);b=visto();print('3 tras repasar',b['dias'][:2],'quedan',b['quedan_hoy']);assert b['ultimo_repaso']>a['ultimo_repaso']
q=col.sched.get_queued_cards().cards[0];c=col.get_card(q.card.id);c.start_timer();col.sched.answer_card(col.sched.build_answer(card=c,states=q.states,rating=CardAnswer.AGAIN))
t=time.time();V._widget_al_cerrar();x=visto();print('4 al cerrar   ',x['dias'][:2],round(time.time()-t,2),'s');assert x['ultimo_repaso']>b['ultimo_repaso']
viejo={**V.pronostico.contar(col),'ultimo_repaso':1};assert V.nube.subir_pronostico(V.nube.leer(V.NUBE),viejo) is False;assert visto()==x;print('5 un equipo atrasado no pisa la cuenta nueva')
srv.shutdown();srv.server_close();V._widget_guardar({});t=time.time();V._widget_al_cerrar();print('6 sin red cierra en',round(time.time()-t,2),'s')
print('menú:',[a.text() for a in mw.form.menuTools.actions() if 'widget' in a.text()]);print('TODO OK');os._exit(0)
