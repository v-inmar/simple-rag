"""Only the test image includes this deterministic provider."""
import os

from app.api.dependencies import get_embedder
from app.main import app

if os.getenv("RAG_TEST_STACK") != "1" or os.getenv("PGDATABASE") != "rag_test" or os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("Use the dedicated test stack")


def embed(texts):
    return [[1.0, 0.0] + [0.0]*1534 if "april" in s.lower() or "begins" in s.lower()
            else [0.0, 1.0] + [0.0]*1534 for s in texts]


app.dependency_overrides[get_embedder] = lambda: embed
