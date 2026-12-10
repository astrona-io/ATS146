# Common Setups

An application with a web front and a cache needs two kinds of network access. The web front must be reachable from the host, and the cache must be reachable only from the web front. Podman gives each container one of a few network setups, and `-p` decides what the host can reach. This part compares the setups and builds the common one: a published front and a private cache on one network.

## The network setups

The option `--network` chooses the setup of a container:

| Setup | How you choose it | Container addresses | Names of other containers | Published ports |
| --- | --- | --- | --- | --- |
| Bridge network | `--network starfleet` (or `podman`) | its own address in the network's subnet | yes, on networks with DNS | with `-p` |
| pasta | default for rootless containers on Linux | copies of the host's addresses | no | with `-p` |
| Host | `--network host` | the host's own addresses | no | not needed: the container listens on the host directly |
| None | `--network none` | only the loopback address | no | not possible |

A container with `--network none` has no way out at all:

```sh
podman run --rm --network none docker.io/library/busybox:1.37.0 ip -o addr
```

The output lists only `lo`, the loopback interface, with `127.0.0.1/8` and `::1/128`. This suits a job that only reads and writes files.

`--network host` does the opposite: the container shares the network namespace of the host, so it sees the host's interfaces, and a server in it listens on the host's ports directly:

```sh
podman run --rm --network host docker.io/library/busybox:1.37.0 ip -o -4 addr
```

The output lists the same interfaces and addresses as `ip -o -4 addr` on the host. Host networking removes the network isolation, so use it only when a program needs the host's network, for example a network monitor.

## Rootless and rootful defaults

A rootful container (`sudo podman run`) without `--network` joins the default bridge network `podman`, and root may publish any port. A rootless container without `--network` uses `pasta`, and may publish ports from 1024 up.

Rootless bridge networks live inside a separate network namespace that Podman creates for your user. The host has no route to those container addresses, so a rootless container on a bridge network is reachable from the host only through a published port. That is one more reason to publish exactly the ports you need.

## Build a published front and a private cache

Create a network, run the cache without `-p`, and run the web front with `-p` on the same network:

```sh
podman network create starfleet
podman run -d --name beacon --network starfleet docker.io/valkey/valkey:9.2.1-alpine
podman run -d --name web --network starfleet -p 8146:80 docker.io/library/nginx:1.30.8-alpine
```

Valkey is an in-memory key-value store, often used as a cache. It listens on port 6379. Check what each container publishes:

```sh
podman ps --format '{{.Names}} {{.Ports}}'
```

```text
web 0.0.0.0:8146->80/tcp
beacon 6379/tcp
```

`beacon` shows `6379/tcp` without an arrow: the image declares the port with `EXPOSE`, but nothing on the host forwards to it. `podman port beacon` prints nothing.

The host reaches the front:

```sh
curl -s -o /dev/null -w '%{http_code}\n' http://localhost:8146
```

```text
200
```

The host does not reach the cache:

```sh
curl -sS http://127.0.0.1:6379
```

```text
curl: (7) Failed to connect to 127.0.0.1 port 6379 after 1 ms: Couldn't connect to server
```

The time in the message differs. Containers on `starfleet` still reach the cache by name. A short-lived Valkey client on the network asks it:

```sh
podman run --rm --network starfleet docker.io/valkey/valkey:9.2.1-alpine valkey-cli -h beacon ping
```

```text
PONG
```

The cache answers containers on its network and nobody else.

![Diagram: curl on the host connects to host port 8146, and Podman forwards it to port 80 of web; beacon publishes no port, so the host cannot connect to port 6379, while web reaches beacon by name on the network starfleet](images/published-and-private.svg)

## Clean up

```sh
podman rm -f web beacon
podman network rm starfleet
```
