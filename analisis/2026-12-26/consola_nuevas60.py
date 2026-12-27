D=mw.col.decks
N={'MIR':60,'MIR::01 Digestivo':18,'MIR::03 Cardiologia':14,'MIR::08 Ginecologia':16,'MIR::06 Neumologia':4,'MIR::13 Nefrologia':4,'MIR::14 Psiquiatria':4}
for k,v in N.items(): d=D.by_name(k); d['newLimitToday']={'limit':v,'today':1600}; D.save(d)
mw.reset(); print('LISTO',[(k[5:] or 'MIR',D.by_name(k)['newLimitToday'],D.by_name(k)['newLimit']) for k in N])
