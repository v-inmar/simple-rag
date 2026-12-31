# FastAPI services

Run commands from the repository root. Start the complete stack using the [setup instructions](../README.md). The browser continues to use the frontend on port 8000. Only the gateway accepts proxied browser requests.

| Compose name | Source | Private dependencies |
| --- | --- | --- |
| app | api_gateway | library and answer over HTTP |
| library | services/library_service | PostgreSQL, pgvector and OpenAI embeddings |
| answer | services/answer_service | library retrieval over HTTP and OpenAI Responses |

Each image runs one Uvicorn worker. Keep one library instance to maintain single-upload admission. Shared modules contain wire types and infrastructure. The [v001 migration](../db/v001.sql) remains the bootstrap for the library database. Existing data needs no conversion. Use the root .env for Compose. Service examples describe the variables inside each container.

Rebuild one service with the other containers running. Replace library with app or answer as needed. Rebuild all affected images after editing shared code.

```sh
docker compose up -d --wait --build --no-deps library
```

## Verification

With Docker Compose, Node 24, frontend npm dependencies and Playwright Chromium installed, run the following in a POSIX shell. The suite clears documents in the dedicated rag_test database. It uses provider doubles and no OpenAI key. Keep port 18000 free.

```sh
sh check.sh
python3 backend/tests/restart_check.py
docker compose -p rag-basic-tests -f compose.yaml -f compose.test.yaml stop
```

For a separate paid live check, run `python3 backend/tests/live_smoke.py` with a configured API key and empty test library. This uses the runtime targets from compose.services-test.yaml, enables provider access via compose.live.yaml and restores the deterministic stack on exit.

## Dependency locks

Use Python 3.12 and uv. Within each service directory, compile requirements.in to requirements.txt. Keep versions consistent with the combined backend lock. The test target adds infrastructure/test.txt. Regenerate the combined local tooling locks from the backend directory.

```sh
sort -u api_gateway/requirements.txt services/*_service/requirements.txt > requirements.txt
sort -u requirements.txt infrastructure/test.txt > test.txt
```
