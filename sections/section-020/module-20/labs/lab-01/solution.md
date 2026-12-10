---
title: Terminal walkthrough
order: 10
summary: Publish ports from containers in pasta mode and on a bridge network, then find the program that holds each host port with ss.
---
# Follow Published Ports To Their Forwarders — Solution

You solve this lab with one network, three containers and one file. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check below turns green as you finish its task.

## Step 1: look at the starting state

```sh
podman ps -a
podman network ls
```

No container exists and only the network `podman` exists. Every check fails at this point.

## Step 2: publish a port in pasta mode (check `pasta`)

```sh
podman run -d --name relay-146 -p 127.0.0.1:8146:80 docker.io/library/nginx:1.30.8-alpine
podman port relay-146
```

```text
80/tcp -> 127.0.0.1:8146
```

Without `--network`, a rootless container uses `pasta`. The check `pasta` passes.

## Step 3: publish a port on a bridge network (check `bridge`)

```sh
podman network create starfleet-146
podman run -d --name beacon-146 --network starfleet-146 -p 8246:80 docker.io/library/nginx:1.30.8-alpine
podman port beacon-146
```

```text
starfleet-146
80/tcp -> 0.0.0.0:8246
```

The second command prints the container ID before these lines. The check `bridge` passes.

## Step 4: publish a UDP port (check `udp`)

```sh
podman run -d --name probe-146 -p 5146:5146/udp docker.io/library/busybox:1.37.0 sleep infinity
podman ps --format '{{.Names}} {{.Ports}}'
```

The line of `probe-146` shows `0.0.0.0:5146->5146/udp`. The check `udp` passes.

## Step 5: name the forwarders (check `file`)

List the TCP sockets that listen, with their programs:

```sh
sudo ss -tlnp
```

Find the lines for ports 8146 and 8246. The program name is the first quoted word after `users:((`: `pasta` for port 8146 and `rootlessport` for port 8246. On some machines `pasta` shows with a suffix, such as `pasta.avx2`; write the name exactly as `ss` shows it. Then write the file:

```sh
printf '8146 pasta\n8246 rootlessport\n' > ~/forwarders-146.txt
cat ~/forwarders-146.txt
```

The check `file` passes.

## Step 6: submit

When `astrona submit --watch` shows every check passing, stop it and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

```sh
astrona submit --watch
```
