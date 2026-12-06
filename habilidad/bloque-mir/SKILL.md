---
name: bloque-mir
description: Prepara, corrige y convierte en tarjetas de Anki los bloques de estudio MIR (manual AMIR + Libro Gordo) de Ricardo, con su formato exacto. Úsala siempre que haya que preparar un bloque, corregirlo o generar sus tarjetas.
---

# Bloque MIR (método de Ricardo)

Ricardo prepara el MIR (enero 2028) con AMIR y escribe en español (Perú, hora de Lima). Sus preferencias completas están en su memoria; esta habilidad es el **cómo** se hace cada bloque. Si algo de aquí choca con lo que él pida en el chat, manda lo que pida él.

## Fuentes y dónde están las páginas
- **Manuales AMIR** (`Mn<ASIG>MIR20aED_Int.pdf`, p. ej. MnORMIR = Otorrino, MnCDMIR = Cardio, MnNMMIR = Neumo, MnGCMIR = Gine). Página del PDF = página impresa. El índice (págs. 1-10) da la página de inicio de cada tema y la tabla «distribución de preguntas» por tema (sirve para el **Top**: más preguntas = Top más alto).
- **Libro Gordo** (`LIBRO_GORDO_PREGUNTAS.pdf`): página del PDF = página impresa **+ 10**. Está a 2 columnas: extraer con `pdftotext -layout` y partir cada línea en el carácter **66** (columna 1 = `l[:66]`, columna 2 = `l[66:]`). La línea «Respuesta: N» a veces sale desordenada: confirmar con el comentario.
- **Cuaderno de imágenes del Libro Gordo** (`LGIMIR14aED_Int.pdf`): por años, 2 imágenes por página. 2025 = págs. 16-27, 2024 = 29-41, 2023 = 42-54, 2022 = 55-67, 2021 = 68-80, 2020 = 81-93. Para localizar: `pdftotext -f P -l P` y buscar «Imagen N».
- **Transcripciones de clase** en `pdfs/clases/` (CA = Cardio, GO = Gine, NM = Neumo, Nefro en PDF): mismo peso que el manual. Buscar el tema con `grep -n -i` y leer solo ese tramo; los trucos de diagnóstico y tips del profesor van SIEMPRE al bloque (explicación y preguntas) y a las tarjetas.
- En el repo: manuales en `pdfs/manuales/`, Libro Gordo en `pdfs/libro_gordo/`, imágenes ya recortadas en `media/`, registro de temas y Tops en `temas.md`.

## 1. Preparar el bloque
1. Extraer el texto del tema (`pdftotext -f A -l B manual.pdf t.txt`) y las preguntas del Libro Gordo del tema (columnas partidas).
2. **Lámina**: renderizar las páginas (`pdftoppm -r 110`), hacer una vista general para localizar figuras, recortar a 200 ppp y montar con
   `python3 scripts/lamina.py salida.png "Título" img1.png "[1] etiqueta" img2.png "[2] etiqueta" ...`
   - Todas las figuras, tablas y recuadros útiles del manual van en la lámina y se explican en el texto con [n].
   - Las imágenes de preguntas MIR van **sin** pie que revele la respuesta (recortar el pie si hace falta), con etiqueta «[n] … (pregunta X)».
   - Guardar cada recorte por separado (nombre `ASIG_Tn_figX_descripcion.png`) para las tarjetas.
   - **Imágenes típicas SIEMPRE** (en el MIR son de suma importancia, en todas las asignaturas): si la explicación describe una imagen característica (ECG en Cardio, Rx/TC en Neumo, lesión en Derma, fondo de ojo en Oftalmo, otoscopia en Otorrino, frotis en Hemato…), va en la lámina: del manual (aunque esté en otra página), del cuaderno de imágenes del Libro Gordo o de internet (fuente fiable) si no está. En **Dermatología, el máximo de imágenes** posible.
