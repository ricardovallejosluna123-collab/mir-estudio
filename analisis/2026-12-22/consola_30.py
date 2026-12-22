D=mw.col.decks; T=mw.col.sched.today; mw.create_backup_now()
N={'MIR':30,'MIR::01 Digestivo':10,'MIR::03 Cardiologia':8,'MIR::08 Ginecologia':8,'MIR::06 Neumologia':2,'MIR::13 Nefrologia':2}
for k,v in N.items(): d=D.by_name(k); d['newLimitToday']={'limit':d['newLimit'],'today':T}; d['newLimit']=v; D.save(d)
mw.reset(); print('LISTO', [(k,D.by_name(k)['newLimit']) for k in N])
