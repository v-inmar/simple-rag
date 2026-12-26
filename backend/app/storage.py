import psycopg
from psycopg.rows import dict_row
from pgvector.psycopg import register_vector
from pgvector import Vector

from .errors import Problem


def connect():
    return psycopg.connect(connect_timeout=4, row_factory=dict_row)


def count():
    with connect() as db:
        return db.execute("SELECT count(*) AS n FROM documents").fetchone()["n"]


def check_capacity(n):
    if n >= 100:
        raise Problem(409, "library_full", "Remove a document to free up space.")


def documents():
    with connect() as db:
        return db.execute("""
            SELECT d.id, filename, format, status, created_at, indexed_at,
                   count(c.id) AS chunk_count
            FROM documents d JOIN chunks c ON c.document_id=d.id
            GROUP BY d.id ORDER BY created_at DESC, d.id
        """).fetchall()


def publish(filename, fmt, chunks, vectors):
    if not chunks or len(chunks) != len(vectors) or any(len(v) != 1536 for v in vectors):
        raise ValueError("Invalid embedding batch")
    with connect() as db:
        register_vector(db)
        db.execute("LOCK TABLE documents IN SHARE ROW EXCLUSIVE MODE")
        check_capacity(db.execute("SELECT count(*) AS n FROM documents").fetchone()["n"])
        doc = db.execute("""
            INSERT INTO documents(filename,format) VALUES (%s,%s)
            RETURNING id,filename,format,status,created_at,indexed_at
        """, (filename, fmt)).fetchone()
        with db.cursor() as cur:
            cur.executemany("""
                INSERT INTO chunks(document_id,ordinal,content,token_count,page,embedding)
                VALUES (%s,%s,%s,%s,%s,%s)
            """, ((doc["id"], i, c["content"], c["token_count"], c["page"], Vector(vectors[i]))
                  for i, c in enumerate(chunks)))
        return {**doc, "chunk_count": len(chunks)}


def delete(doc_id):
    with connect() as db:
        if not db.execute("DELETE FROM documents WHERE id=%s", (doc_id,)).rowcount:
            raise Problem(404, "document_not_found", "This document no longer exists.")


# Both ranks share the same statement snapshot. Building the OR query from
# individually quoted lexemes keeps punctuation in user text out of tsquery syntax.
SEARCH = """
WITH query AS (
    SELECT string_agg(quote_literal(term), ' | ')::tsquery AS q
    FROM unnest(tsvector_to_array(to_tsvector('simple', %s))) AS terms(term)
), semantic AS (
    SELECT id, row_number() OVER (ORDER BY embedding <=> %s, id) AS r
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


def search(question, vector):
    with connect() as db:
        register_vector(db)
        return db.execute(SEARCH, (question, Vector(vector))).fetchall()
