#!/usr/bin/env bash
# Reference solution: a pod that adds the PID namespace to the shared list,
# with a cache and a client in it.
set -euo pipefail
lab="ats-146-lab-030-01-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman pod create --name outpost-146 --share +pid
as_student podman run -d --pod outpost-146 --name beacon-146 docker.io/valkey/valkey:9.2.1-alpine
as_student podman run -d --pod outpost-146 --name probe-146 docker.io/library/busybox:1.37.0 sleep infinity
wait_as_student 30 podman exec probe-146 sh -c 'printf "PING\r\n" | nc -w 2 127.0.0.1 6379 | grep -q PONG'
