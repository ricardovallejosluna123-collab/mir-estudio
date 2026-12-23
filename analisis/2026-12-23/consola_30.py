D=mw.col.decks; mw.create_backup_now()
N={'MIR':30,'MIR::01 Digestivo':9,'MIR::03 Cardiologia':7,'MIR::08 Ginecologia':8,'MIR::06 Neumologia':2,'MIR::13 Nefrologia':2,'MIR::14 Psiquiatria':2}
for k,v in N.items(): d=D.by_name(k); d['newLimit']=v; D.save(d)
mw.reset(); print('LISTO', [(k,D.by_name(k)['newLimit']) for k in N])
