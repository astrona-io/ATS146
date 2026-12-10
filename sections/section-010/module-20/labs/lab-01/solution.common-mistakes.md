---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Build An Internal Network With A Fixed Cache Address — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## A network without --internal

Symptom: `network` fails with "must be an internal network".

The internal setting is fixed when the network is created. Remove the containers on it, remove the network with `podman network rm deepspace-146`, and create it again with `--internal`.

## The wrong subnet or gateway

Symptom: `network` fails with "must use the subnet 10.146.0.0/24 with the gateway 10.146.0.1".

Create the network again with both `--subnet 10.146.0.0/24` and `--gateway 10.146.0.1`.

## DNS turned off

Symptom: `network` fails with "must have DNS turned on", and `by-alias` fails because `nc` prints `bad address`.

`--disable-dns` removes name lookups. Create the network again without it.

## The address or the name missing

Symptom: `cache` fails with "must have the address 10.146.0.10" or "must have the extra name cache-146".

Both are set when the container is created. Remove `cargo-146` with `podman rm -f cargo-146` and run it again with `--ip 10.146.0.10 --network-alias cache-146`.

## The address is already taken

Symptom: `podman run` fails with `IPAM error: requested ip address 10.146.0.10 is already allocated`.

Another container on the network holds the address, often an old copy of `cargo-146`. Remove it first.

## Using sudo

Symptom: every check fails with "Missing ...".

`sudo podman` creates the objects in root's store. Remove them with `sudo podman rm -f` and `sudo podman network rm`, then run the commands again as `student`.
