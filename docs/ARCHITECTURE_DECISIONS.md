# Stage 3 decision record

Approved at Stage 3. Applies to [system design](SYSTEM_ARCHITECTURE.md), [storage](DATABASE_SCHEMA.md) and [HTTP contracts](API_SPECIFICATION.md).

| Choice | Reason and consequence | Acceptance checks |
| --- | --- | --- |
| Single origin, five containers, no accounts | The UI, gateway, library, answer service and database run separately. Vite preview adds a local Node process. Loopback and origin checks limit browser exposure. Other local programs remain trusted. | A1, A9 |
| Request-scoped ingestion with volatile upload storage | No retained source file or background job. Large imports occupy the ingestion slot. A failed operation requires another upload. | A2, A3, A4 |
| Publish all rows in one transaction | Keeps partial imports out of both searches. Pending status is visible only in the uploading tab. | A4, A8 |
| One PostgreSQL database and exact cosine search | A foreign key handles deletion and no vector index tuning is needed initially. Measure scan time as chunk counts grow. | A5, A8 |
| Page-local PDF chunks and rank fusion | Keeps page citations unambiguous. Overlap helps at chunk boundaries but cannot bridge PDF pages. Treat chunk size, overlap and ranking depth as evaluation defaults. | A2, A5, A6 |
| Independent evidence-based answers | The server validates source references. Correct references alone cannot prove factual support. Test unsupported questions and malicious passage instructions. | A6, A7 |

## Risks to verify before accepting the environment

- Extracted content can reconstruct much of an original. Protect the database volume accordingly. Confirm temporary files never reach persistent mounts or swap, including after interrupted ingestion.
- Bound parser expansion, execution time and memory. Confirm failures leave prior documents available. Benchmark embedding cost with synthetic inputs before large imports.
- The user must see the provider disclosure before upload. OpenAI receives all embedded text, questions and selected evidence. Disabling response storage does not guarantee zero provider retention. Review [OpenAI data controls](https://developers.openai.com/api/docs/guides/your-data) for the account in use.
- Verify that a missing key, timeout or rate limit never appears as a successful unsupported answer. Check tokeniser and UI assets work without runtime downloads.

## Backend refactor — Stage 3 approved

| Decision | Consequence and verification |
| --- | --- |
| One Docker container per service | Verify five distinct running containers. Rebuild and recreate each backend service separately with --no-deps and confirm the other four container IDs stay unchanged. Preserve the Vite target and browser contract. Check public route allowlist, service isolation and failed upstream handling (A1, A7, A9). |
| Library owns both embedding paths and storage | One model and vector dimension for ingestion and search. Test admission, parser limits, transaction rollback, ranking, deletion and restart (A2–A5, A8). |
| Answer receives ranked passages through REST | Extra network hop carrying private excerpts. Validate responses, prohibit payload logging and test citation provenance and empty evidence (A6, A7). |
| Provider key on library and answer only | Restart instructions must account for both services. Keep app dependent on both in Compose and verify the existing UI command docker compose up -d app applies changed configuration to both. Test overrides must clear both keys. |
| Local trusted backend network | No new public ports or internal authentication infrastructure. Other containers attached to that network could access private content. Restrict membership to the three backend services and verify isolation before acceptance. |
