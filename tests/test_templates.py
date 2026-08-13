from app import app


def test_courses_page_contains_all_courses():
    response = app.test_client().get("/cursos")
    assert b"Python" in response.data
    assert b">R<" in response.data
    assert b"Linux" in response.data


def test_pages_include_shared_navigation():
    response = app.test_client().get("/")
    for label in [b"Cursos", b"Tienda", b"Oferta"]:
        assert label in response.data
