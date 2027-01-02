# 1 ene 2027: aligera el 2 ene. Mueve al 5-8 ene los repasos del 2 con intervalo de 7 dias o mas (35 por dia, los mas cortos primero) y deja 0 nuevas SOLO el 2. Una sola vez.
c = mw.col
D = c.decks
if c.sched.today != 1605 or c.get_config('mir_pausa', 0) != 1606:
    print('NO HECHO: ya estaba aplicado o no toca hoy')
else:
    mw.create_backup_now()
    L = [c.get_card(i) for d in D.deck_and_child_ids(D.id_for_name('MIR'))
         for i in c.db.list('select id from cards where queue=2 and odid=0 and did=? and due=1606 and ivl>=7', d)]
    L.sort(key=lambda x: (x.ivl, x.id))
    for n, x in enumerate(L):
        x.due = 1609 + min(3, n // 35)
    c.update_cards(L)
    for n in list(D.all_names_and_ids()):
        if n.name == 'MIR' or n.name.startswith('MIR::'):
            d = D.get(n.id)
            if 'newLimitToday' in d:
                d['newLimitToday'] = {'limit': 0, 'today': 1606}
                D.save(d)
    c.set_config('mir_pausa', 1607)
    mw.reset()
    print('LISTO: movidas', len(L), '| dias', [sum(x.due == k for x in L) for k in (1609, 1610, 1611, 1612)], '| nuevas el 2 ene: 0')
