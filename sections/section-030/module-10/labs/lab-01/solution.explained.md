---
title: Why it works
order: 20
summary: How --share sets the namespaces of a pod, and why the client sees the processes and the port of the cache.
---
# Share The Process List Inside A Pod — Why It Works

This page explains what each shared namespace gives the containers of the pod.

## The shared list

`podman pod create` creates the infra container, which holds the namespaces that the pod shares. `--share` sets that list. A value that starts with `+` adds to the default list `ipc`, `net` and `uts`; a value without `+` replaces it. `--share +pid` therefore gives `ipc`, `net`, `pid` and `uts`.

## What the client sees

Every container that joins the pod with `--pod` enters the shared namespaces of the infra container. Because the PID namespace is shared, `ps` in `probe-146` lists every process of the pod: `catatonit` of the infra container, `valkey-server` of `beacon-146` and its own `sleep`. Because the network namespace is shared, `127.0.0.1:6379` inside `probe-146` is the same port that Valkey listens on.

## How the checks work

The checks read `podman pod inspect` for the state and the shared namespaces, read `podman inspect` for the pod of each container, run `ps -o comm` inside `probe-146` and look for `valkey-server`, and send `PING` to `127.0.0.1:6379` from `probe-146`.
