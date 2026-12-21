# Pizarra MIR — https://claude.ai/artifact/2jPN3wd6hCVwRgr3cSvCbm (slug 0e04289d-84f0-450c-8c84-7d93fe516c24)
Diagnóstico → encierra la lesión → imagen anotada. 32 casos (12 se abren solos entre el 22 y el 26 dic, después de su bloque).
- Añadir: en `casos.py`, `c(id, asignatura, img, img_anotada, caso, opciones, índice_correcta, qué encerrar, zonas, explicación, desde)`; `python3 casos.py` y MIRAR /tmp/w/piz.png; `python3 construye.py` → publicar /home/claude/pub/piz (publish_files, mode patch: index.html + imágenes nuevas).
- Resultados: `db_list` colección `imagenes` (dia, veces, nota 0-2, racha, hist con dx/zona/opción marcada). Leerlos en el análisis semanal: lo fallado 2 veces → re-explicar y tarjeta.
- Regla: cada imagen que se explique en un bloque entra en la pizarra con fecha del día siguiente.
