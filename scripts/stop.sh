#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=common.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
[[ $# == 0 ]] || fail 'Usage: ./scripts/stop.sh'
require_docker
lock_project
check_existing_ownership
remove_runtime
printf 'Containers and network removed. Data volume retained: %s\n' "$VOLUME"
