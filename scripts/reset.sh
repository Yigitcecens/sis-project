#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=common.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
[[ $# == 1 && "$1" == --yes ]] || fail 'Deletes all project data. Usage: ./scripts/reset.sh --yes'
require_docker
lock_project
check_existing_ownership
remove_runtime
if exists volume "$VOLUME"; then docker volume rm "$VOLUME" >/dev/null; fi
printf 'Project containers, network, and data volume removed.\n'
