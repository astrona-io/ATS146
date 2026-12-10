---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Share The Process List Inside A Pod — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## --share pid without the plus sign

Symptom: `pod` fails with "must share exactly the ipc, net, pid and uts namespaces", and `nc` from `probe-146` gets no answer.

`--share pid` replaces the default list, so the pod shares only the PID namespace. Remove the pod with `podman pod rm -f outpost-146` and create it again with `--share +pid`.

## The default list

Symptom: `pod` fails, and `ps` in `probe-146` shows only its own processes.

A pod created without `--share` does not share the PID namespace. The shared list is fixed when the pod is created, so create it again.

## Containers outside the pod

Symptom: `members` fails with "must be in the pod outpost-146".

`--pod outpost-146` must be on `podman run`. Remove the container and run it again with the option.

## Using sudo

Symptom: every check fails with "Missing ...".

`sudo podman` creates the pod in root's store. Remove it with `sudo podman pod rm -f outpost-146` and run the commands as `student`.
