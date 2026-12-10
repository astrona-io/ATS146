# Custom Subnets And Static IPs

When you run `podman network create` without options, netavark, the network tool of Podman, picks a free subnet such as `10.89.1.0/24` and hands out addresses from it in order. You cannot know the subnet in advance, and a container gets a new address each time it is created again. This part chooses the subnet yourself and pins a container to one address, for the few cases where a fixed address really matters.

## Choose the subnet and the gateway

`--subnet` sets the address range of the network, and `--gateway` sets the address of the bridge on the host side, which is also where `aardvark-dns` answers name lookups. `--ip-range` limits the addresses that Podman hands out on its own to a smaller part of the subnet. Create a network with all three:

```sh
podman network create --subnet 10.146.0.0/24 --gateway 10.146.0.1 \
  --ip-range 10.146.0.128/25 deepspace
podman network inspect deepspace --format '{{range .Subnets}}{{.Subnet}} {{.Gateway}}{{end}}'
```

```text
deepspace
10.146.0.0/24 10.146.0.1
```

Without `--gateway`, Podman uses the first address of the subnet. The range `10.146.0.128/25` is the upper half of the subnet, so a container without a fixed address gets an address from `10.146.0.129` up:

```sh
podman run --rm --network deepspace docker.io/library/busybox:1.37.0 ip -o -4 addr show eth0
```

```text
3: eth0    inet 10.146.0.129/24 brd 10.146.0.255 scope global eth0\       valid_lft forever preferred_lft forever
```

The lower half of the subnet stays free for fixed addresses, so the two never collide.

Two networks cannot share a subnet. netavark refuses a second network on `10.146.0.0/24`:

```sh
podman network create --subnet 10.146.0.0/24 clash
```

```text
Error: netavark: subnet 10.146.0.0/24 is already used on the host or by another config
```

## Pin a container to one address

`--ip` on `podman run` asks for one address. It must lie inside the subnet of the network, but it does not have to lie inside the range from `--ip-range`. Start Valkey, an in-memory key-value store that listens on port 6379, on a fixed address and give it an extra name with `--network-alias`:

```sh
podman run -d --name cargo --network deepspace --ip 10.146.0.10 \
  --network-alias cache docker.io/valkey/valkey:9.2.1-alpine
podman inspect cargo --format '{{range $n, $s := .NetworkSettings.Networks}}{{$n}} {{$s.IPAddress}} {{$s.Aliases}}{{"\n"}}{{end}}'
```

```text
deepspace 10.146.0.10 [cache]
```

The container keeps `10.146.0.10` every time it is created again with the same option. `aardvark-dns` answers for both names, `cargo` and `cache`:

```sh
podman run --rm --network deepspace docker.io/library/busybox:1.37.0 nc -z -v -w 3 cache 6379
```

```text
cache (10.146.0.10:6379) open
```

A fixed address belongs to one container at a time. A second container that asks for the same address fails, and so does an address outside the subnet:

```sh
podman run --rm --network deepspace --ip 10.146.0.10 docker.io/library/busybox:1.37.0 true
podman run --rm --network deepspace --ip 10.99.0.5 docker.io/library/busybox:1.37.0 true
```

```text
Error: IPAM error: requested ip address 10.146.0.10 is already allocated to container ID c4209b689b85faf53fef46731133a02082f5592c2e9233e9ca4d1ce81a01ee4c
Error: requested static ip 10.99.0.5 not in any subnet on network deepspace
```

IPAM, IP address management, is the part of netavark that hands out addresses. The container ID in the first message differs on your machine.

## When to use a fixed address

A fixed address is the right tool when something outside Podman must know the address in advance, for example a firewall rule or a program that accepts only one client address. Between containers, the name is still the better choice: an alias such as `cache` lets you replace the container behind it without changing any setting. A container on several networks takes the fixed address with the network, in the long form `--network deepspace:ip=10.146.0.20,alias=probe`.

You can now choose the address range of a network and place a container on one address of it. The network still lets its containers reach the internet, which a private cache does not need. The next question is how to close that door.

## Common pitfalls

> [!WARNING]
> - `--ip` needs a network you created with a subnet; the address must lie inside that subnet.
> - Two containers cannot hold the same fixed address, even if one of them has stopped. Remove the old container first.
> - Two networks cannot use the same subnet. Pick a range that is also free on the host and on your office network.
> - Applications should still use names. Keep fixed addresses for things outside Podman that need them.
