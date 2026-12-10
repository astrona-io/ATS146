# Prepare A Pod With An Init Container And Limits

You start as `student` on a Fedora 45 machine with Podman. The image `docker.io/library/busybox:1.37.0` is in your store. No pod, no container and no volume of the lab exists yet.

1. A running pod `station-146` has an infra container named `station-infra-146`, shares only the `net` namespace, and is limited to 256 megabytes of memory and half of one processor.
2. An init container `init-146` from `docker.io/library/busybox:1.37.0` belongs to `station-146`, runs on every start of the pod, and writes the text `ready` into the file `status` of the named volume `status-146`, mounted at `/data`.
3. A running container `cargo-146` from `docker.io/library/busybox:1.37.0` in `station-146` mounts `status-146` at `/data` and runs `sh -c 'cat /data/status; sleep infinity'`.

Work as `student`. The init container must have run and exited with code 0.
