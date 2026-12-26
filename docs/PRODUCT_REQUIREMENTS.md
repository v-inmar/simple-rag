# Local document Q&A

One person uses a browser on the same Ubuntu machine as the application. The goal is to find answers that can be checked against the uploaded text. There are no accounts, roles, billing, public hosting or separate workspaces.

| ID | Required behaviour |
| --- | --- |
| R1 | The Documents view accepts file selection and drag and drop for PDF, DOCX, TXT and Markdown (.md). Validate files and show processing, success or actionable error feedback per upload. |
| R2 | Extract readable text, normalise whitespace without losing paragraph boundaries, tokenise, form overlapping chunks and embed with OpenAI. Publish only complete documents to search. |
| R3 | Keep one persistent local library. Store filename, format, status, timestamps, ordered text chunks, token counts, available page references, embeddings and lexical search data. List documents with status and chunk counts. Delete a selected document and all associated local records. |
| R4 | Never persist original file bytes or a separate complete text copy. Clean temporary data on success and failure. No original file download. Retained excerpts can collectively reveal the source text. |
| R5 | The Ask view searches all ready documents using both query embedding similarity and lexical matching. Combine ranks and deduplicate chunks before selecting context. |
| R6 | Answer independent questions using OpenAI and retrieved evidence only. Show expandable supporting excerpts, filenames and page numbers where available. Report insufficient evidence when unsupported. Do not retain conversation history. |
| R7 | Run locally with Docker Compose and loopback-only browser access. Keep secrets server-side. Do not log document bodies, questions or credentials. Explain before upload that text goes to OpenAI for embeddings and questions and relevant excerpts go to OpenAI for answers. |
| R8 | Show loading and recoverable errors. Keep existing documents usable after failed ingestion. Only OpenAI requires internet during normal use after setup. |

## Baseline for the first release

Use the plan's proposed defaults of 100 documents, 10 MB (10,000,000 bytes) per upload and text extraction only. Reject excess uploads before embedding. No OCR, agents, reranking or external search services. Technology choices are reviewed separately.
