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
 ('ApplicationFrameHost.exe','WhatsApp','whatsapp'),('claude.exe','Claude','ok'),('explorer.exe','','distraccion'),('explorer.exe','Program Manager','distraccion'),('explorer.exe','Descargas','ok'),('Taskmgr.exe','Administrador de tareas','ok'),('chrome.exe','El Comercio - Noticias','distraccion'),('chrome.exe','Campus AMIR','ok'),('chrome.exe','Pilates en Miramar','distraccion'),('steam.exe','Steam','distraccion'),('Spotify.exe','Jazz','ok')]:
    assert K(e,t)==r,(e,t,K(e,t))
assert n.clasificar('claude.exe','Claude',cfg,True)=='distraccion' and n.clasificar('chrome.exe','x - Claude',cfg,True)=='distraccion' and n.clasificar('WhatsApp.exe','',cfg,True)=='whatsapp' and n.clasificar('Taskmgr.exe','',cfg,True)=='ok'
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
w.addonManager=types.SimpleNamespace(addonConfigDefaults=lambda m:json.load(open(A+'/modo_concentracion/config.json')),getConfig=lambda m:None);aqt.mw=w;w.state='review';ST=[];w.moveToState=lambda x:(ST.append(x),setattr(w,'state',x));w.col=None;w.resize(900,600);w.show()
import modo_concentracion as mc
inf=[];mc.showInfo=lambda x,**k:inf.append(x);mc.tooltip=lambda *a,**k:None;ab=[];mc.openLink=ab.append
F=[None,'anki','Anki',True];mini=[];mc.ventanas.delante=lambda:tuple(F);mc.ventanas.minimizar=mini.append;tr=[];mc.ventanas.existe=bool;mc.ventanas.traer=lambda h:(tr.append(h),True)[1]
R=[1000.0];mc.time=types.SimpleNamespace(time=lambda:R[0])
def av(k):
    for _ in range(k): R[0]+=1;mc._tick()
NR=[0];mc.conteo.respuestas=lambda *a:NR[0];mc._leer_pos=lambda:None;mc._guardar_pos=lambda:None;mc._S['pos']=None;mc.empezar(120,True,cfg['musica'][0][1],False);assert ab;R[0]+=100;mc._cuenta();NR[0]=1;mc._ensuciar();mc.conteo.resumen=lambda *a:None;av(3);assert mc._S['barra'].m.text()=='En esta sesión: 1'
F[:]=[7,'claude.exe','Claude',False];av(2);F[:]=[9,'chrome.exe','Inicio / X - Google Chrome',False];av(3)
b=mc._S['barra'];print('barra:',b.t.text(),b.m.text());b.grab().save('/tmp/w/barra1.png');av(3);assert mini==[9] and tr==[7],(mini,tr)
F[:]=[11,'WhatsApp.exe','Llamada',False];av(2);assert b.w.isVisible();b.grab().save('/tmp/w/barra2.png')
F[:]=[7,'claude.exe','Claude',False];R[0]=1000+3310;av(1);assert b.d.isVisible();b.grab().save('/tmp/w/barra3.png')
R[0]=1000+7201;av(1);assert mc._S['s'] is None and inf;print(inf[-1])
# --- versión 2: solo Anki + ventanita de WhatsApp
V=[];mc.ventanas.buscar_whatsapp=lambda:33;mc.ventanas.ventanita=lambda h,a,x,y,z:V.append((h,x,y));sol=[];mc.ventanas.soltar=sol.append;P=[];mc.askUser=lambda *a,**k:(P.append(a[0]),True)[1]
F[:]=[None,'anki','Anki',True];mini.clear();tr.clear();mc.empezar(25,True,None,True);av(2);assert w.isMaximized()
F[:]=[7,'claude.exe','Claude',False];av(6);assert mini==[7] and tr==[int(w.winId())],(mini,tr)          # Claude también vuelve en «solo Anki»
F[:]=[5,'explorer.exe','Program Manager',False];w.showMinimized();mini.clear();av(6);assert mini==[] and w.isMaximized()
F[:]=[1,'anki','Anki',True];w.showMinimized();av(6);assert mini==[] and w.isMaximized()   # Windows dice que Anki sigue delante, pero está minimizado
   # minimizar Anki → vuelve
