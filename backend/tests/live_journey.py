"""Synthetic upload and cited answer against the test gateway."""
import json

from restart_check import ids, request, upload


def verify() -> None:
    if ids() or not request("health")["configured"]:
        raise RuntimeError("Requires an empty, configured test library")
    data = "The synthetic workshop starts on 18 April."
    doc_id = upload(data)
    try:
        result = request("ask", json.dumps({
            "question": "Which month does the workshop start?"
        }).encode())
        assert "april" in result["answer"].lower()
        assert result["citations"][0]["document_id"] == doc_id
        assert result["citations"][0]["excerpt"] == data
        print("Live embedding, retrieval, generation and citation verified")
    finally:
        request("documents/" + doc_id, method="DELETE")
