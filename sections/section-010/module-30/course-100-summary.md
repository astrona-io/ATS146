# Summary

A connection between containers passes through layers, and a fault in any of them stops it. Check them in order and stop at the first that fails: does the name resolve, are both containers on the same network, does the server listen on the port you expect, and, for a connection from the host, does the published port point to that port.

`nc -z -w 3 <name> <port>`, run from a container on the network of the server, tests the name and the port in one go. BusyBox `nc` prints `bad address` when the name lookup fails, which happens on a network created with `--disable-dns` and for a client that is not on the network of the server. `podman network inspect --format '{{.DNSEnabled}}'` shows the DNS setting, and `podman inspect` shows the networks and the network mode of each container. A rootless container started without `--network` uses `pasta` and cannot see any network you created.

`podman exec <container> netstat -tln` lists the ports a server listens on inside its container, and `podman port` shows which host port leads to which container port. `Connection reset by peer` on a published port means the host port accepts connections but nothing answers on the container port behind it.

Most repairs mean creating the object again. DNS cannot be turned on for an existing network; `podman network rm -f` removes the network and its containers, and the network is created again. `podman network connect` refuses a container on `pasta`, so that container is created again with `--network`. Published ports are fixed when the container is created, so a wrong mapping means a new container.

Key facts to remember:

- Check name, network, port and published port in that order.
- `bad address` means the name lookup failed, not that the server is down.
- DNS settings, network mode and published ports are fixed when the object is created.

<!-- astrona:playground:destroy -->
