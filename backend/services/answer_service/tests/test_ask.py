from unittest.mock import AsyncMock
from uuid import uuid4

import httpx
import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.mark.parametrize("case,status,code", [
    ("empty", 200, None), ("bad", 500, "internal_error"), ("offline", 500, "internal_error"),
    ("key", 503, "provider_not_configured"), ("timeout", 504, "provider_timeout"),
])
def test_retrieval(monkeypatch, case, status, code):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    app = create_app()
    with TestClient(app) as client:
        request = AsyncMock()
        monkeypatch.setattr(app.state.client, "request", request)
        if case == "offline":
            request.side_effect = httpx.ConnectError("private")
        elif case == "timeout":
            request.return_value = httpx.Response(504, json={
                "error": {"code": "provider_timeout", "message": "private"}})
        else:
            passage = {"document_id": str(uuid4()), "filename": "file.txt", "page": None,
                       "content": "April"}
            if case == "bad":
                passage["embedding"] = [1]
            request.return_value = httpx.Response(200, json={
                "passages": [] if case == "empty" else [passage]})
        result = client.post("/ask", json={"question": " example "})
        request.assert_awaited_once_with("POST", "/retrieve", json={"question": "example"})
        assert result.status_code == status
        assert "private" not in result.text
        if code:
            assert result.json()["error"]["code"] == code
        else:
            assert result.json()["status"] == "insufficient_evidence"
