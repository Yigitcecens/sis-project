#!/usr/bin/env bash
set -euo pipefail
# Runs against a separate project namespace and destroys ONLY that test namespace.
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
export SIS_PROJECT="sis-test-$$"
export POSTGRES_USER=sis POSTGRES_DB=sis POSTGRES_PASSWORD=sis-integration-test-only
export APP_IMAGE="sis-project-app:test-$$"
cleanup_test() {
    local code=$?
    trap - EXIT
    "$ROOT_DIR/scripts/reset.sh" --yes || true
    docker image rm "$APP_IMAGE" >/dev/null 2>&1 || true
    exit "$code"
}
trap cleanup_test EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
"$ROOT_DIR/scripts/start.sh"
first_db="$(docker inspect --format '{{.Id}}' "$SIS_PROJECT-db")"
first_app="$(docker inspect --format '{{.Id}}' "$SIS_PROJECT-app")"
"$ROOT_DIR/scripts/start.sh"
[[ "$(docker inspect --format '{{.Id}}' "$SIS_PROJECT-db")" == "$first_db" ]]
[[ "$(docker inspect --format '{{.Id}}' "$SIS_PROJECT-app")" == "$first_app" ]]
SIS_DOCKER_TEST=1 python3 "$ROOT_DIR/tests/integration.py" "$ROOT_DIR/sis"
"$ROOT_DIR/sis" add --id 900001 --name Persistence --surname Test --dept CSE --email persistence@example.test
"$ROOT_DIR/scripts/stop.sh"
"$ROOT_DIR/scripts/stop.sh"
"$ROOT_DIR/scripts/start.sh"
"$ROOT_DIR/sis" list | grep -F 'persistence@example.test'
"$ROOT_DIR/scripts/status.sh"
"$ROOT_DIR/scripts/reset.sh" --yes
"$ROOT_DIR/scripts/reset.sh" --yes
"$ROOT_DIR/scripts/start.sh"
if "$ROOT_DIR/sis" list | grep -Fq 'persistence@example.test'; then
    printf 'Reset failed to erase old data.\n' >&2; exit 1
fi
printf 'Docker CRUD, repeated start/stop/reset, persistence, and reset verification passed.\n'
