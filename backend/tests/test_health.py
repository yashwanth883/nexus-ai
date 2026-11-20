import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.config import get_settings


@pytest.fixture
def client():
    """
    TestClient fixture using FastAPI application.
    """
    with TestClient(app) as test_client:
        yield test_client


def test_root_endpoint(client: TestClient):
    """
    Verify GET / returns service identity and expected metadata.
    """
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Nexus AI"
    assert data["status"] == "online"
    assert "version" in data
    assert data["docs_url"] == "/docs"
    assert data["health_url"] == "/api/v1/health"


def test_liveness_health_endpoint(client: TestClient):
    """
    Verify top-level GET /health endpoint for cloud/ALB probes.
    """
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_api_v1_health_endpoint(client: TestClient):
    """
    Verify versioned GET /api/v1/health endpoint returns full schema.
    """
    settings = get_settings()
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "healthy"
    assert data["app_name"] == settings.PROJECT_NAME
    assert data["environment"] == settings.APP_ENV
    assert data["version"] == settings.VERSION
