#!/usr/bin/env bash
# Lab: Fedora 45 with the pinned Podman, a systemd user session for
# student, the nginx and Valkey images in the rootless store and the
# network starfleet-146.
set -euo pipefail
lab="ats-146-lab-010-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/helpers.sh"
install_podman
enable_linger
preload_image "$IMAGE_NGINX" "$IMAGE_VALKEY"
as_student podman network exists starfleet-146 || as_student podman network create starfleet-146 >/dev/null
