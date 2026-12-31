#!/bin/sh
# Run from the repository root with the isolated test stack healthy.
set -eu
smoke_compose() {
  docker compose -p rag-basic-tests -f compose.yaml -f compose.test.yaml "$@"
}
for service in library answer app; do
  smoke_compose exec -T "$service" python -m pytest -q -p no:cacheprovider
done
smoke_compose exec -T frontend node -e '
  fetch("http://127.0.0.1:8000/api/health").then(async response => {
    const body = await response.json()
    if (!response.ok || body.ready !== true || body.configured !== false) process.exit(1)
    console.log("Frontend proxy readiness passed")
  })'
for service in app library answer; do
  smoke_compose exec -T "$service" python - "$service" <<'PY'
import os
import sys
from pathlib import Path

service = sys.argv[1]
assert os.getuid() != 0 and os.statvfs("/").f_flag & os.ST_RDONLY
assert not os.getenv("OPENAI_API_KEY")
assert bool(os.getenv("PGPASSWORD")) == (service == "library")
assert Path("/srv/tokenizer").exists() == (service == "library")
assert not list(Path("/srv").rglob(".env*"))
print(service, "runtime isolation passed")
PY
done
