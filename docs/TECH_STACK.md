# Approved technology selection

Approved at Stage 2. The user proposed Ubuntu, Docker, FastAPI, PostgreSQL and Svelte and specified OpenAI for both model tasks.

| Layer | Selection |
| --- | --- |
| Runtime | Ubuntu 24.04 with Docker Compose and persistent PostgreSQL volume |
| Browser | Svelte 5, TypeScript, Vite, Node 24 for build, local preview and tests |
| API | Python 3.12, FastAPI, Uvicorn |
| Storage | PostgreSQL 17 with pgvector, SQLAlchemy Core and Psycopg 3 |
| Extraction | pypdf for text PDFs, python-docx for DOCX paragraphs and tables, built-in UTF-8 decoding for TXT and MD |
| Tokenisation | tiktoken with cl100k_base for embedding input |
| Embeddings | OpenAI text-embedding-3-small, 1,536 dimensions |
| Retrieval | Cosine similarity and PostgreSQL full-text search, reciprocal rank fusion by chunk |
| Answers | OpenAI Responses API with gpt-6-luna, independent requests and storage disabled |
| Verification | pytest, HTTPX and Playwright with Chromium |

The browser uses the local API only. No account provider, background queue, dedicated vector service or hosted document storage is planned. See the [service architecture](SYSTEM_ARCHITECTURE.md).

## Full FastAPI refactor — approved

Stage 2 revision approved by the user’s direction to implement the presented backend stack.

- Use Python 3.12, FastAPI, Pydantic and Uvicorn for independently packaged applications. Use HTTPX for asynchronous REST calls, Docker Compose for local orchestration and standard Python logging for structured events.
- Add SQLAlchemy 2.0 Core over the existing Psycopg 3 driver for all runtime database operations. Retain PostgreSQL 17, pgvector and versioned SQL migrations.
- Keep the existing browser, provider models, extraction tools and test frameworks. See [tradeoffs](TECHNICAL_RESEARCH.md) and [dependency changes](DEPENDENCIES.md).

### Backend-only scope

Keep frontend code, dependencies and browser API unchanged. The backend library service calls OpenAI for both document chunk embeddings and question embeddings. It owns vector storage and hybrid retrieval. The answer service sends question text to the library and receives ranked passages with citation metadata. Keep raw vectors and provider credentials out of browser requests and responses.
