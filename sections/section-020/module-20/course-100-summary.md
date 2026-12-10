# Summary

A normal user cannot change the firewall of the host, so Podman cannot route a host port into a rootless container the way it does for root. Instead it starts a port forwarder: a program that runs as your user, opens the host port like any server and copies each connection into the network namespace of the container.

A container in `pasta` mode, the rootless default, gets its own `pasta` process. It builds the network namespace of the container and opens every port that `-p` names, TCP and UDP. A container on a rootless bridge network lives in the rootless network namespace, which holds the bridges such as `podman1` and which the host cannot reach directly. For such a container, Podman starts one `rootlessport` process that listens on the host port and passes each connection on to the container. `podman unshare --rootless-netns` runs a command inside that namespace.

`sudo ss -tlnp` lists the TCP sockets that listen on the host with the program behind each one, and `sudo ss -ulnp` does the same for UDP. Both forwarders end when their container stops, and the host port closes with them. `-p` publishes TCP unless the container port ends in `/udp`.

Key facts to remember:

- `pasta` mode: the host port is held by `pasta`. Bridge network: the host port is held by `rootlessport`.
- The host cannot reach the addresses of a rootless bridge network, only its published ports.
- `ss -p` with `sudo` names the program behind each host port.

<!-- astrona:playground:destroy -->
