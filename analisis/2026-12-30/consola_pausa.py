c=mw.col; h=c.sched.today
if h not in (1604,1605) or c.get_config('mir_pausa',0)==h: print('NO HECHO: ya se aplico hoy o no es 31 dic / 1 ene')
else:
    mw.create_backup_now(); L=[c.get_card(i) for d in c.decks.deck_and_child_ids(c.decks.id_for_name('MIR')) for i in c.db.list('select id from cards where queue=2 and odid=0 and did=?',d)]
    n=sum(x.due<=h for x in L)
    for x in L: x.due=max(x.due,h)+1
    c.update_cards(L); c.set_config('mir_pausa',h); mw.reset(); print('LISTO: hoy 0, manana',n,'| movidas',len(L))
