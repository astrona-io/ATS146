#!/usr/bin/env bash
# Reference solution: one published port per network mode, a UDP port, and
# the program behind each TCP port as ss shows it.
set -euo pipefail
lab="ats-146-lab-020-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM of %s\n' "$lab" >&2
  exit 1
fi
source "$(dirname "$0")/../bootstrap/helpers.sh"
as_student podman network create starfleet-146
as_student podman run -d --name relay-146 -p 127.0.0.1:8146:80 docker.io/library/nginx:1.30.8-alpine
as_student podman run -d --name beacon-146 --network starfleet-146 -p 8246:80 docker.io/library/nginx:1.30.8-alpine
as_student podman run -d --name probe-146 -p 5146:5146/udp docker.io/library/busybox:1.37.0 sleep infinity
wait_as_student 30 curl -fsS -o /dev/null http://127.0.0.1:8146/
wait_as_student 30 curl -fsS -o /dev/null http://127.0.0.1:8246/
holder() { sudo -n ss -Htlnp "sport = :$1" | grep -o 'users:(("[^"]*"' | head -n 1 | cut -d '"' -f 2; }
for _ in $(seq 30); do
  first="$(holder 8146 || true)"
  second="$(holder 8246 || true)"
  [[ -n "$first" && -n "$second" ]] && break
  sleep 2
done
printf '8146 %s\n8246 %s\n' "$first" "$second" | write_student_file forwarders-146.txt
