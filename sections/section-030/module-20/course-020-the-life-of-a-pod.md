# The Life Of A Pod

The point of a pod is that its containers live and die together. Instead of stopping `web` and `beacon` one by one, in the right order, you give one command to the pod. This part stops, starts and removes the `outpost` pod from the last part and explains the states a pod can be in.

## Stop and start the whole pod

`podman pod stop` stops every container of the pod:

```sh
podman pod stop outpost
podman pod ps --format '{{.Name}} {{.Status}}'
podman ps -a --filter pod=outpost --format '{{.Names}} {{.Status}}'
```

```text
outpost
outpost Exited
dd8fe2df4bdd-infra Exited (0) Less than a second ago
web Exited (0) 1 second ago
beacon Exited (0) Less than a second ago
```

The first line is the output of `podman pod stop`, which prints the name of the pod. The containers are stopped, not removed: their files and settings stay. `podman pod start` starts the infra container first and then the others:

```sh
podman pod start outpost
podman pod ps --format '{{.Name}} {{.Status}}'
```

```text
outpost
outpost Running
```

`podman pod restart` does both in one step.

## The states of a pod

The status of a pod sums up the states of its containers:

- `Created`: the pod exists, but nothing in it has started yet.
- `Running`: every container of the pod runs.
- `Degraded`: some containers run and others do not.
- `Exited`: no container of the pod runs.

Stop one container on its own and the pod is `Degraded`:

```sh
podman stop beacon
podman pod ps --format '{{.Name}} {{.Status}}'
```

```text
beacon
outpost Degraded
```

`Degraded` is a useful warning: part of the group is down. `podman pod start outpost` starts the stopped container again, and the pod is `Running` once more.

![Diagram: a pod moves from Created to Running with podman pod start or the first podman run --pod; podman pod stop takes it to Exited, and podman pod start back to Running; when only some containers run, the pod is Degraded](images/pod-states.svg)

## Remove the pod

`podman pod rm` removes the pod together with all its containers. A running pod cannot be removed this way:

```sh
podman pod rm outpost
```

```text
Error: not all containers could be removed from pod dd8fe2df4bdd8a688627d3885767f0692286f828074a1e441521d82181b12f59: removing pod containers. 3 errors occurred:
...
```

The output is shortened: each of the three errors says that a running container cannot be removed. Stop the pod first, or force it:

```sh
podman pod stop outpost
podman pod rm outpost
```

```text
outpost
dd8fe2df4bdd8a688627d3885767f0692286f828074a1e441521d82181b12f59
```

`podman pod rm` prints the full ID of each pod it removed. `podman pod rm -f outpost` stops and removes in one step. Afterwards `podman ps -a` no longer lists `web`, `beacon` or the infra container. `podman pod exists outpost` checks for a pod without output: its exit code is 0 when the pod exists and 1 when it does not.

## Pods and single containers together

A pod is useful when its containers share a life. When they do not, use a network instead. Both can be combined: `podman pod create --network starfleet` puts the whole pod on a network, where other containers find it by the pod name.
