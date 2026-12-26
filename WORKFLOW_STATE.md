# Workflow state

## Stage 1 — Discovery and requirements analysis · Complete

The user directed implementation of the presented requirements plan. The single persistent library, independent cited answers and content-only retention reflect explicit user decisions. The plan's 100-document and 10 MB limits and text-only extraction are baseline defaults.

Deliverables: PRODUCT_REQUIREMENTS.md, USER_STORIES.md, ACCEPTANCE_CRITERIA.md.
Reviewed scope, consistency and measurable outcomes. Automated reference check passed for 8 requirements, 6 stories and 9 acceptance scenarios. No application tests run.

## Stage 2 — Technical research and technology selection · Complete

Produced TECHNICAL_RESEARCH.md, TECH_STACK.md and DEPENDENCIES.md. Compared alternatives, cost, maintenance, licensing and privacy risks. Checked local tool versions and upstream interfaces. Package resolution, vulnerability scans and runtime verification remain pending. No dependencies installed or application code created.

The user explicitly approved the proposed stack and installation of the listed dependencies during Stage 5. This covers the inventory in DEPENDENCIES.md.

## Stage 3 — System architecture and technical design · Complete

Produced SYSTEM_ARCHITECTURE.md, DATABASE_SCHEMA.md, API_SPECIFICATION.md and ARCHITECTURE_DECISIONS.md. Reviewed service boundaries, local access, content retention, atomic publication, cascading deletion and citation provenance. Static checks passed for document links, three JSON examples, four operations, all nine acceptance references, document fields, cascade declaration and vector dimensions. No runtime tests or migrations performed.

The user explicitly approved the Stage 3 technical design. Parser limits, swap configuration, provider behaviour and answer quality remain runtime verification items.

## Stage 4 — Development planning · Complete

Created DEVELOPMENT_PLAN.md, TASK_BACKLOG.md and tasks/T01.md through tasks/T10.md. Defined priorities, prerequisites, completion checks and tests. Verified local links, ordered dependencies and matching task references. All nine acceptance scenarios have implementation and verification coverage. No runtime tests have run. Host capabilities and live OpenAI access still require verification.

User approved Stage 4. Stage 5 initialisation is authorised.

## Stage 5 — Environment initialisation · Complete

T01 created the Compose stack, Dockerfile, database bootstrap, backend and frontend scaffolds, pinned dependencies, protected local configuration, README and smoke tests. Preserved AGENTS.md. Added GET /api/health for readiness. No document or answer functionality yet.

Verified Compose config, image build, Svelte type check and production build. Both services healthy, loopback-only app on port 8000, no published database port. pgvector 1.0.0 available, runtime role non-superuser. Verified read-only filesystem, tmpfs, zero swap allowance, disabled core dumps, cached tokenizer and startup without a key. Four pytest checks passed outside the restricted sandbox after a sandbox hang. Chromium passed after waiting for startup following an early connection refusal. TypeScript 5.9.3 resolved the Svelte checker incompatibility. Python and npm audits clean. See DEPENDENCIES.md for unassessed Debian advisories. No live OpenAI verification performed.


Stage 5 revision implemented. The user moved design documents and task specifications under docs/ and requested separate Compose containers if beneficial. Adopt the split for independent rebuilds using the existing Vite preview server for this local-only environment. Preserve the database volume, app service name and browser origin.

Validated the revised three-service stack. The frontend publishes only 127.0.0.1:8000, proxies /api/ to app on web and has no database network membership. The original database container remained in place. A frontend-only rebuild preserved both backend and database container IDs. Readiness, four backend tests, Chromium smoke and 62 local Markdown references passed. Vite preview is for local use only. User approved the revised Stage 5 environment.

## Stage 6 — Implementation · Complete

T02–T09 implemented. See docs/IMPLEMENTATION_REPORT.md for initial checks. Key was initially empty and subsequently configured.

## Stage 7 — Code review · Complete

Reviewed implementation and added isolation checks. Findings and corrections recorded in docs/CODE_REVIEW.md. No unresolved critical project code findings identified.

## Stage 8 — Testing and validation · Complete

Running regression and integration checks in a dedicated Compose project. The key was configured during verification.

Two deterministic suite runs passed (16 backend tests and 3 browser tests each) after synchronising retries with upload state. The local schema migration committed and readiness passed. Live embeddings succeeded. The answer endpoint returned HTTP 404 reporting gpt-5-mini deprecated. Requested explicit model substitution approval.

User selected Luna. Use the general-purpose gpt-6-luna listed in the configured account. Preserve text-embedding-3-small. Restart and migration replay checks passed.

Live end-to-end validation passed with GPT-6 Luna. All 16 backend and 3 browser tests passed with the updated selection. See docs/TEST_REPORT.md.

## Stage 9 — Integration and build · Complete

Final build passed. Local app and database healthy, Luna configuration confirmed, browser startup verified, 16 backend tests and 3 browser tests passed again. See docs/BUILD_REPORT.md.

Current status — local delivery complete through Stage 9. All T01–T10 tasks complete. The test stack is stopped. No deployment authorised or requested. Stages 10–12 are outside this local delivery. Next action is local use and feedback. See docs/DEPENDENCIES.md for outstanding image advisory limitations.
