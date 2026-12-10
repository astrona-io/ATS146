# Run An Application And Its Cache In One Pod

You start as `student` on a Fedora 45 machine with Podman. The images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/valkey/valkey:9.2.1-alpine` are in your store. No pod and no container exists yet.

1. A running pod `starfleet-146` publishes its port 80 on host port 8146, and `http://localhost:8146` shows the nginx page.
2. The pod holds a running container `bridge-146` from `docker.io/library/nginx:1.30.8-alpine` and a running container `beacon-146` from `docker.io/valkey/valkey:9.2.1-alpine`.
3. `bridge-146` reaches the Valkey server of `beacon-146` at `127.0.0.1:6379`.

Work as `student`. Do not create a network and do not publish the Valkey port on the host.
