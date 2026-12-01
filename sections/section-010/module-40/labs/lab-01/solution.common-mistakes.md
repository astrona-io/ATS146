---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Run An Application And Its Cache In One Pod — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## The port on the container

Symptom: `podman run` stops with "published or exposed ports must be defined when the pod is created".

`-p` belongs to `podman pod create`. Remove the pod with `podman pod rm -f starfleet-146` and create it again with `-p 8146:80`.

## A pod without the port

Symptom: `pod` fails with "must publish port 80 on host port 8146".

A pod's ports cannot be changed after it is created. Remove the pod with `podman pod rm -f starfleet-146`, create it again with `-p 8146:80` and run both containers in it again.

## The cache published too

Symptom: `pod` fails with "must publish port 80 only".

`-p 6379:6379` on `podman pod create` publishes the cache on the host. Create the pod again with `-p 8146:80` only.

## Containers outside the pod

Symptom: `members` fails with "must be in the pod starfleet-146".

A container started without `--pod` gets its own network namespace and cannot reach Valkey on `127.0.0.1`. Remove it with `podman rm -f` and run it again with `--pod starfleet-146`.

## A pod that is not running

Symptom: `pod` fails with "must be running".

The pod is `Created` until a container in it starts, and `Degraded` or `Exited` after `podman stop` or `podman pod stop`. Run `podman pod start starfleet-146`.
