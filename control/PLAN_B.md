# Plan B de Anki (guardado el 1 ene 2027 a petición de Ricardo: «tenlo siempre presente», «no te lo olvides»)
**Estado: EN RESERVA. No está aplicado. Solo se aplica si Ricardo dice que sí.**

## Cuándo recordárselo
`control/control_atraso.py` lo dice solo (al empezar cada día y en el análisis del domingo). Se le recuerda si:
1) en los últimos 7 días hubo menos de 5 con 3 h o más de Anki, o
2) un domingo las nuevas sin ver pasan en más de 80 el tope de ese domingo.
Enseñarle los datos, recordarle el plan en pocas líneas y preguntarle si lo aplicamos. Si dice que no, volver a mirarlo el domingo siguiente.

## El plan
| | Días | Tiempo | Qué hace |
|---|---|---|---|
| Fuertes | lun, mié, vie, dom (se pueden cambiar) | 3 h 45 (domingo 4 h 15) | todos los repasos + 60 nuevas |
| Cortos | mar, jue, sáb | 2 h (mejor 2 h 30) | solo repasos, 0 nuevas |

- Nunca dos días cortos seguidos. Tras uno corto quedan hasta unos 200 repasos para el día siguiente.
- Siguen las 7 tarjetas activas por bloque (rechazó bajar a 5).
- Fin del atraso con 2 h 30 en los cortos: 28 feb a finales de marzo · 2 h: 22-29 mar · 1 h: mediados de abril o después (analisis/2027-01-01/plan_b.py).
- Al aplicarlo: 0 nuevas en los días cortos (newLimitToday) y cambiar el Plan, con su OK.

## Plan principal
Hasta 3 h 45 al día (media 3 h 10), nuevas 50 y 60 desde el 7 ene solo con los repasos a 0, fin 18-22 feb. Topes: 10 ene 850 · 17 ene 670 · 24 ene 545 · 31 ene 420 · 7 feb 260 · 14 feb 200 · 21 feb 65 · 28 feb 0.

## Colchones (11, 18, 24 y 27 feb)
Propuesta: 100 nuevas en vez de 60, unas 5 h de Anki, con los repasos a 0. **Ricardo NO lo ha confirmado**: pidió que se le recuerde UN DÍA ANTES (10, 17, 23 y 26 feb) para ver si tiene algo importante ese día. Preguntar siempre; no cambiar nada sin su OK.
