# Condensar Dermatología y Otorrino (decidido por Ricardo el 14 dic)
Objetivo: las 563 tarjetas SIN VER de DM (323) y OR (240) → unas 220 en el formato actual. Quita ~340 nuevas del atraso.
Material: `DM_OR_sin_ver.json` (por tema: nid, mazo, frente, reverso, imágenes, etiquetas; sacado de su colección de la laptop el 14 dic 00:15).

Reglas
1. Por tema, de mayor a menor Top (DM: T2, T3, T4, T16, T6, T5, T11, T1, T10 · OR: T1, T4, T6, T2, T3, T5).
2. Antes de escribir: sacar las preguntas del Libro Gordo del tema (y las marcas (MIR) del manual). TODO concepto preguntado debe quedar en una tarjeta («Así lo preguntó el MIR 20XX #N»). Lista de cobertura en `condensar/<ASIG>_<Tn>_cobertura.md`.
3. 1 tarjeta = 1 idea preguntable con sus puntos debajo (clínica, diagnóstico, tratamiento, dato llave, 🔑 pista). Fusionar las que repiten; tablas-lista en tarjetas de 2-3 filas con los nombres en el enunciado; 1-2 de detección rápida por patología.
4. JAMÁS quitar imágenes: toda imagen de las viejas pasa a la nueva que corresponda (en DM, el máximo de imágenes). Conservar valores, cortes y datos del profesor.
5. Mazo: el mismo del tema + subdeck `::Condensado`. Etiqueta `condensado_14dic`. Formato con lib2 (c2/case), siglas definidas.
6. Las viejas sin ver NO se borran: se SUSPENDEN (lista de nid → `condensar/<ASIG>_<Tn>_suspender.txt`; el importador o un script en su PC las suspende tras importar las nuevas).
7. Revisar 2-3 veces: imágenes (`faltan: []`), siglas, cobertura del Libro Gordo.
8. Las ya en repaso NO se tocan (salvo las marcadas por Ricardo).

Duplicados en mazos antiguos (CD, NM, NF, PQ): `duplicados_candidatos.json` (detector automático; MUCHOS falsos positivos: tablas partidas por filas y estadios a propósito). Revisar a mano por tema, Top altos primero: si dos tarjetas dicen lo mismo, dejar la que tiene más historial, añadirle lo que solo tenía la otra y suspender la otra. Programado como tarea aparte 26-29 dic.
