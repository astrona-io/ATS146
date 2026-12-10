# Summary

`podman pod create` shapes a pod before any container joins it. `--infra-name` gives the infra container a fixed name instead of the short pod ID followed by `-infra`. `--share` sets the shared namespaces: a list without a leading `+` replaces the default list `ipc`, `net` and `uts`, and a list with `+` adds to it. A pod that shares only `net` still lets its containers talk on `127.0.0.1`, but each container has its own host name.

`--memory` and `--cpus` set limits on the control group of the pod, which all its containers share. `podman pod inspect` shows them as `MemoryLimit` in bytes and as `CPUQuota` and `CPUPeriod` in microseconds, so `--cpus 0.5` reads as a quota of 50000 in a period of 100000.

An init container, created with `podman create --init-ctr`, runs after the infra container and before the other containers of the pod, and it must exit with code 0 before they start. `always` runs it on every start of the pod; `once` runs it on the first start and then removes it. Init containers can be added only to a pod that is not running, so create the containers first and start the pod with `podman pod start`.

Key facts to remember:

- Start order in a pod: infra container, init containers, application containers.
- `--share net` replaces the default list; `--share +pid` adds to it.
- Pod limits cover all containers of the pod together.

<!-- astrona:playground:destroy -->
