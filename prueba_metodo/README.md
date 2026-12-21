# Prueba: ¿qué método le funciona mejor a Ricardo?
Preparada el 21 dic 2026. Compara dos formas de repasar con SUS datos.

- **Método A (el de ahora)**: 7 tarjetas activas por bloque.
- **Método B**: 4 tarjetas activas, de una sola pregunta, y 5 casos nuevos a los 7 días.

El método de cada bloque se eligió por sorteo dentro de cada pareja (temas parecidos):

| Pareja | Método A | Método B | Casos de B |
|---|---|---|---|
| 1 | Digestivo T43 B3 (21 dic) | Digestivo T43 B2 (21 dic) | 28 dic |
| 2 | express T5+T7 (27 dic) | Digestivo T48 B1 (22 dic) | 29 dic |
| 3 | Digestivo T19 B1 (23 dic) | Digestivo T19 B2 (25 dic) | 2 ene (el 1 es pausa) |
| 4 | Psiquiatría T4 B2 (26 dic) | Psiquiatría T4 B1 (26 dic) | 2 ene |

Si un bloque se estudia otro día, sus casos se mueven lo mismo.

**Examen final**: domingo 17 ene, 24 casos nuevos (3 por bloque), mezclados y sin decir de qué método es cada uno. `casos.json` → `examen_final`.
**Se mide**: aciertos en el examen final (12 de A y 12 de B) y minutos por bloque (Anki + casos).
**Se decide así**: si empatan (diferencia de 2 o menos), gana el que gaste menos minutos. Si la diferencia es de 3 o más, se repite con otras 4 parejas antes de cambiar nada. Con 12 contra 12 solo se ven diferencias grandes: es una pista, no una demostración.
**Reglas**: las tarjetas que no se activan van en reserva, no se borran. No enseñar a Ricardo los casos ni sus respuestas antes de tiempo. No comentar en las correcciones que un caso va a volver a salir.
`casos.py` genera `casos.json` con el orden de opciones fijo.
