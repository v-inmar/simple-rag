#!/bin/sh
# Only run synthetic fixtures on the isolated stack.
set -eu
test_compose() {
  docker compose -p rag-basic-tests -f compose.yaml -f compose.test.yaml "$@"
}
test_compose up --build --wait -d
sh backend/infrastructure/smoke.sh
(cd frontend && RAG_TEST_ORIGIN=http://127.0.0.1:18000 npm test)
