#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=common.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
[[ $# == 0 ]] || fail 'Usage: ./scripts/status.sh'
require_docker
for name in "$DB_CONTAINER" "$APP_CONTAINER"; do
    if exists container "$name"; then
        docker container inspect --format '{{.Name}}: {{.State.Status}}' "$name"
    else printf '%s: absent\n' "$name"; fi
done
for kind in network volume; do
    if [[ "$kind" == network ]]; then name="$NETWORK"; else name="$VOLUME"; fi
    if exists "$kind" "$name"; then printf '%s %s: present\n' "$kind" "$name"
    else printf '%s %s: absent\n' "$kind" "$name"; fi
done
if exists container "$DB_CONTAINER"; then
    if docker exec "$DB_CONTAINER" pg_isready -h 127.0.0.1 -U "$POSTGRES_USER" -d "$POSTGRES_DB" >/dev/null 2>&1; then
        printf 'Database readiness: accepting connections\n'
    else printf 'Database readiness: unavailable\n'; fi
fi
