from uuid import UUID

from pgvector.sqlalchemy import VECTOR
from sqlalchemy import bindparam, text
from sqlalchemy.engine import Engine

from app.domain.library import check_capacity
from shared.contracts import Document
from shared.errors import Problem

COUNT = text("SELECT count(*) FROM documents")
INSERT_CHUNK = text("""
    INSERT INTO chunks(document_id,ordinal,content,token_count,page,embedding)
    VALUES (:doc_id,:ordinal,:content,:token_count,:page,:embedding)
""").bindparams(bindparam("embedding", type_=VECTOR(1536)))

# Both ranks share the same statement snapshot. Building the OR query from
# individually quoted lexemes keeps punctuation in user text out of tsquery syntax.
SEARCH = """
WITH query AS (
    SELECT string_agg(quote_literal(term), ' | ')::tsquery AS q
    FROM unnest(tsvector_to_array(to_tsvector('simple', :question))) AS terms(term)
), semantic AS (
    SELECT id, row_number() OVER (ORDER BY embedding <=> :vector, id) AS r
    FROM chunks ORDER BY r LIMIT 20
), lexical AS (
    SELECT id, row_number() OVER (ORDER BY ts_rank_cd(search_vector,q) DESC, id) AS r
    FROM chunks, query WHERE search_vector @@ q ORDER BY r LIMIT 20
), fused AS (
    SELECT id, sum(1.0 / (60 + r)) AS score
    FROM (SELECT * FROM semantic UNION ALL SELECT * FROM lexical) hits
    GROUP BY id ORDER BY score DESC, id LIMIT 6
)
SELECT c.id, document_id, filename, page, content, score
FROM fused f JOIN chunks c ON f.id=c.id JOIN documents d ON c.document_id=d.id
ORDER BY score DESC, c.id
"""


RANKED = text(SEARCH).bindparams(bindparam("vector", type_=VECTOR(1536)))


def is_ready(engine: Engine) -> bool:
    with engine.connect() as connection:
        return bool(connection.scalar(text("""
            SELECT EXISTS (SELECT FROM pg_extension WHERE extname = 'vector')
               AND to_regclass('documents') IS NOT NULL
               AND to_regclass('chunks') IS NOT NULL
        """)))


class LibraryRepository:
    def __init__(self, engine: Engine):
        self.engine = engine

    def count(self) -> int:
        with self.engine.connect() as db:
            return db.execute(COUNT).scalar_one()

    def documents(self) -> list[Document]:
        with self.engine.connect() as db:
            rows = db.execute(text("""
                SELECT d.id, filename, format, status, created_at, indexed_at,
                       count(c.id) AS chunk_count
                FROM documents d JOIN chunks c ON c.document_id=d.id
                GROUP BY d.id ORDER BY created_at DESC, d.id
            """))
            return [Document(**row) for row in rows.mappings()]

    def publish(self, filename: str, fmt: str, chunks: list[dict],
                vectors: list[list[float]]) -> Document:
        if not chunks or len(chunks) != len(vectors) or any(len(v) != 1536 for v in vectors):
            raise ValueError("Invalid embedding batch")
        with self.engine.begin() as db:
            db.execute(text("LOCK TABLE documents IN SHARE ROW EXCLUSIVE MODE"))
            check_capacity(db.execute(COUNT).scalar_one())
            doc = db.execute(text("""
                INSERT INTO documents(filename,format) VALUES (:name,:fmt)
                RETURNING id,filename,format,status,created_at,indexed_at
            """), {"name": filename, "fmt": fmt}).mappings().one()
            db.execute(INSERT_CHUNK, [
                {**chunk, "doc_id": doc["id"], "ordinal": i, "embedding": vectors[i]}
                for i, chunk in enumerate(chunks)
            ])
            return Document(**doc, chunk_count=len(chunks))

    def delete(self, doc_id: UUID) -> None:
        with self.engine.begin() as db:
            result = db.execute(text("DELETE FROM documents WHERE id=:id"), {"id": doc_id})
            if not result.rowcount:
                raise Problem(404, "document_not_found", "This document no longer exists.")

    def search(self, question: str, vector: list[float]) -> list[dict]:
        with self.engine.connect() as db:
            rows = db.execute(RANKED, {"question": question, "vector": vector})
            return [dict(row) for row in rows.mappings()]
