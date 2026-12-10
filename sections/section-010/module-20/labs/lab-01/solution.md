---
title: Terminal walkthrough
order: 10
summary: Create an internal network with a fixed subnet, place the cache on a fixed address with an extra name, and reach it by that name.
---
# Build An Internal Network With A Fixed Cache Address — Solution

You solve this lab with one network and two containers. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
podman network ls
podman ps -a
podman images
```

Only the network `podman` exists, no container exists, and the Valkey and BusyBox images are in your store. Every check fails at this point.

## Step 2: create the internal network (check `network`)

```sh
podman network create --subnet 10.146.0.0/24 --gateway 10.146.0.1 --internal deepspace-146
podman network inspect deepspace-146 --format '{{.Internal}} {{.DNSEnabled}} {{range .Subnets}}{{.Subnet}} {{.Gateway}}{{end}}'
```

```text
deepspace-146
true true 10.146.0.0/24 10.146.0.1
```

`--internal` removes the way out, and DNS stays on. The check `network` passes.

## Step 3: run the cache on its fixed address (check `cache`)

```sh
podman run -d --name cargo-146 --network deepspace-146 --ip 10.146.0.10 --network-alias cache-146 docker.io/valkey/valkey:9.2.1-alpine
podman inspect cargo-146 --format '{{range $n, $s := .NetworkSettings.Networks}}{{$n}} {{$s.IPAddress}} {{$s.Aliases}}{{"\n"}}{{end}}'
```

The first command prints the container ID. The second prints the network, the address `10.146.0.10` and the extra name `cache-146` in brackets. The check `cache` passes.

## Step 4: reach the cache by its extra name (check `by-alias`)

```sh
podman run -d --name bridge-146 --network deepspace-146 docker.io/library/busybox:1.37.0 sleep infinity
podman exec bridge-146 nc -z -v -w 3 cache-146 6379
```

```text
cache-146 (10.146.0.10:6379) open
```

`aardvark-dns` answered for the name `cache-146` with the fixed address. The check `by-alias` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
