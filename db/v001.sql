\set ON_ERROR_STOP on
BEGIN;
CREATE TABLE IF NOT EXISTS schema_versions (
    version integer PRIMARY KEY,
    applied_at timestamptz NOT NULL DEFAULT now()
);
LOCK TABLE schema_versions IN EXCLUSIVE MODE;
SELECT NOT EXISTS(SELECT FROM schema_versions WHERE version=1) AS pending \gset
\if :pending
CREATE TABLE documents (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    filename text NOT NULL CHECK (length(trim(filename)) > 0),
    format text NOT NULL CHECK (format IN ('pdf','docx','md','txt')),
    status text NOT NULL DEFAULT 'ready' CHECK (status='ready'),
    created_at timestamptz NOT NULL DEFAULT now(),
    indexed_at timestamptz NOT NULL DEFAULT now(),
    embedding_model text NOT NULL DEFAULT 'text-embedding-3-small'
);
CREATE TABLE chunks (
    id uuid PRIMARY KEY DEFAULT gen_random_uuid(),
    document_id uuid NOT NULL REFERENCES documents ON DELETE CASCADE,
    ordinal integer NOT NULL CHECK (ordinal >= 0),
    content text NOT NULL CHECK (length(trim(content)) > 0),
    token_count integer NOT NULL CHECK (token_count BETWEEN 1 AND 512),
    page integer CHECK (page > 0),
    embedding vector(1536) NOT NULL,
    search_vector tsvector GENERATED ALWAYS AS (to_tsvector('simple', content)) STORED,
    UNIQUE(document_id, ordinal)
);
CREATE INDEX chunks_lexical ON chunks USING gin(search_vector);
GRANT SELECT, INSERT, DELETE ON documents, chunks TO rag_app;
INSERT INTO schema_versions(version) VALUES (1);
\endif
COMMIT;
