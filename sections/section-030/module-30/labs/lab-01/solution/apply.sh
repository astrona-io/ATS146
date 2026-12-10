#!/usr/bin/env bash
# Reference solution: a pod with a named infra container, only the network
# shared and limits, an init container that writes a status file, and an app
# container that reads it.
set -euo pipefail
lab="ats-146-lab-030-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman pod create --name station-146 --infra-name station-infra-146 --share net --memory 256m --cpus 0.5
as_student podman create --pod station-146 --init-ctr always --name init-146 -v status-146:/data docker.io/library/busybox:1.37.0 sh -c 'echo ready > /data/status'
as_student podman create --pod station-146 --name cargo-146 -v status-146:/data docker.io/library/busybox:1.37.0 sh -c 'cat /data/status; sleep infinity'
as_student podman pod start station-146
