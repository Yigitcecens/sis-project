#!/usr/bin/env bash
set -euo pipefail
trap 'printf "start.sh failed at line %s\n" "$LINENO" >&2' ERR

if [[ "${1:-}" == --help ]]; then
    printf 'Usage: ./scripts/start.sh\n'
    printf 'Initial scaffold. Docker orchestration will be added next.\n'
    exit 0
fi

# TODO: Create the network and volume, start PostgreSQL, wait for readiness,
# build the application image, and start the application container.
printf 'Docker startup is not implemented yet. See docs/PLAN.md.\n' >&2
exit 1
