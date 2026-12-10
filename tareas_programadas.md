# Tareas programadas (estado 5 dic 2026)

Las que siguen activas se crearon desde el chat del 4 dic y **despiertan ese chat** (caro). Plan: recrearlas como tareas que abren un chat nuevo y ligero, que lee este repositorio (`INICIO.md`, `estado.md`) y necesita la PC de Ricardo encendida con la app de Claude (para su Anki).

## Diarias (ligeras, no abren archivos: se dejan como están)
- **Recordatorio Anki de la mañana** (9:50 Lima, Sonnet, solo texto al teléfono).
- **Recordatorio cierre del día** (22:50 Lima, Sonnet, solo texto).

## Chat del día (CREADAS el 5 dic, abren un chat NUEVO cada vez)
- «Chat del día MIR: preparar bloque 1 (lun-sáb 15:25)» y «… (domingo 14:25)». Requieren su PC. ⚠️ NUNCA BORRARLAS: borrar una tarea borra también todos los chats que creó. Para pararlas, desactivarlas.

## (Referencia) Qué hace la tarea del chat del día
- A las 15:25 Lima (14:25 los domingos): abrir un chat nuevo = «chat del día», seguir `INICIO.md`, preparar el bloque 1 (y avanzar recursos del bloque 2) y enviárselo (lámina con SendUserFile render + bloque con SendUserMessage), título «Tema · Bloque X/N (Top NN) · Hoy: 1/N», cierre «📊 Recuerda mirar Ajustes > Uso». No crear chat en días de pausa (24, 25, 30, 31 dic; 1 ene; 12 mar; 27-28 mar; 2 abr) ni si el Plan no tiene bloques. Si `estado.md` ya marca «chat del día iniciado» con la fecha de hoy, no crear otro.

## Con fecha
Las que no dicen «convertida» siguen despertando el chat grande del 4 dic: el chat del día que las vea próximas debe recrearlas (create_trigger con requires_local_device y run_once_at, prompt autosuficiente que lea este repo) y borrar la antigua (las antiguas NO crearon chats, se pueden borrar sin perder nada).
- **Dom 6 dic** — Lo hace el chat del domingo (tarea de 14:25): análisis semanal + 40 sanguijuelas + las 26 marcadas de `revision/`. (La antigua de las 14:30 se borró.)
- **Lun 7 dic, 9:25** — ✅ YA CONVERTIDA a chat nuevo (5 dic). Fin de la recuperación de Anki (con control de su PC, antes de que repase): mazo MIR «Este mazo»: repasos/día 9999 y nuevas/día 70. Reparto 2 de nuevas («Este mazo» de cada especialidad, sin tocar «Predeterminado»): 06 Neumologia 20 (T1 primero) · 03 Cardiologia 15 · 08 Ginecologia 15 · 16 Otorrinolaringologia 10 · 17 Dermatologia 5 · 13 Nefrologia 5; repasos de cada especialidad 9999; orden «Mazo, luego fecha de revisión». NO tocar FSRS. Comprobar con captura, soltar el control e informar.
- **Vie 11 dic, 14:30** — Control semanal: pendientes, tiempo, AUDITORÍA DE MAZOS (Plan vs mazos reales: Gine, deudas 2-9 dic, primeros temas de Digestivo) y programar lo que falte para el fin de semana.
- **Dom 13 dic, 14:30** — Análisis semanal (informe `Anki2/informes/informe_ultimo.json` del complemento Informe MIR). El lun 14 hay clase de Digestivo; del 14 al 19 nuevas = 35, todas de Digestivo. SM 06 es el dom 20.
- **Lun 14 dic, 9:40** — Nuevas del mazo MIR a 35, todas de Digestivo hasta el sáb 19 (resto 0 nuevas); todas las vencidas.
- **Vie 18 dic, 14:30** — Control semanal + auditoría de mazos (Digestivo de la semana).
- **Dom 20 dic, 14:30** — Análisis semanal; empiezan vacaciones AMIR: nuevas a 120 (20-23 y 26-29 dic, 2-6 ene), sin tope de repasos; recordar pausa (24, 25, 30, 31 dic, 1 ene: sin nuevas).
- **Mié 23 dic, 14:30** — Antes de la pausa: carga de vencidas y plan de vuelta (26-29 media jornada; 2 ene vuelta).
- **Lun 28 dic, 14:30** — Mitad de la pausa: vencidas acumuladas y cómo recuperarlas.
- **Sáb 2 ene, 9:40** — Vuelta de la pausa: todas las vencidas primero; hasta 120 nuevas del 2 al 6 ene (si las vencidas pasan de ~5 h, bajar nuevas).
- **Dom 3 ene, 14:30** — Análisis semanal; preparar la vuelta (jue 7 ene: Digestivo parte 2, T27, T29, T30).
- **Vie 8 ene, 14:30** — Control semanal + auditoría (empieza Hematología T8 B1-B3 con los express de Digestivo; sáb 9 repaso DG con el Libro Gordo; dom 10 simulacro SM 07 8:00-12:30, corrección el lun 11).
- **Dom 31 ene, 14:30** — Control: horas reales de Anki/día y segundos por tarjeta de enero; si Anki + bloques > ~10 h/día, proponer Plan B (4 bloques/día feb-mar); «Días fáciles»: recomendar si activar el domingo en «Reducido».

- 10 dic 2026: «Chat del día MIR» lun-sáb 15:25 (trig_01U31A7svjsPATwftHUwKN5S) y domingo 14:25 (trig_01YLriDzPLp9ThNY3VqVpA1Y) DESACTIVADAS por petición de Ricardo (no borrar).
