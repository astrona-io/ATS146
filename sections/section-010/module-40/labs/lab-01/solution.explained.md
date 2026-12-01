---
title: Why it works
order: 20
summary: Why the port goes on the pod, how the containers join it, and why localhost reaches the cache.
---
# Run An Application And Its Cache In One Pod — Why It Works

This page explains which Podman component does the work in each step.

## The pod and its port

`podman pod create` creates the pod and its infra container. The infra container runs only `catatonit` and holds the network namespace that every container of the pod will share. `-p 8146:80` is stored on the pod, so Podman forwards host port 8146 to port 80 of that shared namespace. The pod stays `Created` until a container in it starts.

## Joining the pod

`--pod starfleet-146` makes `podman run` create the container inside the namespaces of the infra container instead of new ones. Starting the first container starts the pod. A container in a pod cannot have its own `-p` or `--network`, because the network belongs to the pod. nginx listens on port 80 of the shared namespace, which is exactly where the published port of the pod points.

## Localhost

Both containers live in one network namespace: one loopback interface, one set of ports. Valkey listens on port 6379 there, so `127.0.0.1:6379` from `bridge-146` reaches it with no network and no DNS name. The host has no route to port 6379, because the pod publishes port 80 only.
