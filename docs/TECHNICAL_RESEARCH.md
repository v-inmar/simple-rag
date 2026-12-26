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
