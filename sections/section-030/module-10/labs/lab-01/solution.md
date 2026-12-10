---
title: Terminal walkthrough
order: 10
summary: Create a pod that adds the PID namespace to the shared list, run a cache and a client in it, and check what the client sees.
---
# Share The Process List Inside A Pod — Solution

You solve this lab with one pod and two containers. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
podman pod ls
podman ps -a
```

No pod and no container exists. Every check fails at this point.

## Step 2: create the pod (check `pod`)

`+pid` adds the PID namespace to the default list `ipc`, `net` and `uts`:

```sh
podman pod create --name outpost-146 --share +pid
podman pod inspect outpost-146 --format '{{.SharedNamespaces}}'
```

```text
[ipc net pid uts]
```

The first command prints the pod ID before this line. The pod starts as soon as its first container runs; the check `pod` passes after the next step.

## Step 3: run both containers in the pod (check `members`)

```sh
podman run -d --pod outpost-146 --name beacon-146 docker.io/valkey/valkey:9.2.1-alpine
podman run -d --pod outpost-146 --name probe-146 docker.io/library/busybox:1.37.0 sleep infinity
podman ps --pod --format '{{.Names}} {{.PodName}}'
```

The list shows the infra container, `beacon-146` and `probe-146`, each with the pod name `outpost-146`. The checks `pod` and `members` pass.

## Step 4: check what the client shares (check `shared`)

```sh
podman exec probe-146 ps
podman exec probe-146 sh -c 'printf "PING\r\n" | nc -w 2 127.0.0.1 6379'
```

`ps` lists `catatonit`, `valkey-server` and `sleep`, and Valkey answers `+PONG`. The check `shared` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
