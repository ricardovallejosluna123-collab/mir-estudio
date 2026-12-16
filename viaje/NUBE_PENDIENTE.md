# Nube de Anki Viaje (v7, 15 dic) — ACTIVA
- Repo privado de Ricardo `anki-repasos`; la clave la escribe solo él (Anki: user_files/nube.json; iPhone: IndexedDB). Caduca en dic 2027.
- iPhone → laptop: la app sube `repasos/<export_id>.json`; Anki lo recoge a los 10 s de abrir o tras sincronizar.
- Laptop → iPhone: tras recoger, Anki prepara el mazo MIR (vencidas de hoy + nuevas) y lo deja en la rama `mazo` (un solo commit que se reemplaza; info.json + mazo.json). Automático si hay repasos nuevos desde el último envío o empezó otro día de Anki; a mano: Herramientas → «mandar el mazo al iPhone por la nube…» (permite 1 día más). En la app: botón «⬇️ Actualizar mazo».
- Seguro: la app no deja actualizar si el mazo se hizo antes de recoger sus últimas respuestas.
- Arreglado: importar repasos justo después de estudiar en el PC fallaba con «not at top of queue» (core.apply_results vacía la cola).
- Probado con Anki real y GitHub simulado; el envío del mazo con el GitHub real queda por comprobar (primer uso de Ricardo).
- En la PC de casa NO está: instalar `addons/paquetes/anki_viaje_v7_nube.ankiaddon`.
