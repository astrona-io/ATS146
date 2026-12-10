---
learning_objectives:
- Find and fix connectivity faults between containers and on a published port
---
# Playground Guide: Troubleshoot Container Connectivity

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. Podman is installed, and the images `docker.io/library/nginx:1.30.8-alpine`, `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in your store. Keep this shell open while you work through the pages of the module.

## Build the broken setup

```sh
podman network create --disable-dns starfleet
podman run -d --name cargo --network starfleet docker.io/valkey/valkey:9.2.1-alpine
podman run -d --name bridge docker.io/library/busybox:1.37.0 sleep infinity
podman run -d --name web -p 127.0.0.1:8146:8080 docker.io/library/nginx:1.30.8-alpine
```

## Run the checks

```sh
podman run --rm --network starfleet docker.io/library/busybox:1.37.0 nc -z -w 3 cargo 6379
podman network inspect starfleet --format '{{.DNSEnabled}}'
podman inspect bridge cargo --format '{{.Name}} {{range $n, $s := .NetworkSettings.Networks}}{{$n}} {{end}}{{.HostConfig.NetworkMode}}'
curl --max-time 5 http://127.0.0.1:8146
podman exec web netstat -tln
podman port web
```

## Fix the faults

```sh
podman network rm -f starfleet
podman network create starfleet
podman run -d --name cargo --network starfleet docker.io/valkey/valkey:9.2.1-alpine
podman network connect starfleet bridge
podman rm -f bridge
podman run -d --name bridge --network starfleet docker.io/library/busybox:1.37.0 sleep infinity
podman exec bridge nc -z -v -w 3 cargo 6379
podman rm -f web
podman run -d --name web -p 127.0.0.1:8146:80 docker.io/library/nginx:1.30.8-alpine
curl -s -o /dev/null -w '%{http_code}\n' --max-time 5 http://127.0.0.1:8146
podman rm -f web bridge cargo
podman network rm starfleet
```

## Common pitfalls

> [!WARNING]
> - `bad address` is a name lookup fault, not a sign that the server is down.
> - `podman network connect` refuses a container on `pasta`.
> - Published ports and the DNS setting are fixed when the object is created.
