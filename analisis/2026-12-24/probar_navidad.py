import shutil,sqlite3,json,collections,os
for f in os.listdir('a'):
    if f.startswith('t.'): os.remove('a/'+f)
shutil.copy('a/orig.anki2','a/t.anki2')
from anki.collection import Collection
col=Collection('a/t.anki2')
class M:pass
mw=M();mw.col=col;mw.reset=lambda:None;mw.create_backup_now=lambda:print('(backup)')
def snap():
    ids=col.decks.deck_and_child_ids(col.decks.id_for_name('MIR'));s=','.join(map(str,ids))
    return {r[0]:tuple(r[1:]) for r in col.db.all(f'select id,queue,type,due,ivl,reps,lapses,data,factor,did,left from cards')},set(ids)
def tree(t=None,p=''):
    out={}
    def w(n,pre=''):
        nm=pre+n.name
        if nm.startswith('MIR') and nm.count('::')<=1: out[nm]=(n.new_count,n.learn_count,n.review_count)
        for ch in n.children:w(ch,nm+'::' if nm else '')
    w(col.sched.deck_due_tree());return out
print('today',col.sched.today); A,ids=snap(); print('ANTES',tree())
src=open('consola.py').read(); exec(src)
B,_=snap(); print('DESPUES',tree())
ch=[k for k in A if A[k]!=B[k]]
print('cambiadas',len(ch),'solo due:',all(A[k][:2]+A[k][3:]==B[k][:2]+B[k][3:] for k in ch),'fuera de MIR:',sum(A[k][8] not in ids for k in ch))
h=col.sched.today
for nm,X in(('antes',A),('despues',B)):
    cc=collections.Counter(max(v[2],h)-h for k,v in X.items() if v[0]==2 and v[8] in ids); print(nm,[cc[i] for i in range(9)])
print('usn -1:',col.db.scalar('select count(*) from cards where usn=-1'),'integridad',col.db.scalar('pragma integrity_check'))
exec(src)
def R(t,s,d):
    f=0.9**(-1/d)-1; return (1+f*t/s)**(-d)
import time
r0=[];r1=[];crt=col.crt
for k,v in A.items():
    if v[0]==2 and v[8] in ids and v[2]<=h:
        j=json.loads(v[6]);t=h-((j['lrt']-6*3600-5*3600)//86400-(crt-6*3600-5*3600)//86400)
        dc=j.get('decay',.1542);r0.append(R(t,j['s'],dc));r1.append(R(t+1,j['s'],dc))
print('recuerdo medio hoy',sum(r0)/len(r0),'manana',sum(r1)/len(r1),len(r0))
print(col.undo_status())
