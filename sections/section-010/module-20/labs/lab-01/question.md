# Publish The Web Front And Keep The Cache Private

You start as `student` on a Fedora 45 machine with Podman. The images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/valkey/valkey:9.2.1-alpine` are in your store, and the network `starfleet-146` exists.

1. A running container `bridge-146` from `docker.io/library/nginx:1.30.8-alpine` is on `starfleet-146` and publishes its port 80 on host port 8146, on every host address. `http://localhost:8146` shows the nginx page. No other port is published.
2. A running container `beacon-146` from `docker.io/valkey/valkey:9.2.1-alpine` is on `starfleet-146`, publishes no port on the host, and answers containers on `starfleet-146` by its name.
3. The file `~/ports-146.txt` holds the output of `podman port bridge-146`.

Work as `student`. Do not use `--network host` and do not change the network `starfleet-146`.
