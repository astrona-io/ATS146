---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Connect An Application To Its Database By Name — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Containers on the default network

Symptom: `database` or `by-name` fails with "must be on the network starfleet-146".

Without `--network`, a container does not join `starfleet-146`. Remove it with `podman rm -f` and run it again with `--network starfleet-146`.

## The container exits at once

Symptom: `database` fails with "must be running".

PostgreSQL stops when `POSTGRES_PASSWORD` is missing; `podman logs cargo-146` shows the reason. A BusyBox container without a long-running command, such as `sleep infinity`, ends right away. Run the container again with the missing part.

## Checking too early

Symptom: `database` fails with "does not accept connections" right after `podman run`.

PostgreSQL needs a few seconds to set up its data folder. Wait and run the check again.

## The address instead of the name

Symptom: `by-name` fails with "must have DB_HOST=cargo-146".

The variable must hold the container name, not its IP address. Run `bridge-146` again with `-e DB_HOST=cargo-146`.

## A published port

Symptom: `database` fails with "must not publish a port on the host".

The application reaches the database over the network, so `-p` is not needed. Run `cargo-146` again without `-p`.

## Using sudo

Symptom: every check fails with "Missing ...".

`sudo podman` creates the objects in root's store. Remove them with `sudo podman rm -f` and `sudo podman network rm`, then run the commands again as `student`.
