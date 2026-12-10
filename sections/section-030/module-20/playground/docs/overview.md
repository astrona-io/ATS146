---
learning_objectives:
- Run an application and its cache together in one pod
---
# Playground Guide: Working With Pods

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. Podman is installed, and the images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/valkey/valkey:9.2.1-alpine` are in your store. Keep this shell open while you work through the pages of the module.

## Create and fill a pod

```sh
podman pod create --name outpost -p 8146:80
podman pod ps
podman run -d --pod outpost --name web docker.io/library/nginx:1.30.8-alpine
podman run -d --pod outpost --name beacon docker.io/valkey/valkey:9.2.1-alpine
podman pod ps
podman ps --pod
curl -s http://localhost:8146 | grep title
podman exec web sh -c 'printf "PING\r\n" | nc -w 2 127.0.0.1 6379'
podman exec beacon hostname
podman pod inspect outpost --format '{{.State}} {{.NumContainers}} {{.SharedNamespaces}}'
podman run -d --pod outpost -p 9000:80 --name extra docker.io/library/nginx:1.30.8-alpine
```

## Stop, start and remove

```sh
podman pod stop outpost
podman ps -a --filter pod=outpost --format '{{.Names}} {{.Status}}'
podman pod start outpost
podman stop beacon
podman pod ps --format '{{.Name}} {{.Status}}'
podman pod start outpost
podman pod rm outpost
podman pod rm -f outpost
podman pod exists outpost; echo $?
```

## Common pitfalls

> [!WARNING]
> - Publish ports on `podman pod create`, not on `podman run --pod`.
> - Two containers in one pod cannot listen on the same port.
> - `podman pod rm` refuses a running pod; stop it first or add `-f`.
