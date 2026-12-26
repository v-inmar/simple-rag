import psycopg
import pytest
from fastapi.testclient import TestClient

from app import main

client = TestClient(main.app, base_url="http://127.0.0.1")


@pytest.mark.parametrize("connected", [True, False])
def test_readiness(monkeypatch, connected):
    monkeypatch.setattr(main, "check_database", lambda: connected)
    monkeypatch.setattr(main.tiktoken, "get_encoding", lambda _: object())
    result = client.get("/api/health")
    assert result.status_code == (200 if connected else 503)
    assert result.json()["ready"] == connected
    assert result.headers["cache-control"] == "no-store"


def test_connection_error(monkeypatch):
    def offline():
        raise psycopg.OperationalError("sensitive connection details")

    monkeypatch.setattr(main, "check_database", offline)
    result = client.get("/api/health")
    assert result.status_code == 503
    assert result.json()["ready"] is False


def test_host():
    assert client.get("/api/health", headers={"host": "invalid.example"}).status_code == 400
