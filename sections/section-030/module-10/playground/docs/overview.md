---
learning_objectives:
- Create a pod and check what its containers share
---
# Playground Guide: What Is A Pod?

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. Podman is installed, and the images `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in your store. Keep this shell open while you work through the pages of the module.

## Look inside a pod

```sh
podman pod create --name outpost
podman run -d --pod outpost --name beacon docker.io/valkey/valkey:9.2.1-alpine
podman run -d --pod outpost --name probe docker.io/library/busybox:1.37.0 sleep infinity
podman ps --pod --format '{{.Names}} {{.PodName}}'
podman pod inspect outpost --format '{{.SharedNamespaces}}'
podman exec probe sh -c 'printf "PING\r\n" | nc -w 2 127.0.0.1 6379'
podman exec probe hostname
podman exec probe ps
```

## Share the PID namespace

```sh
podman pod rm -f outpost
podman pod create --name outpost --share +pid
podman run -d --pod outpost --name beacon docker.io/valkey/valkey:9.2.1-alpine
podman run -d --pod outpost --name probe docker.io/library/busybox:1.37.0 sleep infinity
podman exec probe ps
podman pod rm -f outpost
```

## Common pitfalls

> [!WARNING]
> - `--share pid` without `+` replaces the default list.
> - Two containers of one pod cannot listen on the same port.
> - Ports belong to the pod, not to its containers.
