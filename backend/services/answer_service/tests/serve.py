import os

from app.api.dependencies import get_generator
from app.main import app
from app.schemas.evidence import Evidence

if os.getenv("RAG_TEST_STACK") != "1" or os.getenv("OPENAI_API_KEY"):
    raise RuntimeError("Use the isolated test stack")


def generate(question, hits):
    for number, hit in enumerate(hits, 1):
        if "April" in hit.content and "begins" in question:
            return Evidence(answer="April.", sources=[number])
    return Evidence(answer="", sources=[])


app.dependency_overrides[get_generator] = lambda: generate
