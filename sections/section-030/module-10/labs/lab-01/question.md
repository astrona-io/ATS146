# Share The Process List Inside A Pod

You start as `student` on a Fedora 45 machine with Podman. The images `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in your store. No pod and no container of the lab exists yet.

1. A running pod `outpost-146` shares the `ipc`, `net`, `pid` and `uts` namespaces, and no others.
2. A running container `beacon-146` from `docker.io/valkey/valkey:9.2.1-alpine` and a running container `probe-146` from `docker.io/library/busybox:1.37.0` that runs `sleep infinity` are both in `outpost-146`.
3. From inside `probe-146`, `ps` lists the `valkey-server` process, and Valkey answers on `127.0.0.1:6379`.

Work as `student`. Do not publish any port on the host.
