# CursosAppV2: catálogo y promociones

## Estado

Diseño aprobado por el usuario el 8 de agosto de 2026.

## Objetivo

Construir la primera versión funcional de `CursosAppV2`, una página web en Flask para presentar y promocionar cursos virtuales, certificados y productos relacionados. La versión incluirá un catálogo, una tienda informativa, una oferta combinada y un formulario de reseñas.

El flujo de compra queda fuera del alcance de esta versión. Los botones de adquisición serán visuales y mostrarán `Próximamente`.

## Decisiones de diseño

- Usar Flask con plantillas Jinja renderizadas en el servidor.
- Mantener los datos de catálogo separados de las rutas en un módulo `data.py`.
- Usar herencia de plantillas desde `templates/base.html`.
- Usar Bootstrap desde CDN.
- Mantener CSS, JavaScript e imágenes separados.
- Guardar las reseñas en una lista en memoria mientras el proceso Flask esté activo.
- Crear cinco ilustraciones SVG locales en `static/images/`.
- Mantener el estilo tecnológico y profesional, con azul marino, azul/cian, blanco y grises suaves.
- No usar Git ni crear un flujo de compra en esta etapa.

## Estructura prevista

```text
app.py
data.py
PROCESO.md
templates/
  base.html
  inicio.html
  cursos.html
  tienda.html
  oferta.html
  resenas.html
static/
  css/
    styles.css
  js/
    main.js
  images/
    python.svg
    r.svg
    linux.svg
    llavero-print-world.svg
    llavero-world-print.svg
docs/
  superpowers/
    specs/
      2026-08-08-cursosapp-v2-catalogo-design.md
```

`app.py` creará la aplicación, expondrá las rutas y gestionará el envío de reseñas. `data.py` contendrá los datos estáticos de cursos, productos y oferta sin lógica de presentación.

## Catálogo y contenido

### Cursos

El catálogo tendrá tres cursos:

| Curso | Duración | Precio | Certificado |
| --- | ---: | ---: | ---: |
| Python | 24 horas | S/ 25 | S/ 10 |
| R | 20 horas | S/ 20 | S/ 10 |
| Linux | 15 horas | S/ 20 | S/ 10 |

Cada curso tendrá nombre, descripción, duración, precio, precio del certificado, imagen SVG y un botón visual `Próximamente`.

### Productos

La tienda tendrá dos llaveros de plástico con estilo pixel-art:

- `print('World')`, por S/ 7.50.
- `world('print')`, por S/ 7.50.

Cada producto tendrá nombre, descripción, precio, imagen SVG y un botón visual `Próximamente`.

### Oferta

La página de oferta mostrará los tres cursos por S/ 80, con los tres certificados incluidos sin costo adicional. También comunicará que dejar una reseña sobre los cursos permite recibir los dos llaveros como regalo.

## Rutas y flujo

- `GET /`: página de inicio con presentación de `CursosAppV2`, acceso al catálogo, resumen de cursos y llamado destacado a la oferta.
- `GET /cursos`: catálogo de Python, R y Linux.
- `GET /tienda`: catálogo de los dos llaveros.
- `GET /oferta`: detalle de la oferta combinada y sus beneficios.
- `GET /resenas`: formulario de reseña y reseñas almacenadas.
- `POST /resenas`: valida el formulario, agrega la reseña válida a la lista en memoria, muestra un mensaje de éxito y redirige a `GET /resenas`.

La navegación común aparecerá en `base.html` con enlaces a Inicio, Cursos, Tienda, Oferta y Reseñas. Todas las páginas heredarán de esa plantilla y usarán bloques para título, contenido y scripts opcionales.

## Modelo de datos

Los cursos se representarán con los campos `slug`, `nombre`, `descripcion`, `duracion`, `precio`, `precio_certificado` e `imagen`.

Los productos se representarán con los campos `slug`, `nombre`, `descripcion`, `precio` e `imagen`.

La oferta se representará con el precio total, los cursos incluidos, los certificados incluidos y la condición del regalo por reseña.

Cada reseña temporal tendrá `nombre`, `comentario` y `fecha`. La colección se inicializará vacía cada vez que se reinicie Flask; no habrá base de datos ni persistencia entre reinicios.

## Validación y errores

- El nombre de la reseña será obligatorio, se recortará y tendrá un máximo de 80 caracteres.
- El comentario será obligatorio, se recortará y tendrá un máximo de 500 caracteres.
- Los errores de validación impedirán guardar la reseña.
- La página conservará los valores introducidos y mostrará un mensaje claro junto al formulario.
- Una reseña válida mostrará un mensaje de éxito y aparecerá inmediatamente en la misma página después de la redirección.
- Flask/Jinja conservará el escape automático del contenido introducido por el usuario.
- Los recursos ausentes o errores generales deberán mostrar una respuesta de error comprensible sin exponer detalles internos.

## Diseño de interfaz

Bootstrap proporcionará el sistema responsive mediante contenedores, navbar, grid, cards, badges y alertas.

- La portada tendrá un hero de alto contraste, una llamada a explorar cursos, un resumen de beneficios y un bloque de oferta.
- La página de cursos mostrará tres cards en desktop y una columna adaptable en pantallas pequeñas.
- La página de tienda mostrará una card por llavero con sus ilustraciones pixel-art.
- La página de oferta dará prioridad visual al precio de S/ 80 y a los certificados incluidos.
- La página de reseñas colocará el formulario antes del listado público.
- Todas las imágenes tendrán texto alternativo descriptivo.
- Los botones de adquisición no ejecutarán acciones de compra y mostrarán `Próximamente`.

Las cinco ilustraciones SVG locales serán `python.svg`, `r.svg`, `linux.svg`, `llavero-print-world.svg` y `llavero-world-print.svg`. Las tres primeras usarán motivos asociados a cada curso; las dos últimas representarán llaveros de plástico con estética pixel-art.

## Pruebas y verificación

La implementación deberá incluir pruebas con el cliente de pruebas de Flask para:

- Verificar que las rutas principales responden correctamente.
- Confirmar que cada ruta renderiza la plantilla esperada.
- Confirmar que una reseña válida se agrega y aparece en `/resenas`.
- Confirmar que los campos vacíos o demasiado largos no se guardan.
- Confirmar que una recarga después del envío no duplica la reseña.

También se hará una verificación manual en escritorio y móvil para revisar la navegación, el layout responsive, la carga de las SVG y los estados `Próximamente`.

`PROCESO.md` explicará la estructura creada, la instalación, la ejecución local, las rutas, la gestión temporal de reseñas y las decisiones principales del desarrollo.

## Fuera de alcance

- Página o ruta de compra.
- Pasarela de pago.
- Base de datos.
- Autenticación de usuarios.
- Persistencia de reseñas después de reiniciar la aplicación.
- Panel administrativo.
- Git y commits del proyecto.
