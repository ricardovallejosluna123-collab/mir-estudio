"""Página «Revisa tus tarjetas»: las del rescate, con botones para aprobar o pedir un cambio."""
import json,re,os,shutil,html
import muestra1 as m
O='/home/claude/pub/resc';shutil.rmtree(O,ignore_errors=True);os.makedirs(O+'/img')
def im(x):
    for f in set(re.findall(r'src="([^"]+)"',x)):
        shutil.copy('/home/claude/mir-estudio/media/'+f,f'{O}/img/{f}')
    return re.sub(r'src="([^"]+)" style="[^"]*"',r'src="img/\1" alt="Imagen de la tarjeta"',re.sub(r'src="([^"]+)">',r'src="\1" style="">',x))
as_=lambda d:re.sub(r'^\d+ ','',d.split('::')[1]) if '::' in d else d
C=[];K=[k for k in range(30) if k not in m.RESERVA]
for k,r in zip(K,m.R): C.append(dict(id=f't{k:02d}',tipo='Rescatada',mazo=as_(r[3]),f=im(r[0]),b=im(r[1]),antes=re.sub('<[^>]+>','',m.T[k]['preg']),fallos=m.T[k]['fallos']))
for i,r in enumerate(m.H): C.append(dict(id=f'n{i+1}',tipo='Nueva',mazo=as_(r[3]),f=r[0],b=r[1],antes='',fallos=0))
R=[dict(q=re.sub('<[^>]+>','',m.T[k]['preg']),por=v) for k,v in m.RESERVA.items()]
j=json.dumps(dict(c=C,r=R),ensure_ascii=False).replace('<','\\u003c')
open(O+'/index.html','w').write(open('plantilla.html').read().replace('/*DATOS*/',j));print(len(C),len(R),len(os.listdir(O+'/img')))
