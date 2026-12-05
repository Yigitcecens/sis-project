#!/usr/bin/env bash
set -euo pipefail
# shellcheck source=common.sh
source "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/common.sh"
[[ $# -le 1 ]] || fail 'Usage: ./scripts/push.sh [v0.2]'
require_docker
[[ "$DOCKERHUB_USERNAME" =~ ^[a-z0-9][a-z0-9_-]+$ ]] || fail 'Set DOCKERHUB_USERNAME.'
tag="${1:-v0.2}"
[[ "$tag" =~ ^v[0-9]+\.[0-9]+(\.[0-9]+)?$ ]] || fail 'Use a version such as v0.2.'
remote="$DOCKERHUB_USERNAME/sis-project-app"
docker image inspect "$APP_IMAGE" >/dev/null 2>&1 || fail 'Build the app first.'
docker tag "$APP_IMAGE" "$remote:$tag"
docker tag "$APP_IMAGE" "$remote:latest"
docker push "$remote:$tag"
docker push "$remote:latest"
printf 'Image page: https://hub.docker.com/r/%s\n' "$remote"
