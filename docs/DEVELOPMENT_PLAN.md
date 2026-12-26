# Development plan for local document Q&A

Implement the [approved architecture](SYSTEM_ARCHITECTURE.md) in the order defined by the [backlog](TASK_BACKLOG.md). Each linked task describes its inputs, work and pass conditions. All tasks are required. No public deployment is planned.

## Delivery sequence

1. **Stage 5 — Environment.** T01 establishes a reproducible local build. Verify startup, database access and test infrastructure, then obtain environment acceptance before feature work. Installation of [listed dependencies](DEPENDENCIES.md) is already approved.
2. **Stage 6 — Implementation.** T02–T05 deliver storage, extraction, OpenAI access and document operations. T06–T07 deliver retrieval and grounded answers. T08 connects the two browser views. T09 supplies the complete journey tests. Each task includes its own tests and implementation notes.
3. **Stages 7–9 — Verification.** T10 reviews changes, validates all acceptance scenarios and verifies the integrated build in separate, ordered stages. Report failures and re-run affected checks after corrections. No unresolved critical findings or unapproved test exceptions.

## Engineering boundaries

Use the [schema](DATABASE_SCHEMA.md), [HTTP contract](API_SPECIFICATION.md) and [decision record](ARCHITECTURE_DECISIONS.md). Keep Python application modules and pytest tests under backend, Svelte and browser tests under frontend and Compose at the repository root. Keep the existing operating instructions. Record task outcomes and stage decisions in [workflow state](../WORKFLOW_STATE.md).

Use synthetic fixtures and a deterministic provider double by default. Exercise real PostgreSQL with pgvector in a separate test database. Never reuse the personal library for tests. Keep live OpenAI verification separate, with synthetic content, a configured key and an explicit record of whether it ran. It incurs API usage. Missing credentials block that check and must be reported.

## Definition of done

Every [acceptance check](ACCEPTANCE_CRITERIA.md) has implementation coverage and a recorded verification outcome. The local build starts from the documented instructions, preserves indexed content across restarts and leaves no persistent source uploads. Record test commands, results, unresolved risks and any approved exceptions. Seek review for changes to approved scope, architecture, security or dependencies.

## Option A — Continuous integration

[T11](tasks/T11.md) automates the verified T10 build and deterministic checks in one GitHub Actions job. Reuse the accepted local environment and existing dependencies. Validate locally before the first hosted run.
