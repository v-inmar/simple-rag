# Task backlog

P0 establishes the environment and core services. P1 integrates the required UI and journeys. P2 verifies the complete build. Dependencies refer to completed tasks. Approved at Stage 4. See [workflow state](../WORKFLOW_STATE.md) for progress.

| Task | Stage | Priority | Depends on | Acceptance |
| --- | --- | --- | --- | --- |
| [T01 Local environment](tasks/T01.md) | 5 | P0 | — | A1 A9 |
| [T02 Library storage](tasks/T02.md) | 6 | P0 | T01 | A2 A4 A8 |
| [T03 Extraction and tokenisation](tasks/T03.md) | 6 | P0 | T01 | A2 A3 A4 |
| [T04 OpenAI integration](tasks/T04.md) | 6 | P0 | T01 | A2 A4 A7 A9 |
| [T05 Document API](tasks/T05.md) | 6 | P0 | T02 T03 T04 | A1 A2 A3 A4 A8 |
| [T06 Hybrid search](tasks/T06.md) | 6 | P0 | T02 T04 | A5 A8 |
| [T07 Grounded answers](tasks/T07.md) | 6 | P0 | T05 T06 | A5 A6 A7 |
| [T08 Documents and Ask views](tasks/T08.md) | 6 | P1 | T05 T07 | A1 A2 A3 A6 A7 A8 |
| [T09 Journey test suite](tasks/T09.md) | 6 | P1 | T08 | A1 A2 A3 A4 A5 A6 A7 A8 A9 |
| [T10 Review, validation and build](tasks/T10.md) | 7–9 | P2 | T09 | A1 A2 A3 A4 A5 A6 A7 A8 A9 |
| [T11 Build and test CI](tasks/T11.md) | 6–9 | P2 | T10 | Build, pytest and Chromium |

## Withdrawn proposals

[T12 incremental refactor](tasks/T12.md) was declined.

## Backend refactor — approved

| Task | Stage | Priority | Depends on | Acceptance |
| --- | --- | --- | --- | --- |
| [T13 Service containers and environment](tasks/T13.md) | 5 | P0 | T11 | A1 A9 |
| [T14 Library service](tasks/T14.md) | 6 | P0 | T13 | A2 A3 A4 A5 A8 |
| [T15 Answer service](tasks/T15.md) | 6 | P1 | T14 | A5 A6 A7 |
| [T16 Gateway and Compose integration](tasks/T16.md) | 6 | P1 | T14 T15 | A1 A3 A4 A7 A9 |
| [T17 Review, regression and independent builds](tasks/T17.md) | 7–9 | P2 | T16 | A1 A2 A3 A4 A5 A6 A7 A8 A9 |
