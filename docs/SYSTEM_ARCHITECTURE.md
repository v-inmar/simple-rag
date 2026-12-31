# Local RAG architecture

The [requirements](PRODUCT_REQUIREMENTS.md) and [approved stack](TECH_STACK.md) define this local deployment.

## Service topology

The browser connects to the frontend on 127.0.0.1:8000. Vite proxies the [API](API_SPECIFICATION.md) to the gateway with the original Host header. Only PostgreSQL has persistent application storage.

```text
frontend → app:8000 (gateway) → library:8000 → db:5432
                     │              │
                     │              └→ OpenAI embeddings
                     └→ answer:8000 → library:8000 (retrieval)
                               └────→ OpenAI Responses
```

| Backend package | Responsibility | Access |
| --- | --- | --- |
| backend/api_gateway | Preserve Host, Origin, body bounds, no-store, safe errors and aggregate readiness. Forward only the five public operations. | web and backend networks, no provider key or DB credentials |
| backend/services/library_service | Admit uploads, parse, chunk, embed documents and questions, publish, list, delete and retrieve. | backend and database networks, runtime DB role and provider key |
| backend/services/answer_service | Validate questions, request evidence, generate answers and verify source numbers against returned passages. Stateless. | backend network and provider key, no DB credentials |

Run each service in its own Docker container. The default stack has five containers.

| Compose service | Container role | Image source |
| --- | --- | --- |
| `app` | API gateway | backend/api_gateway/Dockerfile |
| `library` | Library and embeddings | backend/services/library_service/Dockerfile |
| `answer` | Answer generation | backend/services/answer_service/Dockerfile |
| `frontend` | Existing browser UI and proxy | Existing frontend build target |
| `db` | PostgreSQL with pgvector | Existing pinned image |

Each backend service has its own image, dependency lock, environment example, health check and tests. Root Compose remains the local entry point. Keep app as the proxy target. Preserve loopback-only publication. Limit the database network to library and db. Treat backend network membership as trusted within the approved local machine boundary. No internal routes exposed through the gateway. Retain read-only filesystems, volatile temporary storage, swap and core restrictions. Keep the extraction child free of credentials.

Each app/main.py wires lifespan resources, middleware and routers. Put routes and dependency factories in api/, settings and safe exceptions in core/, Pydantic contracts in schemas/, rules and interfaces in domain/, use cases in services/ and HTTP or parser adapters in infrastructure/. Only library needs repositories/, infrastructure/database/ and migration ownership. Limit backend/shared/ to wire contracts and infrastructure helpers packaged into each image. No cross-service implementation imports. Use backend/infrastructure/ for common build and test support.

Use async HTTPX clients with explicit connection and operation timeouts, disabled redirects and no automatic replay. Stream bounded multipart requests without gateway spooling. The single library worker acquires the upload lock and checks capacity before consuming the upload. Release resources on errors and cancellation. Keep blocking extraction, SDK and database work off the event loop. If a response is lost after publication, refresh the list before retry. Use structured logs limited to operation, duration and safe code.

Test images inject deterministic providers in both services, clear both provider keys and isolate rag_test. Exercise gateway contracts and service failures using synthetic data. Keep live checks opt-in. See [internal contracts](API_SPECIFICATION.md), [ownership](DATABASE_SCHEMA.md) and [tradeoffs](ARCHITECTURE_DECISIONS.md).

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
