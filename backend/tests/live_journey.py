"""Opt-in real API journey. Limit outbound name resolution to Compose DB and OpenAI."""
import os
import socket
from unittest.mock import patch

from fastapi.testclient import TestClient
from app import main, storage


def restricted(host, *args, **kwargs):
    if host not in ("db", "api.openai.com", b"api.openai.com", b"db"):
        raise RuntimeError("Unexpected network destination")
    return resolve(host, *args, **kwargs)


resolve = socket.getaddrinfo
if __name__ == "__main__":
    if os.getenv("RAG_TEST_STACK") != "1" or os.getenv("PGDATABASE") != "rag_test":
        raise RuntimeError("Requires the isolated test database")
    with patch("socket.getaddrinfo", restricted), TestClient(
        main.app, base_url=main.ORIGIN, headers={"origin":main.ORIGIN}
    ) as client:
        assert storage.count() == 0
        data = "The synthetic workshop starts on 18 April."
        created = client.post("/api/documents", files={"file":("synthetic.txt",data)})
        assert created.status_code == 201, created.text
        doc = created.json()["id"]
        try:
            result = client.post("/api/ask",json={"question":"Which month does the workshop start?"})
            assert result.status_code == 200, result.text
            answer = result.json()
            assert "april" in answer["answer"].lower()
            assert answer["citations"][0]["document_id"] == doc
            assert answer["citations"][0]["excerpt"] == data
            print("Live embedding, retrieval, Luna answer and source verified")
        finally:
            assert client.delete("/api/documents/"+doc).status_code == 204
