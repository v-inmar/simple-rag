# Acceptance checks

Use synthetic files with distinct facts and a deterministic OpenAI test double for repeatable checks. Verify provider integration separately with synthetic data. These are expected results, not recorded test passes.

| ID | Story | Exercise and observable result |
| --- | --- | --- |
| A1 | S1 | Open Documents before choosing a file. The disclosure identifies local retained content and OpenAI transfers. Inspect published ports, browser requests and logs. Only loopback serves the UI, the database is private and no credentials or content appear in logs or API keys in the browser. |
| A2 | S2 | Upload one readable fixture per format using both input methods across the set. Each progresses to ready with a positive chunk count. A multi-chunk fixture has normalised text, ordered overlapping token ranges, matching token counts and an embedding per chunk. |
| A3 | S3 | Try a corrupt DOCX, unsupported extension, empty TXT, image-only PDF, 10,000,001-byte file and 101st document. Each shows a reason and contributes zero searchable chunks. Accept valid inputs at both limits. |
| A4 | S3 | Fail embedding after one successful batch. No partial results appear, existing results remain available and a retry succeeds. Inspect temporary storage and persisted data after success and failure for absence of original files and redundant full-text copies. |
| A5 | S4 | Use a unique identifier and a paraphrase with no shared keywords. Verify the expected lexical and semantic hits respectively, both branches running per query and no repeated chunk IDs in merged context. |
| A6 | S4 | Ask about a known fact on PDF page two. The answer matches the fixture and expanding its citation shows the correct filename, page and verbatim indexed excerpt. A TXT answer invents no page number. |
| A7 | S5 | Ask an unsupported question after a supported one and with an empty library. Each reports insufficient evidence. No prior turn enters the next prompt or persistent storage. A provider timeout shows a retryable error instead. |
| A8 | S6 | Restart containers preserving volumes. Verify the same count and search results. Delete one document. Its metadata, text, embeddings and search entries are absent after restart and unrelated results remain. |
| A9 | S1 | After setup, restrict outbound traffic to OpenAI. Start the app, ingest and query a synthetic file without additional runtime downloads. |