3. Escribir el bloque con este orden exacto (ver `references/ejemplo_bloque_express.md`):
   - Título: `# ASIG Tn · Bloque X/N (Top NN) · Hoy: X/N` (express: `Bloque 1/1 express`).
   - Subtítulo con tema, páginas y nº de preguntas MIR.
   - **Siglas del bloque** (todas, antes de usarlas).
   - **📏 Valores a mano** en grupos pequeños.
   - Explicación con **lenguaje sencillo pero contenido completo** (desde el 4 dic): por apartados, en listas (una idea por línea), con negritas, (MIR año, n.º) donde el manual lo marca, ⭐ en lo más preguntado y 🧠 mnemotecnias (siempre las del manual).
     - **El porqué de lo clave**: una línea de mecanismo donde ayuda a deducir la respuesta en un caso (p. ej. «la cuerda no tiene linfáticos → el glótico da pocos ganglios → mejor pronóstico»).
     - **🎯 Cómo lo pregunta el MIR**: en cada apartado importante, una línea con la trampa o el distractor típico (sacado del Libro Gordo).
     - **Profundidad según el Top**: Top altos = todo el manual con porqué y diagnóstico diferencial; express = solo lo preguntable, también con su porqué. Explicar mejor, no más largo (los bloques largos le marean).
   - Si conecta con algo ya visto: recuadro breve de repaso.
   - **Casos SIEMPRE tipo MIR exigente** (5 dic, regla fija): la base son las preguntas del Libro Gordo del tema (reescritas) y, si no hay, casos nuevos **igual de exigentes** siguiendo su patrón: un caso clínico con datos que obliguen a **deducir** (edad, antecedentes, exploración, pruebas con valores), **distractores verosímiles** (los errores típicos que el MIR pone; nada de opciones absurdas como «aspirina» para rellenar) y la pregunta sobre lo que el MIR repite. Objetivo: que sean preguntas que «casi fijo caen». Usar SIEMPRE: las líneas marcadas (MIR …) del manual, los recuadros «Recuerda»/reglas, y lo que dice el profesor en la clase (trucos de diagnóstico, tips de examen), tanto en la explicación como en las preguntas. Las teóricas siguen siendo cortas y directas.
   - **Preguntas: 10-14.** Primero TODAS las teóricas (abiertas), luego TODOS los casos A-D. Numeradas `1)` `2)` … (**nunca** `1.`, ni en las teóricas). Cada sigla con su significado entre paréntesis. El origen va **al principio** de cada pregunta: `*(propia)*` o `**MIR 2022 #68 (reescrita)**`. Opciones **una por línea** (`- A) …`). No preguntar nada que no se haya explicado. **Preguntas con imagen siempre que el tema lo pida**: buscar en el cuaderno de imágenes del Libro Gordo las preguntas con imagen del tema (y, si no hay, usar una imagen típica de internet o del manual en un caso propio); en cada bloque con patología visual, al menos un caso con imagen. La imagen va en la lámina sin pie que revele la respuesta y el caso dice «ver imagen [n]».
   - Cerrar con `📊 Recuerda mirar Ajustes > Uso`.
4. Enviar: primero la lámina (SendUserFile, display render), luego el bloque (SendUserMessage). **Un bloque cada vez**; el siguiente se prepara mientras responde y se envía junto con la corrección.
5. **Guardar al enviar** (regla fija desde el 5 dic): el texto completo del bloque en `bloques/<fecha>/<ASIG>_Tn_Bk.md` + su lámina, y commit + push en ese momento. Si Ricardo cambia de chat, el siguiente carga ese bloque en vez de rehacerlo.

