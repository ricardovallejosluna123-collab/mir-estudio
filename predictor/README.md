# Predictor MIR (21 dic 2026)
**Datos**: 2.122 de 2.125 preguntas del Libro Gordo 2017-2026 con asignatura, tema y año (`extrae.py` → `preguntas.json`; contadas contra el tamaño real de cada examen).
**Prueba honesta**: predecir cada año 2020-2026 solo con los anteriores (`modelo.py`, `conceptos_cardio.py`).
- TEMAS: el tercio de temas más probable se lleva ≈ 62 % de las preguntas (58-67 % según el año; azar 31-33 %). Cardio: ≈ 62 % (57-67 %).
- El «modelo» NO gana a la simple frecuencia de los 10 años: dar más peso a lo reciente apenas cambia nada.
- «Este tema no cayó el año pasado, así que le toca»: FALSO (caen 0,94 veces lo esperado).
- CONCEPTOS (27 de Cardio, codificados a mano): NO se pueden predecir (tercio alto cae el 48-50 %, el bajo el 52 %). Excepciones por constancia: estenosis aórtica (8 años seguidos), infarto (9 de 10).
- FORMA: MIR 2026 tuvo menos casos clínicos (≈ 43 %; media anterior ≈ 55 %) y más teóricas.
- Aviso: la lista de temas sale del propio Libro Gordo y los conceptos se definieron viendo los años; la prueba real es 2027.
**Predicción congelada**: `prediccion_2027.json` (examen 23 ene 2027). Apuesta: los 93 temas del tercio alto se llevan 58-67 % de las preguntas; los 6 primeros de Cardio, 57-67 % de las de Cardio. NO regenerar después del examen.
**Al salir el examen**: clasificar sus 210 preguntas por asignatura y tema, y calcular qué parte cae en `tercio_alto`.
**Plan frente a examen**: `python3 plan_vs_examen.py ../plan/plan_vNNN_live.html`.
