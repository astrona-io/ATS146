---
title: Terminal walkthrough
order: 10
summary: Publish nginx on host port 8146, run Valkey on the same network without -p, and save the port mapping.
---
# Publish The Web Front And Keep The Cache Private — Solution

You solve this lab with two `podman run` commands and one `podman port`. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
podman network ls
podman ps -a
podman images
```

The network `starfleet-146` exists, no container exists, and the nginx and Valkey images are in your store. Every check fails at this point.

## Step 2: publish the web front (check `published`)

```sh
podman run -d --name bridge-146 --network starfleet-146 -p 8146:80 docker.io/library/nginx:1.30.8-alpine
curl -s http://localhost:8146 | grep title
```

```text
<title>Welcome to nginx!</title>
```

The check `published` passes.

## Step 3: run the private cache (check `private`)

Run Valkey on the same network, without `-p`:

```sh
podman run -d --name beacon-146 --network starfleet-146 docker.io/valkey/valkey:9.2.1-alpine
podman ps --format '{{.Names}} {{.Ports}}'
```

```text
beacon-146 6379/tcp
bridge-146 0.0.0.0:8146->80/tcp
```

`6379/tcp` without an arrow means the port is not published. The check `private` passes.

## Step 4: save the port mapping (check `port-file`)

```sh
podman port bridge-146 > ~/ports-146.txt
cat ~/ports-146.txt
```

```text
80/tcp -> 0.0.0.0:8146
```

The check `port-file` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
