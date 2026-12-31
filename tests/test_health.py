"""Health check tests for tensor-console-146."""

import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


def test_health_endpoint(client: TestClient):
    """Test /health returns 200."""
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["service"] == "tensor-console-146"


def test_status_endpoint(client: TestClient):
    """Test /status returns configuration."""
    response = client.get("/status")
    assert response.status_code == 200
    data = response.json()
    assert "host" in data
    assert "port" in data


def test_list_models(client: TestClient):
    """Test /v1/models endpoint."""
    response = client.post("/v1/models")
    assert response.status_code == 200
    data = response.json()
    assert "data" in data


def test_chat_completions_basic(client: TestClient):
    """Test /v1/chat/completions with basic request."""
    response = client.post(
        "/v1/chat/completions",
        json={"messages": [{"role": "user", "content": "Hello"}]},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["object"] == "chat.completion"
    assert len(data["choices"]) == 1
    assert data["choices"][0]["finish_reason"] == "stop"
    assert "id" in data


def test_chat_completions_missing_messages(client: TestClient):
    """Test /v1/chat/completions rejects missing messages."""
    response = client.post("/v1/chat/completions", json={})
    assert response.status_code == 400
