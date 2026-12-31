import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.mark.parametrize("key, configured", [("", False), ("  ", False), ("synthetic", True)])
def test_readiness(monkeypatch, key, configured):
    monkeypatch.setenv("OPENAI_API_KEY", key)
    with TestClient(create_app()) as client:
        result = client.get("/health")
        assert result.status_code == 200
        assert result.json() == {"ready": True, "configured": configured}
