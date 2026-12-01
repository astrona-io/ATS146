---
learning_objectives:
- Publish a container port on the host and keep another container private
---
# Playground Guide: Ports And Common Setups

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. Podman is installed, and the images `docker.io/library/nginx:1.30.8-alpine`, `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in your store. Keep this shell open while you work through the pages of the module.

## Publish and read ports

```sh
podman run -d --name web -p 8146:80 docker.io/library/nginx:1.30.8-alpine
curl -s http://localhost:8146 | grep title
podman port web
podman port web 80
podman ps --format '{{.Names}} {{.Ports}}'
podman run -d --name local -p 127.0.0.1:8246:80 docker.io/library/nginx:1.30.8-alpine
podman run -d --name random -p 80 docker.io/library/nginx:1.30.8-alpine
podman port --all
podman run -d --name low -p 80:80 docker.io/library/nginx:1.30.8-alpine
podman rm -f web local random low
```

## Compare the setups

```sh
podman run --rm --network none docker.io/library/busybox:1.37.0 ip -o addr
podman run --rm --network host docker.io/library/busybox:1.37.0 ip -o -4 addr
ip -o -4 addr
```

## A published front and a private cache

```sh
podman network create starfleet
podman run -d --name beacon --network starfleet docker.io/valkey/valkey:9.2.1-alpine
podman run -d --name web --network starfleet -p 8146:80 docker.io/library/nginx:1.30.8-alpine
podman ps --format '{{.Names}} {{.Ports}}'
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8146
curl -sS http://127.0.0.1:6379
podman run --rm --network starfleet docker.io/valkey/valkey:9.2.1-alpine valkey-cli -h beacon ping
podman rm -f web beacon
podman network rm starfleet
```

## Common pitfalls

> [!WARNING]
> - `-p` takes the host port first; `podman port` prints the container port first.
> - Rootless containers cannot publish host ports below 1024.
> - A port in the `PORTS` column without an arrow is not published.
