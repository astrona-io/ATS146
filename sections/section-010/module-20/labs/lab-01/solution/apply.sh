#!/usr/bin/env bash
# Reference solution: publish the web front on host port 8146, keep the
# cache private on the same network, and save the port mapping.
set -euo pipefail
lab="ats-146-lab-010-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman run -d --name bridge-146 --network starfleet-146 -p 8146:80 docker.io/library/nginx:1.30.8-alpine
as_student podman run -d --name beacon-146 --network starfleet-146 docker.io/valkey/valkey:9.2.1-alpine
as_student podman port bridge-146 | write_student_file ports-146.txt
