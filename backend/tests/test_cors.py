import pytest
from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_cors_preflight_for_localhost_5173(client: TestClient):
    """
    Verify OPTIONS preflight request from http://localhost:5173 is permitted.
    """
    headers = {
        "Origin": "http://localhost:5173",
        "Access-Control-Request-Method": "GET",
        "Access-Control-Request-Headers": "authorization,content-type",
    }
    response = client.options("/api/v1/health", headers=headers)
    assert response.status_code == 200
    assert response.headers.get("access-control-allow-origin") == "http://localhost:5173"
    assert "GET" in response.headers.get("access-control-allow-methods", "")
    assert response.headers.get("access-control-allow-credentials") == "true"


def test_cors_simple_get_for_localhost_5173(client: TestClient):
    """
    Verify GET request with Origin: http://localhost:5173 returns the allowed origin header.
    """
    headers = {"Origin": "http://localhost:5173"}
    response = client.get("/api/v1/health", headers=headers)
    assert response.status_code == 200
    assert response.headers.get("access-control-allow-origin") == "http://localhost:5173"


def test_cors_rejects_untrusted_origin(client: TestClient):
    """
    Verify that an unauthorized origin is not granted Access-Control-Allow-Origin.
    """
    headers = {
        "Origin": "http://untrusted-attacker.com",
        "Access-Control-Request-Method": "GET",
    }
    response = client.options("/api/v1/health", headers=headers)
    # Untrusted origin should NOT have access-control-allow-origin header
    assert response.headers.get("access-control-allow-origin") is None
