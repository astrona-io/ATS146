# A Connectivity Checklist

A connection from one container to another passes through several layers. The name must turn into an address, the address must be reachable on a shared network, and a program must listen on the port at the other end. A connection from the host adds one more layer: the published port must point to the port the program listens on. A fault in any layer stops the connection, so the trick is to check the layers in order and stop at the first one that fails.

## Build a broken setup

Create a small setup with three faults in it. The network `starfleet` has DNS turned off, the client `bridge` is not on that network, and the web server `web` publishes the wrong container port:

```sh
podman network create --disable-dns starfleet
podman run -d --name cargo --network starfleet docker.io/valkey/valkey:9.2.1-alpine
podman run -d --name bridge docker.io/library/busybox:1.37.0 sleep infinity
podman run -d --name web -p 127.0.0.1:8146:8080 docker.io/library/nginx:1.30.8-alpine
```

Each command prints the network name or a container ID. Nothing complains: every fault here is a valid setting that does not do what the application needs.

![Diagram: four checks in order, name with nc -z, network with podman inspect, port with netstat -tln, published with podman port; stop at the first check that fails](images/connectivity-checks.svg)

## Check 1: does the name resolve?

Start with the real symptom. Run `nc -z` from a container on the network of the server, with a short timeout, and read the message:

```sh
podman run --rm --network starfleet docker.io/library/busybox:1.37.0 nc -z -w 3 cargo 6379
```

```text
nc: bad address 'cargo'
```

`bad address` means that the name lookup failed before any connection was tried. The server may be perfectly fine. The next question is why the name has no answer, and the network settings tell you:

```sh
podman network inspect starfleet --format '{{.DNSEnabled}}'
```

```text
false
```

The network runs no `aardvark-dns`, so no component knows the container names. The file `/etc/resolv.conf` in a container on this network shows it too: the search domain `dns.podman`, which Podman writes on networks with DNS, is missing.

## Check 2: are both containers on the same network?

A name lookup also fails when the client sits on a different network from the server, because `aardvark-dns` answers only for containers on the network it serves. `podman inspect` shows the networks of each container and its network mode:

```sh
podman inspect bridge cargo --format '{{.Name}} {{range $n, $s := .NetworkSettings.Networks}}{{$n}} {{end}}{{.HostConfig.NetworkMode}}'
```

```text
bridge pasta
cargo starfleet bridge
```

`cargo` is on `starfleet` in bridge mode. `bridge` has no network at all: it was started without `--network`, so as a rootless container it uses `pasta`, which shares the address of the host and cannot see `starfleet`. Even with DNS on, `bridge` could not reach `cargo`.

## Check 3: does the server listen on the port you expect?

For a connection from the host, start with the published port. `curl` with a short timeout shows the symptom:

```sh
curl --max-time 5 http://127.0.0.1:8146
```

```text
curl: (56) Recv failure: Connection reset by peer
```

The host port accepted the connection and handed it on, but nothing answered on the other side. Look at the ports the server really listens on inside the container. The nginx image has `netstat`, from BusyBox:

```sh
podman exec web netstat -tln
```

```text
Active Internet connections (only servers)
Proto Recv-Q Send-Q Local Address           Foreign Address         State
tcp        0      0 0.0.0.0:80              0.0.0.0:*               LISTEN
tcp        0      0 :::80                   :::*                    LISTEN
```

nginx listens on port 80, on every address. `0.0.0.0` means every IPv4 address and `:::` every IPv6 address. A server that listens on `127.0.0.1` only would be another fault: it cannot be reached from outside its own container.

## Check 4: does the published port point to that port?

`podman port` prints the mapping of a container:

```sh
podman port web
```

```text
8080/tcp -> 127.0.0.1:8146
```

Host port 8146 leads to container port 8080, but nginx listens on 80. That is the fault: the left side of `-p` is right, the right side is wrong.

## Read the error message

The message often tells you which check to start with:

- `nc: bad address` from BusyBox `nc` means the name lookup failed: check DNS on the network and whether both containers share it. A client on `pasta` that asks for `cargo` gets the same message.
- `nc -z` that prints nothing and exits with code 1 reached no program: the address may be right, but nothing listens on that port. Check the port inside the container.
- `Connection reset by peer` on a published port means the host port works but the container port behind it does not answer: compare `podman port` with what the server listens on.

Keep the broken setup running: the next part fixes it. You now have four checks that each answer one question, in the order a connection uses them. The checks find the faults; repairing them is the next step.

## Common pitfalls

> [!WARNING]
> - Checking from the host does not test a connection between containers; run `nc` from a container on the network of the server.
> - `bad address` is a name lookup fault, not a sign that the server is down.
> - A container started without `--network` is on `pasta` and cannot see any network you created.
> - Leave out the timeout and a broken connection can hang for minutes; always pass `-w` to `nc` and `--max-time` to `curl`.
