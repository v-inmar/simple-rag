# Local HTTP API

Base URL http://127.0.0.1:8000. Same-origin browser requests only. POST and DELETE require the matching Origin header. JSON responses use UTF-8 and Cache-Control no-store. UUIDs are strings and timestamps are UTC ISO 8601.

| Method | Path | Input | Success |
| --- | --- | --- | --- |
| GET | /api/health | None | 200 with ready and configured booleans, 503 when storage is unavailable |
| GET | /api/documents | None | 200 with a documents array, newest first |
| POST | /api/documents | multipart/form-data with one file field named file | 201 with a Document after indexing |
| DELETE | /api/documents/{id} | Document UUID in path | 204 with no body after cascade |
| POST | /api/ask | JSON with a nonblank question string (up to 2,000 characters, 32 KiB request) | 200 with an Answer |

## Documents

Document fields are id, filename, format, status, created_at, indexed_at and chunk_count. Status is ready. Processing and failure feedback belong to the pending upload in the browser. Refresh the list before retrying an upload with uncertain network outcome.

Accept pdf, docx, txt and md extensions case-insensitively. Limit file bytes to 10,000,000 and the complete multipart request to 10,065,536 bytes including framing. Enforce limits during streaming even without Content-Length. Limit library to 100 ready documents.

## Answers

Example response for a supported question.

```json
{
  "status": "answered",
  "answer": "The project starts in April. [1]",
  "citations": [
    {
      "number": 1,
      "document_id": "ba438e8d-a3a1-44ed-98a4-7410cf84b977",
      "filename": "schedule.pdf",
      "page": 2,
      "excerpt": "The project starts in April."
    }
  ]
}
```

Each bracketed number resolves to one citation with the stored chunk as its excerpt. Use null for unknown pages. For an empty library or insufficient support return the following result.

```json
{"status":"insufficient_evidence","answer":"The documents do not provide enough evidence.","citations":[]}
```

## Errors

Use a uniform JSON envelope. Never echo uploaded content, provider payloads or stack traces.

```json
{"error":{"code":"no_text","message":"Choose a document containing readable text."}}
```

| HTTP status | Codes |
| --- | --- |
| 400 | malformed_request |
| 403 | origin_denied |
| 404 | document_not_found |
| 409 | library_full, ingestion_busy |
| 413 | upload_too_large, extraction_limit |
| 415 | unsupported_format |
| 422 | invalid_document, no_text, invalid_question, invalid_id |
| 502 | invalid_provider_response |
| 503 | database_unavailable, provider_unavailable, provider_not_configured |
| 504 | provider_timeout |
| 500 | internal_error |

Busy and temporary service errors allow manual retry. Re-select a file after a failed upload. No partial upload can be queried.

## Backend refactor — Stage 3 approved

The five public operations and error envelope above remain unchanged. Internal routes are accessible only on the backend network. Use fixed service destinations. Forward only required content headers and validated fields. Reject malformed internal responses before returning data to the browser.

| Caller | Internal operation | Contract |
| --- | --- | --- |
| Gateway | Library GET and POST /documents, DELETE /documents/{id} | Same inputs, limits, statuses and document shapes as public routes |
| Gateway | Answer POST /ask | Public question and Answer contracts |
| Answer | Library POST /retrieve | Same JSON question and bounds as /api/ask. Return 200 with a passages array in fused rank order |
| Gateway | Library and answer GET /health | Each returns ready and configured booleans with 200 or 503. Gateway requires both ready and both configured for the respective flags |

Each passage contains document_id (UUID), filename (string), page (positive integer or null) and content (stored text). Return at most six distinct chunks. Passage position starting at one identifies evidence for the model. Never return vectors. The library skips embedding on an empty library. Empty passages bypass generation and yield insufficient evidence.

Readiness checks local dependencies without calling OpenAI. Missing keys set configured false independently of readiness. A missing health response contributes false for both flags. Preserve validated application errors. Map transport failures and invalid upstream payloads to the existing safe 500 internal_error envelope. Never report a failed lookup as insufficient evidence. No generic proxy to /retrieve.
