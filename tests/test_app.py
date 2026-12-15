from app import app


def test_health_endpoint():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_create_and_list_items():
    client = app.test_client()
    create_resp = client.post("/items", json={"title": "Teszt elem"})
    assert create_resp.status_code == 201
    created = create_resp.get_json()
    assert created["title"] == "Teszt elem"
    assert created["done"] is False

    list_resp = client.get("/items")
    assert list_resp.status_code == 200
    data = list_resp.get_json()
    assert any(item["title"] == "Teszt elem" for item in data["items"])


def test_create_item_missing_title():
    client = app.test_client()
    resp = client.post("/items", json={})
    assert resp.status_code == 400