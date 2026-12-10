#!/usr/bin/env bash
# Reference solution: a pod that publishes port 80 on host port 8146, with
# nginx and Valkey in it.
set -euo pipefail
lab="ats-146-lab-030-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman pod create --name starfleet-146 -p 8146:80
as_student podman run -d --pod starfleet-146 --name bridge-146 docker.io/library/nginx:1.30.8-alpine
as_student podman run -d --pod starfleet-146 --name beacon-146 docker.io/valkey/valkey:9.2.1-alpine
