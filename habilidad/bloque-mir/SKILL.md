---
name: bloque-mir
description: Prepara, corrige y convierte en tarjetas de Anki los bloques de estudio MIR (manual AMIR + Libro Gordo) de Ricardo, con su formato exacto. Úsala siempre que haya que preparar un bloque, corregirlo o generar sus tarjetas.
---

# Bloque MIR (método de Ricardo)

Ricardo prepara el MIR (enero 2028) con AMIR y escribe en español (Perú, hora de Lima). **Todo en español**, también los avisos de las tareas programadas. Sus preferencias completas están en su memoria (y copia en `metodo.md` del repo); esta habilidad es el **cómo** se hace cada bloque. Si algo de aquí choca con lo que él pida en el chat, manda lo que pida él. Si la conversación se comprime, decirle qué se resumió o cambió.

## Fuentes y dónde están las páginas
- **Manuales AMIR** (`Mn<ASIG>MIR20aED_Int.pdf`, p. ej. MnORMIR = Otorrino, MnCDMIR = Cardio, MnNMMIR = Neumo, MnGCMIR = Gine). Página del PDF = página impresa. El índice (págs. 1-10) da la página de inicio de cada tema y la tabla «distribución de preguntas» por tema (sirve para el **Top**: más preguntas = Top más alto).
- **Libro Gordo** (`LIBRO_GORDO_PREGUNTAS.pdf`): página del PDF = página impresa **+ 10**. Está a 2 columnas: extraer con `pdftotext -layout` y partir cada línea en el carácter **66** (columna 1 = `l[:66]`, columna 2 = `l[66:]`). La línea «Respuesta: N» a veces sale desordenada: confirmar con el comentario.
- **Cuaderno de imágenes del Libro Gordo** (`LGIMIR14aED_Int.pdf`): por años, 2 imágenes por página. 2025 = págs. 16-27, 2024 = 29-41, 2023 = 42-54, 2022 = 55-67, 2021 = 68-80, 2020 = 81-93. Para localizar: `pdftotext -f P -l P` y buscar «Imagen N».
- **Clases AMIR** (transcripción + PPT) en `pdfs/clases/` (CA = Cardio, GO = Gine, NM = Neumo, Nefro en PDF): fuente **igual de importante** que el manual. Buscar el tema con `grep -n -i` y leer solo ese tramo. Se integran en el bloque de su tema: explicaciones y **trucos de diagnóstico/tips de examen del profesor** (explicación, preguntas y tarjetas), diapositivas útiles en la lámina, casos de clase como preguntas (origen «clase»), lo que dice sin diapositiva como «dato extra del profesor»; lo dudoso de la transcripción con [?]. Sin mazo aparte. Si la clase llega después de estudiar el tema: **«bloque de clase»** con lo que añade, y sus tarjetas en los mazos normales del tema.
- Completar solo con fuentes fiables (guías SEC o similares).
- En el repo: manuales en `pdfs/manuales/`, Libro Gordo en `pdfs/libro_gordo/`, imágenes ya recortadas en `media/`, registro de temas y Tops en `temas.md`, plan del día en el Plan de Estudio (ver `INICIO.md`).

