"""OK de Ricardo 30 dic 18:24: 1) MIR 2025 #57 -> 2026 #57 en 2 notas de GC T12 B1 (mismo guid); 2) adelantar los potenciales con la repesca. Probado en copia."""
import sys,csv,json,os,shutil
R='/home/claude/mir-estudio/';sys.path[:0]=[R+'addons/importador_claude']
from anki.collection import Collection
from anki.notes import NoteId
W='/tmp/w/cw/';shutil.rmtree(W,ignore_errors=True);os.makedirs(W+'collection.media');shutil.copy('/tmp/w/c.anki2',W+'collection.anki2')
col=Collection(W+'collection.anki2');import nucleo
O='/mnt/user-data/outputs/anki/';A=O+'anki_CORRIGE_ANIO_30dic.txt';ids=[1798587591793,1798587591796]
with open(A,'w',encoding='utf-8',newline='') as f:
    f.write('#separator:tab\n#html:true\n#notetype:Basic\n#guid column:1\n#deck column:5\n#tags column:4\n');w=csv.writer(f,delimiter='\t',lineterminator='\n')
    for i in ids:
        n=col.get_note(NoteId(i));assert n.fields[1].count('MIR 2025 #57')==1;c=n.cards()[0]
        w.writerow([n.guid,n.fields[0],n.fields[1].replace('MIR 2025 #57','MIR 2026 #57'),' '.join(n.tags),col.decks.name(c.odid or c.did)])
J={"nombre":"Fallos del mini simulacro 3 + potenciales de acción","busca":"nid:1798262152366 OR ((tag:banco::mixto03 OR nid:1795761729750) -rated:2)","n":1}
json.dump(J,open(O+'repesca.json','w',encoding='utf-8'),ensure_ascii=False)
foto=lambda:{r[0]:r[1:] for r in col.db.execute('select id,nid,did,type,queue,due,ivl,factor,reps,lapses,odid,data from cards')}
F=lambda:{r[0]:(r[1],r[2]) for r in col.db.execute('select id,flds,tags from notes')}
print('mixto03 con respuesta hoy o ayer',len(col.find_cards('(tag:banco::mixto03 OR nid:1795761729750) rated:2')),'total',len(col.find_cards('tag:banco::mixto03 OR nid:1795761729750')))
c0,f0=foto(),F()
_,r=nucleo.importar(col,A);print(r);c1,f1=foto(),F()
print('tarjetas cambiadas',sum(c0[k]!=c1[k] for k in c0),'notas',[k for k in f0 if f0[k]!=f1[k]],all(f0[i][0].replace('MIR 2025 #57','MIR 2026 #57')==f1[i][0] and f0[i][1]==f1[i][1] for i in ids))
_,r=nucleo.importar(col,O+'anki_DIA_2026-12-30_MIR.txt');print('dia',r,'suspendidas',nucleo.suspender_marcadas(col),'mazos',nucleo.unificar_mazos(col))
d,n=nucleo.repesca(col,J['busca']);print('repesca',n,'potenciales dentro',col.db.scalar('select count() from cards where did=? and nid=1798262152366',d))
print(col.fix_integrity()[0][:80]);col.close()
