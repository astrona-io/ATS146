---
learning_objectives:
- Build an internal network with a fixed subnet and a container on a fixed address
---
# Playground Guide: DNS, Internal Networks, Custom Subnets And Static IPs

You work in a shell on a Fedora 45 virtual machine, logged in as `student`. Podman is installed, and the images `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in your store. Keep this shell open while you work through the pages of the module.

## Choose the subnet and pin an address

```sh
podman network create --subnet 10.146.0.0/24 --gateway 10.146.0.1 \
  --ip-range 10.146.0.128/25 deepspace
podman run --rm --network deepspace docker.io/library/busybox:1.37.0 ip -o -4 addr show eth0
podman run -d --name cargo --network deepspace --ip 10.146.0.10 \
  --network-alias cache docker.io/valkey/valkey:9.2.1-alpine
podman run --rm --network deepspace docker.io/library/busybox:1.37.0 nc -z -v -w 3 cache 6379
podman run --rm --network deepspace --ip 10.146.0.10 docker.io/library/busybox:1.37.0 true
podman rm -f cargo
podman network rm deepspace
```

## Cut a network off from the outside

```sh
podman network create --internal outpost
podman network inspect outpost --format '{{.Internal}} {{.DNSEnabled}}'
podman run -d --name beacon --network outpost docker.io/valkey/valkey:9.2.1-alpine
podman run --rm --network outpost docker.io/library/busybox:1.37.0 nc -z -v -w 3 beacon 6379
podman run --rm --network outpost docker.io/library/busybox:1.37.0 wget -T 3 -q -O- http://1.1.1.1
podman rm -f beacon
podman network rm outpost
```

## Change name lookups

```sh
podman network create --internal --disable-dns quiet
podman network create --dns 9.9.9.9 relay
podman network update --dns-add 149.112.112.112 relay
podman network inspect quiet relay --format '{{.Name}} {{.DNSEnabled}} {{.NetworkDNSServers}}'
podman run --rm --add-host probe:10.146.0.99 docker.io/library/busybox:1.37.0 grep probe /etc/hosts
podman network rm quiet relay
```

## Common pitfalls

> [!WARNING]
> - A fixed address must lie inside the subnet and must be free.
> - An internal network has no way out, but a published port still lets the host in.
> - DNS on or off is fixed when the network is created.
