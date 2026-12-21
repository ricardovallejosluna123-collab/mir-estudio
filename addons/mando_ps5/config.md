**Mando PS5 para Anki**

- `botones`: número de cada botón tal como lo ve Windows (0 = primero). Si alguno no responde, usa *Herramientas → Mando PS5: probar botones* para ver el número real y cámbialo aquí.
- `acciones` posibles: `mostrar_o_bien`, `mostrar`, `otra_vez`, `dificil`, `bien`, `facil`, `deshacer`, `marcar_estrella`, `bandera_roja`, `nada`.
- En la pregunta, solo **X** (`mostrar_o_bien` o `mostrar`) da la vuelta a la tarjeta; los demás botones de respuesta no hacen nada hasta ver la respuesta (para no calificar sin querer).
- En la pantalla del mazo, **X** empieza a estudiar.
- `solo_con_anki_en_primer_plano`: si es true, el mando no hace nada mientras juegas o usas otra ventana.
- `palanca_desplaza_tarjeta`: la palanca izquierda (L3) desplaza la tarjeta arriba, abajo y a los lados. Cuanto más la inclinas, más rápido va. `velocidad_palanca` = píxeles por segundo con la palanca a tope.
- `zona_muerta_palanca`: súbelo (p. ej. 0.25) si la tarjeta se mueve sola con la palanca suelta.
- `touchpad_mueve_raton`: el touchpad mueve el ratón y hundirlo hace clic izquierdo. `sensibilidad_touchpad`: 0.7 más lento, 1.5 más rápido.
