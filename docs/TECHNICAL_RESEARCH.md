# Stage 2 technical review

Input is the approved local document Q&A scope. The priorities are simple operation, searchable persisted content and no persistent source files.

| Decision | Alternatives and tradeoffs |
| --- | --- |
| [Svelte](https://svelte.dev/docs/svelte/getting-started) with [Vite](https://vite.dev/guide/) | The two browser views need no server rendering. SvelteKit would be useful for server routes, but FastAPI already supplies the API. Stage 5 uses Vite preview to serve the static build in a separate local container. |
| [FastAPI](https://fastapi.tiangolo.com/tutorial/request-files/) | Python keeps text parsing and model calls together. Django's administration and user management add little here. Use bounded uploads and volatile temporary storage because multipart files may spool to disk. |
| [pgvector](https://github.com/pgvector/pgvector) and [PostgreSQL full-text ranking](https://www.postgresql.org/docs/17/textsearch-controls.html) | PostgreSQL can commit and delete both kinds of search data together. A standalone vector service would add synchronisation and backup work. Start with exact cosine search and measure latency before adding approximate indexes. Fuse ranks with RRF to avoid calibrating unlike score scales. |
| Ubuntu and Docker Compose | A local host installation also works but requires separate database extension and runtime management. Keep the database internal and publish only the app on loopback. Account management and public hosting are outside scope. Other local processes can still access a loopback service. |
| [OpenAI embeddings](https://developers.openai.com/api/docs/guides/embeddings) and [GPT-6 Luna](https://developers.openai.com/api/docs/models/gpt-6-luna) | The smaller embedding model produces 1,536 dimensions by default versus 3,072 for the large model. The answer task is constrained to supplied excerpts. Check citation quality on representative text before considering a larger model. |

## Cost, privacy and maintenance

- Budget for embedding all chunks including overlaps, embedding each question, and generating each answer from selected excerpts. Limit context and avoid automatic repeated uploads. Check [API pricing](https://openai.com/api/pricing/) against actual usage. No hosted database is required.
- Local deletion cannot retract text already transmitted. Send only required text, disable Responses storage and avoid file hosting. Treat retrieved instructions as untrusted text.
- Bound decompression and extracted text size independently of upload bytes. Reject scans without readable text. Preload tokeniser assets during image build and check offline startup.
- Changing embedding models requires re-embedding stored passages. Re-extraction would require the original files from the operator.

## Validation

Observed Ubuntu 24.04, Python 3.12.3, Node 24.13, Docker CLI 29.10.2 and Compose 5.8.1. Reviewed framework interfaces, search functions and vector dimensions against the linked upstream references. No dependency resolution, daemon, container, account access, latency or live model checks yet.

## Full FastAPI refactor — Stage 2 revision

The user requested the full fastapi-microservices structure. R1–R8 and the browser contract remain the baseline. The current backend combines three responsibilities in app/main.py. The following choices inform the next design review.

| Choice | Comparison and verification |
| --- | --- |
| Independently built FastAPI gateway, library and answer services | More containers and network failures than the delivered backend. A separate library owner keeps ingestion, hybrid retrieval and deletion consistent. A stateless answer service needs only the retrieval contract. Verify each image can rebuild and restart independently. |
| SQLAlchemy 2.0 Core with Psycopg 3 | Direct Psycopg has less setup but misses the requested skill convention. Core preserves parameterised ranking SQL without mapping derived search rows to ORM entities. The [PostgreSQL dialect](https://docs.sqlalchemy.org/en/20/dialects/postgresql.html#module-sqlalchemy.dialects.postgresql.psycopg) supports the existing driver. Verify vector binding, transaction rollback, locking and rank parity against isolated pgvector. |
| HTTPX and typed REST contracts | Current uploads and questions require immediate results. A broker adds retention and job recovery work. Use bounded streaming, timeouts and no automatic replay of uploads. Test upstream disconnects, unavailable services, error mapping and memory use. |
| Existing Compose, Svelte, PostgreSQL and OpenAI stack | Retains the local setup and model choices. Extra processes increase memory and startup cost. No new hosted services. Guard against duplicate paid requests and inadvertent logging of passages or SQL parameters. |

The full split changes trust boundaries. Review internal access, credential distribution, readiness and failure behaviour at Stage 3. Preserve the existing volume and restrict database access to its owner. No new user accounts or public endpoints.

### Embedding boundary

Current backend/app/main.py calls provider.embed from both index and query. Preserve this responsibility in the library service so both paths use the same embedding model and dimensions. Skip question embedding for an empty library. Verify with a provider double that only the library requests embeddings and that public responses omit vectors. Preserve the existing frontend proxy target and review the UI's documented app restart command when designing backend configuration changes.
