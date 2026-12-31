# Stage 8 validation

Validation passed. Used isolated Compose services on port 18000 with a synthetic provider and real pgvector. Only the opt-in live check received an OpenAI key in the test stack. The local app runs on port 8000. No personal documents were used.

| Checks | Outcome |
| --- | --- |
| A1 | Browser disclosure, same-origin traffic, denied foreign origin and private database checked. Uploaded files excluded from build context. |
| A2 | PDF page two, DOCX text and table, TXT, MD, Unicode overlap and counts passed. Picker and drop target tested at desktop and mobile widths. |
| A3 | Corrupt, encrypted, unsupported, empty and oversized files rejected. Size and concurrent document capacity boundaries passed. |
| A4 | Simulated provider failure, partial batch timeout, database rollback, temporary directory check and retry passed. |
| A5 | Deterministic vector and identifier matches produced expected reciprocal ranks in PostgreSQL. |
| A6 | Synthetic citation, excerpt display, absent pages and invalid references passed. Live GPT-6 Luna answer and exact citation verified. |
| A7 | Empty library, unrelated question, independent prompts and timeout translation passed with test doubles. |
| A8 | Cascade, search after restart, deletion after a second restart and safe migration replay passed. |
| A9 | Browser used local assets only. Extraction and tokenisation passed in a container without networking. Live API journey passed with Python name resolution limited to the database and OpenAI. |

## Regression and remediation

- Two consecutive runs of `sh check.sh` each passed 16 pytest checks and 3 Playwright tests. An earlier browser retry raced the refresh after a rejected file. The file input now mirrors the disabled upload button and the test waits for it to be enabled.
- Svelte diagnostics reported zero errors and warnings. Local build, readiness and page load succeeded.
- Live embedding request succeeded. OpenAI returned HTTP 404 on the Responses request for the approved gpt-5-mini and identified it as deprecated. User chose Luna. The general-purpose gpt-6-luna model passed the synthetic upload, embedding, retrieval, generation, citation and deletion journey. The deterministic suite passed again with the updated model.

## T11 — Local CI validation

YAML parsing, trigger and permission assertions, shell syntax and Compose configuration with a fresh init-env.sh file passed. The merged configuration uses rag_test and an empty OpenAI key. With existing local dependencies and test database credentials, `CI=true sh check.sh` passed 16 pytest and 3 Chromium tests.

## T17 — Five-container regression

Stage 8 passed locally with synthetic providers, the real v001 schema, SQLAlchemy and pgvector. Ran `sh check.sh` (15 library, 9 answer, 10 gateway, 3 Chromium passed) and `python3 backend/tests/restart_check.py` (passed). No live provider traffic or personal library access.

| Coverage | Verified |
| --- | --- |
| A1, A9 | Browser origins, Host and Origin checks, private test networks, offline parser and tokenizer, no provider credentials, read-only application containers and proxy readiness. Checked backend logs for synthetic content and key markers. |
| A2, A3, A4 | Four formats, Unicode overlap, busy and capacity checks, size limits, parser failures, embedding batch errors, failed inserts, rollback and retry. |
| A5, A6, A7 | Real lexical and vector ranking, one question embedding, empty-library bypass, passage-only retrieval, PDF page provenance, invalid references, independent questions, errors and unsupported answers. |
| A8 | Upload and search after restart, cascade deletion, absence after second restart and unrelated document preservation. |

Live OpenAI quality and connectivity for the new topology remain unverified. The separate opt-in command is documented in the [backend guide](../backend/README.md).