F[:]=[None,'anki','Anki',True];mc._S['barra'].a.click();assert V[-1]==(33,460,560) and mc._S['wa_h']==33;av(2);b=mc._S['barra'];print(b.a.text(),'|',b.m.text());b.grab().save('/tmp/w/b4.png')
F[:]=[33,'WhatsApp.exe','WhatsApp',False];av(181);assert sol==[33] and mc._S['wa_h'] is None               # a los 3 min se cierra sola
F[:]=[None,'anki','Anki',True];av(1);print(b.a.text());b.grab().save('/tmp/w/b5.png');nv=len(V);b.a.click();assert P and len(V)==nv+1;av(290);assert mc._S['wa_h']==33;av(15);assert mc._S['wa_h'] is None
av(620);F[:]=[33,'WhatsApp.exe','WhatsApp',False];nv=len(V);av(2);assert len(V)==nv+1;b.a.click();assert mc._S['wa_h'] is None     # desde una notificación
F[:]=[None,'anki','Anki',True];av(1);mc._terminar(False)
# sin la aplicación: navegador
mc.ventanas.buscar_whatsapp=lambda:None;mc.ventanas.hay_whatsapp=lambda:False;mc.empezar(25,True,None,True);mc._S['barra'].a.click();assert ab[-1]=='https://web.whatsapp.com';mc._terminar(False);print('versión 2 bien')
# --- versión 4: aviso de pausa
_ss=mc.QTimer.singleShot;mc.QTimer.singleShot=lambda ms,f:f();AV=[];mc._aviso_pausa=lambda n:AV.append(n)
mc._S.update(seguidas=0,siguiente_aviso=None,ultima_tarjeta=R[0])
for _ in range(249): mc._cuenta()
assert AV==[];mc._cuenta();assert AV==[250],AV
for _ in range(49): mc._cuenta()
assert AV==[250];mc._cuenta();assert AV==[250,300],AV
R[0]+=21*60;mc._cuenta();assert mc._S['seguidas']==1
s=mc.nucleo.Sesion(cfg,0,120);s.pausa(100,720);assert s.desc==(100,820) and s.fin==7200+720-600,s.fin
mc.QTimer.singleShot=_ss;print('pausa bien')
# error interno → se apaga solo
mc.empezar(25,True);mc.ventanas.delante=lambda:1/0;av(6);assert mc._S['s'] is None and 'apagado por un error' in inf[-1]
mc.ventanas.delante=lambda:tuple(F);mc.empezar(25,True);mc._cierre();assert mc._S['s'] is None
mc.ventanas.ES_WINDOWS=True
def foto():
    d=[x for x in app.topLevelWidgets() if isinstance(x,QDialog) and x.isVisible()][0];d.grab().save('/tmp/w/dlg.png');d.reject()
QTimer.singleShot(300,foto);mc._dialogo();print(open(A+'/modo_concentracion/user_files/sesiones.json').read()[:400])

# --- versión 5: pausa corta (reloj parado) y cuenta atrás
s=n.Sesion(cfg,0,120);t,o=corre(s,0,'ok',600);q=s.queda(600);assert s.pausa_corta(600) and s.estado(700)=='pausa' and s.queda(700)==200 and s.pasada(960)==60
assert s.paso(800,'distraccion')[0]=='nada';s.pausa_corta(960);assert s.queda(960)==300;s.reanudar(1000);assert s.queda(1000)==q and s.estado(1000)=='estudio' and s.fin==7600 and s.r['pausas']==1 and s.r['seg_pausa']==400
s=n.Sesion(cfg,0,25);s.abrir_whatsapp(10);s.pausa_corta(60);assert s.estado(99999)=='pausa';s.reanudar(360);assert s.wa_hasta==490
R[0]=9e5;F[:]=[None,'anki','Anki',True];mc._S['pos']=None;D={'nombre':'Neumologia','quedan':270,'hechas':30,'total_quedan':916,'total_hechas':30,'es_total':False};mc.conteo.resumen=lambda *a:dict(D)
w.state='review';mc.empezar(120,True,None,True);b=mc._S['barra'];av(2);assert b.q.text()=='270' and b.h.text()=='30 hechas' and '300' in b.qt.text();app.processEvents();b.adjustSize();b.grab().save('/tmp/w/v5a.png')
q=mc._S['s'].queda(R[0]);b.pa.click();assert w.state=='overview';F[:]=[9,'chrome.exe','X',False];mini.clear();av(100);assert mini==[] and b.v.isVisible();b.adjustSize();b.grab().save('/tmp/w/v5b.png')
av(260);assert 'Se acabó' in b.m.text();b.adjustSize();b.grab().save('/tmp/w/v5c.png');F[:]=[None,'anki','Anki',True];b.v.click();assert w.state=='review' and abs(mc._S['s'].queda(R[0])-q)<1
D.update(quedan=269,hechas=31);mc._ensuciar();av(1);assert b.q.text()=='269';mc._terminar(False);print(inf[-1]);print('versión 5 bien')
# --- versión 7: modo bloques con Claude
kb=lambda e,t:n.clasificar(e,t,cfg,False,True)
for e,t,r in [('claude.exe','Claude','ok'),('chrome.exe','Estudio - Claude - Google Chrome','ok'),('chrome.exe','Entrenamiento de imágenes - Google Chrome','ok'),('msedge.exe','manual.pdf - Microsoft Edge','ok'),('chrome.exe','Zelda - YouTube','distraccion'),('chrome.exe','X - PDF','distraccion'),
 ('explorer.exe','Descargas','ok'),('explorer.exe','Program Manager','distraccion'),('steam.exe','Steam','distraccion'),('AlbionOnline.exe','Albion','distraccion'),('Acrobat.exe','x','ok'),('WhatsApp.Root.exe','WhatsApp','whatsapp'),('SnippingTool.exe','Recortes','ok')]: assert kb(e,t)==r,(e,t,kb(e,t))
