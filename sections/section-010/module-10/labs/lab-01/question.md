# Connect An Application To Its Database By Name

You start as `student` on a Fedora 45 machine with Podman. The images `docker.io/library/postgres:18.7-alpine` and `docker.io/library/busybox:1.37.0` are in your store. No container and no network of the lab exists yet.

1. A network `starfleet-146` exists and its containers can look up each other by name.
2. A running container `cargo-146` from `docker.io/library/postgres:18.7-alpine` is on `starfleet-146`. Its database administrator password is `orbit-146`, and the database accepts connections.
3. A running container `bridge-146` from `docker.io/library/busybox:1.37.0` runs `sleep infinity` on `starfleet-146`. It has the environment variable `DB_HOST=cargo-146` and reaches `cargo-146` by name on port 5432.

Work as `student`. Do not use container IP addresses and do not publish any port on the host.
