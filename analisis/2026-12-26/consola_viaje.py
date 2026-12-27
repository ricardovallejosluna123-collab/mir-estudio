c=mw.col; h=c.sched.today
if h not in (1599,1600) or c.get_config('mir_viaje26',0): print('NO HECHO: ya se aplico o ya no es el dia')
else:
    mw.create_backup_now(); L=[c.get_card(i) for d in c.decks.deck_and_child_ids(c.decks.id_for_name('MIR')) for i in c.db.list('select id from cards where queue=2 and odid=0 and did=?',d)]
    n=sum(x.due<=1599 for x in L)
    for x in L: x.due=max(x.due,1599)+1
    c.update_cards(L); c.set_config('mir_viaje26',1); mw.reset(); print('LISTO: domingo 27 =',n,'| lunes 28 =',sum(x.due==1601 for x in L),'| movidas',len(L))
