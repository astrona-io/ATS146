# Init Containers

Some work must happen before an application starts: a configuration file must be written, a database must be prepared, or a directory must get the right content. An init container does that work. It runs in the pod, runs to the end, and only when it exits with success do the other containers of the pod start.

## Add an init container

`--init-ctr` on `podman create` makes a container an init container of its pod. Init containers must be added while the pod is not running, so create the containers first and start the pod afterwards. The init container writes a file into the named volume `status`, and the application container reads it:

```sh
podman create --pod station --init-ctr always --name init -v status:/data \
  docker.io/library/busybox:1.37.0 sh -c 'echo ready > /data/status'
podman create --pod station --name cargo -v status:/data \
  docker.io/library/busybox:1.37.0 sh -c 'cat /data/status; sleep infinity'
podman pod start station
podman ps -a --pod --format '{{.Names}} {{.Status}}'
```

```text
station
station-infra Up 1 second
init Exited (0) 1 second ago
cargo Up 1 second
```

The two `podman create` commands each print a container ID. When the pod starts, the infra container comes first, then the init container, which writes the file and exits with code 0, and last the application container. The first use of the volume `status` creates it.

![Diagram: inside the pod station, with a memory limit of 256m, half a processor and only net shared, the infra container station-infra starts first, the init container runs next, writes ready to the volume status and exits, and the app container cargo starts last and reads the file](images/pod-internals.svg)

Read the file from the application, and check how Podman records the init container:

```sh
podman exec cargo cat /data/status
podman inspect init --format '{{.IsInitCtr}} {{.InitContainerType}} {{.State.ExitCode}}'
```

```text
ready
true always 0
```

## always or once

The value of `--init-ctr` decides what happens on the next start of the pod:

- `always` keeps the init container and runs it again every time the pod starts. Use it for work that must be done fresh each time, such as writing a status file.
- `once` runs the init container on the first start of the pod and then removes it. Use it for work that must happen only one time, such as preparing a new database.

After a `once` init container has run, it no longer shows in `podman ps -a`.

## Init containers and a running pod

Podman adds an init container only to a pod that is not running:

```sh
podman create --pod station --init-ctr once --name setup docker.io/library/busybox:1.37.0 true
```

```text
Error: cannot add init-ctr to a running pod
```

Stop the pod with `podman pod stop station` first, then add the init container and start the pod again. Clean up when you are done:

```sh
podman pod rm -f station
podman volume rm status
```

You can now shape a pod and control the order of the work inside it: the infra container first, init containers next, the application last. Together with the shared namespaces and the limits, that covers the pod settings a real application needs.

## Common pitfalls

> [!WARNING]
> - Adding an init container to a running pod fails; create init containers with `podman create` while the pod is stopped.
> - An init container must exit with code 0. Otherwise `podman pod start` fails with `init container ... exited with code 1` (or another code), and the application containers stay in `Created`.
> - A `once` init container is removed after it ran; do not look for it later.
> - `--init-ctr` is not `--init`: `--init` adds a small init process inside one container.
