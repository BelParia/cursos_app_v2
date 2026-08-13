from data import COURSES, OFFER, PRODUCTS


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
