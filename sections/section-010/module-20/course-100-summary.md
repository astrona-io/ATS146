# Summary

`podman network create` takes `--subnet` for the address range of a network, `--gateway` for the address of the bridge on the host side and `--ip-range` for the part of the subnet that Podman hands out on its own. Two networks cannot use the same subnet. Without `--gateway`, the gateway is the first address of the subnet.

`podman run --ip` pins a container to one address inside the subnet, and `--network-alias` gives it extra names on that network. A fixed address belongs to one container at a time, so an old container must be removed before a new one can take the address. The long form `--network <name>:ip=<address>,alias=<name>` sets both for one network when a container joins several. Applications should still use names; a fixed address is for firewalls and other things outside Podman that must know it in advance.

`--internal` creates a network without a route to the outside. Containers on it still reach each other, and `aardvark-dns` still answers for their names, but traffic to the internet finds no route and names on the internet are not resolved. An internal network does not block published ports: `-p` still lets the host in.

`--disable-dns` creates a network without name lookups; the setting is fixed when the network is created. `--dns` sets the DNS servers that `aardvark-dns` asks for names it does not know, and `podman network update --dns-add` and `--dns-drop` change that list later. `podman run --add-host` writes a fixed name into `/etc/hosts` of one container.

Key facts to remember:

- `--subnet`, `--gateway` and `--ip-range` set the addresses of a network; `--ip` and `--network-alias` set the address and the extra names of one container.
- An internal network blocks the way out, not the names between its containers and not published ports.
- DNS on or off is chosen when the network is created.

<!-- astrona:playground:destroy -->
