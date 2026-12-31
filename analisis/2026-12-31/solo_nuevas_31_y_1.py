# 31 dic y 1 ene solo nuevas: deja lo pendiente del 30 y corre 2 dias todo lo que tocaba desde el 31. Una sola vez.
c = mw.col
h = c.sched.today
if h not in (1603, 1604) or c.get_config('mir_pausa', 0) >= 1604:
    print('NO HECHO: ya estaba aplicado o no toca hoy')
else:
    mw.create_backup_now()
    L = [c.get_card(i) for d in c.decks.deck_and_child_ids(c.decks.id_for_name('MIR'))
         for i in c.db.list('select id from cards where queue=2 and odid=0 and did=? and due>=1604', d)]
    n = sum(x.due == 1604 for x in L)
    for x in L:
        x.due += 2
    c.update_cards(L)
    c.set_config('mir_pausa', 1605)
    mw.reset()
    print('LISTO: corridas 2 dias', len(L), '| del 31:', n)