## 1. Preparar el bloque
Empezar a preparar hacia las **15:30** para que a las 16:00-16:30 arranque sin esperar. Manual AMIR **en orden, por patología, sin mezclar** conceptos; temas por Top (más preguntados primero); repaso en conjunto al final del tema.
1. Extraer el texto del tema (`pdftotext -f A -l B manual.pdf t.txt`) y las preguntas del Libro Gordo del tema (columnas partidas).
2. **Lámina** (una sola por bloque, abierta en el panel): renderizar las páginas (`pdftoppm -r 110`), hacer una vista general para localizar figuras, recortar a 200 ppp y montar con
   `python3 scripts/lamina.py salida.png "Título" img1.png "[1] etiqueta" img2.png "[2] etiqueta" ...`
   - **TODAS** las figuras, esquemas, tablas y recuadros útiles del manual («Recuerda», «Recordar para el MIR»…) van en la lámina y **se explican** en el texto con 📷 [n] donde toca mirarla. No basta con enviarlas.
   - Las imágenes de preguntas MIR van **sin** pie que revele la respuesta (recortar el pie si hace falta), con etiqueta «[n] … (pregunta X)».
   - Guardar cada recorte por separado (nombre `ASIG_Tn_figX_descripcion.png`) para las tarjetas.
   - **Imágenes típicas SIEMPRE** (en el MIR son de suma importancia, en todas las asignaturas): si la explicación describe una imagen característica (ECG en Cardio, Rx/TC en Neumo, lesión en Derma, fondo de ojo en Oftalmo, otoscopia en Otorrino, frotis en Hemato…), va en la lámina: del manual (aunque esté en otra página), del cuaderno de imágenes del Libro Gordo o de internet (fuente fiable) si no está. En **Dermatología, el máximo de imágenes** posible.
   - Toda imagen nueva se añade también a la **galería de esquemas** (https://claude.ai/artifact/QDPJ4dXsR2UCfx5gNrpeU1, mismo enlace; fuente local `galeria/galeria4.html`), al menos al cierre del día.
3. Escribir el bloque con este orden exacto (ver `references/ejemplo_bloque_express.md`):
   - Título: `# ASIG Tn · Bloque X/N (Top NN) · Hoy: X/N` (express: `Bloque 1/1 express`).
   - Subtítulo con tema, páginas y nº de preguntas MIR.
   - **Siglas del bloque** (todas, antes de usarlas; ninguna sin definir, p. ej. VA, VO, «H.»).
   - **📏 Valores a mano** (valores normales de todo lo que se maneje) en grupos pequeños, nunca todos juntos; sobre todo en Otorrino.
   - Explicación con **lenguaje sencillo pero contenido completo** (desde el 4 dic): por apartados, en listas (una idea por línea), con negritas, (MIR año, n.º) donde el manual lo marca, ⭐ en lo más preguntado y 🧠 mnemotecnias para listas o combinaciones difíciles (destacar SIEMPRE las del manual AMIR).
     - **💡 El porqué de lo clave**: una línea de mecanismo donde ayuda a deducir la respuesta en un caso (p. ej. «la cuerda no tiene linfáticos → el glótico da pocos ganglios → mejor pronóstico»).
     - **🎯 Cómo lo pregunta el MIR**: en cada apartado importante, una línea con la trampa o el distractor típico (sacado del Libro Gordo).
     - **Profundidad según el Top**: Top altos = todo el manual con porqué y diagnóstico diferencial; express = solo lo preguntable, también con su porqué. Explicar mejor, no más largo (los bloques largos le marean; si es denso, dividir y mandarlo a Anki por secciones, un subdeck por sección).
     - **Grupos de fármacos que no conoce**: primero qué son, cómo funcionan y dónde actúan; comprobar que lo entendió y solo entonces casos. En el tratamiento, el fármaco concreto de elección y cómo actúa en esa patología.
     - **Entidades que se confunden**: de una en una, cada una con su explicación y sus preguntas; si ayuda, un **esquema visual claro** que las compare (sin llenar de dibujos).
     - **Flujograma / mapa mental** cuando algo no se entienda o en lo de suma importancia (cómo se diagnostica, cómo se genera, evoluciona y trata, por qué un fármaco es mejor); también va a Anki.
     - Al final del tema: **cuadro resumen comparativo** con «datos clave» (le encantan), también a Anki.
     - Nunca la palabra «estirpe»: «tipo de cáncer» o «tipo histológico».
   - Si conecta con algo ya visto: **recuadro de repaso** breve pero algo detallado que refresque ese bloque.
   - **Casos SIEMPRE tipo MIR exigente** (5 dic, regla fija): la base son las preguntas del Libro Gordo del tema (reescritas, no copiadas) y, si no hay, casos nuevos **igual de exigentes** siguiendo su patrón: un caso clínico con datos que obliguen a **deducir** (edad, antecedentes, exploración, pruebas con valores), **distractores verosímiles** (los errores típicos que el MIR pone; nada de opciones absurdas como «aspirina» para rellenar) y la pregunta sobre lo que el MIR repite. Objetivo: que sean preguntas que «casi fijo caen». Usar SIEMPRE: las líneas marcadas (MIR …) del manual, los recuadros «Recuerda»/reglas, y lo que dice el profesor en la clase (trucos de diagnóstico, tips de examen), tanto en la explicación como en las preguntas. Las teóricas siguen siendo cortas y directas.
   - **Preguntas: 10-14** (según importancia), cortas y puntuales, centradas en lo preguntable. Primero TODAS las teóricas (abiertas: clasificaciones, listas, pasos, definiciones), luego TODOS los casos A-D; nunca mezcladas; evitar «relaciona cada…». Numeradas `1)` `2)` … (**nunca** `1.`, ni en las teóricas: él pega la sección y responde al lado). Cada sigla con su significado entre paréntesis. El origen va **al principio** de cada pregunta: `*(propia)*`, `*(clase)*` o `**MIR 2022 #68 (reescrita)**`. Enunciado completo que diga qué hay que responder. Opciones **una por línea** (`- A) …`). No preguntar nada que no se haya explicado. Preguntas en el chat, nunca en artefactos.
   - **Preguntas con imagen siempre que el tema lo pida**: buscar en el cuaderno de imágenes del Libro Gordo las preguntas con imagen del tema (y, si no hay, usar una imagen típica de internet o del manual en un caso propio); en cada bloque con patología visual, al menos un caso con imagen. La imagen va en la lámina sin pie que revele la respuesta y el caso dice «ver imagen [n]».
   - **Libro Gordo completo**: sus preguntas del tema van como extra en su bloque (si abarcan muchos bloques, en un apartado final de refuerzo). Las redundantes o que no caben en 14 van directas a Anki como **«sorpresa»** (pregunta completa + explicación); si son muchas y de conceptos distintos, ampliar el límite.
   - Cerrar con `📊 Recuerda mirar Ajustes > Uso`.
4. Enviar: primero la lámina (SendUserFile, display render), luego el bloque (SendUserMessage). **Un bloque cada vez, nunca dos juntos**; el siguiente se prepara mientras responde y se envía junto con la corrección.
5. **Guardar al enviar** (regla fija desde el 5 dic): el texto completo del bloque en `bloques/<fecha>/<ASIG>_Tn_Bk.md` + su lámina, y commit + push en ese momento. Si Ricardo cambia de chat, el siguiente carga ese bloque en vez de rehacerlo.

## 2. Corregir (ver `references/ejemplo_correccion.md`)
- Resultado X/N. Acertadas: ✅ y como mucho un aporte breve.
- Teóricas incompletas: ⚠️ y lo que faltó.
- MC falladas o dudosas: **enunciado completo, opción marcada, correcta con explicación paso a paso de cómo llegar al diagnóstico y por qué fallan las otras**, 🔑 pista del examen.
- **Descarte** (desde el 7 dic): en cada caso fallado o dudoso, qué dato del enunciado elimina cada opción incorrecta («❌ B) … → se descarta porque …»). También en su tarjeta.
- **Preguntas con imagen**: al corregir (acierte o falle), enseñarle a leer la imagen: qué se ve, dónde mirar y qué hallazgo da el diagnóstico (p. ej. «ST elevado en II, III y aVF → inferior»). Lo mismo en su tarjeta, con la imagen.
- Responder sus dudas. Lo que dice no saber o pide explicar se convierte en tarjeta.

