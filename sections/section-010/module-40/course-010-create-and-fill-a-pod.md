# Create And Fill A Pod

A web application and its cache are a good pair for a pod: they always run together, the application talks to the cache all the time, and nobody else needs the cache. This part creates a pod for them, publishes the web port on the pod, and connects the two containers over `localhost`.

## Create the pod

`podman pod create` makes an empty pod. Ports belong to the pod, so publish them here, with the same `-p` you know from `podman run`:

```sh
podman pod create --name outpost -p 8146:80
```

```text
dd8fe2df4bdd8a688627d3885767f0692286f828074a1e441521d82181b12f59
```

Podman prints the full ID of the new pod. List your pods:

```sh
podman pod ps
```

```text
POD ID        NAME        STATUS      CREATED                 INFRA ID      # OF CONTAINERS
dd8fe2df4bdd  outpost     Created     Less than a second ago  6fb7c2875a3a  1
```

The pod is `Created`, not yet running, and it already holds one container: the infra container, whose short ID is in the `INFRA ID` column. The IDs differ on your machine.

## Run containers in the pod

`--pod` on `podman run` puts the new container into a pod. Starting a container in a pod starts the pod too:

```sh
podman run -d --pod outpost --name web docker.io/library/nginx:1.30.8-alpine
podman run -d --pod outpost --name beacon docker.io/valkey/valkey:9.2.1-alpine
podman pod ps
```

```text
POD ID        NAME        STATUS      CREATED        INFRA ID      # OF CONTAINERS
dd8fe2df4bdd  outpost     Running     2 seconds ago  6fb7c2875a3a  3
```

Three containers: the infra container, `web` and `beacon`. `podman ps --pod` adds the pod to each container line:

```sh
podman ps --pod
```

```text
CONTAINER ID  IMAGE                                  COMMAND               CREATED        STATUS        PORTS                           NAMES               POD ID        PODNAME
6fb7c2875a3a                                                               2 seconds ago  Up 2 seconds  0.0.0.0:8146->80/tcp            dd8fe2df4bdd-infra  dd8fe2df4bdd  outpost
51fcb48fe06a  docker.io/library/nginx:1.30.8-alpine  nginx -g daemon o...  2 seconds ago  Up 2 seconds  0.0.0.0:8146->80/tcp            web                 dd8fe2df4bdd  outpost
c498adc63cdc  docker.io/valkey/valkey:9.2.1-alpine   valkey-server         2 seconds ago  Up 2 seconds  0.0.0.0:8146->80/tcp, 6379/tcp  beacon              dd8fe2df4bdd  outpost
```

The infra container has no image and no command in this list: Podman builds it from a tiny file system that holds only `catatonit`. Every container shows the published port `0.0.0.0:8146->80/tcp`, because they all share the network namespace that owns it. `--filter pod=outpost` shows the containers of one pod only.

## Reach the pod and talk over localhost

The host reaches nginx through the port of the pod:

```sh
curl -s http://localhost:8146 | grep title
```

```text
<title>Welcome to nginx!</title>
```

Inside the pod, nginx reaches Valkey on `127.0.0.1`, with no network and no DNS name. The BusyBox tools in the nginx image include `nc`; send Valkey the `PING` command with it:

```sh
podman exec web sh -c 'printf "PING\r\n" | nc -w 2 127.0.0.1 6379'
```

```text
+PONG
```

`+PONG` is how Valkey answers `PING` over its network protocol. The containers also share the host name, which is the name of the pod:

```sh
podman exec beacon hostname
```

```text
outpost
```

`podman pod inspect` reports the state, the number of containers and the shared namespaces:

```sh
podman pod inspect outpost --format '{{.State}} {{.NumContainers}} {{.SharedNamespaces}}'
```

```text
Running 3 [ipc net uts]
```

![Diagram: host port 8146 forwards to port 80 of the pod outpost; inside it, web (nginx) reaches beacon (Valkey) at 127.0.0.1:6379; the infra container holds the shared network namespace](images/outpost-pod.svg)

## A container cannot bring its own port

A container that joins a pod cannot publish its own ports, because the pod owns the network:

```sh
podman run -d --pod outpost -p 9000:80 --name extra docker.io/library/nginx:1.30.8-alpine
```

```text
Error: invalid config provided: published or exposed ports must be defined when the pod is created: network cannot be configured when it is shared with a pod
```

Decide the ports when you create the pod. To change them later, create the pod again. Keep `outpost` for the next part.
