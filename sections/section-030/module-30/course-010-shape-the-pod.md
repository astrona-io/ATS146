# Shape The Pod

Every option in this part belongs to `podman pod create`. The pod settings are fixed when the pod is created, so it pays to know them before the first container joins.

## Name the infra container

The infra container gets a name made of the short pod ID and `-infra`, which changes with every new pod. `--infra-name` gives it a fixed name, which is easier to find in lists and logs. Create a pod with a named infra container, a shared network namespace only, and limits:

```sh
podman pod create --name station --infra-name station-infra \
  --share net --memory 256m --cpus 0.5
podman ps -a --pod --format '{{.Names}} {{.Status}}'
```

```text
station-infra Created
```

The first command prints the pod ID. The infra container exists from the moment the pod is created, in the state `Created`; it starts with the first container of the pod or with `podman pod start`.

## Choose what the pod shares

`--share` takes a comma-separated list of namespaces: `cgroup`, `ipc`, `net`, `pid`, `uts` or `none`. A list without a leading `+` replaces the default list `ipc`, `net` and `uts`. The pod `station` shares only the network:

```sh
podman pod inspect station --format '{{.SharedNamespaces}}'
```

```text
[net]
```

Its containers still reach each other on `127.0.0.1`, but each one gets its own `uts` namespace and with it its own host name: the short container ID instead of the pod name. Leave out `uts` when the containers should look like separate machines, and leave out `ipc` when they must not share memory segments. Keep `net` whenever the containers talk over `localhost`, because that is the reason most pods exist.

## Limit the whole pod

`--memory` and `--cpus` on `podman pod create` set limits on the control group of the pod, which holds every container in it. `256m` means 256 megabytes, and `0.5` means half of one processor. The containers in the pod share these limits; one container can use the whole amount if the others are idle. Read the limits back:

```sh
podman pod inspect station --format '{{.MemoryLimit}} {{.CPUQuota}} {{.CPUPeriod}}'
```

```text
268435456 50000 100000
```

The memory limit is in bytes: 256 times 1024 times 1024. The processor limit is a quota of 50000 microseconds in every period of 100000 microseconds, which is half of one processor. When the containers of the pod together use more memory than the limit, the kernel stops a process in the pod with an out-of-memory kill.

Keep the pod: the next part adds containers to it. You can now decide what a pod shares and how much of the host it may use. What runs in the pod, and in which order, comes next.

## Common pitfalls

> [!WARNING]
> - `--share` without `+` replaces the default list; `--share pid` alone drops the shared network.
> - Without `uts` in the list, each container has its own host name.
> - Pod limits apply to all containers together, not to each one.
> - The shared namespaces and the limits are fixed when the pod is created.
