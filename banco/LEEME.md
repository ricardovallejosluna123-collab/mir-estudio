# Mini simulacros (artefacto «Banco MIR mixto», slug df3364d0-1ea3-445b-9591-c7ec4718c875)
- Cada sesión = documento en la colección `sesiones` (modelo: mixto-02.json). Página: banco.html → /home/claude/pub/banco/index.html.
- **Desde el 22 dic, SIEMPRE con preguntas de imagen que se rodean: 4-5 si el mini es de 25-30, 2-3 si es de 15-20.** Solo de temas ya estudiados.
- Campos extra de la pregunta: `img` («img/x.jpg»), `imgA` (la anotada), `w`, `h`, `pide` («Encierra…»), `zonas` = [{"x","y","rx","ry"}] en fracciones. Se copian de pizarra/casos.json (ahí las zonas son listas: pasarlas a objetos). Publicar esas imágenes en el artefacto (publish_files, patch) ANTES de cargar la sesión.
- El trazo queda en `respuestas/<sesión>.items.<id>.t`; el resultado trae `zonas` y `zonasBien`. La zona no suma ni resta en la neta. Al corregir: hallazgo mal rodeado = se explica aunque haya acertado la opción.
- No repetir una imagen que haya hecho en la Pizarra en los últimos días (mirar `imagenes`).