## 3. Tarjetas (justo después de corregir)
Script por bloque como `references/ejemplo_tarjetas.py`, usando `scripts/lib2.py`:
- `c2(deck, tag, pregunta, respuesta_corta, [puntos], img=[...], pista=, det=, mnemo=, trampa=, recuerda=, siglas=[(sigla, significado)])`
- `case(deck, tag, enunciado, [opciones A-D], respuesta, [explicación], fimg=[imagen del enunciado], pista=, recuerda=, siglas=)` (case NO acepta `trampa`).
- `lib2.AUTO.update(siglas_auto.OR)` (o `.CD`, `.NM`) + siglas propias del bloque.
- Mazo: `MIR::<Asignatura>::(Top NN) Tn Nombre::B<k> Nombre del bloque` (el importador lo numera solo). Etiqueta `ASIG_Tn Bk` y `… caso` para casos.
- **Formato**: respuesta corta en negrita arriba, detalle debajo con los puntos uno debajo de otro («- X: …»), nunca de corrido; opciones de los casos en vertical; toda la info en la respuesta (no hace falta consultar otra fuente); al final, los conceptos raros y el significado de las siglas.
- **Pregunta autosuficiente**: con contexto completo (nunca «mismo paciente» sin contexto) y que diga qué hay que responder.
- **Contenido obligatorio**: imágenes siempre (nunca quitarlas); todo dato extra oficial (manual, Libro Gordo, profesor); valores y cortes (p. ej. oliguria < 400 ml/día); en los casos, el valor normal de los parámetros del enunciado; recordatorio muy breve si cita un concepto de otro tema (p. ej. Eisenmenger).
- **Por patología**: 1-2 de **«detección rápida»** (síntoma + dato + dato distintivo = enfermedad) con su dato llave (p. ej. «espículas/plata/anti-PLA2R → membranosa»); **🔑 Pista del examen** donde sirva (p. ej. «SIADH → vaptanes»); tratamiento = fármaco de elección + cómo actúa, y ficha del grupo de fármacos cuando aparezca; un par de casos por bloque. Estadios de cáncer de pulmón: «el estadio X se forma por qué T+N y qué tratamiento».
- Cuadros, flujogramas y esquemas de Claude también a Anki: listas largas partidas en tarjetas de 2-3 (con los nombres en el enunciado); flujogramas con orden, enteros.
- Los fallos del alumno van con explicación paso a paso. Preguntas del Libro Gordo que no cupieron: tarjetas «sorpresa».
- Cantidad (desde el 8 dic): **~12 tarjetas por bloque de media** (Top altos hasta 18, Top medios ~15, express ~10), **sin saltarse nada oficial**: 1 tarjeta = 1 idea preguntable con sus puntos uno debajo del otro; sin duplicar teórica y caso; si el concepto de una pregunta del Libro Gordo ya tiene tarjeta, va como línea «Así lo preguntó el MIR 2024 #72» («sorpresa» aparte solo si es concepto nuevo). Siempre tarjeta propia: fallos y dudas, datos del profesor y tablas que el manual dice que se preguntan.
- Banco mixto: no duplicar (reprogramar la que ya existe); las nuevas en su asignatura con etiqueta `banco::mixtoNN`.
- **Revisar 2-3 veces** antes de cerrar el archivo: imágenes, siglas, conceptos, valores.
- Copiar las imágenes a una carpeta `media_<fecha>/` y añadir el bloque al archivo del día:
  `python3 scripts/build_dia.py AAAA-MM-DD cards_a.json cards_b.json ...` → `/mnt/user-data/outputs/anki/anki_DIA_AAAA-MM-DD_MIR.txt` (avisa si falta alguna imagen: debe decir `faltan: []`).
