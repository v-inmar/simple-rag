# Approved dependencies

Installed for Stage 5. See backend requirements.txt and test.txt, frontend package-lock.json and digest pins in Dockerfile and compose.yaml.

| Group | Direct dependencies and purpose | Licence considerations |
| --- | --- | --- |
| Images | Python 3.12 slim, Node 24 for builds and local preview, pgvector/pgvector for PostgreSQL 17 | Check image contents, licences and digests separately from application packages. |
| API | fastapi, uvicorn, python-multipart for serving and uploads | MIT, BSD and Apache family notices |
| Database | psycopg[binary] and pgvector Python adapter for typed vector queries | Review LGPL and bundled native library obligations for Psycopg. |
| Parsing | pypdf, python-docx, tiktoken | BSD/MIT family. Review transitive XML libraries and cache tokeniser data at build time. |
| Provider | openai Python SDK for embeddings and Responses | Apache family SDK. API use has separate provider terms and usage charges. |
| UI | svelte, vite, @sveltejs/vite-plugin-svelte, typescript, svelte-check | MIT/Apache family. Match Vite and plugin peer versions. |
| Tests | pytest, httpx, @playwright/test and Chromium | Review browser distribution notices separately. |

## Checks before acceptance

The [Starlette multipart advisory](https://github.com/Kludex/starlette/security/advisories/GHSA-2c2j-9gv5-cj73) makes the resolved transitive version relevant. Use a patched FastAPI-compatible release and enforce request limits before parsing. Review [pypdf advisories](https://github.com/py-pdf/pypdf/security/advisories) for the selected release.

At initialisation check lockfiles with pip-audit and npm audit, inspect image advisories and verify actual licences. Record findings and resolve critical issues before accepting the environment. The inventory is preliminary and does not certify vulnerability status.

## Stage 5 results

Python and npm audits reported no known vulnerabilities in the locked dependencies. TypeScript 5.9.3 supports Svelte checking without the additional content mapper required by TypeScript 7. Metadata review found Psycopg and its binary package under LGPL-3.0-only, certifi and some frontend dependencies under MPL-2.0, plus MIT, ISC, Apache, BSD, PSF and CNRI-Python licences. Preserve bundled notices. No redistribution review performed.

Compared installed Debian source packages to the [Debian tracker](https://security-tracker.debian.org/tracker/) using open status or installed versions below a listed fix. Preliminary matches by urgency were 102 unassigned and 30 unimportant for the app, 178 unassigned and 127 unimportant for PostgreSQL, and 81 unassigned, 40 unimportant and one low for the Node frontend base. No high-rated matches appeared. These counts include source packages whose affected components may be absent. Unassigned issues remain unassessed. This comparison does not cover every bundled binary. Recheck before any release.

## Full FastAPI refactor — approved for Stage 5

Approved Stage 5 installation scope for the library service is [SQLAlchemy](https://pypi.org/project/SQLAlchemy/) 2.0.x (MIT) and required runtime dependencies including greenlet where required. Resolve and pin a compatible patch and transitive versions, review licences and audit before accepting the environment. No packages installed during review.

Use existing HTTPX and Pydantic as direct requirements wherever imported. Split the current dependency inventory by service. Keep database and parser packages in the library image and provider packages only where used. No new broker, logging framework or migration tool proposed.

### T13 verification

Resolved each service's requirements.in against the existing Python 3.12 pins. The library adds SQLAlchemy 2.0.59 (MIT) and greenlet 3.5.6 (MIT AND PSF-2.0) per installed package metadata. Test targets use backend/infrastructure/test.txt with existing pytest and HTTP client pins. The HTTPX2 test dependency resolves the gateway TestClient deprecation warning. All pip checks passed. pip-audit found no known vulnerabilities in the combined pinned Python inventory. This package check does not update the Debian image assessment above.
