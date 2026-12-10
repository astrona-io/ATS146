---
title: Why it works
order: 20
summary: How netavark builds the internal network and hands out the fixed address, and how aardvark-dns answers for the extra name.
---
# Build An Internal Network With A Fixed Cache Address — Why It Works

This page explains which Podman component does the work in each step.

## The network

`podman network create` writes the network definition. `--subnet` and `--gateway` replace the range that netavark, the network tool of Podman, would otherwise pick. `--internal` tells netavark to set up no route and no address translation to the host's network, so traffic from the containers cannot leave the bridge. DNS is not affected: every network you create has DNS turned on, and netavark starts `aardvark-dns` on the gateway address `10.146.0.1` when the first container joins.

## The fixed address and the extra name

`--ip 10.146.0.10` asks the IP address management of netavark for one address. It hands that address out only if it lies inside the subnet and no other container holds it. `--network-alias cache-146` adds a second name for the container on this network. Podman tells `aardvark-dns` about both names, `cargo-146` and `cache-146`.

## The name lookup

`bridge-146` joins the same network, so its `/etc/resolv.conf` points to `aardvark-dns` on the gateway. `nc` asks for `cache-146`, gets `10.146.0.10` and opens port 6379. The connection stays inside the bridge, so the internal setting does not block it.

## How the checks work

The checks read `podman network inspect` for the subnet, the gateway and the `internal` and `dns_enabled` fields, read `podman inspect` for the address and the aliases of `cargo-146`, and run `nc -z -w 3 cache-146 6379` inside `bridge-146`.
