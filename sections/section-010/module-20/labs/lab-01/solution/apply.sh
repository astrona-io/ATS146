#!/usr/bin/env bash
# Reference solution: an internal network with a fixed subnet, the cache on
# a fixed address with an extra name, and a client that uses that name.
set -euo pipefail
lab="ats-146-lab-010-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman network create --subnet 10.146.0.0/24 --gateway 10.146.0.1 --internal deepspace-146
as_student podman run -d --name cargo-146 --network deepspace-146 --ip 10.146.0.10 --network-alias cache-146 docker.io/valkey/valkey:9.2.1-alpine
as_student podman run -d --name bridge-146 --network deepspace-146 docker.io/library/busybox:1.37.0 sleep infinity
