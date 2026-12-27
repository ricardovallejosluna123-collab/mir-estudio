import shutil,os,collections,time,json
os.makedirs('/home/claude/w/a',exist_ok=True)
from anki.collection import Collection
import datetime
src=open('/home/claude/mir-estudio/analisis/2026-12-26/consola_viaje.py').read()
def run(tag):
    p='/home/claude/w/a/t.anki2'
    for f in os.listdir('/home/claude/w/a'): os.remove('/home/claude/w/a/'+f)
    shutil.copy('/home/claude/w/c.anki2',p);os.chmod(p,0o644)
    if os.environ.get('MANANA'):
        import sqlite3;k=sqlite3.connect(p);k.execute('update col set crt=crt-86400');k.commit();k.close()
    col=Collection(p)
    class M:pass
    mw=M();mw.col=col;mw.reset=lambda:None;mw.create_backup_now=lambda:print('(copia)')
    ids=set(col.decks.deck_and_child_ids(col.decks.id_for_name('MIR')))
    S=lambda:{r[0]:tuple(r[1:]) for r in col.db.all('select id,due,queue,type,ivl,reps,lapses,data,factor,did,left,odid,odue from cards')}
    A=S();print(tag,'today',col.sched.today);ns={'mw':mw};exec(src,ns);B=S()
    ch=[k for k in A if A[k]!=B[k]]
    print('cambian',len(ch),'solo la fecha:',all(A[k][1:]==B[k][1:] for k in ch),'fuera de MIR:',sum(A[k][8] not in ids for k in ch))
    for n,X in(('antes',A),('despues',B)):
        q=collections.Counter(max(v[0],1599) for v in X.values() if v[1]==2 and v[8] in ids);print(n,{d:q[1599+i] for i,d in enumerate(['26','27','28','29','30','31'])})
    def tree():
        n=col.decks.find_deck_in_tree(col.sched.deck_due_tree(),col.decks.id_for_name('MIR'));return n.new_count,n.learn_count,n.review_count
    print('mazo MIR ahora (nuevas,aprend,repasos)',tree(),'integridad',col.db.scalar('pragma integrity_check'));exec(src,ns);col.close()
run(os.environ.get('T',''))
