#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=common.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
[[ $# -le 1 ]] || fail 'Usage: ./scripts/test.sh [--integration]'
if [[ $# == 1 && "$1" != --integration ]]; then fail 'Unknown test argument.'; fi
cmake -S "$ROOT_DIR" -B "$ROOT_DIR/build" -DCMAKE_BUILD_TYPE=Release
cmake --build "$ROOT_DIR/build" --parallel 2
ctest --test-dir "$ROOT_DIR/build" --output-on-failure
if [[ "${1:-}" == --integration ]]; then
    python3 "$ROOT_DIR/tests/integration.py" "$ROOT_DIR/build/sis"
fi