import tempfile;D7=tempfile.mkdtemp();mc._uf=D7;BL=mc.bloques.Bloques
s=n.Sesion(cfg,0,150);assert s.desc==(4200,4800);s.pausa_corta(600);assert s.activo(700)==600;s.reanudar(900);assert s.activo(1000)==700 and s.activo(4500+600)==4200,(s.activo(5100))
s=n.Sesion(cfg,0,0);assert s.estado(1e6)=='estudio' and s.activo(3600)==3600 and s.desc is None
R[0]=1798000000.0;F[:]=[50,'claude.exe','Claude',False];CL=[50];mx=[];mc.ventanas.buscar_claude=lambda:CL[0];mc.ventanas.abrir_claude=lambda:(CL.__setitem__(0,50),True)[1];mc.ventanas.maximizar=mx.append
CJ=[];RS=[True];mc._caja=lambda x,a,b=None:(CJ.append(x),RS[0])[1];_ss=mc.QTimer.singleShot;mc.QTimer.singleShot=lambda ms,f:f()
tr.clear();mini.clear();mc.empezar(150,True,None,False,4);b=mc._S['barra'];assert tr[-1]==50 and mx==[50];av(1500)
assert b.q.text()=='Bloque 1' and b.qt.text()=='de 4' and b.m.text()=='Este bloque: 25:00 de 35 min',b.m.text()
def foto(f): app.processEvents();b.adjustSize();b.grab().save('/tmp/w/'+f)
foto('b7a.png');av(840);assert '4 min de más' in b.m.text(),b.m.text();foto('b7b.png')
F[:]=[9,'chrome.exe','Inicio / X - Google Chrome',False];tr.clear();mini.clear();av(6);assert mini==[9] and tr==[50],(mini,tr)
F[:]=[50,'claude.exe','Claude',False];b.ok.click();assert b.q.text()=='Bloque 2' and b.h.text()=='1 hecho' and mc._S['b'].en_este(mc._S['s'].activo(R[0]))==0
av(5);b.me.click();assert b.q.text()=='Bloque 1' and mc._S['b'].en_este(mc._S['s'].activo(R[0]))==2351,mc._S['b'].en_este(mc._S['s'].activo(R[0]));b.ok.click()
b.pa.click();av(200);b.v.click();av(60);assert b.m.text().startswith('Este bloque: 1:0'),b.m.text();foto('b7c.png')
mc._terminar(False);print(CJ[-1]);assert 'Te quedan 3' in CJ[-1]
mc.empezar(0,True,None,False,4);b=mc._S['barra'];av(10);assert b.q.text()=='Bloque 2' and b.t.text()=='0:10' and b.m.text()=='Este bloque: 1:10',(b.t.text(),b.m.text());foto('b7d.png')      # sigue el bloque a medias
for i in range(3): av(1800);b.ok.click()
assert mc._S['s'] is None and '¡Bloques terminados!' in CJ[-1];print(CJ[-1])
R[0]+=86400;mc.empezar(25,True,None,False,2);av(1501);assert mc._S['s'] is not None and 'Llevas 0 de 2' in CJ[-1];RS[0]=False;av(1801);assert mc._S['s'] is None
RS[0]=True;mc.QTimer.singleShot=_ss
F[:]=[None,'anki','Anki',True];mc.empezar(25,True,None,True);assert mc._S['b'] is None;b=mc._S['barra'];av(1);assert not b.ok.isVisible();mc._terminar(False)
def foto2():
    d=[x for x in app.topLevelWidgets() if isinstance(x,QDialog) and x.isVisible()][0];c=d.findChildren(QComboBox);c[0].setCurrentIndex(1);app.processEvents();d.grab().save('/tmp/w/dlg7.png');print([c[1].itemText(i) for i in range(c[1].count())],c[1].currentText());d.reject()
QTimer.singleShot(300,foto2);mc._dialogo();print('versión 7 bien')
