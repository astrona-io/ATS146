---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Repair A Broken Container Setup — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Trying to update the network

Symptom: `dns` keeps failing with "must have DNS turned on".

`podman network update` changes only the list of DNS servers. Remove the network with `podman network rm -f starfleet-146` and create it again without `--disable-dns`.

## Forgetting the cache after removing the network

Symptom: `dns` fails with "Missing container cargo-146".

`podman network rm -f` also removes the containers on the network. Run `cargo-146` again on the new network.

## Connecting the client instead of creating it again

Symptom: `podman network connect` prints `Error: "pasta" is not supported: invalid network mode`, and `by-name` fails.

Remove `bridge-146` and run it again with `--network starfleet-146`.

## Changing the host port instead of the container port

Symptom: `published` fails with "must publish container port 80 on 127.0.0.1:8146".

The host side `127.0.0.1:8146` was right. Only the container side must change, from 8080 to 80.

## Publishing on every address

Symptom: `published` fails with "must publish container port 80 on 127.0.0.1:8146" although the page loads.

`-p 8146:80` listens on every host address. Keep `127.0.0.1:` in front of the host port.

## Using sudo

Symptom: every check fails, and `sudo podman ps` shows the new containers.

`sudo podman` works in root's store. Remove those objects with `sudo podman rm -f` and `sudo podman network rm`, and run the commands as `student`.
