# PostgreSQL 17 schema

Approved Stage 3 design. Apply through an ordered initial SQL migration during implementation. Enable the vector extension with the migration role. Grant the runtime role select, insert and delete on library tables and no schema administration privileges.

## documents

| Column | Type | Constraints |
| --- | --- | --- |
| id | uuid | Primary key, generated per upload |
| filename | text | Required, nonempty sanitised basename |
| format | text | Required, one of pdf, docx, txt, md |
| status | text | Required, ready only for committed documents |
| created_at | timestamptz | Required, defaults to now() |
| indexed_at | timestamptz | Required, set at publication |
| embedding_model | text | Required, text-embedding-3-small in v1 |

## chunks

| Column | Type | Constraints |
| --- | --- | --- |
| id | uuid | Primary key |
| document_id | uuid | Required foreign key to documents.id ON DELETE CASCADE |
| ordinal | integer | Required, zero-based, unique within document |
| content | text | Required, nonblank normalised passage |
| token_count | integer | Required, 1 through 512 |
| page | integer | Positive PDF page number or NULL |
| embedding | vector(1536) | Required |
| search_vector | tsvector | Stored generated column using to_tsvector('simple'::regconfig, content) |

## Integrity and retrieval

- One document owns one or more chunks. Enforce unique (document_id, ordinal). The writer checks for a nonempty contiguous sequence and complete embeddings before committing the single transaction. Processing and failure are transient UI states. Derive chunk_count from rows. List newest first, breaking ties by ID.
- Serialise publication with a transaction-scoped lock on documents in SHARE ROW EXCLUSIVE mode. Recheck the 100-document cap before insert. Never hold a transaction open across OpenAI calls. Duplicate filenames are allowed. Delete by UUID.
- Add a GIN index on search_vector. Rank lexical hits by ts_rank_cd descending using an OR query of distinct nonempty lexemes parsed with the same simple configuration. Bind input as data. Skip empty lexical queries. Rank semantic hits by exact cosine distance (embedding <=> query vector) ascending. Break ties by chunk ID for both branches.
- Store no original binary, separate full document text, user records, prompts, answers or citation history. Generated search data and vectors are owned by their chunk. Deletion removes searchable records atomically. Logical deletion does not promise physical overwriting of database storage.

## Backend refactor — Stage 3 approved

The library service exclusively owns documents, chunks, indexes and migration definitions. Preserve the existing library volume and v001 schema, including schema_versions. No new DDL, data movement or re-embedding. Keep bootstrap SQL under the migration role. Supply rag_app credentials only to the library runtime among application services.

Use SQLAlchemy Core with the Psycopg dialect, bound vector parameters and hidden SQL parameters. Open one transaction for locked publication and one statement for hybrid search. Close all database resources before network calls. Return typed domain records from repositories. Neither gateway nor answer imports database models or opens database connections. Verify v001 compatibility, rollback, rank parity, cascade and restart with an isolated synthetic database.
