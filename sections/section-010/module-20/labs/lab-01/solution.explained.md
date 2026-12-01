---
title: Why it works
order: 20
summary: How -p forwards a host port into the container, and why a container without -p stays private.
---
# Publish The Web Front And Keep The Cache Private — Why It Works

This page explains which Podman component does the work in each step.

## Publishing the front

`-p 8146:80` tells Podman to listen on host port 8146 and forward each connection to port 80 in `bridge-146`. For a rootless container on a bridge network, a helper process of Podman (rootlessport) holds the host port and passes connections into the rootless network namespace, where netavark set up the bridge. The host port is 8146 and not 80, because a normal user may not listen on ports below 1024. Without a host address in front, Podman listens on every host address, `0.0.0.0`.

## Keeping the cache private

`beacon-146` has no `-p`, so nothing on the host forwards to it. The `PORTS` column shows `6379/tcp` only because the Valkey image declares the port with `EXPOSE`; that declaration publishes nothing. The host has no route into a rootless bridge network, so the cache is reachable only from containers on `starfleet-146`, which find it by name through `aardvark-dns`.

## The port file

`podman port bridge-146` reads the port mappings Podman stored for the container and prints one line per published port, container side first: `80/tcp -> 0.0.0.0:8146`. The shell's `>` saves that line.

## How the checks work

The checks read `podman inspect` as `student`: the image, the network, and `HostConfig.PortBindings`, which holds the published ports. `published` also fetches `http://127.0.0.1:8146/` with `curl` as `student`. `private` starts a short-lived Valkey client on `starfleet-146` and expects `PONG` from `beacon-146`. `port-file` compares your file with a fresh `podman port bridge-146`.
