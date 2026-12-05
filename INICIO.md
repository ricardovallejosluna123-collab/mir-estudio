# Cómo empezar cada chat del día (léelo primero)

Ricardo prepara el MIR (enero 2028) con AMIR. Escribe en español (Perú, hora de Lima). Sus preferencias completas están en su memoria; `metodo.md` es la copia de seguridad.

## Arranque (en este orden)
1. Clonar (si no está): `git clone --depth 1 https://github.com/ricardovallejosluna123-collab/mir-estudio /home/claude/mir-estudio`
2. Leer `estado.md` (pendientes y registro) y `temas.md` (dónde está cada tema).
3. Abrir el **Plan de Estudio** (https://claude.ai/artifact/T1YxNUdqvTBVxxgUnTEPEz, Artifact read) y ver qué toca HOY, en orden. Mostrárselo brevemente.
4. Marcar en `estado.md` «Chat del día iniciado: <fecha>» y hacer commit + push.
5. Preparar el bloque 1 con la habilidad **bloque-mir** (si no está instalada, seguir `habilidad/bloque-mir/SKILL.md`). Herramientas en `herramientas/` (lib2.py, siglas_auto.py, build_dia.py, lamina.py). Imágenes ya hechas en `media/`.

## Durante el día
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
