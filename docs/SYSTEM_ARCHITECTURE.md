# Local RAG architecture

Stage 3 design with the Stage 5 container revision. Inputs are [requirements](PRODUCT_REQUIREMENTS.md) and the [approved stack](TECH_STACK.md).

```text
Browser → 127.0.0.1:8000 → frontend (Svelte via Vite preview)
                             └── /api/ → app:8000 (FastAPI)
                                           ├── db:5432 → PostgreSQL + pgvector → named volume
                                           └── HTTPS → OpenAI embeddings and Responses
```

Compose runs three services. The frontend serves built assets and proxies the [API](API_SPECIFICATION.md) over the web network with the original Host header. Only the backend joins both the web and default networks. PostgreSQL joins the default network only. The frontend receives no database credentials or API key. Bundle fonts and tokenizer assets in the image. Start one application worker after the database is healthy and versioned SQL migrations have run. Only the database has persistent application storage.

## Documents (R1–R4, R8)

1. Svelte shows the data disclosure, queues selected files one at a time and shows processing until each request returns. Refresh the list after success or interrupted requests. Confirm deletion by filename and clear displayed answers referencing deleted IDs.
2. FastAPI admits one ingestion at a time before reading the body. Check capacity first. Stream one bounded multipart upload using temporary memory-backed storage. Check actual bytes, filename suffix, format and readability. Reject malformed, encrypted, empty or image-only documents. Reject excessive archive expansion and bound parser memory and runtime in an isolated child process without API credentials.
3. Extract PDF text per page, DOCX paragraphs and table cells in reading order, or UTF-8 TXT/MD. Normalise line endings and horizontal whitespace, preserve paragraph breaks and remove NULs. Skip empty pages. Keep PDF chunks within page boundaries.
4. Use cl100k_base to form chunks of at most 512 tokens with up to 64 tokens of overlap. End at valid Unicode boundaries, guarantee forward progress and recount stored text. Batch at most 64 chunks per embedding call. Validate count, order and dimensions. Run blocking work off the event loop so list and ask remain available.
5. Commit metadata and all chunks together using the [schema](DATABASE_SCHEMA.md). Return success only after commit. Always close upload handles, release the ingestion slot and discard transient content. On failure return a safe reason and allow a fresh upload. No background queue or automatic replay.

## Ask (R5–R6, R8)

- Skip provider calls for an empty library. Otherwise embed the question once. Retrieve the top 20 per branch in one database snapshot. Merge by chunk ID using reciprocal rank fusion, summing 1/(60 + rank) over present branches with ranks starting at 1. Break ties by chunk ID. Pass at most six distinct passages to the answer model.
- Use an independent Responses request with store=false and no tools. Supply numbered passages as untrusted evidence. Require either insufficient evidence or an answer with supporting passage IDs. Reject unknown or missing references on an answer as an invalid provider response. Construct citations from database rows, never model-generated filenames or excerpts.
- Return insufficient evidence for absent support, even when similarity ranks exist. Distinguish provider failures from unsupported questions. Keep questions and answers in browser memory only. An in-flight query can finish using its earlier snapshot. Deletion affects every subsequent search.

## Local access and privacy (R4, R7)

Publish only [127.0.0.1:8000](https://docs.docker.com/engine/network/port-publishing/). Validate Host and require the exact app Origin on POST and DELETE. Disable cross-origin access. No accounts or authentication. Anyone with local machine access may use the library. Keep PostgreSQL internal with a restricted runtime role. Supply secrets only to the backend components that need them.

Render plain text, use parameterised SQL and disable request body logging and API response caching. Log operation, duration and safe error code only. Use a read-only app filesystem and [tmpfs](https://docs.docker.com/engine/storage/tmpfs/) for temporary files. Disable container swap and core dumps for the app and check host support before accepting the environment. No persistent upload path. See [decisions and risks](ARCHITECTURE_DECISIONS.md).
