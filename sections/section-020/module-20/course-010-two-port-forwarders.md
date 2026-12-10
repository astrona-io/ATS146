# Two Port Forwarders

A rootful container lives behind firewall rules that root writes. A rootless container cannot have those: the kernel lets only root change the firewall and the network of the host. Podman therefore starts a small program, running as your user, that opens the host port like any other server and copies each connection into the network namespace of the container. Which program it starts depends on the network mode of the container.

## Publish one port in each mode

Start three containers. `relay` uses `pasta`, the rootless default, and publishes a TCP port on the loopback address only. `beacon` sits on a bridge network and publishes a TCP port on every address. `probe` uses `pasta` and publishes a UDP port:

```sh
podman network create starfleet
podman run -d --name relay -p 127.0.0.1:8146:80 docker.io/library/nginx:1.30.8-alpine
podman run -d --name beacon --network starfleet -p 8246:80 docker.io/library/nginx:1.30.8-alpine
podman run -d --name probe -p 5146:5146/udp docker.io/library/busybox:1.37.0 sleep infinity
podman ps --format '{{.Names}} {{.Ports}}'
```

```text
relay 127.0.0.1:8146->80/tcp
beacon 0.0.0.0:8246->80/tcp
probe 0.0.0.0:5146->5146/udp
```

`/udp` after the container port publishes UDP instead of TCP. Without it, `-p` publishes TCP only. `podman inspect` confirms the network mode of each:

```sh
podman inspect relay beacon probe --format '{{.Name}} {{.HostConfig.NetworkMode}}'
```

```text
relay pasta
beacon bridge
probe pasta
```

## Find the program behind each port

`ss` lists the sockets of the host. `-t` picks TCP, `-u` UDP, `-l` sockets that listen, `-n` numbers instead of names and `-p` the program that holds each socket. Seeing the program of every user needs root, so run it with `sudo`:

```sh
sudo ss -tlnp
sudo ss -ulnp
```

Among the lines on your machine are these:

```text
LISTEN 0      128        127.0.0.1:8146      0.0.0.0:*    users:(("pasta",pid=9576,fd=152))
LISTEN 0      4096               *:8246            *:*    users:(("rootlessport",pid=9664,fd=11))
UNCONN 0      0                  *:5146            *:*    users:(("pasta",pid=9750,fd=152))
```

The process IDs differ on your machine, and on some machines the name of `pasta` carries a suffix such as `pasta.avx2`, the build of `pasta` made for newer processors. `UNCONN` is how `ss` shows a UDP socket that waits for packets, because UDP has no connections.

![Diagram: host port 8146 on 127.0.0.1 is held by pasta, which forwards into the own network namespace of relay; host port 8246 on every address is held by rootlessport, which forwards into the rootless network namespace, where the bridge podman1 connects to beacon on starfleet](images/rootless-forwarders.svg)

## pasta: one program per container

A container in `pasta` mode gets its own `pasta` process. It builds the network namespace of the container, copies the addresses of the host into it, and opens every port that `-p` names, TCP and UDP alike. A connection to `127.0.0.1:8146` on the host reaches `pasta`, which opens a matching connection to port 80 inside the namespace of `relay`. When the container stops, its `pasta` process ends and the host port closes. The course Rootless Containers (ATS144) explains how `pasta` builds that network in more detail.

## rootlessport: the bridge side

A container on a bridge network does not live in a namespace of its own that `pasta` built. All rootless bridge networks of a user share one network namespace, the rootless network namespace. It holds the bridges, such as `podman1`, and netavark sets up the networks inside it. You can run a command inside it with `podman unshare --rootless-netns`:

```sh
podman unshare --rootless-netns ip -o -4 addr show podman1
```

```text
4: podman1    inet 10.89.0.1/24 brd 10.89.0.255 scope global podman1\       valid_lft forever preferred_lft forever
```

That is the gateway address of `starfleet`. The host itself has no `podman1`, which is why the host cannot reach the container addresses of a rootless bridge network. A published port must therefore get from the host into this namespace first. `rootlessport` does that: Podman starts one `rootlessport` process for each container that publishes ports, it listens on the host port, and it passes each connection on to the container inside the rootless network namespace. When the container stops, its `rootlessport` process ends as well.

## Clean up

```sh
podman rm -f relay beacon probe
podman network rm starfleet
```

You can now name the program that holds a published port of a rootless container, find it with `ss`, and explain why a bridge network needs a second forwarder. Both forwarders run as your user, so they obey the same rule as any other program you start: no host port below 1024 unless the host allows it.

## Common pitfalls

> [!WARNING]
> - `ss -p` without `sudo` hides the programs of other users; in the lab and on servers, run it with `sudo`.
> - `-p 5146:5146` publishes TCP only. Add `/udp` for a UDP port.
> - The host cannot reach the addresses of a rootless bridge network; only published ports come through.
> - A port forwarder runs only while its container runs. A stopped container frees its host port.
