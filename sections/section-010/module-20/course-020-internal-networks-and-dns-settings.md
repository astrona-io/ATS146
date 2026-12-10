# Internal Networks And DNS Settings

A cache or a database often has no reason to reach the internet. If a program in it is ever broken into, a way out lets the attacker download tools or send data away. An internal network removes that way out while the containers on it still reach each other. This part builds one, and then changes how containers look up names: with no lookups at all, with other DNS servers, or with fixed host names.

## Create an internal network

`--internal` creates a network without a route to the outside. netavark still builds the bridge and hands out addresses, but it sets up no gateway route and no address translation to the host's network. Create one and read the two fields that matter:

```sh
podman network create --internal outpost
podman network inspect outpost --format '{{.Internal}} {{.DNSEnabled}}'
```

```text
outpost
true true
```

DNS stays on. With netavark, `aardvark-dns` answers name lookups on an internal network too, so the containers still find each other by name. Start a Valkey cache on the network and reach it from a short-lived client:

```sh
podman run -d --name beacon --network outpost docker.io/valkey/valkey:9.2.1-alpine
podman run --rm --network outpost docker.io/library/busybox:1.37.0 nc -z -v -w 3 beacon 6379
```

```text
beacon (10.89.0.2:6379) open
```

The address in brackets differs on your machine. Traffic between containers on `outpost` works as on any other network.

## What an internal network blocks

The same client cannot leave the network. A connection to an address on the internet finds no route, and a name on the internet finds no answer:

```sh
podman run --rm --network outpost docker.io/library/busybox:1.37.0 wget -T 3 -q -O- http://1.1.1.1
podman run --rm --network outpost docker.io/library/busybox:1.37.0 nslookup podman.io
```

```text
wget: can't connect to remote host (1.1.1.1): Network is unreachable
Server:		10.89.0.1
Address:	10.89.0.1:53

** server can't find podman.io: NXDOMAIN

** server can't find podman.io: NXDOMAIN
```

`aardvark-dns` on the gateway answered the lookup, but on an internal network it does not pass names it does not know to the DNS servers of the host. NXDOMAIN means "no such name".

An internal network blocks the way out, not the way in. A port published with `-p` still forwards connections from the host into a container on an internal network, so publish nothing on a network that must stay private.

![Diagram: on the internal network outpost, the client reaches beacon on port 6379 by name through aardvark-dns on the gateway, while connections to the internet are dropped](images/internal-network.svg)

## Turn name lookups off

Some setups want no DNS on a network at all, for example when every program uses fixed addresses. `--disable-dns` creates the network without `aardvark-dns`, and it combines with `--internal`:

```sh
podman network create --internal --disable-dns quiet
podman network inspect quiet --format '{{.Internal}} {{.DNSEnabled}}'
```

```text
quiet
true false
```

On such a network, `nc cargo 6379` fails with `nc: bad address 'cargo'`, because no component knows the container names. The setting is fixed when the network is created; to turn DNS on, remove the network and create it again.

## Choose the DNS servers and add host names

On a network with DNS and a way out, `aardvark-dns` passes names it does not know to the DNS servers of the host. `--dns` gives the network its own DNS servers instead, and `podman network update --dns-add` adds more later:

```sh
podman network create --dns 9.9.9.9 relay
podman network update --dns-add 149.112.112.112 relay
podman network inspect relay --format '{{.NetworkDNSServers}}'
```

```text
relay
relay
[9.9.9.9 149.112.112.112]
```

Each of the first two commands prints the network name. `--dns-drop` removes a server again.

A fixed name for one container needs no DNS server. `--add-host` on `podman run` writes a line into the container's `/etc/hosts` file, which programs read before they ask a DNS server:

```sh
podman run --rm --add-host probe:10.146.0.99 docker.io/library/busybox:1.37.0 grep probe /etc/hosts
```

```text
10.146.0.99	probe
```

Podman also writes the name `host.containers.internal` into that file. It points to the host, so a container can reach a service that runs on the host itself.

## Clean up

A network can be removed only when no container uses it. Podman says so if you try:

```sh
podman network rm outpost
```

```text
Error: "outpost" has associated containers with it. Use -f to forcibly delete containers and pods: network is being used
```

Remove the container first, then the networks:

```sh
podman rm -f beacon
podman network rm outpost quiet relay
```

You can now cut a network off from the outside while its containers keep their names, and you can decide where those names come from. Together with a fixed subnet and fixed addresses, that covers the settings a private back end needs.

## Common pitfalls

> [!WARNING]
> - An internal network has no way out: a container on it cannot download anything or reach a DNS server on the internet.
> - `--internal` does not stop `-p`: a published port still lets the host in. Leave out `-p` for a private service.
> - `--disable-dns` cannot be undone with `podman network update`. Create the network again.
> - `--add-host` changes `/etc/hosts` of one container only; other containers do not see the name.
