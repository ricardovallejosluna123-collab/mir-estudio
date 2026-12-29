# -*- coding: utf-8 -*-
"""Construye los 2 archivos de la auditoría para «Importar archivos de Claude» y los prueba en una copia de su colección."""
import sys,json,csv,re,os,shutil,collections;sys.path[:0]=['/home/claude/mir-estudio/addons/importador_claude','/home/claude']
from anki.collection import Collection
from anki.notes import NoteId
R='/home/claude/mir-estudio/';O='/mnt/user-data/outputs/anki/'
W='/home/claude/w4/';shutil.rmtree(W,ignore_errors=True);os.makedirs(W+'collection.media')
U='/mnt/user-data/uploads/Anki2/Usuario 1/collection.anki2'
for s in('','-wal'):shutil.copy(U+s,W+'collection.anki2'+s)
col=Collection(W+'collection.anki2')
import nucleo
OCULTA=re.compile(r'<div class="auditoria-mir"[^>]*>.*?</div>',re.S)
op=json.load(open('opciones.json'));re_=json.load(open('rehechas.json'))
hechas={z['origen'] for z in re_}
N1,N2=[],[];info={}
def fila(nid,f,b,extra):
    n=col.get_note(NoteId(int(nid)));cs=n.cards();info[int(nid)]=(n,cs)
    assert n.note_type()['name']=='Basic' and len(n.fields)==2 and len(cs)==1,(nid,n.note_type()['name'],len(n.fields),len(cs))
    did=cs[0].odid or cs[0].did
    t=[x for x in n.tags if x!='auditoria::pendiente']+[extra]
    N1.append([n.guid,f,b,' '.join(t),col.decks.name(did)])
for nid,v in op.items():
    if int(nid) in hechas:continue
    n=col.get_note(NoteId(int(nid)));assert n.fields[0]==v['antes'],nid
    fila(nid,v['despues'],OCULTA.sub('',n.fields[1]),'auditoria_29dic')
for z in re_:
    if not z['nueva']:fila(z['origen'],z['frente'],z['dorso'],'auditoria_29dic')
    else:
        n=col.get_note(NoteId(z['origen']));c=n.cards()[0];t=[x for x in n.tags if x not in('auditoria::pendiente','marked','leech')]+['auditoria_29dic']
        N2.append([z['frente'],z['dorso'],' '.join(t),col.decks.name(c.odid or c.did)])
def esc(p,cab,filas):
    with open(p,'w',encoding='utf-8',newline='') as f:
        f.write(cab);csv.writer(f,delimiter='\t',lineterminator='\n').writerows(filas)
A=O+'anki_AUDITORIA_29dic.txt';B=O+'anki_AUDITORIA_29dic_nuevas.txt'
esc(A,'#separator:tab\n#html:true\n#notetype:Basic\n#guid column:1\n#deck column:5\n#tags column:4\n',N1)
esc(B,'#separator:tab\n#html:true\n#notetype:Basic\n#deck column:4\n#tags column:3\n',N2)
print('archivo 1:',len(N1),'· archivo 2:',len(N2))
# --- prueba ---
foto=lambda:{r[0]:r[1:] for r in col.db.execute('select id,nid,did,type,queue,due,ivl,factor,reps,lapses,odid,data from cards')}
flds=lambda:{r[0]:(r[1],r[2]) for r in col.db.execute('select id,flds,tags from notes')}
c0,f0=foto(),flds()
med=R+'media/'
imgs=sorted(set(nucleo.imagenes_de(A.replace('x','x')))|set(re.findall(r'src="+([^"]+)"',open(A).read()+open(B).read())))
falta=[i for i in imgs if not os.path.exists(med+i)]
print('imágenes citadas',len(imgs),'no en el repo',falta)
for p in(A,B):
    _,r=nucleo.importar(col,p);print(os.path.basename(p),r)
print('suspendidas de más',nucleo.suspender_marcadas(col),'mazos',nucleo.unificar_mazos(col))
c1,f1=foto(),flds()
print('tarjetas viejas con algo cambiado (mazo, fechas, repasos):',sum(c0[k]!=c1[k] for k in c0),'· nuevas:',len(c1)-len(c0),[c1[k][3] for k in c1 if k not in c0])
cam={k for k in f0 if f0[k]!=f1[k]};print('notas cambiadas',len(cam),'= previstas',cam==set(info))
pal=lambda s:re.findall(r'\w+',re.sub('<[^>]+>',' ',s))
mal=[k for k in cam if k not in hechas and pal(OCULTA.sub('',f0[k][0].replace('\x1f',' ')))!=pal(f1[k][0].replace('\x1f',' '))];print('texto alterado en las 105:',len(mal))
menos=[k for k in cam if k not in hechas and set(re.findall(r'src="([^"]+)"',f0[k][0]))-set(re.findall(r'src="([^"]+)"',f1[k][0]))];print('imágenes perdidas en las 105:',len(menos))
print('etiquetas:',collections.Counter((frozenset(f0[k][1].split())-frozenset(f1[k][1].split()),frozenset(f1[k][1].split())-frozenset(f0[k][1].split())) for k in cam))
print('notas de auditoría que quedan:',len(col.find_notes('tag:auditoria::pendiente')),'·',col.fix_integrity()[0][:80])
print('mazos de las nuevas:',[(x[3][-60:]) for x in N2]);col.close()
json.dump(imgs,open('/tmp/imgs_aud.json','w'))
