# 1 ene 2027: hoy solo nuevas. Pasa al 2 ene los repasos del mazo MIR que salen hoy. Una sola vez.
c = mw.col
h = c.sched.today
if h != 1605 or c.get_config('mir_pausa', 0) >= 1606:
    print('NO HECHO: ya estaba aplicado o no toca hoy')
else:
    mw.create_backup_now()
    L = [c.get_card(i) for d in c.decks.deck_and_child_ids(c.decks.id_for_name('MIR'))
         for i in c.db.list('select id from cards where queue=2 and odid=0 and did=? and due<=1605', d)]
    for x in L:
        x.due = 1606
    c.update_cards(L)
    c.set_config('mir_pausa', 1606)
    mw.reset()
    print('LISTO: pasadas al 2 de enero', len(L))
