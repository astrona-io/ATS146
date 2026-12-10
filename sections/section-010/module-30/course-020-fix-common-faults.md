# Fix Common Faults

The checklist found three faults in the setup: a network without DNS, a client on the wrong network and a published port that points to the wrong container port. None of them can be changed on a running container or network. This part repairs each one, and shows why the quick fixes you may try first do not work.

## A network without DNS

DNS on or off is chosen when a network is created, and `podman network update` cannot turn it on. The network must be created again, which means its containers must go first. `podman network rm -f` removes the network together with every container on it:

```sh
podman network rm -f starfleet
podman network create starfleet
podman run -d --name cargo --network starfleet docker.io/valkey/valkey:9.2.1-alpine
```

The first two commands each print `starfleet`, the third the new container ID. Read the new setting with `podman network inspect starfleet --format '{{.DNSEnabled}}'`; it prints `true`. Use `-f` with care: on a network that many containers share, remove the containers one by one so that you know what you remove.

## A container on the wrong network

`podman network connect` attaches a running container to a network, so it looks like the right tool for `bridge`. It works for a container in bridge mode, but `bridge` uses `pasta`:

```sh
podman network connect starfleet bridge
```

```text
Error: "pasta" is not supported: invalid network mode
```

The network mode of a container is fixed when it is created. Remove the container and run it again with `--network`:

```sh
podman rm -f bridge
podman run -d --name bridge --network starfleet docker.io/library/busybox:1.37.0 sleep infinity
podman exec bridge nc -z -v -w 3 cargo 6379
```

```text
cargo (10.89.0.2:6379) open
```

`podman rm -f` may wait ten seconds and then print a warning that `SIGTERM failed to stop container bridge`. `sleep` runs as the first process of the container and ignores the stop signal, so Podman kills it. The address in brackets differs on your machine.

## A published port that points to the wrong container port

Published ports are fixed when the container is created, too. Run the web server again with the container port it really listens on:

```sh
podman rm -f web
podman run -d --name web -p 127.0.0.1:8146:80 docker.io/library/nginx:1.30.8-alpine
podman port web
curl -s -o /dev/null -w '%{http_code}\n' --max-time 5 http://127.0.0.1:8146
```

```text
80/tcp -> 127.0.0.1:8146
200
```

`podman port` now names port 80, and `curl` prints the HTTP status code `200`, which means the page arrived.

## Run the checks again

After a fix, run the same check that failed. A fix in one layer can uncover a fault in the next one, so go through the list again from the top until every check passes. Then clean up:

```sh
podman rm -f web bridge cargo
podman network rm starfleet
```

You can now find a connectivity fault with a fixed list of checks and repair it. Most repairs mean creating a network or a container again with the right options, because Podman fixes these settings when it creates the object.

## Common pitfalls

> [!WARNING]
> - `podman network update` cannot turn DNS on; create the network again.
> - `podman network connect` works only for containers on bridge networks, not for containers on `pasta`.
> - Published ports cannot be changed on an existing container; remove it and run it again.
> - `podman network rm -f` also removes every container on the network.
