# CursosAppV2 Implementation Plan

**Goal:** Construir la primera versión funcional de `CursosAppV2` como un catálogo Flask responsive de cursos, productos, ofertas y reseñas temporales.

**Architecture:** Flask renderizará las páginas con Jinja. `data.py` será la fuente de datos estáticos; `app.py` manejará las rutas y una lista de reseñas en memoria; `base.html` concentrará la estructura compartida. CSS, JavaScript e ilustraciones SVG vivirán en `static/`.

**Tech Stack:** Python 3.12, Flask, Jinja, Bootstrap por CDN, HTML, CSS, JavaScript, SVG y pytest.

## Global Constraints

- Usar Bootstrap para las plantillas.
- Separar archivos HTML, CSS, JS e imágenes.
- Usar herencia desde `templates/base.html` y no repetir la estructura común.
- Crear rutas para las páginas en `app.py`.
- Los cursos son Python (24 horas, S/ 25), R (20 horas, S/ 20) y Linux (15 horas, S/ 20).
- Cada certificado cuesta S/ 10 cuando se adquiere por separado.
- Los dos llaveros cuestan S/ 7.50 cada uno.
- La oferta de los tres cursos cuesta S/ 80 e incluye los tres certificados.
- La reseña solicita nombre y comentario y se conserva en memoria mientras Flask está activo.
- Las ilustraciones deben ser SVG locales dentro de `static/images/`.
- No crear una ruta ni una página de compra en esta versión.
- No usar Git ni crear commits.
- Documentar el proceso en `PROCESO.md`.

---

## Mapa de archivos

| Archivo | Responsabilidad |
| --- | --- |
| `app.py` | Crear Flask, registrar rutas, validar reseñas y renderizar plantillas. |
| `data.py` | Definir cursos, productos y oferta como datos estáticos. |
| `templates/base.html` | Layout, navbar, mensajes flash, Bootstrap y bloques Jinja. |
| `templates/inicio.html` | Hero, resumen de cursos y llamado a la oferta. |
| `templates/cursos.html` | Cards de los tres cursos. |
| `templates/tienda.html` | Cards de los dos llaveros. |
| `templates/oferta.html` | Detalle de la oferta combinada. |
| `templates/resenas.html` | Formulario, errores y listado temporal de reseñas. |
| `static/css/styles.css` | Paleta tecnológica, layout y responsive. |
| `static/js/main.js` | Interacciones visuales pequeñas, si son necesarias. |
| `static/images/*.svg` | Cinco ilustraciones locales. |
| `tests/test_app.py` | Pruebas de rutas y reseñas. |
| `PROCESO.md` | Procedimiento, ejecución y decisiones del proyecto. |

## Interfaces entre módulos

`data.py` expondrá estas estructuras:

```python
COURSES: list[dict]
PRODUCTS: list[dict]
OFFER: dict
```

Cada curso tendrá las claves `slug`, `nombre`, `descripcion`, `duracion`, `precio`, `precio_certificado` e `imagen`.

Cada producto tendrá `slug`, `nombre`, `descripcion`, `precio` e `imagen`.

`app.py` mantendrá:

```python
reviews: list[dict]
```

Cada reseña tendrá `nombre`, `comentario` y `fecha`.

---

### Task 1: Definir los datos del catálogo

**Files:**
- Create: `data.py`
- Test: `tests/test_data.py`

**Interfaces:**
- Produces: `COURSES`, `PRODUCTS` y `OFFER`, importables desde `app.py` y los tests.

- [ ] **Step 1: Escribir las pruebas de datos**

Crear pruebas que comprueben exactamente tres cursos, dos productos y los precios definidos:

