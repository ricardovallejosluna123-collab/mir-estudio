from anki.collection import Collection
import shutil
shutil.copy('/home/claude/t/collection.anki2','/home/claude/t/b.anki2')
c=Collection('/home/claude/t/b.anki2')
# codigo que se pegaria en la consola (col = mw.col)
def aplicar(col,hoy_dom):
    dk=col.decks; base=dk.get_config(1)
    g=dk.add_config('MIR',clone_from=base); g['desiredRetention']=0.80; dk.update_config(g)
    n=0
    for d in dk.all():
        if (d['name']=='MIR' or d['name'].startswith('MIR::')) and not d.get('dyn') and d['conf']==1:
            d['conf']=g['id']; dk.save(d); n+=1
    L={'MIR':20,'MIR::01 Digestivo':8,'MIR::03 Cardiologia':5,'MIR::06 Neumologia':3,'MIR::08 Ginecologia':3,'MIR::13 Nefrologia':1}
    for k,v in L.items():
        d=dk.by_name(k); d['newLimit']=v; d['newLimitToday']={'limit':0,'today':hoy_dom}; dk.save(d)
    return n,g['id']
print(aplicar(c,1593))
g=[x for x in c.decks.all_config() if x['name']=='MIR'][0];print(g['desiredRetention'],len(g['fsrsParams6']),g['fsrsParams6']==c.decks.get_config(1)['fsrsParams6'],c.decks.get_config(1)['desiredRetention'],g['new'].get('delays'),c.decks.get_config(1)['new'].get('delays'))
i=c.decks.id('MIR::01 Digestivo::(Top 10) T12 prueba::B1 x');print('conf de subdeck nuevo',c.decks.get(i)['conf'],'preset MIR',g['id'])
t=c.sched.deck_due_tree()
def show(n,l=0):
    if l<=2: print(' '*l*2,n.name,n.new_count,n.learn_count,n.review_count)
    for x in n.children: show(x,l+1)
for x in t.children:
    if x.name=='MIR':show(x)
# las due no cambian
a=Collection('/home/claude/t/collection.anki2')
print('cards iguales',a.db.all('select id,due,ivl,queue from cards')==c.db.all('select id,due,ivl,queue from cards'))
