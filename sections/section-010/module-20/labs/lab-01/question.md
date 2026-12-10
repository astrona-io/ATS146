# Build An Internal Network With A Fixed Cache Address

You start as `student` on a Fedora 45 machine with Podman. The images `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in your store. No container and no network of the lab exists yet.

1. A network `deepspace-146` uses the subnet `10.146.0.0/24` with the gateway `10.146.0.1`. Its containers cannot reach anything outside the network, and they can look up each other by name.
2. A running container `cargo-146` from `docker.io/valkey/valkey:9.2.1-alpine` is on `deepspace-146` at the address `10.146.0.10`, and the name `cache-146` also points to it on that network.
3. A running container `bridge-146` from `docker.io/library/busybox:1.37.0` runs `sleep infinity` on `deepspace-146` and reaches port 6379 at the name `cache-146`.

Work as `student`. Do not publish any port on the host.