```python
from data import COURSES, PRODUCTS, OFFER


def test_courses_match_catalog():
    assert [course["nombre"] for course in COURSES] == ["Python", "R", "Linux"]
    assert [course["duracion"] for course in COURSES] == ["24 horas", "20 horas", "15 horas"]
    assert [course["precio"] for course in COURSES] == [25, 20, 20]
    assert all(course["precio_certificado"] == 10 for course in COURSES)


def test_products_match_catalog():
    assert [product["nombre"] for product in PRODUCTS] == ["print('World')", "world('print')"]
    assert all(product["precio"] == 7.50 for product in PRODUCTS)


def test_offer_matches_catalog():
    assert OFFER["precio"] == 80
    assert OFFER["certificados_incluidos"] == 3

```

- [ ] **Step 2: Ejecutar las pruebas de datos**

Run: `python -m pytest tests/test_data.py -q`

Expected: FAIL porque `data.py` aún no existe.

- [ ] **Step 3: Implementar `data.py`**

Definir las tres listas/diccionarios con los textos del catálogo y estas referencias de imagen:

```python
"imagen": "images/python.svg"
"imagen": "images/r.svg"
"imagen": "images/linux.svg"
"imagen": "images/llavero-print-world.svg"
"imagen": "images/llavero-world-print.svg"
```

- [ ] **Step 4: Ejecutar las pruebas de datos nuevamente**

Run: `python -m pytest tests/test_data.py -q`

Expected: PASS.

---

### Task 2: Crear las rutas Flask y el flujo de reseñas

**Files:**
- Modify: `app.py`
- Create: `tests/test_app.py`

**Interfaces:**
- Consumes: `COURSES`, `PRODUCTS` y `OFFER` desde `data.py`.
- Produces: `app`, `reviews` y las rutas `GET /`, `GET /cursos`, `GET /tienda`, `GET /oferta`, `GET /resenas` y `POST /resenas`.

- [ ] **Step 1: Escribir las pruebas de rutas**

Usar el cliente de Flask y vaciar `app_module.reviews` antes de cada caso:

```python
import app as app_module


def test_catalog_routes_return_success():
    client = app_module.app.test_client()
    for path in ["/", "/cursos", "/tienda", "/oferta", "/resenas"]:
        response = client.get(path)
        assert response.status_code == 200


def test_valid_review_is_redirected_and_displayed():
    app_module.reviews.clear()
    client = app_module.app.test_client()
    response = client.post(
        "/resenas",
        data={"nombre": "Ana", "comentario": "Curso muy claro"},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert b"Ana" in response.data
    assert b"Curso muy claro" in response.data
    assert len(app_module.reviews) == 1


def test_invalid_review_is_not_saved():
    app_module.reviews.clear()
    client = app_module.app.test_client()
    response = client.post(
        "/resenas",
        data={"nombre": "", "comentario": ""},
        follow_redirects=True,
    )
    assert response.status_code == 200
    assert len(app_module.reviews) == 0

```

- [ ] **Step 2: Ejecutar las pruebas de rutas antes de implementar**

Run: `python -m pytest tests/test_app.py -q`

Expected: FAIL porque las rutas todavía no están implementadas.

- [ ] **Step 3: Implementar las rutas mínimas**

Mantener `app = Flask(__name__)`, importar los datos y configurar una clave de desarrollo para mensajes flash:

```python
app.config["SECRET_KEY"] = "cursosappv2-development"
reviews = []
```

Las rutas GET deberán pasar sus datos a `render_template`. La ruta POST deberá aplicar `.strip()`, rechazar campos vacíos, limitar nombre a 80 caracteres y comentario a 500, insertar una fecha legible y usar `redirect(url_for("resenas"))` después de una reseña válida.

- [ ] **Step 4: Añadir los casos límite de validación**

Agregar pruebas para nombre de 81 caracteres, comentario de 501 caracteres y recarga después de un envío válido. En todos los casos inválidos, `len(app_module.reviews)` debe permanecer en cero.

- [ ] **Step 5: Ejecutar todas las pruebas Flask**

Run: `python -m pytest tests/test_app.py -q`

Expected: PASS.

---

### Task 3: Crear el layout compartido y las plantillas

