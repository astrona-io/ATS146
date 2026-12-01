# Summary

`podman pod create --name <pod> -p host:container` creates a pod with its infra container and publishes its ports; the pod starts in the state `Created`. `podman run -d --pod <pod>` creates a container in the pod and starts the pod with it. A container in a pod cannot add its own `-p` or `--network`, because the pod owns the network namespace, so decide the ports when you create the pod.

`podman pod ps` lists pods with their status, infra container ID and number of containers, which counts the infra container. `podman ps --pod` adds the pod ID and name to each container, and `--filter pod=<pod>` shows the containers of one pod. `podman pod inspect --format` reads single fields such as `{{.State}}`, `{{.NumContainers}}` and `{{.SharedNamespaces}}`.

Containers in one pod reach each other on `127.0.0.1` and share the pod's host name. The host reaches the pod through the ports published on the pod.

`podman pod stop` stops every container of the pod and `podman pod start` starts them again, infra container first; `podman pod restart` does both. A pod is `Created`, `Running`, `Degraded` when only some containers run, or `Exited`. `podman pod rm` removes a stopped pod with all its containers, and `podman pod rm -f` stops and removes a running one. `podman pod create --network` puts a whole pod on a network, where other containers reach it by the pod name.

Key facts to remember:

- Ports go on `podman pod create`, never on `podman run --pod`.
- One command stops, starts or removes the whole group.
- `Degraded` means part of the pod is down.

<!-- astrona:playground:destroy -->
