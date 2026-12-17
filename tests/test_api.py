"""tests/test_api.py

Run with:
    pytest tests/test_api.py
"""

from fastapi.testclient import TestClient
from src.api.main import app

client = TestClient(app)


def test_ask_rejects_missing_question():
    response = client.post("/ask", json={})
    assert response.status_code == 422
    body = response.json()
    detail_text = str(body.get("detail", ""))
    assert "text" in detail_text.lower()


def handle_health_returns_ok():
    response = client.post("/health", json={})
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