**Files:**
- Modify: `templates/base.html`
- Create: `templates/inicio.html`
- Create: `templates/cursos.html`
- Create: `templates/tienda.html`
- Create: `templates/oferta.html`
- Create: `templates/resenas.html`
- Test: `tests/test_templates.py`

**Interfaces:**
- Consumes: variables `courses`, `products`, `offer`, `reviews` y `form_values` desde `app.py`.
- Produces: HTML heredado de `base.html` con navegación consistente y contenido de cada ruta.

- [ ] **Step 1: Escribir pruebas de contenido**

Comprobar que las páginas contienen los nombres de catálogo y que todas incluyen la navegación compartida:

```python
from app import app


def test_courses_page_contains_all_courses():
    response = app.test_client().get("/cursos")
    assert b"Python" in response.data
    assert b">R<" in response.data
    assert b"Linux" in response.data


def test_pages_include_shared_navigation():
    response = app.test_client().get("/")
    for label in [b"Cursos", b"Tienda", b"Oferta", b"Resenas"]:
        assert label in response.data

```

- [ ] **Step 2: Implementar `base.html`**

Añadir HTML5, viewport, Bootstrap CDN, navbar responsive, `get_flashed_messages()`, bloques `title`, `content` y `scripts`, además del footer.

- [ ] **Step 3: Implementar las cinco páginas**

Hacer que cada página empiece con `{% extends "base.html" %}`. Iterar cursos y productos con Jinja en lugar de copiar tres o dos cards. En las reseñas, mostrar el formulario antes del listado y conservar `form_values` cuando haya un error.

- [ ] **Step 4: Usar botones no funcionales**

Usar botones deshabilitados o controles sin `href` para adquisición, con el texto exacto `Próximamente`. Los enlaces de navegación sí deben apuntar a `url_for()`.

- [ ] **Step 5: Ejecutar las pruebas de plantillas**

Run: `python -m pytest tests/test_templates.py -q`

Expected: PASS.

---

### Task 4: Crear las cinco ilustraciones SVG

**Files:**
- Create: `static/images/python.svg`
- Create: `static/images/r.svg`
- Create: `static/images/linux.svg`
- Create: `static/images/llavero-print-world.svg`
- Create: `static/images/llavero-world-print.svg`

**Interfaces:**
- Produces: recursos estáticos referenciados por las claves `imagen` de `data.py`.

- [ ] **Step 1: Crear la ilustración de Python**

Usar una composición SVG local con bloques geométricos y la etiqueta visual `PY` o Python, en colores compatibles con azul marino y cian.

- [ ] **Step 2: Crear las ilustraciones de R y Linux**

Usar motivos identificables para cada curso, manteniendo dimensiones y viewBox consistentes con `python.svg`.

- [ ] **Step 3: Crear las ilustraciones de llaveros**

Representar plástico pixel-art, aro del llavero y los textos exactos `print('World')` y `world('print')`.

- [ ] **Step 4: Confirmar los archivos estáticos**

Run: `python -c "from pathlib import Path; p=Path('static/images'); print(len(list(p.glob('*.svg'))))"`

Expected: `5`.

---

### Task 5: Aplicar la identidad visual responsive

**Files:**
- Create: `static/css/styles.css`
- Create: `static/js/main.js`
- Test: `tests/test_static.py`

**Interfaces:**
- Consumes: clases usadas por `base.html` y las plantillas.
- Produces: paleta tecnológica profesional, layout adaptable y comportamiento visual mínimo.

- [ ] **Step 1: Escribir la prueba de referencias estáticas**

```python
from pathlib import Path


def test_static_assets_exist():
    assert Path("static/css/styles.css").exists()
    assert Path("static/js/main.js").exists()
    assert len(list(Path("static/images").glob("*.svg"))) == 5

```

- [ ] **Step 2: Crear `styles.css`**

Definir variables para azul marino, cian, blanco y grises; estilizar hero, cards, oferta, formularios y estados `Próximamente`; añadir media queries para que las cards se apilen en móvil.

