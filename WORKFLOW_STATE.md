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

## Stage 9 — Local delivery update · Complete

The user requested the display name Simple RAG. Updated the header, browser title, README and Chromium smoke test. Retained internal package and Compose identifiers. Svelte checks, production build and the targeted browser test passed against the rebuilt local frontend. No outstanding rename issues or decisions. Local use remains the next step.

## Stage 9 — README update · Complete

Simplified README.md at the user's request. Added ingestion and retrieval flowcharts, explained the stack and retained local setup and startup instructions. Removed test commands. Checked the descriptions against the implementation. Shell syntax, Compose configuration, diagram connectivity and whitespace checks passed. Mermaid rendering was not tested. No application changes or pending decisions. Local use remains the next step.

## Stage 9 — README screenshots · Complete

Captured Documents and Ask in Chromium using the built frontend and synthetic API responses. Added linked PNGs under docs/screenshots/ to README.md. Visually reviewed both images and checked all four image and link paths. No private library access, application changes or pending decisions. Local use remains the next step.

## Stage 9 — Cross-platform setup · Complete

Updated README.md to use the existing .env.example template and Docker Compose on Windows, macOS and Linux. Aligned missing-password messages in compose.yaml and set LF checkout for db/init.sh in .gitattributes. Verified Git attributes, whitespace and Compose configuration with the existing environment and temporary LF and CRLF files on Linux. Native Windows and macOS startup remains unverified. No pending decisions. Local use remains the next step.

## Follow-up — GitHub Actions exploration

Local delivery remains complete through Stage 9. Explored one Ubuntu CI job for pull requests and pushes to main using init-env.sh, frontend npm ci, Playwright Chromium and check.sh. The test override clears the OpenAI key. Both scripts passed shell syntax checks and the merged test Compose configuration validated with dummy credentials. No tests or hosted jobs ran. No Git remote is configured in this checkout.

No workflow added or implementation approved. If the user selects this scope, return to Stage 4 for planning. Deployment and live provider checks remain outside this proposal.

## T11 — Option A

Stage 4 complete. The user directed implementation of the proposed single-job build and test plan. Updated docs/DEVELOPMENT_PLAN.md and docs/TASK_BACKLOG.md with docs/tasks/T11.md. Confirmed T10 is complete and check.sh supplies both test suites. Stage 5 reuses the accepted environment without changes. Stage 6 in progress. Remote setup remains with the user.

Stage 6 implemented .github/workflows/ci.yml and updated docs/IMPLEMENTATION_REPORT.md. YAML trigger and permission assertions and shell syntax checks passed.

Stage 7 review passed. See docs/CODE_REVIEW.md. Stage 8 local validation in progress.

Stages 8–9 passed locally. See docs/TEST_REPORT.md and docs/BUILD_REPORT.md. All three services healthy during verification, 16 backend and 3 Chromium tests passed. Test stack stopped. No deployment or live calls. T11 local implementation ready. Next verify the first hosted CI run after the workflow reaches GitHub. No remote configured or further scope decisions pending.

## T12 — FastAPI refactor · Stage 4 review

T01–T11 remain complete locally. Reviewed the approved design, API, backend and test doubles using fastapi-microservices. Updated docs/DEVELOPMENT_PLAN.md and docs/TASK_BACKLOG.md and added docs/tasks/T12.md. Checked task order, prerequisites, file references and acceptance coverage. The sandbox pytest run stalled and was stopped. All 10 health and provider tests passed outside the sandbox. No integration, browser or live checks run for planning.

Awaiting explicit plan approval before implementation. Preserve the existing backend and Psycopg stack. Reuse the accepted Stage 5 environment, then proceed through Stages 6–9. No application changes yet.

## Full FastAPI microservices refactor — Stage 2 review

User declined the limited T12 plan and requested full skill alignment. Marked T12 withdrawn in the plan, backlog and task record. Stage 1 requirements remain unchanged. Reopened technology selection because the skill specifies SQLAlchemy and the delivered stack uses direct Psycopg. The original Stage 3 and Stage 5 approvals cover the delivered system only.

Updated docs/TECHNICAL_RESEARCH.md, docs/TECH_STACK.md and docs/DEPENDENCIES.md. Compared service boundaries, REST, persistence and operational costs against R1–R8. Checked existing pins, SQLAlchemy dialect support and local references. Package resolution, audit, runtime compatibility and failure tests remain pending. No source changes, installs, builds or test runs in this revision.

Next decision is approval of the revised stack and proposed dependency installation scope. Stage 3 must review service ownership, internal access and failure handling before replacement Stage 4 tasks. Stages 5–9 follow their normal gates. No deployment requested.

### Stage 2 scope clarification — backend only

User confirmed backend-only work and server-side embedding. Updated docs/TECH_STACK.md and docs/TECHNICAL_RESEARCH.md. Static inspection confirmed backend/app/main.py embeds document chunks and questions through backend/app/provider.py. The browser uses the local API. Keep frontend unchanged. No runtime tests or implementation changes in this clarification. Revised stack and SQLAlchemy installation approval remain pending before Stage 3.

## Backend refactor — Stage 2 complete

The user directed implementation in response to the pending stack approval. Recorded approval of the backend-only technology revision and listed Stage 5 dependency scope. Stage 3 design in progress. No installation or source changes.

## Backend refactor — Stage 3 review

Updated docs/SYSTEM_ARCHITECTURE.md, docs/DATABASE_SCHEMA.md, docs/API_SPECIFICATION.md and docs/ARCHITECTURE_DECISIONS.md. Proposed gateway, library and answer images, private REST contracts, library-only database ownership and backend-only embeddings. Static checks passed for local documentation links, five existing routes, vector dimension, cascade, runtime role, migration ledger, proxy target, UI command text, A1–A9 references and whitespace.

