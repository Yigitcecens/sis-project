#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
# All destructive checks use a dedicated namespace, never the user's project.
export SIS_PROJECT="sis-check-$$"
export POSTGRES_USER=sis POSTGRES_DB=sis POSTGRES_PASSWORD=ci-check-only
export APP_IMAGE="sis-project-app:check-$$" DB_READY_TIMEOUT=120
db="$SIS_PROJECT-db"
app="$SIS_PROJECT-app"
cleanup_test() {
    local code=$?
    trap - EXIT
    "$ROOT_DIR/scripts/stop.sh" || true
    docker volume rm "$SIS_PROJECT-data" >/dev/null 2>&1 || true
    docker image rm "$APP_IMAGE" >/dev/null 2>&1 || true
    exit "$code"
}
trap cleanup_test EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
sql() { docker exec "$db" psql -U "$POSTGRES_USER" -d "$POSTGRES_DB" -v ON_ERROR_STOP=1 -Atc "$1"; }
"$ROOT_DIR/scripts/start.sh"
first_db="$(docker inspect --format '{{.Id}}' "$db")"
first_app="$(docker inspect --format '{{.Id}}' "$app")"
"$ROOT_DIR/scripts/start.sh"
[[ "$(docker inspect --format '{{.Id}}' "$db")" == "$first_db" ]]
[[ "$(docker inspect --format '{{.Id}}' "$app")" == "$first_app" ]]
[[ "$(docker network inspect --format '{{.Internal}}' "$SIS_PROJECT-net")" == true ]]
[[ "$(docker inspect --format '{{len .HostConfig.PortBindings}}' "$db")" == 0 ]]
docker exec "$app" sis --db-check
if docker exec -e PGPASSWORD=incorrect "$app" sis --db-check; then
    printf 'Invalid credentials were accepted.\n' >&2; exit 1
fi
docker stop "$app" >/dev/null
"$ROOT_DIR/scripts/start.sh"
docker stop "$db" >/dev/null
"$ROOT_DIR/scripts/start.sh"
sql "CREATE TABLE week2_probe (value text); INSERT INTO week2_probe VALUES ('persistent');"
"$ROOT_DIR/scripts/status.sh"
"$ROOT_DIR/scripts/stop.sh"
"$ROOT_DIR/scripts/stop.sh"
if docker container inspect "$db" >/dev/null 2>&1; then exit 1; fi
if docker network inspect "$SIS_PROJECT-net" >/dev/null 2>&1; then exit 1; fi
docker volume inspect "$SIS_PROJECT-data" >/dev/null
"$ROOT_DIR/scripts/start.sh"
[[ "$(sql 'SELECT value FROM week2_probe')" == persistent ]]
sql 'DROP TABLE week2_probe'
printf 'PASS: repeated start/stop, container reuse, stopped-container recovery, private network, DB connection, rejected password and persistent volume.\n'
