# Approved technology selection

Approved at Stage 2. The user proposed Ubuntu, Docker, FastAPI, PostgreSQL and Svelte and specified OpenAI for both model tasks.

| Layer | Selection |
| --- | --- |
| Runtime | Ubuntu 24.04 with Docker Compose and persistent PostgreSQL volume |
| Browser | Svelte 5, TypeScript, Vite, Node 24 for build, local preview and tests |
| API | Python 3.12, FastAPI, Uvicorn |
| Storage | PostgreSQL 17 with pgvector, Psycopg 3 and SQL |
| Extraction | pypdf for text PDFs, python-docx for DOCX paragraphs and tables, built-in UTF-8 decoding for TXT and MD |
| Tokenisation | tiktoken with cl100k_base for embedding input |
| Embeddings | OpenAI text-embedding-3-small, 1,536 dimensions |
| Retrieval | Cosine similarity and PostgreSQL full-text search, reciprocal rank fusion by chunk |
| Answers | OpenAI Responses API with gpt-6-luna, independent requests and storage disabled |
| Verification | pytest, HTTPX and Playwright with Chromium |

The browser uses the local API only. No account provider, background queue, dedicated vector service or hosted document storage is planned. Architecture and implementation tasks require separate review.
