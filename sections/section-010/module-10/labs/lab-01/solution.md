---
title: Terminal walkthrough
order: 10
summary: Create a network with DNS, run the database and the application on it, and reach the database by its container name.
---
# Connect An Application To Its Database By Name — Solution

You solve this lab with one network and two containers. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
podman network ls
podman ps -a
podman images
```

Only the network `podman` exists, no container exists, and the PostgreSQL and BusyBox images are in your store. Every check fails at this point.

## Step 2: create the network (check `network`)

```sh
podman network create starfleet-146
podman network inspect starfleet-146 --format '{{.DNSEnabled}}'
```

```text
starfleet-146
true
```

A network you create has DNS turned on. The check `network` passes.

## Step 3: run the database (check `database`)

```sh
podman run -d --name cargo-146 --network starfleet-146 -e POSTGRES_PASSWORD=orbit-146 docker.io/library/postgres:18.7-alpine
```

Podman prints the container ID. Give PostgreSQL a few seconds to start, then ask it:

```sh
podman exec cargo-146 pg_isready -h localhost
```

```text
localhost:5432 - accepting connections
```

The check `database` passes.

## Step 4: run the application (check `by-name`)

```sh
podman run -d --name bridge-146 --network starfleet-146 -e DB_HOST=cargo-146 docker.io/library/busybox:1.37.0 sleep infinity
podman exec bridge-146 nc -z -v -w 3 cargo-146 5432
```

```text
cargo-146 (10.89.7.2:5432) open
```

The address in brackets differs on your machine. `nc` found it through the name `cargo-146`. The check `by-name` passes.

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
