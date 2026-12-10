---
title: Terminal walkthrough
order: 10
summary: Create the pod with its published port, then run nginx and Valkey in it and check that they talk over localhost.
---
# Run An Application And Its Cache In One Pod — Solution

You solve this lab with one `podman pod create` and two `podman run --pod`. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
podman pod ps
podman ps -a
podman images
```

No pod and no container exists, and the nginx and Valkey images are in your store. Every check fails at this point.

## Step 2: create the pod with its port (check `pod`)

Ports belong to the pod, so publish port 80 when you create it:

```sh
podman pod create --name starfleet-146 -p 8146:80
podman pod ps
```

The pod is `Created` and holds only its infra container. The check `pod` still fails: the pod does not run yet and nothing answers on port 8146.

## Step 3: run the web server and the cache in the pod (check `pod` and `members`)

```sh
podman run -d --pod starfleet-146 --name bridge-146 docker.io/library/nginx:1.30.8-alpine
podman run -d --pod starfleet-146 --name beacon-146 docker.io/valkey/valkey:9.2.1-alpine
podman pod ps
curl -s http://localhost:8146 | grep title
```

```text
<title>Welcome to nginx!</title>
```

The pod is `Running` with 3 containers. The checks `pod` and `members` pass.

## Step 4: talk over localhost (check `localhost`)

```sh
podman exec bridge-146 sh -c 'printf "PING\r\n" | nc -w 2 127.0.0.1 6379'
```

```text
+PONG
```

The check `localhost` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