## 2. Corregir (ver `references/ejemplo_correccion.md`)
- Resultado X/N. Acertadas: ✅ y como mucho un aporte breve.
- Teóricas incompletas: ⚠️ y lo que faltó.
- MC falladas o dudosas: **enunciado completo, opción marcada, correcta con explicación paso a paso y por qué fallan las otras**, 🔑 pista del examen.
- **Preguntas con imagen**: al corregir (acierte o falle), enseñarle a leer la imagen: qué se ve, dónde mirar y qué hallazgo da el diagnóstico (p. ej. «ST elevado en II, III y aVF → inferior»). Lo mismo en su tarjeta, con la imagen.
- Responder sus dudas. Lo que dice no saber se convierte en tarjeta.

## 3. Tarjetas (justo después de corregir)
Script por bloque como `references/ejemplo_tarjetas.py`, usando `scripts/lib2.py`:
- `c2(deck, tag, pregunta, respuesta_corta, [puntos], img=[...], pista=, det=, mnemo=, trampa=, recuerda=, siglas=[(sigla, significado)])`
- `case(deck, tag, enunciado, [opciones A-D], respuesta, [explicación], fimg=[imagen del enunciado], pista=, recuerda=, siglas=)` (case NO acepta `trampa`).
- `lib2.AUTO.update(siglas_auto.OR)` (o `.CD`, `.NM`) + siglas propias del bloque.
- Mazo: `MIR::<Asignatura>::(Top NN) Tn Nombre::B<k> Nombre del bloque` (el importador lo numera solo). Etiqueta `ASIG_Tn Bk` y `… caso` para casos.
- Formato: respuesta corta en negrita arriba, detalle debajo en líneas separadas, imágenes siempre, valores normales en los casos, recordatorio breve si cita un concepto de otro tema. Los fallos del alumno van con explicación paso a paso.
- Copiar las imágenes a una carpeta `media_<fecha>/` y añadir el bloque al archivo del día:
  `python3 scripts/build_dia.py AAAA-MM-DD cards_a.json cards_b.json ...` → `/mnt/user-data/outputs/anki/anki_DIA_AAAA-MM-DD_MIR.txt` (avisa si falta alguna imagen: debe decir `faltan: []`).
- Por la noche: llevar archivo + imágenes a la carpeta `importar` de su Anki (`C:\Users\ricar\AppData\Roaming\Anki2\importar\`, imágenes en `importar\media\`; si una imagen ya existe y se rechaza, es la misma: no pasa nada). Él importa con Herramientas → «Importar archivos de Claude».
- **Verificar**: copiar su `collection.anki2` y comparar el **primer campo** de cada tarjeta del archivo del día (no hay columna guid) y que sus imágenes estén. Ningún bloque está terminado hasta que sus tarjetas están en Anki.
- Commit + push tras cada bloque (tarjetas `.py`/`.json`, imágenes nuevas a `media/`, `estado.md`).

## 4. Ahorrar uso (el límite semanal es justo)
- Leer solo las páginas necesarias (`pdftotext -f A -l B`) y buscar con `grep`; nunca volcar un PDF o una transcripción entera al chat.
- Vistas generales de páginas a baja resolución solo para localizar figuras; recortar y comprobar una vez.
- Nada de capturas de pantalla de su PC si un archivo o una herramienta lo resuelve.
- Un chat por día: al cerrar, todo queda en el repo y en `estado.md`; el chat siguiente arranca de ahí.
- Respuestas de chat breves fuera de los bloques; el detalle va al bloque y a las tarjetas.

## Checklist antes de enviar (2-3 pasadas)
Título con Top y «Hoy: X/N» · todas las siglas definidas · valores a mano · todas las figuras en la lámina y citadas · 10-14 preguntas, teóricas primero, numeradas `1)` · origen al principio de cada pregunta · casos exigentes con distractores verosímiles · imágenes típicas en la lámina y casos con imagen si el tema lo pide · tips del profesor integrados · opciones en líneas separadas · bloque guardado en `bloques/<fecha>/` y subido · tarjetas con imágenes y `faltan: []` · cierre con `📊 Recuerda mirar Ajustes > Uso`.
