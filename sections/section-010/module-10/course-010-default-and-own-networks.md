# The Default Network And Your Own

A container gets a network connection when it starts, and you never had to set one up. Podman ships a default network for this, called `podman`. It is enough for a single container that talks to the internet, but it has one gap: containers on it cannot find each other by name. This part reads the settings of the default network, creates a network of your own and compares the two.

## List the networks

`podman network ls` lists every network Podman knows for your user:

```sh
podman network ls
```

```text
NETWORK ID    NAME        DRIVER
2f259bab93aa  podman      bridge
```

On a fresh machine, the list holds only the default network `podman`. The driver `bridge` means Podman connects the containers of this network to a virtual switch (a Linux bridge), so they can send packets to each other and, through the host, to the outside world. Your network ID differs.

## Read the default network

`podman network inspect` prints the settings of a network in JSON:

```sh
podman network inspect podman
```

```text
[
     {
          "name": "podman",
          "id": "2f259bab93aaaaa2542ba43ef33eb990d0999ee1b9924b557b7be53c0b7a1bb9",
          "driver": "bridge",
          "network_interface": "podman0",
          "created": "2026-12-01T12:45:37.274639928+01:00",
          "subnets": [
               {
                    "subnet": "10.88.0.0/16",
                    "gateway": "10.88.0.1"
               }
          ],
          "ipv6_enabled": false,
          "internal": false,
          "dns_enabled": false,
          "ipam_options": {
               "driver": "host-local"
          },
          "containers": {}
     }
]
```

The output is shortened: on a busy machine, `containers` lists every container on the network. The fields that matter most:

- `subnets` is the range of IP addresses the network hands out. Every container gets one address from it, and `gateway` is the address of the host side of the bridge.
- `network_interface` is the name of the bridge on the host.
- `dns_enabled` is `false`. Nothing on this network answers questions such as "what is the address of the container `cargo`?".

Read one field with `--format`. The template uses the Go field names, which start with a capital letter:

```sh
podman network inspect podman --format '{{.DNSEnabled}}'
```

```text
false
```

The default network has DNS turned off so that it behaves like the default network of Docker, where containers on the default network cannot look up each other either.

> [!NOTE]
> On Linux, a rootless container that you start without `--network` uses `pasta` by default. `pasta` gives the container its own network namespace and connects it to the network of the host. The default network `podman` is used when you name it with `--network podman`, and by rootful containers. Either way, a container started without `--network` cannot look up other containers by name.

## Create your own network

`podman network create` makes a new bridge network. Name it after the application that will use it:

```sh
podman network create starfleet
```

```text
starfleet
```

Podman prints the name of the new network. It picks a free subnet and a free interface name on its own. Read the new network:

```sh
podman network inspect starfleet
```

```text
[
     {
          "name": "starfleet",
          "id": "6fa0d6edf4375d3712d21506216740d628d98917ee3fa1e3564ed67ce6a42a53",
          "driver": "bridge",
          "network_interface": "podman9",
          "created": "2026-12-01T11:45:37.212317172Z",
          "subnets": [
               {
                    "subnet": "10.89.7.0/24",
                    "gateway": "10.89.7.1"
               }
          ],
          "ipv6_enabled": false,
          "internal": false,
          "dns_enabled": true,
          "ipam_options": {
               "driver": "host-local"
          },
          "containers": {}
     }
]
```

The ID, the date, the subnet and the interface name differ on your machine: Podman takes the next free subnet of the range `10.89.x.0/24` and the next free interface name `podmanN`. On a fresh machine, the first network you create usually gets `10.89.0.0/24` and `podman1`; the output above comes from a machine that already had other networks. The important difference is `dns_enabled: true`. Every network you create has DNS turned on, unless you add `--disable-dns`.

Compare the two networks in one line each:

```sh
podman network inspect podman starfleet --format '{{.Name}} {{.DNSEnabled}}'
```

```text
podman false
starfleet true
```

![Diagram: the default network podman has DNS turned off, so a container cannot find another by name; a network you create, such as starfleet, has DNS turned on, and aardvark-dns answers name lookups for the containers on it](images/networks-and-dns.svg)

## Useful options and clean up

`podman network create` has options for special cases:

- `--subnet 10.90.0.0/24` chooses the address range yourself, for example when the default range clashes with a network of your company;
- `--internal` creates a network with no route to the outside world, so its containers can talk only to each other;
- `--disable-dns` turns name lookups off.

`podman network rm` removes a network that no container uses. Keep `starfleet` for the next part; when you no longer need a network, remove it with:

```sh
podman network rm starfleet
```

`podman network prune` removes every network that no container uses, except the default network.
