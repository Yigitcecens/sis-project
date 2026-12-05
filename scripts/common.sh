#!/usr/bin/env bash
# Shared by entry scripts; Bash 3.2+ compatible (macOS and Linux).
# Config variables are consumed by sourcing scripts.
# shellcheck disable=SC2034
set -euo pipefail
ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
LOCK_HELD=0
CREATED_DB=0
CREATED_APP=0
CREATED_NETWORK=0
START_SUCCESS=0
START_MODE=0
fail() { printf 'Error: %s\n' "$*" >&2; exit 1; }
cleanup() {
    local code=$?
    trap - EXIT
    if [[ "$START_MODE" == 1 && "$START_SUCCESS" == 0 ]]; then
        if [[ "$CREATED_APP" == 1 ]]; then docker rm -f "$APP_CONTAINER" >/dev/null 2>&1 || true; fi
        if [[ "$CREATED_DB" == 1 ]]; then docker rm -f "$DB_CONTAINER" >/dev/null 2>&1 || true; fi
        if [[ "$CREATED_NETWORK" == 1 ]]; then docker network rm "$NETWORK" >/dev/null 2>&1 || true; fi
        printf 'Startup failed. The data volume is retained; inspect status and retry.\n' >&2
    fi
    if [[ "$LOCK_HELD" == 1 ]]; then rmdir "$ROOT_DIR/.sis-lock" 2>/dev/null || true; fi
    exit "$code"
}
trap cleanup EXIT
trap 'printf "Error in %s at line %s\n" "${BASH_SOURCE[0]}" "$LINENO" >&2' ERR
trap 'exit 130' INT
trap 'exit 143' TERM
load_config() {
    local key value
    if [[ -f "$ROOT_DIR/.env" ]]; then
        while IFS= read -r line || [[ -n "$line" ]]; do
            line="${line%$'\r'}"
            [[ -z "$line" || "$line" == \#* ]] && continue
            [[ "$line" == *=* ]] || fail 'Invalid .env line: expected KEY=value.'
            key="${line%%=*}"; value="${line#*=}"
            case "$key" in
                POSTGRES_USER|POSTGRES_DB|POSTGRES_PASSWORD|POSTGRES_IMAGE|SIS_PROJECT|APP_IMAGE|DB_READY_TIMEOUT|DOCKERHUB_USERNAME)
                    # Preserve explicit environment overrides, including CI variables.
                    if [[ -z "${!key+x}" ]]; then export "$key=$value"; fi ;;
                *) fail "Unsupported .env key: $key" ;;
            esac
        done < "$ROOT_DIR/.env"
    fi
    : "${SIS_PROJECT:=sis-project}"
    : "${POSTGRES_USER:=sis}"
    : "${POSTGRES_DB:=sis}"
    : "${POSTGRES_PASSWORD:=}"
    : "${POSTGRES_IMAGE:=postgres:latest}"
    : "${APP_IMAGE:=sis-project-app:local}"
    : "${DB_READY_TIMEOUT:=60}"
    : "${DOCKERHUB_USERNAME:=yigitcecens}"
    [[ "$SIS_PROJECT" =~ ^[a-z][a-z0-9-]*$ ]] || fail 'SIS_PROJECT must match [a-z][a-z0-9-]*.'
    [[ "$POSTGRES_USER" =~ ^[a-zA-Z_][a-zA-Z0-9_]*$ ]] || fail 'Invalid POSTGRES_USER.'
    [[ "$POSTGRES_DB" =~ ^[a-zA-Z_][a-zA-Z0-9_]*$ ]] || fail 'Invalid POSTGRES_DB.'
    [[ "$DB_READY_TIMEOUT" =~ ^[1-9][0-9]*$ ]] || fail 'DB_READY_TIMEOUT must be a positive integer.'
    DB_CONTAINER="$SIS_PROJECT-db"
    APP_CONTAINER="$SIS_PROJECT-app"
    NETWORK="$SIS_PROJECT-net"
    VOLUME="$SIS_PROJECT-data"
    OWNER_LABEL="io.sis.project=$SIS_PROJECT"
}
require_docker() {
    command -v docker >/dev/null || fail 'Install Docker first (see INSTALL.md).'
    docker info >/dev/null 2>&1 || fail 'Docker daemon is unavailable.'
}
lock_project() {
    mkdir "$ROOT_DIR/.sis-lock" 2>/dev/null || fail 'Another operation is running (.sis-lock exists). See INSTALL.md.'
    LOCK_HELD=1
}
exists() { docker "$1" inspect "$2" >/dev/null 2>&1; }
assert_owned() {
    local owner
    if [[ "$1" == container ]]; then
        owner="$(docker container inspect --format '{{index .Config.Labels "io.sis.project"}}' "$2")"
    else
        owner="$(docker "$1" inspect --format '{{index .Labels "io.sis.project"}}' "$2")"
    fi
    [[ "$owner" == "$SIS_PROJECT" ]] || fail "Refusing to alter unowned $1: $2"
}
check_existing_ownership() {
    local name
    for name in "$APP_CONTAINER" "$DB_CONTAINER"; do
        if exists container "$name"; then assert_owned container "$name"; fi
    done
    if exists network "$NETWORK"; then assert_owned network "$NETWORK"; fi
    if exists volume "$VOLUME"; then assert_owned volume "$VOLUME"; fi
}
remove_runtime() {
    local name
    for name in "$APP_CONTAINER" "$DB_CONTAINER"; do
        if exists container "$name"; then docker rm -f "$name" >/dev/null; fi
    done
    if exists network "$NETWORK"; then docker network rm "$NETWORK" >/dev/null; fi
}
load_config
