from unittest.mock import AsyncMock
from uuid import uuid4

import httpx
import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def gateway(monkeypatch):
    origin = "http://127.0.0.1:18000"
    monkeypatch.setenv("APP_ORIGIN", origin)
    app = create_app()
    with TestClient(app, base_url=origin, headers={"origin": origin}) as client:
        downstream = AsyncMock()
        monkeypatch.setattr(app.state.client, "request", downstream)
        yield client, downstream


def test_rejections(gateway):
    client, downstream = gateway
    for path in ("/api/retrieve", "/retrieve", "/api/docs"):
        assert client.get(path).status_code == 404
    assert client.post("/api/retrieve").status_code == 404
    assert client.post("/api/ask", headers={"origin": "http://bad.example"}).status_code == 403
    assert client.delete("/api/documents/invalid", headers={"origin": ""}).status_code == 403
    assert client.delete("/api/documents/invalid").status_code == 422
    for body, status in [(b"bad", 400), (b"{}", 422), (b'{"question":123}', 422),
                         (b'{"question":" "}', 422), (b"." * 32769, 413)]:
        response = client.post("/api/ask", content=body)
        assert response.status_code == status
        assert response.headers["cache-control"] == "no-store"
    assert client.post("/api/ask", json={"question": "x"*2001}).status_code == 422
    downstream.assert_not_called()


def test_contracts(gateway):
    client, downstream = gateway
    downstream.return_value = httpx.Response(200, json={"documents": []})
    assert client.get("/api/documents").json() == {"documents": []}
    downstream.return_value = httpx.Response(204)
    assert client.delete(f"/api/documents/{uuid4()}").content == b""
    downstream.return_value = httpx.Response(200, json={
        "status": "insufficient_evidence", "answer": "Unknown", "citations": []})
    assert client.post("/api/ask", content=b'{"question":"OK"}'.ljust(32768)).status_code == 200
    downstream.return_value = httpx.Response(200, json={"documents": [], "private": "secret"})
    response = client.get("/api/documents")
    assert response.status_code == 500 and "secret" not in response.text


@pytest.mark.parametrize("size,status", [(10_065_536, 500), (10_065_537, 413)])
def test_stream_limit_and_no_replay(gateway, size, status):
    client, downstream = gateway

    async def disconnect(method, url, **kwargs):
        assert set(kwargs["headers"]) == {"content-type"}
        async for part in kwargs["content"]:
            pass
        raise httpx.ReadError("private")

    downstream.side_effect = disconnect
    result = client.post("/api/documents", content=iter([b"." * size]))
    assert result.status_code == status
    assert "private" not in result.text
    downstream.assert_awaited_once()


def test_reject_uncited_answer(gateway):
    client, downstream = gateway
    downstream.return_value = httpx.Response(200, json={
        "status": "answered", "answer": "Unsupported", "citations": []})
    result = client.post("/api/ask", json={"question": "When?"})
    assert result.status_code == 500
    assert "Unsupported" not in result.text
