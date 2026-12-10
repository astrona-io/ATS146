#!/usr/bin/env bash
# Lab: Fedora 45 with the pinned Podman, a systemd user session for
# student, the nginx, Valkey and BusyBox images in the rootless store, and a
# broken setup: a network without DNS, a client on pasta and a web server
# whose published port points to the wrong container port.
set -euo pipefail
lab="ats-146-lab-010-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/helpers.sh"
install_podman
enable_linger
preload_image "$IMAGE_NGINX" "$IMAGE_VALKEY" "$IMAGE_BUSYBOX"
as_student podman network create --disable-dns starfleet-146
as_student podman run -d --name cargo-146 --network starfleet-146 docker.io/valkey/valkey:9.2.1-alpine
as_student podman run -d --name bridge-146 docker.io/library/busybox:1.37.0 sleep infinity
as_student podman run -d --name web-146 -p 127.0.0.1:8146:8080 docker.io/library/nginx:1.30.8-alpine
