#!/usr/bin/env bash
# Reference solution: create the network again with DNS, put both containers
# on it, and publish the port nginx really listens on.
set -euo pipefail
lab="ats-146-lab-010-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman network rm -f starfleet-146
as_student podman network create starfleet-146
as_student podman run -d --name cargo-146 --network starfleet-146 docker.io/valkey/valkey:9.2.1-alpine
as_student podman rm -f -t 0 bridge-146
as_student podman run -d --name bridge-146 --network starfleet-146 docker.io/library/busybox:1.37.0 sleep infinity
as_student podman rm -f -t 0 web-146
as_student podman run -d --name web-146 -p 127.0.0.1:8146:80 docker.io/library/nginx:1.30.8-alpine
