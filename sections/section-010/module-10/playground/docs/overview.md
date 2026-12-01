---
learning_objectives:
- Create a network and let containers reach each other by name
---
# Playground Guide: Networks

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. Podman is installed, and the images `docker.io/library/postgres:18.7-alpine` and `docker.io/library/busybox:1.37.0` are in your store. Keep this shell open while you work through the pages of the module.

## Read the networks

```sh
podman network ls
podman network inspect podman
podman network inspect podman --format '{{.DNSEnabled}}'
podman network create starfleet
podman network inspect podman starfleet --format '{{.Name}} {{.DNSEnabled}}'
```

## Connect two containers by name

```sh
podman run -d --name cargo --network starfleet \
  -e POSTGRES_PASSWORD=orbit docker.io/library/postgres:18.7-alpine
podman run --rm --network starfleet docker.io/library/postgres:18.7-alpine pg_isready -h cargo
podman run --rm docker.io/library/postgres:18.7-alpine pg_isready -h cargo
podman run --rm --network starfleet docker.io/library/busybox:1.37.0 cat /etc/resolv.conf
```

## Detach and attach

```sh
podman run -d --name bridge --network starfleet docker.io/library/busybox:1.37.0 sleep infinity
podman exec bridge nc -z -v -w 3 cargo 5432
podman network disconnect starfleet bridge
podman exec bridge nc -z -w 3 cargo 5432
podman network connect starfleet bridge
podman exec bridge nc -z -v -w 3 cargo 5432
podman rm -f cargo bridge
podman network rm starfleet
```

## Common pitfalls

> [!WARNING]
> - Containers on the default network cannot reach each other by name.
> - `podman network rm` fails while a container still uses the network.
> - PostgreSQL needs a few seconds after start before it accepts connections.
