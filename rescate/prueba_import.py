import shutil,sys,json
sys.path.insert(0,'/home/claude/mir-estudio/addons/importador_claude');shutil.copy('/tmp/w/col.db','/tmp/w/t.anki2')
from anki.collection import Collection
import nucleo
col=Collection('/tmp/w/t.anki2');T=json.load(open('/tmp/w/top40.json'))[:30];st=lambda k:(k.ivl,k.reps,k.lapses,k.due)
A={o['cid']:st(col.get_card(o['cid'])) for o in T};n0=col.note_count()
for f in('anki_RESCATE_1.txt','anki_RESCATE_1_nuevas.txt','anki_RESCATE_1_a_reserva.txt'): print(f,nucleo.importar(col,'/home/claude/mir-estudio/rescate/'+f)[1])
print('notas nuevas',col.note_count()-n0,'· progreso intacto',sum(st(col.get_card(k))==v for k,v in A.items()),'· suspendidas',sum(col.get_card(k).queue==-1 for k in A),'· con #leech',sum('leech' in col.get_card(k).note().tags for k in A))
