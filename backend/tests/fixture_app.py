"""Only the test image includes this deterministic provider."""
import os

from app import provider
from app.main import app

if os.getenv("RAG_TEST_STACK") != "1" or os.getenv("PGDATABASE") != "rag_test":
    raise RuntimeError("Use the dedicated test stack")


def embed(texts):
    return [[1.0, 0.0] + [0.0]*1534 if "april" in s.lower() or "begins" in s.lower()
            else [0.0, 1.0] + [0.0]*1534 for s in texts]


def answer(question, hits):
    for hit in hits:
        if "April" in hit["content"] and "begins" in question:
            return dict(status="answered", answer="April. [1]", citations=[
                dict(number=1, document_id=hit["document_id"], filename=hit["filename"],
                     page=hit["page"], excerpt=hit["content"])])
    return provider.EMPTY


