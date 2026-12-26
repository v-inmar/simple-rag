# Local document library

Upload PDF, DOCX, TXT or Markdown files, ask independent questions and inspect cited passages. The single local library stores text chunks, metadata and embeddings. Original uploads are discarded. OpenAI receives extracted text for text-embedding-3-small and relevant passages and questions for GPT-6 Luna. API usage is billed separately.

## Start on Ubuntu

Install Docker Engine with Compose and OpenSSL. Run from the repository root.

```sh
test -f .env || sh init-env.sh
docker compose up --build --wait --detach
```

Before your first upload set `OPENAI_API_KEY` in the ignored .env file and run `docker compose up -d --wait app`. Use the exact browser address below for same-origin upload and deletion.

Open [the local app](http://127.0.0.1:8000/). The page checks PostgreSQL, pgvector and the cached tokenizer through [the readiness endpoint](http://127.0.0.1:8000/api/health). This check works with a blank OpenAI key. A 503 indicates unavailable dependencies. Check service status with `docker compose ps`.

Use `docker compose stop` to stop services without removing the database. Start again with `docker compose up -d --wait`. Keep the generated .env with its original database passwords. Database roles are initialised only on an empty volume. Never commit or share the file or expanded Compose configuration. The optional key belongs in OPENAI_API_KEY in .env. Recreate the app after editing it.

## Layout and checks

- backend contains FastAPI and pytest. The app runs as an unprivileged user with a read-only filesystem and a 64 MiB temporary mount.
- frontend contains Svelte, TypeScript and Playwright. The frontend container serves the compiled UI with Vite preview and proxies /api/ to app:8000. Only the frontend publishes a host port. Use this setup locally only.
- db contains first-start PostgreSQL setup. The database is reachable on the Compose network only.

The backend service is named `app`. It shares the `web` network with `frontend` and the default network with `db`. Rebuild either service independently while the stack is running.

```sh
docker compose up -d --wait --build --no-deps frontend
docker compose up -d --wait --build --no-deps app
```

See the [architecture](docs/SYSTEM_ARCHITECTURE.md), [development plan](docs/DEVELOPMENT_PLAN.md) and [backlog](docs/TASK_BACKLOG.md).

For development use Python 3.12 with uv and Node 24. Run these checks with the Compose services healthy.

```sh
(
  cd backend
  test -d .venv || uv venv --python 3.12
  uv pip sync test.txt
  .venv/bin/python -m pytest -q
  uvx pip-audit -r test.txt --no-deps --disable-pip
)
(
  cd frontend
  npm ci
  npm run check
  npm run build
  npm audit
  npx playwright install chromium --only-shell
  npm test
)
```

The build downloads packages and tokenizer data. The library interface uses local assets only. Ingestion will send extracted text to OpenAI and retain searchable text locally. Use synthetic files for development.

## Development workflow

Follow [AGENTS.md](AGENTS.md) and [workflow state](WORKFLOW_STATE.md). Keep changes scoped to a backlog task. Reference its ID in commits, review staged diffs and exclude secrets, generated assets and test output.

## Upgrade a Stage 5 database

For a volume created before the library schema existed, apply the versioned SQL once before starting the updated backend. New volumes run this automatically. Repeating the command checks the version without overwriting documents.

```sh
docker compose up -d --wait db
docker compose exec -T db psql -U postgres -d rag < db/v001.sql
docker compose up -d --build --wait
```

## Verification

Run `sh check.sh` for the deterministic suite. It starts the separate rag-basic-tests project on port 18000 with a synthetic provider and a test-only volume. Tests clear that synthetic library. Stop it with `docker compose -p rag-basic-tests -f compose.yaml -f compose.test.yaml stop`.

After configuring the key, `docker compose exec -T app python -m app.live_smoke` sends one synthetic embedding batch and one answer request to OpenAI. It does not read or modify the library. See [implementation notes](docs/IMPLEMENTATION_REPORT.md) for parsing limits.

For the persistence check run `python3 backend/tests/restart_check.py` after `sh check.sh`. This stops and restarts the isolated services twice and checks that deleting one synthetic document preserves the other.

For a live end-to-end check after the deterministic suite, keep the test services running and use the command below. It runs in a single disposable backend container, enables the real API key for this check only and deletes its synthetic record afterwards. OpenAI usage charges apply.

```sh
docker compose -p rag-basic-tests -f compose.yaml -f compose.test.yaml -f compose.live.yaml run --rm --no-deps -T app python -m tests.live_journey
```
