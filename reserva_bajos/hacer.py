"""Pasa a reserva (suspende) las tarjetas NUEVAS SIN VER de temas con <= 2 preguntas. Mismo contenido y mazo; solo añade etiquetas. Reversible: buscar tag:reserva_bajos → quitar suspender_claude y reactivar."""
import sys,re,csv,shutil,collections
sys.path.insert(0,'/home/claude/mir-estudio/addons/importador_claude')
from anki.collection import Collection
import nucleo
SRC,OUT='/tmp/c.db','/home/claude/mir-estudio/reserva_bajos/anki_RESERVA_temas_bajos.txt'
shutil.copy(SRC,'/tmp/w/r.anki2');col=Collection('/tmp/w/r.anki2')
LOW={'06 Neumologia':{14,21,12,15,16,17},'13 Nefrologia':{13,6,7,12},'08 Ginecologia':{27,8,14,17,26},'17 Dermatologia':{5,1,10}}
rows=[];cnt=collections.Counter();mix=0;seen=set()
for cid in col.find_cards('deck:MIR is:new -is:suspended'):
    c=col.get_card(cid);p=col.decks.name(c.odid or c.did).split('::')
    m=re.search(r'\bT(\d+)\b',p[2]) if len(p)>2 else None
    if not(p[1] in LOW and m and int(m.group(1)) in LOW[p[1]]): continue
    n=c.note()
    if len(n.cards())>1: mix+=1
    if n.id in seen: continue
    seen.add(n.id);cnt[p[1]]+=1
    rows.append([n.guid,n.note_type()['name'],'::'.join(p),' '.join(sorted(set(n.tags)|{'reserva','reserva_bajos','suspender_claude'}))]+list(n.fields))
print(cnt,len(rows),'multi',mix,collections.Counter(r[1] for r in rows),collections.Counter(len(r) for r in rows))
w=max(len(r) for r in rows)
with open(OUT,'w',encoding='utf8',newline='') as f:
    f.write('#separator:tab\n#html:true\n#guid column:1\n#notetype column:2\n#deck column:3\n#tags column:4\n')
    csv.writer(f,delimiter='\t',lineterminator='\n').writerows([r+['']*(w-len(r)) for r in rows])
# prueba
st={c:(k.type,k.queue,k.due,k.ivl,k.reps,k.did) for c in col.find_cards('') for k in [col.get_card(c)]};fl={r[0]:r[4:] for r in rows}
n0=col.note_count();print(nucleo.importar(col,OUT)[1]);print('suspendidas',nucleo.suspender_marcadas(col),'notas nuevas',col.note_count()-n0)
ch=[c for c,v in st.items() if (lambda k:(k.type,k.queue,k.due,k.ivl,k.reps,k.did))(col.get_card(c))!=v]
print('tarjetas cambiadas',len(ch),'todas nuevas',all(st[c][0]==0 for c in ch),'mazo igual',all(st[c][5]==col.get_card(c).did for c in ch),'campos iguales',all(col.get_note(i).fields==fl[col.get_note(i).guid][:len(col.get_note(i).fields)] for i in seen))
