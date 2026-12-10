# Follow Published Ports To Their Forwarders

You start as `student` on a Fedora 45 machine with Podman, and you may use `sudo`. The images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/library/busybox:1.37.0` are in your store. No container and no network of the lab exists yet.

1. A running container `relay-146` from `docker.io/library/nginx:1.30.8-alpine` uses `pasta` and publishes its port 80 on `127.0.0.1:8146` only.
2. A running container `beacon-146` from `docker.io/library/nginx:1.30.8-alpine` is on a network `starfleet-146` and publishes its port 80 on host port 8246 on every address.
3. A running container `probe-146` from `docker.io/library/busybox:1.37.0` uses `pasta`, runs `sleep infinity` and publishes UDP port 5146 on host port 5146.
4. The file `forwarders-146.txt` in the home directory of `student` has two lines. Each line holds a host port, one space and the name of the program that listens on that host port, exactly as `ss` shows it: first port 8146, then port 8246.

Run every container as `student`.