- [ ] **Step 3: Crear `main.js` sin duplicar validación**

Dejar el archivo listo para mejoras pequeñas y añadir solo comportamiento visual necesario. La aceptación o rechazo de reseñas seguirá ocurriendo en Flask.

- [ ] **Step 4: Vincular los recursos en `base.html`**

Usar `url_for('static', filename='css/styles.css')` y `url_for('static', filename='js/main.js')`.

- [ ] **Step 5: Ejecutar las pruebas de recursos**

Run: `python -m pytest tests/test_static.py -q`

Expected: PASS.

---

### Task 6: Documentar el proceso del proyecto

**Files:**
- Create: `PROCESO.md`

**Interfaces:**
- Produces: instrucciones que permiten ejecutar, revisar y entender el proyecto sin leer cada archivo fuente.

- [ ] **Step 1: Documentar la estructura**

Explicar la responsabilidad de `app.py`, `data.py`, `templates/`, `static/` y `tests/`.

- [ ] **Step 2: Documentar la ejecución**

Incluir activación del entorno virtual, comando `python app.py`, URL local y comando `python -m pytest`.

- [ ] **Step 3: Documentar las rutas y límites**

Describir las cinco páginas, el POST de reseñas, la persistencia temporal y la ausencia de compra, pagos y base de datos.

- [ ] **Step 4: Revisar que los precios coincidan con `anotes`**

Comparar cursos, certificados, llaveros y oferta con los valores originales antes de cerrar la implementación.

---

### Task 7: Verificación final

**Files:**
- Test: `tests/test_data.py`, `tests/test_app.py`, `tests/test_templates.py`, `tests/test_static.py`

**Interfaces:**
- Consumes: todos los archivos producidos por las tareas anteriores.
- Produces: confirmación de que el catálogo, la navegación, la reseña y los recursos funcionan juntos.

- [ ] **Step 1: Ejecutar la suite completa**

Run: `python -m pytest -q`

Expected: todos los tests PASS.

- [ ] **Step 2: Iniciar Flask**

Run: `python app.py`

Expected: la aplicación inicia sin errores y queda disponible en `http://127.0.0.1:5000/`.

- [ ] **Step 3: Revisar manualmente las páginas**

Abrir `/`, `/cursos`, `/tienda`, `/oferta` y `/resenas`; comprobar navbar, cards, precios, SVG y botones `Próximamente`.

- [ ] **Step 4: Revisar el flujo de reseña**

Enviar una reseña válida y confirmar que aparece una sola vez. Enviar campos vacíos y valores que excedan los límites y confirmar que no se guardan.

- [ ] **Step 5: Revisar responsive y accesibilidad básica**

Comprobar desktop y móvil, textos alternativos de imágenes, labels de formulario, contraste y lectura de mensajes de error.

## Criterios de aceptación

- La aplicación inicia con `python app.py` sin errores.
- Todas las páginas heredan de `base.html`.
- Los datos coinciden con `anotes`.
- Las cinco SVG se cargan desde `static/images/`.
- El layout funciona en escritorio y móvil.
- No existe ruta de compra.
- Las reseñas válidas aparecen inmediatamente y las inválidas no se guardan.
- La suite de pruebas pasa.
- `PROCESO.md` explica el desarrollo.

## Auto-revisión del plan

- **Cobertura:** las rutas, datos, plantillas, SVG, estilos, reseñas, pruebas y documentación tienen tareas explícitas.
- **Placeholders:** no hay `TBD`, `TODO` ni pasos sin archivo o resultado definido.
- **Consistencia:** los nombres `COURSES`, `PRODUCTS`, `OFFER`, `reviews` y las cinco rutas se mantienen iguales en todas las tareas.
- **Alcance:** el plan cubre un solo producto: el catálogo/promoción inicial de `CursosAppV2`; compra, pagos, base de datos y autenticación están excluidos.
- **Git:** no se incluyen pasos de commit porque `anotes` exige no usar Git.
