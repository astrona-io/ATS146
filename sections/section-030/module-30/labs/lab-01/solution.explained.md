---
title: Why it works
order: 20
summary: How the pod options shape the pod, and how Podman orders the infra, init and application containers when the pod starts.
---
# Prepare A Pod With An Init Container And Limits — Why It Works

This page explains each part of the pod and the order in which Podman starts it.

## The pod

`--infra-name` names the infra container that Podman creates with the pod. `--share net` replaces the default list `ipc`, `net` and `uts`, so only the network namespace is shared. `--memory 256m` and `--cpus 0.5` set limits on the control group of the pod, which holds all its containers; `podman pod inspect` shows them as 268435456 bytes and a quota of 50000 in a period of 100000 microseconds.

## The start order

`podman pod start` starts the infra container first, so the shared network namespace exists. Then it runs each init container and waits for it to exit. `init-146` writes `ready` into the volume `status-146` and exits with code 0. Only then does Podman start `cargo-146`, which finds the file in the same volume. Because `init-146` has the type `always`, Podman keeps it and runs it again on the next start of the pod.

## How the checks work

The checks read `podman pod inspect` for the state, the infra container, the shared namespaces and the limits, read `podman inspect` for the pod, the mounts, the exit code and the `--init-ctr` value in the create command of each container, read the file `status` in the volume directory of `student`, and run `cat /data/status` inside `cargo-146`.
