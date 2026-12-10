---
learning_objectives:
- Create a pod with a named infra container, selective sharing, limits and an init container
---
# Playground Guide: Infra Container, Init Containers, Selective Namespace Sharing, Pod Limits

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. Podman is installed, and the image `docker.io/library/busybox:1.37.0` is in your store. Keep this shell open while you work through the pages of the module.

## Shape the pod

```sh
podman pod create --name station --infra-name station-infra \
  --share net --memory 256m --cpus 0.5
podman ps -a --pod --format '{{.Names}} {{.Status}}'
podman pod inspect station --format '{{.SharedNamespaces}}'
podman pod inspect station --format '{{.MemoryLimit}} {{.CPUQuota}} {{.CPUPeriod}}'
```

## Add an init container

```sh
podman create --pod station --init-ctr always --name init -v status:/data \
  docker.io/library/busybox:1.37.0 sh -c 'echo ready > /data/status'
podman create --pod station --name cargo -v status:/data \
  docker.io/library/busybox:1.37.0 sh -c 'cat /data/status; sleep infinity'
podman pod start station
podman ps -a --pod --format '{{.Names}} {{.Status}}'
podman exec cargo cat /data/status
podman exec cargo hostname
podman inspect init --format '{{.IsInitCtr}} {{.InitContainerType}} {{.State.ExitCode}}'
podman create --pod station --init-ctr once --name setup docker.io/library/busybox:1.37.0 true
podman pod rm -f station
podman volume rm status
```

## Common pitfalls

> [!WARNING]
> - Init containers can be added only while the pod is not running.
> - `--share` without `+` replaces the default list.
> - Pod limits apply to all containers of the pod together.
