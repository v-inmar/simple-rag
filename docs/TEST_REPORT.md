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
