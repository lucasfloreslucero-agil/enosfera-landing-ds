# Enosfera · landing con el sistema de diseño nuevo

Prueba interna, no se comparte. Es la landing publicada en enosfera.com.ar (repo `enosfera-perfiles`) llevada al sistema de diseño de `sistema/DESIGN.md`: papel piedra, Petrona y Archivo, tinta de marca y arcilla solo en la acción principal.

- Mismos textos, las 13 preguntas frecuentes y el recorrido por perfil (`?perfil=productor|sommelier|creador|miembro`).
- Usa las fotos de la landing actual (en `img/`).
- El formulario no envía nada: al apretar "Enviar postulación" muestra un aviso de prueba.
- Sin Analytics, con `noindex` y `robots.txt` cerrado.

## Cómo se arma

`index.html` se genera, no se edita a mano. La fuente es `fuente/index.src.html`.

```bash
python3 fuente/build.py
```

El script pone los íconos (Lucide, desde `enosfera-app/node_modules/lucide-static`), el logo, las preguntas y las provincias, y copia las fotos desde `enosfera-perfiles/assets/img`. Para verla en local:

```bash
python3 -m http.server 4330
```
