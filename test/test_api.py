"""Pruebas básicas de los endpoints de ShopFast."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_returns_project_information() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["project"] == "ShopFast EP3"


def test_health_returns_ok() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_recommendations_returns_audio_products_in_score_order() -> None:
    payload = {
        "request_id": "demo-001",
        "session_id": "S001",
        "category": "audio",
        "candidate_product_ids": ["P28", "P17", "P35"],
        "limit": 10,
    }

    response = client.post("/api/v1/recommendations", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["mode"] == "baseline_demo"
    assert [item["product_id"] for item in body["products"]] == ["P17", "P28"]


def test_recommendations_omits_when_no_candidates_match() -> None:
    payload = {
        "request_id": "demo-002",
        "session_id": "S002",
        "category": "audio",
        "candidate_product_ids": ["P35"],
        "limit": 10,
    }

    response = client.post("/api/v1/recommendations", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "omitted"
    assert body["products"] == []


def test_recommendations_rejects_limit_above_ten() -> None:
    payload = {
        "request_id": "demo-003",
        "session_id": "S003",
        "category": "audio",
        "candidate_product_ids": ["P17"],
        "limit": 11,
    }

    response = client.post("/api/v1/recommendations", json=payload)

    assert response.status_code == 422
