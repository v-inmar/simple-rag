# Stage 7 review

Reviewed application, browser, test stack, migration and build context against the approved design. No unresolved critical findings identified in the project code. This is a local single-operator application. It must not be exposed on a public interface.

| Finding | Action and verification |
| --- | --- |
| Test isolation depended on specifying a separate Compose project. | Set an explicit project and test volume, require the test database and a dedicated environment flag before loading fixture code. Only the test target includes fixtures. Verify the merged Compose configuration and repeat the suite. |
| Parser failures and large archives could retain sensitive diagnostics or exhaust resources. | Extraction has a scrubbed environment, suppressed stderr, archive and process limits. Added tests for timeout and excessive entry count. |
| Database diagnostics could expose failed statements. | Disable statement and parameter logging on ordinary errors. Use bound parameters and safe HTTP errors. |
| Direct source references from the model could be inaccurate. | Require valid passage numbers and resolve citations against retrieved rows. Reject invented IDs. Factual support still needs live evaluation. |
| The setup screen needed a key status after the split. | Return only a configuration boolean on readiness. Keep the key server-side. |

Verification includes local links, ignored secrets, loopback access, migration versioning and fixture isolation. Residual concerns include unassessed base image advisories, resource use of unusually large input, prompt injection and provider retention. A separate process with limits is not a full sandbox for hostile documents.

## T11 — CI review

The workflow uses read-only contents access, disables credential persistence and relies on check.sh to propagate failures. The test override selects rag_test and clears the OpenAI key. No critical findings. Hosted runner setup still needs a first run.

## T17 — Service review

Checked private service routes, dependency injection, outbound clients, parameter binding, credential separation, logs, Compose overrides and Docker targets. Public API paths remain unchanged. Internal retrieval returns evidence only. No critical findings.

- Moved readiness SQL to the library repository and separated invalid-provider errors from the SDK adapter. The library image excludes the HTTP forwarding module.
- Added gateway rejection of answered responses with no citations or inconsistent numbering. Added a database failure test for safe 503 handling.
- Both test doubles reject a configured provider key. Test-only modules stay outside runtime images. Validate both overrides, synthetic journeys and runtime images in Stages 8–9.
