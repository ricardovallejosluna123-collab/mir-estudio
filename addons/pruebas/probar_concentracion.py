"""Reglas con reloj simulado + la interfaz real de aqt con ventanas simuladas."""
import sys,os,json,types,time
os.environ['QT_QPA_PLATFORM']='offscreen'
A=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,A)
cfg=json.load(open(A+'/modo_concentracion/config.json'))
from importlib import util
sp=util.spec_from_file_location('nuc',A+'/modo_concentracion/nucleo.py');n=util.module_from_spec(sp);sp.loader.exec_module(n)
K=lambda e,t:n.clasificar(e,t,cfg)
for e,t,r in [('chrome.exe','Inicio / X - Google Chrome','distraccion'),('chrome.exe','Zelda lofi - YouTube - Google Chrome','distraccion'),('msedge.exe','Claude AI review - YouTube','distraccion'),
 ('chrome.exe','Estudio MIR: bloques del día - Claude - Google Chrome','ok'),('chrome.exe','(3) WhatsApp - Google Chrome','whatsapp'),('WhatsApp.exe','WhatsApp','whatsapp'),('WhatsApp.Root.exe','','whatsapp'),
 ('ApplicationFrameHost.exe','WhatsApp','whatsapp'),('claude.exe','Claude','ok'),('explorer.exe','','ok'),('chrome.exe','El Comercio - Noticias','distraccion'),('chrome.exe','Campus AMIR','ok'),('chrome.exe','Pilates en Miramar','distraccion'),('steam.exe','Steam','distraccion'),('Spotify.exe','Jazz','ok')]:
    assert K(e,t)==r,(e,t,K(e,t))
def corre(s,t,clase,seg):
    o=[]
    for _ in range(seg): t+=1;o.append(s.paso(t,clase)[0])
    return t,o
s=n.Sesion(cfg,0,120);assert s.desc==(3300,3900) and s.queda(0)==3300
t,o=corre(s,0,'distraccion',5);assert o[:4]==['aviso']*4 and o[4]=='volver',o
t,o=corre(s,t,'whatsapp',185);assert o[178]=='whatsapp' and 'volver' in o and o.count('volver')==1,(o.index('aviso'),o.count('volver'));print('WhatsApp dura',o.count('whatsapp'),'s; luego avisa')
t,o=corre(s,t,'whatsapp',10);assert 'whatsapp' not in o
s.ampliar_whatsapp(t);t,o=corre(s,t,'whatsapp',300);assert o.count('whatsapp')>=298,o.count('whatsapp')
t,o=corre(s,t,'ok',620);t,o=corre(s,t,'whatsapp',5);assert o==['whatsapp']*5
s.pase_musica(t);t,o=corre(s,t,'distraccion',89);assert set(o)=={'nada'};t,o=corre(s,t,'distraccion',8);assert 'volver' in o
t=3301;assert s.estado(t)=='descanso' and s.paso(t,'distraccion')[0]=='nada';s.acabar_descanso(3500);assert s.estado(3501)=='estudio' and s.fin==6800,s.fin
assert s.estado(6800)=='fin';assert n.Sesion(cfg,0,25).desc is None
print('reglas bien',s.r)
# interfaz real
import aqt
from aqt.qt import *
app=QApplication([]);w=QMainWindow();menu=w.menuBar().addMenu('Herramientas');w.form=types.SimpleNamespace(menuTools=menu)
w.addonManager=types.SimpleNamespace(addonConfigDefaults=lambda m:json.load(open(A+'/modo_concentracion/config.json')),getConfig=lambda m:None);aqt.mw=w;w.resize(900,600);w.show()
import modo_concentracion as mc
inf=[];mc.showInfo=lambda x,**k:inf.append(x);mc.tooltip=lambda *a,**k:None;ab=[];mc.openLink=ab.append
F=[None,'anki','Anki',True];mini=[];mc.ventanas.delante=lambda:tuple(F);mc.ventanas.minimizar=mini.append;tr=[];mc.ventanas.traer=lambda h:(tr.append(h),True)[1]
R=[1000.0];mc.time=types.SimpleNamespace(time=lambda:R[0])
def av(k):
    for _ in range(k): R[0]+=1;mc._tick()
mc.empezar(120,True,cfg['musica'][0][1]);assert ab;R[0]+=100;mc._cuenta();av(3);assert mc._S['barra'].m.text()=='1 tarjetas'
F[:]=[7,'claude.exe','Claude',False];av(2);F[:]=[9,'chrome.exe','Inicio / X - Google Chrome',False];av(3)
b=mc._S['barra'];print('barra:',b.t.text(),b.m.text());b.grab().save('/tmp/w/barra1.png');av(3);assert mini==[9] and tr==[7]
F[:]=[11,'WhatsApp.exe','WhatsApp',False];av(2);assert b.w.isVisible();b.grab().save('/tmp/w/barra2.png')
F[:]=[7,'claude.exe','Claude',False];R[0]=1000+3310;av(1);assert b.d.isVisible();b.grab().save('/tmp/w/barra3.png')
R[0]=1000+7201;av(1);assert mc._S['s'] is None and inf;print(inf[-1])
# error interno → se apaga solo
mc.empezar(25,True);mc.ventanas.delante=lambda:1/0;av(6);assert mc._S['s'] is None and 'apagado por un error' in inf[-1]
mc.ventanas.delante=lambda:tuple(F);mc.empezar(25,True);mc._cierre();assert mc._S['s'] is None
mc.ventanas.ES_WINDOWS=True
def foto():
    d=[x for x in app.topLevelWidgets() if isinstance(x,QDialog) and x.isVisible()][0];d.grab().save('/tmp/w/dlg.png');d.reject()
QTimer.singleShot(300,foto);mc._dialogo();print(open(A+'/modo_concentracion/user_files/sesiones.json').read()[:400])
