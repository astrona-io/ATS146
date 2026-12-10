---
title: Terminal walkthrough
order: 10
summary: Find the three faults with the connectivity checks and repair each one by creating the network or the container again.
---
# Repair A Broken Container Setup — Solution

You solve this lab by checking each connection in order and repairing what you find. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you fix its fault.

## Step 1: run the checks

```sh
podman exec bridge-146 nc -z -w 3 cargo-146 6379
podman network inspect starfleet-146 --format '{{.DNSEnabled}}'
podman inspect bridge-146 cargo-146 --format '{{.Name}} {{range $n, $s := .NetworkSettings.Networks}}{{$n}} {{end}}{{.HostConfig.NetworkMode}}'
podman port web-146
podman exec web-146 netstat -tln
```

`nc` prints `nc: bad address 'cargo-146'`. The network has DNS turned off (`false`), `bridge-146` runs on `pasta` instead of `starfleet-146`, and `web-146` publishes container port 8080 while nginx listens on port 80. Every check fails at this point.

## Step 2: create the network again with DNS (check `dns`)

DNS cannot be turned on for an existing network. Remove the network together with `cargo-146`, create it again and run the cache on it:

```sh
podman network rm -f starfleet-146
podman network create starfleet-146
podman run -d --name cargo-146 --network starfleet-146 docker.io/valkey/valkey:9.2.1-alpine
podman network inspect starfleet-146 --format '{{.DNSEnabled}}'
```

The last command prints `true`. The check `dns` passes.

## Step 3: move the client onto the network (check `by-name`)

`podman network connect` refuses a container on `pasta`, so create `bridge-146` again:

```sh
podman rm -f bridge-146
podman run -d --name bridge-146 --network starfleet-146 docker.io/library/busybox:1.37.0 sleep infinity
podman exec bridge-146 nc -z -v -w 3 cargo-146 6379
```

The last command prints `cargo-146` with its address and port 6379, followed by `open`. The check `by-name` passes.

## Step 4: publish the right container port (check `published`)

```sh
podman rm -f web-146
podman run -d --name web-146 -p 127.0.0.1:8146:80 docker.io/library/nginx:1.30.8-alpine
podman port web-146
curl -s -o /dev/null -w '%{http_code}\n' --max-time 5 http://127.0.0.1:8146
```

```text
80/tcp -> 127.0.0.1:8146
200
```

The check `published` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
