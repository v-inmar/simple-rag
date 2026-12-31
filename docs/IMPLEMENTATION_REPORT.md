# Stage 6 implementation

- T02 adds the transactional v001 migration and restricted runtime repository. Existing Stage 5 volumes need the explicit upgrade in README. Fresh installations run the SQL automatically.
- T03 extracts pages and paragraphs in a bounded subprocess. The upload is closed before embedding. Limits include 18 CPU seconds, 22 elapsed seconds, 512 MiB address space, 50 MB expanded DOCX size, 2,048 ZIP entries and 4,096 passages per file. Exceeding these bounds may require splitting documents even below the upload byte limit.
- T04–T05 implement batched embeddings, structured answer requests and the document API. A single upload can publish at a time. On failure no partial document is committed.
- T06–T07 combine exact cosine and PostgreSQL text ranks in one snapshot, apply RRF and validate citation IDs. Questions are independent.
- T08 implements document and question views with a key setup notice, progress, confirmation, errors and expandable excerpts.
- T09 adds an isolated test stack, synthetic fixtures, pytest and Playwright journeys and an opt-in live model check.

Initial validation passed for four readiness and five PostgreSQL/extraction tests, five mock SDK tests and two browser tests. The Svelte check reported no warnings or errors. Live OpenAI checks subsequently passed with GPT-6 Luna. See the [validation report](TEST_REPORT.md). See the [API contract](API_SPECIFICATION.md) and [operating instructions](../README.md).

## T11 — Continuous integration

[CI](../.github/workflows/ci.yml) installs the browser test dependencies on Ubuntu with Node 24, generates an ephemeral .env and runs the existing Compose build and tests via check.sh.

## T14–T16 — Backend services

Migrated original backend modules and tests to three independently built FastAPI services. The library owns parsing, embeddings, retrieval and SQLAlchemy Core transactions. Answer validates retrieved evidence and resolves citations. The gateway preserves the five public routes, Host and Origin policy, bounded uploads, safe responses and readiness. Compose keeps the existing volume, migration, frontend and loopback address. See [backend guide](../backend/README.md).

First integration run passed 14 library, 9 answer, 9 gateway and 3 Chromium tests. Verified the existing app startup command propagates a changed synthetic key to both provider containers. No live calls, production deployment or schema changes.
