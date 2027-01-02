# Cómo empezar cada chat del día (léelo primero)

Ricardo prepara el MIR (enero 2028) con AMIR. Escribe en español (Perú, hora de Lima). Sus preferencias completas están en su memoria; `metodo.md` es la copia de seguridad.

## 🔴 PLAN B DE ANKI Y COLCHONES (1 ene 2027, obligatorio; pedido por Ricardo: «no te lo olvides»)
- **Al EMPEZAR cada día y en el análisis del domingo**: `python3 control/control_atraso.py <collection.anki2>`. Decirle el resultado en una línea.
- Si sale 🔴: recordarle ese mismo día el plan B (`control/PLAN_B.md`) con sus datos y preguntarle si lo aplica. Decide él.
- Si sale 🔔 (10, 17, 23 y 26 feb): avisarle de que mañana es colchón y preguntarle si tiene algo importante y si sube a 100 nuevas. Nada se cambia sin su OK.

## 🔴 CONTROL ANTI-DEUDA (22 dic 2026, obligatorio; pedido por Ricardo: «que esto jamás vuelva a ocurrir»)
1. **AL EMPEZAR y AL CERRAR**: `python3 control/control_deuda.py <collection.anki2> plan/<último>_live.html`. Lista los temas ya estudiados sin ninguna tarjeta. Decirle el resultado en una línea. Lo que salga en rojo y no esté en «Tarjetas que te debo» se apunta ESE día.
2. **Candado**: no se envía el bloque siguiente hasta que las tarjetas del anterior estén GENERADAS y guardadas en el repo.
3. **Sus respuestas se guardan SIEMPRE**, literales, con la corrección: `bloques/<fecha>/<ASIG>_Tn_Bk_correccion.md`, y commit + push, ANTES de hacer las tarjetas.
4. Una tarea «Lo hace Claude» solo se marca lograda si se comprobó en su Anki.
5. Deuda de Gine y TEP: sus respuestas de noviembre están en el chat grande bb0ad244-28c0-4379-8a22-6f37c48aca88 (2.479 turnos; el buscador NO lo encuentra: abrir con read_conversation y page_token «tNNNN»). Orientación: T5 ≈ 1804-1830 (22 nov) · T10, T30, TEP B1 ≈ 1831-1870 · T28, T2 ≈ 1870-1899 (24 nov) · T2 B2 = 1920-1921, T12 B1 = 1922-1923, T12 B2 = desde 1924 (25 nov; ver deudas/GC_T2_T12_respuestas_noviembre.md) · T23 ≈ hasta 1935 (25) · T32 = hasta 1956, T20 = 1968-1970 (26) · T19 = 26 nov, por localizar cerca. Leer SOLO los turnos del tema antes de hacer sus tarjetas e incluir sus fallos.

## 📌 TABLERO DE DEUDAS (26 dic 2026, idea de Ricardo: «para evitar otra vez las deudas»)
- **Qué es**: `deudas/registro.json` = todo lo pendiente a medio (hasta 1 mes) y largo plazo, con fecha, responsable y estado. `deudas/TABLERO.md` = el informe, que se genera solo comprobando su Anki.
- **Cuándo**: al EMPEZAR y al CERRAR cada día: `python3 control/tablero_deudas.py <collection.anki2>`. Decirle a Ricardo UNA línea: «Deudas: X de Y en Anki · Z vencidas». El informe entero, solo los domingos o si lo pide.
- **Entrar**: lo que quede sin hacer al cierre del día entra en el registro ESE día, con fecha. Nada se apunta solo en `estado.md`.
- **Salir**: una deuda de tarjetas solo se cierra cuando el script las encuentra en su colección. Nunca a mano.
- **Vencidas**: se hacen justo después de enviar el Bloque 1, mientras él hace sus Anki. No se dejan para el cierre.
- **Doble control**: que estén en Anki no basta; mirar también cuántas ha VISTO (el 26 dic, GC T29 y T19 tenían 0 de 46).

