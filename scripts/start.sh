#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=common.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
[[ $# == 0 ]] || fail 'Usage: ./scripts/start.sh'
require_docker
[[ -n "$POSTGRES_PASSWORD" && "$POSTGRES_PASSWORD" != change-this-password ]] || fail 'Set POSTGRES_PASSWORD in .env.'
lock_project
check_existing_ownership
START_MODE=1
if ! exists network "$NETWORK"; then
    docker network create --driver bridge --internal --label "$OWNER_LABEL" "$NETWORK" >/dev/null
    CREATED_NETWORK=1
fi
if ! exists volume "$VOLUME"; then
    docker volume create --label "$OWNER_LABEL" "$VOLUME" >/dev/null
fi
if ! exists container "$DB_CONTAINER"; then
    export POSTGRES_USER POSTGRES_DB POSTGRES_PASSWORD
    docker run -d --name "$DB_CONTAINER" --label "$OWNER_LABEL" --network "$NETWORK" \
        --mount "type=volume,source=$VOLUME,target=/var/lib/postgresql" \
        -e POSTGRES_USER -e POSTGRES_DB -e POSTGRES_PASSWORD \
        -e PGDATA=/var/lib/postgresql/data "$POSTGRES_IMAGE" >/dev/null
    CREATED_DB=1
else
    attached="$(docker container inspect --format "{{if index .NetworkSettings.Networks \"$NETWORK\"}}yes{{end}}" "$DB_CONTAINER")"
    [[ "$attached" == yes ]] || fail 'Existing DB is not attached to the configured network. Run stop.sh then start.sh.'
    if [[ "$(docker container inspect --format '{{.State.Running}}' "$DB_CONTAINER")" != true ]]; then
        docker start "$DB_CONTAINER" >/dev/null
    fi
fi
printf 'Waiting for PostgreSQL'
ready=0
for ((attempt=0; attempt<DB_READY_TIMEOUT; attempt++)); do
    # TCP check avoids reporting the temporary initialization socket as ready.
    if docker exec "$DB_CONTAINER" pg_isready -h 127.0.0.1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" >/dev/null 2>&1; then
        ready=1; break
    fi
    printf '.'; sleep 1
done
printf '\n'
[[ "$ready" == 1 ]] || fail 'Database readiness timed out. Check docker logs for the DB container.'
# Build and test before replacing an existing app container.
docker build --tag "$APP_IMAGE" "$ROOT_DIR"
if exists container "$APP_CONTAINER"; then
    attached="$(docker container inspect --format "{{if index .NetworkSettings.Networks \"$NETWORK\"}}yes{{end}}" "$APP_CONTAINER")"
    [[ "$attached" == yes ]] || fail 'Existing app is not attached to the project network.'
    old_image="$(docker container inspect --format '{{.Image}}' "$APP_CONTAINER")"
    new_image="$(docker image inspect --format '{{.Id}}' "$APP_IMAGE")"
    if [[ "$old_image" != "$new_image" ]]; then docker rm -f "$APP_CONTAINER" >/dev/null; fi
fi
export PGHOST="$DB_CONTAINER" PGPORT=5432 PGUSER="$POSTGRES_USER" PGDATABASE="$POSTGRES_DB" PGPASSWORD="$POSTGRES_PASSWORD"
if ! exists container "$APP_CONTAINER"; then
docker run -d --name "$APP_CONTAINER" --label "$OWNER_LABEL" --network "$NETWORK" \
    --read-only --tmpfs /tmp:rw,noexec,nosuid,size=16m --cap-drop ALL \
    --security-opt no-new-privileges \
    -e PGHOST -e PGPORT -e PGUSER -e PGDATABASE -e PGPASSWORD -e PGCONNECT_TIMEOUT=5 \
    --entrypoint /bin/sleep "$APP_IMAGE" infinity >/dev/null
CREATED_APP=1
elif [[ "$(docker container inspect --format '{{.State.Running}}' "$APP_CONTAINER")" != true ]]; then
    docker start "$APP_CONTAINER" >/dev/null
fi
docker exec "$APP_CONTAINER" sis migrate
docker exec "$APP_CONTAINER" sis --db-check
START_SUCCESS=1
printf 'Ready. Try: ./sis list\n'
