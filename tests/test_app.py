import app as app_module


def setup_function():
    app_module.reviews.clear()


def test_catalog_routes_return_success():
    client = app_module.app.test_client()
    for path in ["/", "/cursos", "/tienda", "/oferta", "/resenas"]:
        response = client.get(path)
        assert response.status_code == 200


def test_valid_review_is_redirected_and_displayed():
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
    client = app_module.app.test_client()
    response = client.post(
        "/resenas",
        data={"nombre": "", "comentario": ""},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert len(app_module.reviews) == 0


def test_review_limits_are_enforced():
    client = app_module.app.test_client()
    response = client.post(
        "/resenas",
        data={"nombre": "A" * 81, "comentario": "B" * 501},
        follow_redirects=True,
    )

    assert response.status_code == 200
    assert len(app_module.reviews) == 0
