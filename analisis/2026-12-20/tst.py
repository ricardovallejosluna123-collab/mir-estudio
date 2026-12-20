import shutil
from anki.collection import Collection
shutil.copy('/home/claude/t/collection.anki2','/home/claude/t/c.anki2');col=Collection('/home/claude/t/c.anki2')
class M:pass
mw=M();mw.col=col;mw.reset=lambda:0;mw.create_backup_now=lambda:0
exec(open('/home/claude/w/consola.py').read())
for k in('MIR','MIR::06 Neumologia','MIR::08 Ginecologia','MIR::13 Nefrologia','MIR::17 Dermatologia'):
    d=col.decks.by_name(k);print(k,d['newLimit'],d['newLimitToday'],d['reviewLimit'])
g=col.decks.get_config(1);print(len(g['fsrsParams6']),g['new']['delays'],g['lapse']['delays'])
col.close()
a=Collection('/home/claude/t/collection.anki2');b=Collection('/home/claude/t/c.anki2')
print('tarjetas intactas',a.db.all('select id,did,due,ivl,queue,data from cards')==b.db.all('select id,did,due,ivl,queue,data from cards'))
