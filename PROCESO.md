# PROCESO - CursosAppV2

## Objetivo

Construir un catálogo web de cursos virtuales con Flask. La primera versión presenta los cursos de Python, R y Linux, los certificados, dos llaveros pixel-art, una oferta combinada y un espacio público de reseñas.

La compra no forma parte de esta versión. Los botones de adquisición muestran `Próximamente` y no apuntan a una ruta de pago.

## Estructura

- `app.py`: crea Flask, define las rutas y valida las reseñas.
- `data.py`: mantiene separados los datos de cursos, productos y oferta.
- `templates/base.html`: contiene la navegación, Bootstrap, mensajes y estructura común.
- `templates/inicio.html`: portada con el hero-terminal y resumen del catálogo.
- `templates/cursos.html`: catálogo de los tres cursos.
- `templates/tienda.html`: los dos llaveros de plástico pixel-art.
- `templates/oferta.html`: pase de los tres cursos y regalo por reseña.
- `templates/resenas.html`: formulario y listado temporal de reseñas.
- `static/css/styles.css`: identidad visual, tarjetas, responsive y accesibilidad.
- `static/js/main.js`: contador visual del comentario.
- `static/images/`: cinco ilustraciones SVG creadas localmente.
- `tests/`: pruebas de datos, rutas, plantillas y recursos.

## Dirección visual

La interfaz usa la idea de un pequeño laboratorio de código: una terminal de bienvenida como elemento distintivo, módulos de aprendizaje como tarjetas y etiquetas de consola para precios y metadatos.

- Azul tinta: estructura y concentración.
- Papel frío: superficie de lectura.
- Coral: señal, acción y llamada visual.
- Violeta: sintaxis y productos de comunidad.
- Menta: confirmación y progreso.

La tipografía combina `Bricolage Grotesque` para titulares, `Manrope` para lectura y `DM Mono` para metadatos. Bootstrap se carga desde CDN; los estilos de marca están en `static/css/styles.css`.

## Datos del catálogo

- Python: 24 horas por S/ 25.
- R: 20 horas por S/ 20.
- Linux: 15 horas por S/ 20.
- Certificado individual: S/ 10 por curso.
- Cada llavero: S/ 7.50.
- Oferta de los tres cursos: S/ 80 con tres certificados incluidos.

## Rutas

- `/`: portada.
- `/cursos`: catálogo de cursos.
- `/tienda`: catálogo de llaveros.
- `/oferta`: detalle del pase completo.
- `/resenas`: formulario y reseñas guardadas en memoria.
- `POST /resenas`: valida y publica una reseña válida.

Las reseñas se conservan únicamente mientras el proceso de Flask está activo. Al reiniciar la aplicación, la lista vuelve a estar vacía.

## Ejecución local

Desde la raíz del proyecto:

```bash
.venv/bin/python app.py
```

Abrir `http://127.0.0.1:5000/` en el navegador.

Para ejecutar las pruebas:

```bash
.venv/bin/python -m pytest -q
```

## Decisiones y límites

- Se usa herencia Jinja para evitar repetir la estructura HTML.
- Las cinco ilustraciones son SVG locales dentro de `static/images/`.
- Bootstrap se utiliza desde CDN como se definió en `anotes`.
- No hay base de datos, autenticación, moderación ni panel administrativo.
- No hay ruta de compra ni pasarela de pagos.
- No se utiliza Git en este proyecto inicial.