- Por la noche: llevar archivo + imágenes a la carpeta `importar` de su Anki (`C:\Users\ricar\AppData\Roaming\Anki2\importar\`, imágenes en `importar\media\`; si una imagen ya existe y se rechaza, es la misma: no pasa nada). Él importa con Herramientas → «Importar archivos de Claude».
- **Verificar**: copiar su `collection.anki2` y comparar el **primer campo** de cada tarjeta del archivo del día (no hay columna guid) y que sus imágenes estén. Ningún bloque está terminado hasta que sus tarjetas están en Anki.
- Commit + push tras cada bloque (tarjetas `.py`/`.json`, imágenes nuevas a `media/`, `estado.md`).
- **Cierre del día** con las casillas: bloques hechos · tarjetas generadas · tarjetas importadas · repo actualizado; y revisar qué figuras/recuadros útiles del día se saltaron, para verlos.

## 4. Ahorrar uso (el límite semanal es justo)
- Leer solo las páginas necesarias (`pdftotext -f A -l B`) y buscar con `grep`; nunca volcar un PDF o una transcripción entera al chat.
- Vistas generales de páginas a baja resolución solo para localizar figuras; recortar y comprobar una vez.
- Nada de capturas de pantalla de su PC si un archivo o una herramienta lo resuelve.
- Un chat por día: al cerrar, todo queda en el repo y en `estado.md`; el chat siguiente arranca de ahí.
- Respuestas de chat breves fuera de los bloques; el detalle va al bloque y a las tarjetas.

## Checklist antes de enviar (2-3 pasadas)
**Bloque**: título con Top y «Hoy: X/N» · todas las siglas definidas · valores a mano en grupos pequeños · TODAS las figuras en la lámina, citadas con 📷 [n] y explicadas · imágenes típicas en la lámina · 💡 porqué y 🎯 cómo lo pregunta el MIR · mnemotecnias del manual · tips del profesor integrados · sin «estirpe» · 10-14 preguntas, teóricas primero, numeradas `1)` · origen al principio de cada pregunta · casos exigentes con distractores verosímiles · casos con imagen si el tema lo pide · opciones en líneas separadas · nada preguntado sin explicar · guardado en `bloques/<fecha>/` y subido · cierre con `📊 Recuerda mirar Ajustes > Uso`.
**Tarjetas**: autosuficientes · imágenes y `faltan: []` · detección rápida y 🔑 pista · valores normales en casos · fallos explicados · «sorpresa» del Libro Gordo · importadas y verificadas.
