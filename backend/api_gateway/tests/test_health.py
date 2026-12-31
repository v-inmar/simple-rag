import httpx
import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.mark.parametrize("failure", [None, "offline", "invalid", "unready", "missing_key"])
def test_aggregate_health(failure, monkeypatch):
    async def get(url):
        request = httpx.Request("GET", url)
        assert request.url.path == "/health"
        if request.url.host == "library":
            if failure == "offline":
                raise httpx.ConnectError("private details")
            if failure == "invalid":
                return httpx.Response(200, json={"ready": "yes", "configured": True})
            if failure == "unready":
                return httpx.Response(503, json={"ready": False, "configured": True})
            if failure == "missing_key":
                return httpx.Response(200, json={"ready": True, "configured": False})
        return httpx.Response(200, json={"ready": True, "configured": True})

    app = create_app()
    with TestClient(app, base_url="http://127.0.0.1") as client:
        monkeypatch.setattr(app.state.client, "get", get)
        result = client.get("/api/health")
        ready = failure in (None, "missing_key")
        assert result.status_code == (200 if ready else 503)
        assert result.headers["cache-control"] == "no-store"
        assert result.json() == {"ready": ready, "configured": failure in (None, "unready")}
        assert client.get("/api/health", headers={"host": "bad.example"}).status_code == 400
        assert client.get("/retrieve").status_code == 404
