# Repair A Broken Container Setup

You start as `student` on a Fedora 45 machine with Podman. A colleague set up three containers and left before they worked: the Valkey cache `cargo-146` on the network `starfleet-146`, the BusyBox client `bridge-146` and the nginx web server `web-146`. The client cannot reach the cache by name, and `curl http://127.0.0.1:8146` on the machine gets no page. The images `docker.io/valkey/valkey:9.2.1-alpine`, `docker.io/library/busybox:1.37.0` and `docker.io/library/nginx:1.30.8-alpine` are in your store.

1. The network `starfleet-146` lets its containers look up each other by name, and a running container `cargo-146` from `docker.io/valkey/valkey:9.2.1-alpine` is on it.
2. A running container `bridge-146` from `docker.io/library/busybox:1.37.0` runs `sleep infinity` on `starfleet-146` and reaches `cargo-146` by name on port 6379.
3. A running container `web-146` from `docker.io/library/nginx:1.30.8-alpine` answers with the nginx page at `http://127.0.0.1:8146` on the machine, and the port listens on `127.0.0.1` only.

Work as `student`. Keep every name and image as it is, and do not use container IP addresses.