## Arranque (en este orden)
1. Clonar (si no está): `git clone --depth 1 https://github.com/ricardovallejosluna123-collab/mir-estudio /home/claude/mir-estudio`
2. Leer `estado.md` (pendientes y registro) y `temas.md` (dónde está cada tema).
3. Abrir el **Plan de Estudio** (https://claude.ai/artifact/T1YxNUdqvTBVxxgUnTEPEz, Artifact read) y ver qué toca HOY, en orden. Mostrárselo brevemente.
4. Marcar en `estado.md` «Chat del día iniciado: <fecha>» y hacer commit + push.
5. Preparar el bloque 1 con la habilidad **bloque-mir** (si no está instalada, seguir `habilidad/bloque-mir/SKILL.md`). Herramientas en `herramientas/` (lib2.py, siglas_auto.py, build_dia.py, lamina.py). Imágenes ya hechas en `media/`.

## Controles y análisis con fecha (desde el 13 dic)
Ya no hay tareas que salten solas: mira `tareas_programadas.md` → «Con fecha». Si hoy toca un **control/análisis** (o quedó uno pendiente), hazlo **al final del día**, tras los bloques. Si toca un **cambio de límites de Anki** (14 y 20 dic, 2 y 7 ene), hazlo **al empezar**, antes de sus Anki. Anki se sincroniza por AnkiWeb: la colección de cualquier equipo (PC o laptop) tiene TODO el historial de repasos tras sincronizar; lo único local de cada equipo son los datos de los complementos (Informe MIR, Temporizador/Cronómetro MIR).

## Durante el día
- **Al ENVIAR cada bloque, guarda su texto completo** en `bloques/<fecha>/<ASIG>_Tn_Bk.md` (y su lámina) y haz commit + push en ese momento, antes de esperar la respuesta. Así, si Ricardo cambia de chat, el siguiente chat tiene el bloque exacto y no lo rehace (el 5 dic el B2 no se guardó y hubo que regenerarlo).
- Un bloque cada vez; corregir; generar sus tarjetas; **commit + push después de cada bloque** (tarjetas, imágenes nuevas a `media/`, estado).
- Copiar al trabajar: `cp herramientas/*.py <dir de trabajo>/` y crear `media_<fecha>/` con las imágenes del día (build_dia.py busca `media_*`).

## Cierre del día
1. Archivo del día → `C:\Users\ricar\AppData\Roaming\Anki2\importar\` e imágenes → `importar\media\` (device_commit_files; si un nombre ya existe, no hace falta reescribirlo).
2. Él importa; verificar en su colección (stage de `collection.anki2`, comparar el primer campo de cada tarjeta) que entraron todas con sus imágenes.
3. Actualizar `estado.md` (registro con las 4 casillas, pendientes) y guardar el archivo del día en `bloques/<fecha>/`. Commit + push.

## Si algo falla
- GitHub no responde → pedirle que adjunte el PDF del día; el chat antiguo (4 dic) conserva todo como archivo.
- El chat no está vinculado a su PC → enviarle el archivo del día con SendUserFile para que lo guarde él en la carpeta importar.

## Desde el 8 dic: chat del día abierto por Ricardo cada mañana (Opus 5.5 · Alto)
Ya NO hay tarea de las 15:25 (Ricardo la desactiva; nunca borrarla). Cada mañana, antes de sus Anki, Ricardo abre un chat nuevo en nivel Alto y dice «empezamos el día». Ese chat: clona el repo (add_repo con access push), marca «Chat del día iniciado» en estado.md, muestra el Plan y lo que toca hoy, PREPARA el Bloque 1 (o lo carga si ya está en `bloques/<fecha>/`), envía la lámina (SendUserFile render) y el bloque (SendUserMessage) y sigue el día según este archivo. Ya no se cierra con «Ajustes > Uso» (8 dic: él lo mira solo).

> **Desde el 20 dic 2026 (aprobado por Ricardo):** por bloque, 7 tarjetas activas y el resto con etiqueta `reserva`, suspendidas hasta la fase de repaso (junio). Retención 80 %. Nuevas 20 → 40 (27 dic) → 50 (7 ene). Cualquier cambio en Anki o en el Plan: avisarle antes y esperar su OK.

> **Correcciones (20 dic 2026, pedido por Ricardo):** en cada caso fallado o dudoso, escribir SIEMPRE el texto completo de la opcion que marco y de la correcta, no solo la letra («Correcta: C) Aparece en fases previas a la cirrosis»), y en el descarte el texto de cada opcion, para que no tenga que subir a buscarla.

> **IMÁGENES, regla fija (22 dic 2026, pedido por Ricardo):** en TODO bloque con imagen (Rx, TC, RM, eco, ECG…): 1) antes de enviarlo, añadir su caso al «Entrenamiento de imágenes» (modelo de caso: el primero de `const C` en `io/rodear/index.html`, con img, W, H, t, q, e (polígono), ok, como, `desde` y los pasos `sg` (signo) y `dx` (diagnóstico), cada uno con 4 opciones y su descarte. El enunciado NO debe revelar el signo ni el diagnóstico; publicar en slug 7ead338c-ae22-4424-8781-d0c781ce5144) y poner el enlace en el bloque, junto a la pregunta: «hazlo DESPUÉS de responder»; 2) la misma imagen entra en la Pizarra MIR con fecha del día siguiente; 3) al corregir, mirar también lo que hizo en la Pizarra (`db_list`, colección `imagenes`). No esperar a que él lo recuerde.

> **ABRIRLE LAS PÁGINAS, regla fija (22 dic 2026, pedido por Ricardo «para no olvidarnos»)** — con `open_artifact` + el enlace en el mensaje:
> 1. Bloque con imagen → abrir el **Entrenamiento de imágenes** (7ead338c-ae22-4424-8781-d0c781ce5144) al enviar la corrección, o cuando ya haya respondido esa pregunta.
> 2. Tras corregir el **último bloque del día** → abrir la **Pizarra MIR** (0e04289d-84f0-450c-8c84-7d93fe516c24): 5 imágenes.
> 3. En el **cierre del día** → abrir el **Plan de Estudio** (d2a14c44-661a-40bc-bc88-25dff3d6e84b), repasar con él qué marcar (lograda / no lograda) y actualizar lo que haya cambiado. Comprobar que lo marcado como hecho por Claude esté hecho DE VERDAD (en Anki), sobre todo «Tarjetas que te debo».

> **ORDEN POR TOP, regla ESTRICTA (22 dic 2026, Ricardo):** temas y TARJETAS siempre en orden de Top (nº de preguntas), no por calendario. Nunca pasar a un Top bajo con uno alto sin sus tarjetas. Altos primero, medios con intensidad normal, bajos (≤ 2 preguntas) a reserva. Control: `python3 analisis/2026-12-22/auditoria_tops.py <collection.anki2>` cada viernes y al cerrar cada asignatura.

- **Entrenamiento de imágenes: ahora GUARDA** (23 dic): `db_list` colección `intentos` del slug 7ead338c (caso, dia, zona 0-2, sg, dx, lo que marcó). Leerlo al corregir el bloque y en el cierre; los signos o diagnósticos fallados → explicarlos y tarjeta. Los casos nuevos van delante y salen como pendientes; los hechos no se repiten.

- **Fallos de la Pizarra → Anki** (acordado con Ricardo, 23 dic): al acabar la tanda, leer `imagenes`. Por cada fallo de diagnóstico: ¿ya hay tarjeta con ESA imagen? Sí → no duplicar: reprogramarla para el día siguiente y comprobar que lleva la imagen LIMPIA delante y la ANOTADA detrás. No → tarjeta nueva así (caso A-D + imagen limpia; detrás, anotada, dónde mirar y descarte). Solo falla la zona → sin tarjeta; la Pizarra la repite a los 2 días. Si falla 2 veces → re-explicar en el chat.

> **TODAS LAS IMÁGENES DEL BLOQUE, regla fija (23 dic 2026, pedido por Ricardo):** al «Entrenamiento de imágenes» va CADA imagen de pregunta del bloque, no solo una (el 23 dic faltaban las TC de la 8 y la 9 del CD T10). Modelo: `bloques/2026-12-23/cd10_img.py` (función `nuevo`). Si las explicaciones destripan preguntas aún sin responder, publicarlas junto con la corrección.
> **Modo concentración**: en el cierre, leer `addons21/modo_concentracion/user_files/bloques.json` (minutos reales por bloque).

> **TEMAS NUEVOS, regla fija (23 dic 2026, Ricardo preguntó por qué faltaban):** antes de enviar un bloque, repasar SUS PREGUNTAS Y OPCIONES: todo fármaco que aparezca (también en las opciones incorrectas) va explicado antes en el bloque, con su grupo, su «apellido» (terminación) y para qué sirve; y toda lista difícil lleva su mnemotecnia DENTRO del bloque, diciendo si es del manual o de Claude. Los nombres de fármacos son uno de sus mayores problemas (cuadro modelo: media/PQ_farmacos_apellidos.png).

> **COMPARAR CON EL MANUAL, regla fija (25 dic 2026, Ricardo: «creo que faltan muchas cosas»; el PQ T4 B2 preguntaba por el delirio sin explicarlo):** antes de ENVIAR cada bloque, aunque ya esté preparado: 1) extraer el texto del manual por columnas (pymupdf, `clip`) y comprobar línea a línea qué falta: todo lo marcado (MIR), «Recuerda», reglas mnemotécnicas, definiciones, diferenciales y contraindicaciones; 2) buscar CADA término de las preguntas, las opciones y la clave dentro de la explicación; si no está, se explica o se cambia la pregunta; 3) lo que no sea del manual, marcarlo «dato extra» o «de Claude».

> **PREGUNTAS EN LAS IMÁGENES, regla fija (28 dic 2026, pedido por Ricardo):** el Entrenamiento y la Pizarra tienen al final de cada caso la caja «Pregunta sobre esta imagen». Al corregir y en el cierre, leer la colección `preguntas` de los dos (`db_list`). Cada caso nuevo del Entrenamiento lleva `partes`: el mapa numerado que dice QUÉ ES CADA PARTE de la imagen y POR QUÉ el hallazgo es esa zona (modelo: caso `mixoma`).

> **PEDIDOS DE LA PIZARRA, regla fija (28 dic 2026, pedido por Ricardo):** al corregir cada bloque y en el cierre, leer `pedidos` de la Pizarra (slug 0e04289d) y hacer o reprogramar la tarjeta de cada `pendiente`; después marcarla `hecha` (detalle en pizarra/README.md). Si pide algo parecido escribiéndolo en la caja de preguntas, vale igual.
