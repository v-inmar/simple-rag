import math

from shared.errors import invalid_provider_response
from shared.openai_client import client


def embed(texts: list[str]) -> list[list[float]]:
    vectors = []
    with client() as api:
        for i in range(0, len(texts), 64):
            batch = texts[i:i+64]
            result = api.embeddings.create(model="text-embedding-3-small", input=batch)
            rows = sorted(result.data, key=lambda row: row.index)
            if [r.index for r in rows] != list(range(len(batch))):
                raise invalid_provider_response()
            for row in rows:
                v = row.embedding
                if len(v) != 1536 or not any(v) or not all(math.isfinite(x) for x in v):
                    raise invalid_provider_response()
                vectors.append(v)
    return vectors
