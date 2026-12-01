#!/usr/bin/env bash
set -euo pipefail
trap 'printf "stop.sh failed at line %s\n" "$LINENO" >&2' ERR

if [[ "${1:-}" == --help ]]; then
    printf 'Usage: ./scripts/stop.sh\n'
    printf 'Initial scaffold. Container cleanup will be added next.\n'
    exit 0
fi

# TODO: Stop/remove project containers and the network; retain the data volume.
printf 'No container cleanup is implemented in this initial version.\n'
