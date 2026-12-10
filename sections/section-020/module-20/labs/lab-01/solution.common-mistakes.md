---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Follow Published Ports To Their Forwarders — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Publishing on every address

Symptom: `pasta` fails with "must publish port 80 on 127.0.0.1:8146".

`-p 8146:80` listens on every host address. Remove `relay-146` and run it again with `-p 127.0.0.1:8146:80`.

## Forgetting /udp

Symptom: `udp` fails with "must publish UDP port 5146 only".

`-p 5146:5146` publishes TCP. Remove `probe-146` and run it again with `-p 5146:5146/udp`.

## Running ss without sudo

Symptom: `ss -tlnp` shows the ports but no program names, and the file holds the wrong names.

Without root, `ss` cannot read the programs of every user. Run `sudo ss -tlnp`.

## A different name for pasta

Symptom: `file` fails and names the expected lines.

Write the program name exactly as `ss` shows it on this machine, including any suffix such as `.avx2`. The check message shows the lines it expects.

## Running a container with sudo

Symptom: a check fails with "Missing container", and `ss` shows no `pasta` or `rootlessport` for the port.

`sudo podman` runs a rootful container that needs no forwarder. Remove it with `sudo podman rm -f` and run it again as `student`.
