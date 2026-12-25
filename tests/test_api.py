from fastapi.testclient import TestClient

import app.main as main

client = TestClient(main.app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"service": "Service Health API", "version": "1.0.0"}


def test_health_without_database(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "not_configured"}


def test_health_with_database(monkeypatch):
    async def connected(url):
        return url == "postgresql://test"

    monkeypatch.setenv("DATABASE_URL", "postgresql://test")
    monkeypatch.setattr(main, "check_database", connected)
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


def test_health_database_unavailable(monkeypatch):
    async def unavailable(url):
        return False

    monkeypatch.setenv("DATABASE_URL", "postgresql://test")
    monkeypatch.setattr(main, "check_database", unavailable)
    response = client.get("/health")
    assert response.status_code == 503
    assert response.json() == {"status": "unhealthy", "database": "unavailable"}
