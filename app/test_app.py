from app import app


def test_index():
    res = app.test_client().get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Bonjour depuis Flask"


def test_healthz():
    res = app.test_client().get("/healthz")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_about():
    res = app.test_client().get("/about")
    assert res.status_code == 200
    assert res.get_json()["author"] == "Daniel"


def test_page_inconnue():
    res = app.test_client().get("/nimporte-quoi")
    assert res.status_code == 404
