---
title: Why it works
order: 20
summary: Why each fault stops the connection, and why each repair means creating the object again.
---
# Repair A Broken Container Setup — Why It Works

This page explains each fault and why the repair works.

## The network without DNS

The network was created with `--disable-dns`, so netavark started no `aardvark-dns` for it and no component could turn the name `cargo-146` into an address. The DNS setting is stored when the network is created and `podman network update` cannot change it. `podman network rm -f` removes the network and every container on it; the new network has DNS on, as every network you create has by default.

## The client on pasta

`bridge-146` was started without `--network`. A rootless container without `--network` uses `pasta`, which shares the address of the host and has no lookups for container names. `podman network connect` works only for containers in bridge mode, so the container must be created again with `--network starfleet-146`. Then its `/etc/resolv.conf` points to `aardvark-dns`, which answers for `cargo-146`.

## The wrong container port

`-p 127.0.0.1:8146:8080` sent host port 8146 to container port 8080, where nothing listens. The forwarder on the host accepted the connection, found no program on the other side and reset it. nginx in this image listens on port 80, which `netstat -tln` inside the container shows. Published ports are fixed when the container is created, so the container is created again with `-p 127.0.0.1:8146:80`.

## How the checks work

The checks read `podman network inspect` for the DNS setting, read `podman inspect` for the networks and the port bindings of each container, run `nc -z -w 3 cargo-146 6379` inside `bridge-146`, and fetch `http://127.0.0.1:8146/` as `student` on the machine.
