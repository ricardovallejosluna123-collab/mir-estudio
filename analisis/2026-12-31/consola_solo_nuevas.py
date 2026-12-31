c=mw.col; h=c.sched.today; p=max(h,1604)
if h not in (1603,1604,1605) or c.get_config('mir_pausa',0)>=p: print('NO HECHO: ya estaba aplicado o no toca hoy')
else:
    mw.create_backup_now(); L=[c.get_card(i) for d in c.decks.deck_and_child_ids(c.decks.id_for_name('MIR')) for i in c.db.list('select id from cards where queue=2 and odid=0 and did=? and due>=?',d,p)]
    n=sum(x.due==p for x in L)
    for x in L: x.due+=1
    c.update_cards(L); c.set_config('mir_pausa',p); mw.reset(); print('LISTO: corridas 1 dia',n,'de',len(L))