Pending explicit Stage 3 approval of the design including trusted backend networking and key distribution before Stage 4 planning. Verify network isolation, service failure handling and key rotation through the existing Compose command at runtime. No application changes, installations, migrations or runtime checks in this stage.

### Stage 3 clarification — container isolation

User requires a dedicated Docker container per service. Added five Compose service mappings and independent rebuild checks to the proposed architecture and decision record. Verified the design lists five distinct service names and three distinct backend Dockerfile paths. Current Compose still defines only db, app and frontend. Implementation and runtime verification await architecture and plan approval. Next decision is Stage 3 approval.

## Backend refactor — Stage 3 complete

The user approved implementation of the presented architecture with a separate container per service. Marked the four design revisions approved. Stage 4 planning in progress.

## Backend refactor — Stage 4 review

Updated docs/DEVELOPMENT_PLAN.md and docs/TASK_BACKLOG.md and created docs/tasks/T13.md through T17.md. Reviewed Docker build context, Compose overrides, CI, restart and test entry points. Static checks passed for task links, dependency order, priorities, stages, A1–A9 coverage and whitespace. The current build context excludes the proposed directories and test overrides target only app. T13 and T16 address those constraints. No code, environment or runtime changes.

Next decision is explicit approval of T13–T17 under the mandatory Stage 4 gate. Begin Stage 5 with T13 in the isolated test environment once approved. Stage 5 acceptance precedes Stage 6 migration.

## Backend refactor — Stage 4 complete, Stage 5 in progress

User approved T13–T17. Starting T13 only, with the original local stack and frontend unchanged. Stage 5 environment acceptance precedes T14.

## T13 — Stage 5 environment review

Built backend/api_gateway, backend/services/library_service and backend/services/answer_service with per-service Dockerfiles, pins, examples, factories and smoke tests. Added backend/shared/health.py, backend/infrastructure smoke tooling, compose.services-test.yaml, build context rules and README instructions. Existing AGENTS.md retained. Use rag-basic-tests-smoke for this milestone to avoid recreating stopped rag-basic-tests containers. Initial build reused the previous test app and frontend tags. Rebuilt both from their original Compose files and verified the original app document route offline. No personal volume access.

Five healthy containers verified. All 10 pytest checks passed without warnings on rerun. Verified loopback proxy, isolated networks, read-only non-root backend runtimes, empty provider keys, library-only tokenizer and SQLAlchemy access as rag_app to rag_test with pgvector. Stopping answer produced gateway 503 and restart restored 200. Compose validation, shell syntax, pip checks, package audit and whitespace checks passed. See docs/DEPENDENCIES.md for licences and image audit limitations. Stopped the smoke stack, preserving its volume. No live calls or feature journeys.

Awaiting explicit Stage 5 environment acceptance under STAGE_TEMPLATES.md before T14–T16 feature migration and T17 review, validation and build. Only readiness is implemented in the new services. Existing frontend and normal startup remain unchanged.

## Stage 5 complete — Stage 6 in progress

User accepted T13. Implementing approved T14–T16 in order with separate library, answer and gateway images. Preserving the existing public contract and v001 data.

T14 library migrated. All 14 library checks passed in the isolated smoke stack, including real pgvector search, atomic rollback, capacity concurrency and embedding call counts. T15 answer implementation and tests in progress.

T15 generation and validated citation mapping migrated. Nine answer tests passed with synthetic provider and retrieval responses. T16 gateway, service orchestration and CI checks in progress.

## Stage 6 complete — T17 Stage 7 review

T14–T16 implemented. See docs/IMPLEMENTATION_REPORT.md. Integrated checks passed 32 backend and 3 Chromium tests. Verified both isolated provider containers received the changed synthetic setting via the existing app command. No live calls. Starting review against the approved design.

Stage 7 review complete. No unresolved critical findings. See docs/CODE_REVIEW.md for corrections and new regression tests. Stage 8 validation in progress.

Stage 8 passed. See docs/TEST_REPORT.md for A1–A9. All 34 backend tests, 3 browser tests and the two-restart persistence check passed. Internal networks and log checks passed. Live OpenAI usage remains opt-in. Stage 9 independent runtime builds and final regression in progress.

## T17 — Stage 9 complete

T13–T17 delivered locally. All three runtime images rebuilt independently with the other four container IDs unchanged. All five services healthy during verification. Final regression passed 34 pytest and 3 Chromium checks. See docs/BUILD_REPORT.md. Both test projects stopped with volumes preserved. No frontend or database schema changes. The existing library was not used for testing.

No pending implementation decisions. Next action is local use through the root README. Live provider connectivity and hosted CI remain unverified for this revision. No deployment authorised or performed.

## Local cleanup and Git preparation

Removed stale bytecode from the former backend package and tests, pytest and uv caches, temporary audit output, generated frontend build output and Playwright results. Preserved dependency installs, the local skill, configuration, source files and database volumes. Checking the refactor before committing.

User authorized pushing refactor/fastapi-microservices and opening a pull request against main. Local sh check.sh passed 34 backend and 3 Chromium tests after cleanup. Stopped the test stack and cleared regenerated test output. Reviewed staged file list, example settings, secret patterns and whitespace. The local .agents skill remains untracked. Remote main matched the branch base at review.

## README and v1 publication

PR #1 opened against main for the backend refactor. The hosted CI job for 09d4186 passed. At the user's request, published the existing v1 branch and verified origin/v1 at the same 1b7791c commit. Updated the root README on the refactor branch with the microservices diagram, service ownership, backend embedding flow and links to the implementation. Compose validation, five service names, 14 local links and whitespace checks passed. Mermaid rendering was not tested. No runtime changes.
