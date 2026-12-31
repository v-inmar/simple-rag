# Simple RAG

Simple RAG is a single-user app for asking questions about your documents. Upload a PDF, DOCX, TXT or Markdown file, then ask a question across your library. Expand a citation to see the source passage, filename and PDF page number when available.

The app uses **retrieval-augmented generation (RAG)**. It searches your documents first, then asks a model to answer using the passages it found. Each question stands alone. The app keeps no chat history.

**Privacy and cost** — The library lives on your computer. It stores extracted text, document metadata and embeddings, and discards the original files. OpenAI receives extracted text during ingestion and your question and selected passages during retrieval. API charges apply.

## Screenshots

Select either screenshot to enlarge it. Both views use sample data.

| Documents | Ask |
| --- | --- |
| [![Upload area and three indexed gardening documents](docs/screenshots/documents.png)](docs/screenshots/documents.png) | [![Answer about watering seedlings with the cited handbook passage expanded](docs/screenshots/ask.png)](docs/screenshots/ask.png) |

## Set up and run

On Windows, macOS or Linux, start Docker with **Docker Compose** and Linux containers enabled. Docker Desktop includes Compose. You’ll also need an OpenAI API key with access to the models listed below.

### First-time setup

1. In the folder containing `compose.yaml`, duplicate [`.env.example`](.env.example) and name the copy `.env`. If you already have a `.env` file, keep it and its database passwords.
2. Open `.env` in a text editor. For a new library, use a password manager to generate two different random passwords (at least 32 letters and digits each). Enter one after `POSTGRES_PASSWORD=` and the other after `APP_DB_PASSWORD=`.
3. Paste your OpenAI API key after `OPENAI_API_KEY=` and save the file. Keep `.env` private and never commit it.

### Start the app

Open a terminal in the folder containing `compose.yaml` and run the following command. Docker builds the app and initializes the database on first startup.

```console
docker compose up --build --wait --detach
```

Open [Simple RAG at 127.0.0.1:8000](http://127.0.0.1:8000/). Upload a file in **Documents**. Once it’s ready, select **Ask** and enter a question.

The library holds up to 100 documents, each up to 10 MB. Scanned PDFs need text recognition (OCR) before upload.

| Action | Command |
| --- | --- |
| Stop the app and keep your library | `docker compose stop` |
| Start it again | `docker compose up -d --wait` |
| Apply a new API key after editing `.env` | `docker compose up -d --wait app` |

## Microservices architecture

Simple RAG runs **three FastAPI microservices** alongside the frontend and PostgreSQL. [Docker Compose](compose.yaml) starts each of the five components in its own container. Only the frontend publishes a host port, at `127.0.0.1:8000`.

```mermaid
flowchart TD
    Browser[Browser] --> UI["frontend · Svelte"]
    UI -->|/api/| Gateway["app · API gateway"]
    Gateway -->|Document operations| Library["library · Library service"]
    Gateway -->|Questions| Answer["answer · Answer service"]
    Answer -->|Retrieve passages| Library
    Library --> DB[("db · PostgreSQL + pgvector")]
    Library -->|Documents and questions| Embeddings[OpenAI Embeddings API]
    Answer -->|Question and evidence| Responses[OpenAI Responses API]
```

| Container | Responsibility |
| --- | --- |
| [`frontend`](frontend/) | Serves the Svelte and TypeScript interface through Vite and proxies browser API requests to the gateway. |
| [`app`](backend/api_gateway/) | Checks the request origin and size, routes requests to the appropriate service and reports overall readiness. |
| [`library`](backend/services/library_service/) | Extracts and indexes documents, requests embeddings for both passages and questions, and runs hybrid search. It alone accesses the database through SQLAlchemy Core and Psycopg. |
| [`answer`](backend/services/answer_service/) | Requests ranked passages from the library over HTTP, sends evidence to OpenAI and validates citations. It keeps no conversation history. |
| [`db`](db/) | Stores metadata, passages, embeddings and search indexes in PostgreSQL 17 with pgvector on a persistent Docker volume. |

The browser sends files and plain-text questions. **Embedding requests and API credentials stay on the backend.** The library returns passages and source metadata to the answer service, keeping vectors inside the library and database.

Each microservice has its own Dockerfile, dependency lock, health check and tests. The services share [HTTP contracts and infrastructure helpers](backend/shared/). See the [backend guide](backend/README.md) for independent builds and the [architecture guide](docs/SYSTEM_ARCHITECTURE.md) for service boundaries.

## Ingestion

The library service turns each document into searchable passages. An embedding is a list of numbers that represents a passage’s meaning.

```mermaid
flowchart TD
    A[Upload one file] --> B[Check file type, size and library capacity]
    B --> C[Extract text and clean up whitespace]
    C --> D[Split text into overlapping passages]
    D --> E[Create an embedding for each passage with OpenAI]
    E --> F[Save passages, embeddings and metadata in PostgreSQL]
    F --> G[Document is ready to search]
```

Python uses **pypdf** for PDFs, **python-docx** for Word files and UTF-8 decoding for TXT and Markdown. **tiktoken** splits text into passages of up to 512 tokens with roughly 64 tokens of overlap to preserve context. OpenAI’s `text-embedding-3-small` embeds each passage.

## Retrieval and answering

The answer service sends your question to the library, which searches for both similar meanings and matching words. This helps it find passages that use different wording while still picking up specific terms.

```mermaid
flowchart TD
    A[Ask a question] --> B[Embed the question with OpenAI]
    B --> C[Find similar passages with pgvector]
    A --> D[Find matching words with PostgreSQL full-text search]
    C --> E[Merge rankings and remove duplicates]
    D --> E
    E --> F[Send the question and up to six passages to GPT-6 Luna]
    F --> G{Enough evidence?}
    G -->|Yes| H[Check source references and show the cited answer]
    G -->|No| I[Report insufficient evidence]
```

The question uses the same embedding model as the documents. **pgvector** ranks passages by cosine similarity. **Reciprocal rank fusion** combines the top 20 results from each search based on their positions. **GPT-6 Luna** (`gpt-6-luna`) receives the highest-ranked passages. The answer service checks that each citation points to a passage it supplied.
