# Summary

`podman network ls` lists your networks, `podman network create` makes a new one and `podman network inspect` prints its settings in JSON: the driver, the subnet and gateway, the bridge interface on the host and whether DNS is turned on. `--format '{{.DNSEnabled}}'` prints that last field alone. `podman network rm` removes a network that no container uses.

The default network `podman` has DNS turned off, so containers on it cannot look up each other by name. On Linux, a rootless container started without `--network` uses `pasta`, which has no name lookups for other containers either. Every network you create has DNS turned on.

On a network with DNS, Podman runs `aardvark-dns` on the gateway address and writes that address into `/etc/resolv.conf` of each container. A container name, and every name added with `--network-alias`, answers with the current address of that container. An application should therefore use the container name, never the IP address, which changes when the container is created again.

`podman run --network <name>` puts a new container on a network. `podman network disconnect` takes a running container off a network and `podman network connect` attaches it again; both work for containers on bridge networks.

Key facts to remember:

- Default network `podman`: no DNS. Your own networks: DNS on.
- Containers on the same network reach each other by container name.
- Remove the containers before you remove their network.

<!-- astrona:playground:destroy -->
