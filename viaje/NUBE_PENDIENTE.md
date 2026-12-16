# Guardado automático iPhone → GitHub privado → Anki (15 dic, PROBADO, SIN PUBLICAR)
- App v6: `viaje/v6/{index.html,sw.js}` (la publicada sigue siendo la v5 de `viaje/repo`). Complemento: `addons/anki_viaje` (+ `nube.py`) y `addons/paquetes/anki_viaje_v6_nube.ankiaddon`. En la laptop sigue el anterior.
- Cómo va: la app sube `repasos/<export_id>.json` (todo el mazo acumulado) al volver al inicio, al terminar, al recuperar internet, al salir de la app y cada 25 respuestas. Anki lo recoge al abrir o tras sincronizar, con copia de seguridad, solo lo nuevo y solo en el equipo que exportó el mazo. Sin configurar, todo funciona como antes.
- Lo subido ya no se puede deshacer en el iPhone. La clave vive en el iPhone (IndexedDB) y en user_files/nube.json de la laptop; nunca va al repo ni al archivo de repasos.

## Activarlo (cuando llegue y con los repasos del viaje YA importados)
1. Instalar en la laptop los 5 archivos de `addons/anki_viaje` (NO tocar user_files) y reiniciar Anki.
2. Publicar v6: copiar `viaje/v6/*` a `viaje/repo` y al repo público `anki-interent-sin`.
3. Ricardo: crea el repositorio PRIVADO `anki-repasos` (con README) y una clave «fine-grained» solo para ese repositorio, permiso Contents: Read and write. La escribe ÉL en la app (☁️) y en Anki (Herramientas → Anki Viaje: configurar la nube). Claude no la pide ni la ve.
4. Probar con 3-5 tarjetas.
