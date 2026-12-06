# Cómo empezar cada chat del día (léelo primero)

Ricardo prepara el MIR (enero 2028) con AMIR. Escribe en español (Perú, hora de Lima). Sus preferencias completas están en su memoria; `metodo.md` es la copia de seguridad.

## Arranque (en este orden)
1. Clonar (si no está): `git clone --depth 1 https://github.com/ricardovallejosluna123-collab/mir-estudio /home/claude/mir-estudio`
2. Leer `estado.md` (pendientes y registro) y `temas.md` (dónde está cada tema).
3. Abrir el **Plan de Estudio** (https://claude.ai/artifact/T1YxNUdqvTBVxxgUnTEPEz, Artifact read) y ver qué toca HOY, en orden. Mostrárselo brevemente.
4. Marcar en `estado.md` «Chat del día iniciado: <fecha>» y hacer commit + push.
5. Preparar el bloque 1 con la habilidad **bloque-mir** (si no está instalada, seguir `habilidad/bloque-mir/SKILL.md`). Herramientas en `herramientas/` (lib2.py, siglas_auto.py, build_dia.py, lamina.py). Imágenes ya hechas en `media/`.

## Durante el día
- **Al ENVIAR cada bloque, guarda su texto completo** en `bloques/<fecha>/<ASIG>_Tn_Bk.md` (y su lámina) y haz commit + push en ese momento, antes de esperar la respuesta. Así, si Ricardo cambia de chat, el siguiente chat tiene el bloque exacto y no lo rehace (el 5 dic el B2 no se guardó y hubo que regenerarlo).
- Un bloque cada vez; corregir; generar sus tarjetas; **commit + push después de cada bloque** (tarjetas, imágenes nuevas a `media/`, estado).
- Copiar al trabajar: `cp herramientas/*.py <dir de trabajo>/` y crear `media_<fecha>/` con las imágenes del día (build_dia.py busca `media_*`).

## Cierre del día
1. Archivo del día → `C:\Users\ricar\AppData\Roaming\Anki2\importar\` e imágenes → `importar\media\` (device_commit_files; si un nombre ya existe, no hace falta reescribirlo).
2. Él importa; verificar en su colección (stage de `collection.anki2`, comparar el primer campo de cada tarjeta) que entraron todas con sus imágenes.
3. Actualizar `estado.md` (registro con las 4 casillas, pendientes) y guardar el archivo del día en `bloques/<fecha>/`. Commit + push.
4. Cerrar con «📊 Recuerda mirar Ajustes > Uso».

## Si algo falla
- GitHub no responde → pedirle que adjunte el PDF del día; el chat antiguo (4 dic) conserva todo como archivo.
- El chat no está vinculado a su PC → enviarle el archivo del día con SendUserFile para que lo guarde él en la carpeta importar.

## Desde el miércoles 9 dic: chat del día abierto por Ricardo (Opus 5.5 · Alto)
La tarea de las 15:25 solo prepara el bloque 1 y lo guarda en `bloques/<fecha>/`. Ricardo abre un chat nuevo en nivel Alto (eligiendo su ordenador/carpeta si la app lo ofrece) y pega:

> Empezamos el día. Usa mi repositorio privado ricardovallejosluna123-collab/mir-estudio: léelo empezando por INICIO.md y estado.md, carga el Bloque 1 que la tarea de las 15:25 dejó preparado en bloques/<fecha de hoy> y envíamelo. Este es el chat del día.

Ese chat: clona el repo (add_repo con access push si hace falta), marca «Chat del día iniciado» en estado.md, envía la lámina (SendUserFile render) y el bloque (SendUserMessage) y sigue el día según este archivo.
