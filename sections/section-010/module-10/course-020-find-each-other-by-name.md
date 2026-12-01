# Containers Find Each Other By Name

An application finds its database through a host name and a port in its settings, for example `cargo:5432`. A container IP address is a poor choice for that setting: Podman hands out a new address every time the database container is created again. On a network with DNS turned on, the container name is the host name, and Podman keeps the answer up to date. This part runs a database and a client on the `starfleet` network from the last part and follows one name lookup.

## Run the database on the network

`--network` puts a new container on a network. Start PostgreSQL with the name `cargo`. The image refuses to start without a password for the database administrator, so set one with `-e`:

```sh
podman run -d --name cargo --network starfleet \
  -e POSTGRES_PASSWORD=orbit docker.io/library/postgres:18.7-alpine
```

Podman prints the ID of the new container. Read the network and the address the container got:

```sh
podman inspect cargo --format '{{range $n, $s := .NetworkSettings.Networks}}{{$n}} {{$s.IPAddress}}{{"\n"}}{{end}}'
```

```text
starfleet 10.89.7.2
```

The address comes from the subnet of `starfleet`, so yours differs. Nothing in the rest of this part uses it.

## Reach the database by name

Start a second container on the same network and use the PostgreSQL tool `pg_isready` to ask whether the database answers at the host name `cargo`:

```sh
podman run --rm --network starfleet docker.io/library/postgres:18.7-alpine pg_isready -h cargo
```

```text
cargo:5432 - accepting connections
```

The client knew only the name `cargo`. Run the same command without `--network`:

```sh
podman run --rm docker.io/library/postgres:18.7-alpine pg_isready -h cargo
```

```text
cargo:5432 - no response
```

This client is not on `starfleet`, nothing tells it the address of `cargo`, and `pg_isready` exits with code 2. The database did not change; only the network of the client did.

## How the name lookup works

When the first container joins a network with DNS turned on, Podman starts `aardvark-dns`, a small DNS server, on the gateway address of that network. Podman writes that address into `/etc/resolv.conf` of every container on the network, and tells `aardvark-dns` the name and the address of each container that joins or leaves. A short-lived client shows the file:

```sh
podman run --rm --network starfleet docker.io/library/busybox:1.37.0 cat /etc/resolv.conf
```

```text
search dns.podman localdomain
nameserver 10.89.7.1
```

The `nameserver` is the gateway of `starfleet`, where `aardvark-dns` listens. The search domain `dns.podman` means that `cargo` is also known as `cargo.dns.podman`. The second search domain comes from the host and may differ on your machine.

![Diagram: the client asks aardvark-dns on the gateway 10.89.7.1 for the address of cargo; aardvark-dns answers 10.89.7.2; the client then connects to cargo on port 5432](images/name-lookup.svg)

When `cargo` is removed and started again, it may get another address, and `aardvark-dns` answers with the new one. That is why applications should use the name. A container can also have extra names: `--network-alias db` on `podman run` adds the name `db` for the same container.

## Detach and attach a running container

A container can leave a network and join it again while it runs. Start a long-running client on `starfleet` and check that it reaches the database:

```sh
podman run -d --name bridge --network starfleet docker.io/library/busybox:1.37.0 sleep infinity
podman exec bridge nc -z -v -w 3 cargo 5432
```

```text
cargo (10.89.7.2:5432) open
```

The `nc` tool of BusyBox opens a connection to port 5432 and closes it again; `-z` sends no data and `-v` prints the result. `podman network disconnect` takes the container off the network:

```sh
podman network disconnect starfleet bridge
podman exec bridge nc -z -w 3 cargo 5432
```

```text
nc: bad address 'cargo'
```

"Bad address" means the name lookup failed: the container lost its network card on `starfleet` and no longer reaches `aardvark-dns`. `podman network connect` attaches it again, and prints nothing when it succeeds:

```sh
podman network connect starfleet bridge
podman exec bridge nc -z -v -w 3 cargo 5432
```

```text
cargo (10.89.7.2:5432) open
```

`podman network connect` works for containers that use a bridge network. A rootless container started without `--network` uses `pasta` instead, so start the container on a network first.

## Clean up

A network can be removed only when no container uses it. Remove the containers first, then the network:

```sh
podman rm -f cargo bridge
podman network rm starfleet
```
