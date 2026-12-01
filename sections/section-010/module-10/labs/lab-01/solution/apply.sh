#!/usr/bin/env bash
# Reference solution: a network with DNS, the database and the application
# on it, the application set up to reach the database by name.
set -euo pipefail
lab="ats-146-lab-010-01-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman network create starfleet-146
as_student podman run -d --name cargo-146 --network starfleet-146 -e POSTGRES_PASSWORD=orbit-146 docker.io/library/postgres:18.7-alpine
as_student podman run -d --name bridge-146 --network starfleet-146 -e DB_HOST=cargo-146 docker.io/library/busybox:1.37.0 sleep infinity
