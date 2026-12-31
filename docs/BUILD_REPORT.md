# Stage 9 local build verification

- Built and started the Svelte frontend and FastAPI backend with `docker compose up -d --wait --build` alongside PostgreSQL 17 and pgvector. Verified the backend image uses gpt-6-luna.
- Readiness reported both ready and configured. The local browser smoke test passed at http://127.0.0.1:8000. Only the frontend publishes a host port.
- The Vite build succeeded. Svelte reported zero errors and warnings. The final `sh check.sh` run passed 16 backend and 3 browser tests. The [validation report](TEST_REPORT.md) records the separate restart, migration and live OpenAI results.
- Stopped the isolated test project. The three local services remain running. No public release or deployment is planned. Base image advisory limitations remain in [dependencies](DEPENDENCIES.md).

## T11 — Build and test workflow

The local CI script built both images using Docker cache and all three services became healthy. Both suites passed and the isolated stack was stopped. Fresh runner dependency installation and GitHub event handling await the first hosted run.

## T17 — Local integration and build

Built runtime targets using compose.yaml, compose.test.yaml and compose.services-test.yaml in order under rag-basic-tests. All five services became healthy. Rebuilt library, answer and app individually with `up --build --wait -d --no-deps --force-recreate`. For each run, only that service's container ID changed. The other four IDs stayed stable, the proxy reported readiness and runtime images contained no /srv/tests.

Final `sh check.sh` passed all 34 backend and 3 Chromium tests. Verified the default, test, runtime-test and opt-in live Compose configurations with synthetic credentials. Stopped the test project with volumes retained. The normal user stack was not started. No hosted CI job, paid provider call or deployment ran.
