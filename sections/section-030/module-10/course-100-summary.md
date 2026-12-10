# Summary

A pod is a group of one or more containers that run as one unit: Podman creates, starts, stops and removes them together. The idea comes from Kubernetes, where the pod is the smallest unit you run, and it gives Podman its name. Each container in a pod keeps its own image, files and main program, but the containers share some Linux namespaces.

By default the containers of a Podman pod share the network (`net`), `ipc` and `uts` namespaces. One network namespace means one IP address and one set of ports for the whole pod, so the containers reach each other on `127.0.0.1` and two of them cannot listen on the same port. Each container keeps its own mount and PID namespaces. `podman pod inspect` lists the shared namespaces under `SharedNamespaces`. `podman pod create --share +pid` adds the PID namespace to the default list, so every container sees the processes of the others; `--share` without `+` replaces the list.

Every pod has an infra container. It starts first and runs `catatonit`, a program that only waits, so the shared namespaces stay alive while other containers come and go. Its name is the short pod ID followed by `-infra`. Kubernetes calls the same idea the pause container.

Ports and the network belong to the pod: publish ports with `podman pod create -p`, because a container that joins the pod cannot add its own `-p` or `--network`.

Containers belong in one pod when they always run together, talk to each other a lot and are reached mainly by each other. A shared service, such as a database many applications use, usually runs as its own container.

Key facts to remember:

- Containers in a pod share net, ipc and uts by default.
- Containers in a pod talk over `localhost`.
- The infra container holds the shared namespaces.
- Publish ports on the pod, when you create it.

<!-- astrona:playground:destroy -->
