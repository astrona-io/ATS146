# Publish A Port

A web server in a container listens on port 80 inside the container. That port lives in the network namespace of the container, so the host cannot reach it by connecting to its own port 80. Publishing a port tells Podman to listen on a port of the host and forward each connection into the container. This part publishes nginx, reads the mapping and limits who can connect.

## Publish with -p

The option `-p` (long form `--publish`) takes the host port first and the container port second:

```sh
podman run -d --name web -p 8146:80 docker.io/library/nginx:1.30.8-alpine
curl -s http://localhost:8146 | grep title
```

```text
<title>Welcome to nginx!</title>
```

`curl` connected to port 8146 on the host, and Podman forwarded the connection to port 80 in the container. Read it as "host 8146 goes to container 80".

## Read the mapping with podman port

`podman port` prints the published ports of a container:

```sh
podman port web
```

```text
80/tcp -> 0.0.0.0:8146
```

Here the container port comes first: port 80 over TCP in the container is reachable on host port 8146. The host address `0.0.0.0` means "every address of the host", so other computers that can reach the host can open the page too. Ask for one container port to get only the host side:

```sh
podman port web 80
```

```text
0.0.0.0:8146
```

`podman ps` shows the same mapping the other way round, in the `PORTS` column:

```sh
podman ps --format '{{.Names}} {{.Ports}}'
```

```text
web 0.0.0.0:8146->80/tcp
```

A container that publishes nothing prints nothing with `podman port`. `podman port --all` (or `-a`) lists the published ports of every running container, each line starting with the container ID.

## Limit who can connect

Add a host address in front of the host port to listen on that address only. `127.0.0.1` is the loopback address, which only programs on the host itself can reach:

```sh
podman run -d --name local -p 127.0.0.1:8246:80 docker.io/library/nginx:1.30.8-alpine
podman port local
```

```text
80/tcp -> 127.0.0.1:8246
```

Use this for tools that only you need, such as an admin page, so other computers on the network cannot connect.

## Let Podman choose the host port

Give only the container port, and Podman picks a free host port:

```sh
podman run -d --name random -p 80 docker.io/library/nginx:1.30.8-alpine
podman port random
```

```text
80/tcp -> 0.0.0.0:45967
```

The number differs on your machine and changes each time the container is created. `podman port` is how you find it. `-P` (capital P) publishes every port that the image declares with `EXPOSE`, each on a random host port.

## Ports below 1024

On Linux, ports below 1024 are privileged: only root may listen on them. A rootless container runs with your rights, so this fails:

```sh
podman run -d --name low -p 80:80 docker.io/library/nginx:1.30.8-alpine
```

```text
Error: rootlessport cannot expose privileged port 80, you can add 'net.ipv4.ip_unprivileged_port_start=80' to /etc/sysctl.conf (currently 1024), or choose a larger port number (>= 1024): listen tcp 0.0.0.0:80: bind: permission denied
```

This message comes from a container on a bridge network; with `pasta`, the default for rootless containers, the wording differs but the rule is the same. Choose a host port of 1024 or higher, as in `-p 8080:80`. The container port can stay 80, because inside its own namespace the container may use any port. Lowering `net.ipv4.ip_unprivileged_port_start` changes the rule for every user on the host, so do it only when you must. The failed container stays behind with the status `Created`, so remove it before you use the name again.

Two containers cannot publish the same host port on the same address: the second `podman run` fails because the port is taken.

## Clean up

```sh
podman rm -f web local random low
```
