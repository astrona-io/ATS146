---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Publish The Web Front And Keep The Cache Private — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Host and container port swapped

Symptom: `published` fails with "must publish container port 80 on host port 8146".

`-p 80:8146` asks for host port 80, which a rootless container may not use, and container port 8146, where nginx does not listen. The host port comes first: `-p 8146:80`. Remove the container and run it again.

## Published on localhost only

Symptom: `published` fails with "must listen on every host address".

`-p 127.0.0.1:8146:80` listens on the loopback address only. The task asks for every host address, so use `-p 8146:80`.

## A published cache

Symptom: `private` fails with "must not publish any port on the host".

`-p 6379:6379` or `-P` on `beacon-146` publishes the cache. Run it again without them.

## A container on the wrong network

Symptom: a check fails with "must be on the network starfleet-146", or `private` fails with "does not answer by name".

Without `--network starfleet-146`, the container uses `pasta` and has no name on the network. Run it again with `--network starfleet-146`.

## The wrong port file

Symptom: `port-file` fails.

The file must be `~/ports-146.txt` and hold the output of `podman port bridge-146`, not `podman ps`. If you created `bridge-146` again after you saved the file, save the file again.
