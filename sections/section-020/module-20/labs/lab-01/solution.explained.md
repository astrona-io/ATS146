---
title: Why it works
order: 20
summary: Why a rootless container needs a forwarder on the host, and which program Podman starts for each network mode.
---
# Follow Published Ports To Their Forwarders — Why It Works

This page explains which program holds each host port, and why.

## Why a forwarder exists

A normal user cannot change the firewall of the host, so Podman cannot route a host port into a rootless container the way it does for root. Instead it starts a program that runs as `student`, opens the host port like any server and copies each connection into the network namespace of the container.

## pasta mode

`relay-146` and `probe-146` were started without `--network`, so each uses `pasta`. Every such container gets its own `pasta` process, which builds the namespace of the container and opens each port that `-p` names, TCP and UDP. That is why `ss` shows `pasta` on host port 8146 and on UDP port 5146.

## Bridge mode

`beacon-146` is on the bridge network `starfleet-146`. Rootless bridge networks live in the rootless network namespace, which the host cannot reach directly. Podman starts one `rootlessport` process for the container; it listens on host port 8246 and passes each connection on to the container inside that namespace. That is why `ss` shows `rootlessport` on port 8246.

## How the checks work

The checks read `podman inspect` for the network mode and the port bindings of each container, fetch the nginx page on ports 8146 and 8246 as `student`, and run `sudo ss` to read the program that holds each host port. The file check compares each line of `forwarders-146.txt` with the port and the program name that `ss` shows.
