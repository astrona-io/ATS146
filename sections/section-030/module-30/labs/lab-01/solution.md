---
title: Terminal walkthrough
order: 10
summary: Create a shaped pod, add an init container and an application container while the pod is stopped, then start the pod.
---
# Prepare A Pod With An Init Container And Limits — Solution

You solve this lab with one pod, two containers and one volume. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
podman pod ls
podman ps -a
podman volume ls
```

Nothing of the lab exists. Every check fails at this point.

## Step 2: create the shaped pod

```sh
podman pod create --name station-146 --infra-name station-infra-146 \
  --share net --memory 256m --cpus 0.5
podman pod inspect station-146 --format '{{.SharedNamespaces}} {{.MemoryLimit}} {{.CPUQuota}} {{.CPUPeriod}}'
```

```text
[net] 268435456 50000 100000
```

The first command prints the pod ID before this line. The pod is not running yet, so the check `pod` still fails.

## Step 3: add the init container and the application (checks `init` and `app`)

Init containers can only be added to a pod that is not running, so create both containers before you start the pod:

```sh
podman create --pod station-146 --init-ctr always --name init-146 -v status-146:/data \
  docker.io/library/busybox:1.37.0 sh -c 'echo ready > /data/status'
podman create --pod station-146 --name cargo-146 -v status-146:/data \
  docker.io/library/busybox:1.37.0 sh -c 'cat /data/status; sleep infinity'
```

Each command prints a container ID.

## Step 4: start the pod (checks `pod`, `init` and `app`)

```sh
podman pod start station-146
podman ps -a --pod --format '{{.Names}} {{.Status}}'
podman exec cargo-146 cat /data/status
```

The list shows `station-infra-146` and `cargo-146` as `Up` and `init-146` as `Exited (0)`, and the last command prints `ready`. Every check passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
