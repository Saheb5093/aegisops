from fastapi.testclient import TestClient

from app.main import app


client = TestClient(
    app,
    raise_server_exceptions=False,
)


def test_health_check() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["application"] == "AegisOps"
    assert data["version"] == "0.1.0"
    assert data["environment"] == "development"
    assert "timestamp" in data