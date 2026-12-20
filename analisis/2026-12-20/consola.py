dk=mw.col.decks; mw.create_backup_now()
h=mw.col.sched.today; assert h in (1592,1593), h
p=dk.by_name('PANCREATITIS AGUDA'); g1=dk.get_config(1)
if p['conf']==1:
    g=dk.add_config('Pancreatitis (85)', clone_from=g1); p['conf']=g['id']; dk.save(p)
g1['desiredRetention']=0.80; dk.update_config(g1)
for k,v in {'MIR':20,'MIR::01 Digestivo':8,'MIR::03 Cardiologia':5,'MIR::06 Neumologia':3,'MIR::08 Ginecologia':3,'MIR::13 Nefrologia':1}.items():
    d=dk.by_name(k); d['newLimit']=v; d['newLimitToday']={'limit':0,'today':1593}; dk.save(d)
mw.reset(); print('LISTO', dk.get_config(1)['desiredRetention'], dk.get_config(p['conf'])['desiredRetention'], [(k, dk.by_name(k)['newLimit']) for k in ('MIR','MIR::01 Digestivo','MIR::03 Cardiologia')])
