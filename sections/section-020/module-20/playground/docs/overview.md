---
learning_objectives:
- Find the port forwarder of a rootless container for each network mode
---
# Playground Guide: How Rootless Ports Work

You work in a shell on a Fedora 45 virtual machine, logged in as `student`, who may use `sudo`. Podman is installed, and the images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/library/busybox:1.37.0` are in your store. Keep this shell open while you work through the pages of the module.

## Publish ports in both modes

```sh
podman network create starfleet
podman run -d --name relay -p 127.0.0.1:8146:80 docker.io/library/nginx:1.30.8-alpine
podman run -d --name beacon --network starfleet -p 8246:80 docker.io/library/nginx:1.30.8-alpine
podman run -d --name probe -p 5146:5146/udp docker.io/library/busybox:1.37.0 sleep infinity
podman ps --format '{{.Names}} {{.Ports}}'
podman inspect relay beacon probe --format '{{.Name}} {{.HostConfig.NetworkMode}}'
```

## Find the forwarders

```sh
sudo ss -tlnp
sudo ss -ulnp
podman unshare --rootless-netns ip -o -4 addr show podman1
podman stop beacon
sudo ss -tlnp
podman rm -f relay beacon probe
podman network rm starfleet
```

## Common pitfalls

> [!WARNING]
> - `ss -p` needs `sudo` to show the programs of other users.
> - `-p` publishes TCP unless the container port ends in `/udp`.
> - A stopped container frees its host port.
