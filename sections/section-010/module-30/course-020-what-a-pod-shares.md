# What A Pod Shares

A pod looks like one small machine to the programs inside it. That works because its containers share some Linux namespaces. This part looks at what is shared, what stays separate, and the infra container that holds the shared parts.

## The shared namespaces

By default, the containers of a Podman pod share three namespaces:

- **net**, the network namespace: one set of network interfaces, one IP address and one set of ports for the whole pod.
- **ipc**, for shared memory and message queues between processes.
- **uts**, which holds the host name: every container in the pod has the same host name.

Each container keeps its own mount namespace, so its files come from its own image, and its own PID namespace, so it sees only its own processes. The command `podman pod inspect` lists the shared namespaces of a pod under `SharedNamespaces`; on a new pod it shows `ipc`, `net` and `uts`. `podman pod create --share` changes the list, for example to add `pid`.

## One network namespace means localhost

Because the containers share one network namespace, a program in one container can connect to a program in another on `127.0.0.1`. A web server and a cache in one pod work like two programs on one computer: the web server reaches the cache at `127.0.0.1:6379`, with no DNS name and no network to create.

The same rule has a cost: the containers share one set of ports. Two containers in one pod cannot both listen on port 80, exactly as two programs on one computer cannot.

## The infra container

Namespaces exist only while a process lives in them. If the first container of a pod stopped, its network namespace would go away, and the other containers would lose their network. To avoid that, every Podman pod gets one extra container, the infra container. It is created with the pod, it starts first, and its only job is to keep the shared namespaces alive. It runs a tiny program, `catatonit`, which does nothing but wait.

`podman ps --pod` shows the infra container next to the other containers of a pod. Its name is the short pod ID followed by `-infra`, for example `eda0bdbea3db-infra`. You never start or stop it on its own; Podman does that with the pod. Kubernetes uses the same trick, where this container is often called the pause container.

## Ports belong to the pod

Because all containers of a pod use the network namespace that the infra container holds, a port is published for the whole pod, when the pod is created: `podman pod create -p 8080:80`. A container that joins the pod cannot add its own `-p`. Podman refuses with an error like this:

```text
Error: invalid config provided: published or exposed ports must be defined when the pod is created: network cannot be configured when it is shared with a pod
```

The same rule applies to `--network`: the pod chooses the network, and every container in it uses that choice.

![Diagram: a pod holds the infra container running catatonit and two containers; the infra container holds the shared net, ipc and uts namespaces; the published port 8080 on the host forwards to port 80 of the pod; each container keeps its own files and processes](images/pod-namespaces.svg)

## A pod's life

A pod has a state of its own: `Created`, `Running`, `Degraded` when only some of its containers run, `Exited` and so on. Starting the pod starts the infra container and then the other containers; stopping the pod stops them all. Removing a pod removes its containers too. The commands are `podman pod start`, `podman pod stop` and `podman pod rm`.
