# Summary

A container port lives in the network namespace of the container. `-p host:container` publishes it: Podman listens on the host port and forwards each connection into the container. `-p 127.0.0.1:8246:80` listens on the loopback address only, `-p 80` lets Podman choose a free host port, and `-P` publishes every port the image declares with `EXPOSE` on random host ports.

`podman port <container>` prints each mapping as `80/tcp -> 0.0.0.0:8146`, container port first. `podman port <container> 80` prints only the host side, and `podman port --all` covers every running container. The `PORTS` column of `podman ps` shows `0.0.0.0:8146->80/tcp` for a published port and only `6379/tcp` for a port that the image exposes but nobody publishes.

A rootless container cannot publish a host port below 1024, because those ports need root; inside the container any port is fine. Two containers cannot publish the same host port on the same address.

`--network` picks the setup: a bridge network gives the container its own address and, on networks you create, name lookups; `pasta`, the rootless default, copies the host's addresses; `host` shares the host's network with no isolation; `none` leaves only the loopback interface. Rootful containers default to the bridge network `podman`. The host cannot reach the addresses of rootless bridge networks, only their published ports.

The common setup publishes only the front service and keeps the rest private on a shared network, where the front reaches them by name.

Key facts to remember:

- `-p` is host first, container second; `podman port` shows container first.
- Publish only what the host or users must reach.
- Rootless: host ports from 1024 up.

<!-- astrona:playground:destroy -->
