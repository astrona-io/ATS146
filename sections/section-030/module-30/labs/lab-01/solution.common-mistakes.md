---
title: Common mistakes
order: 30
summary: The mistakes the checks reject, with the symptom and the fix for each.
---
# Prepare A Pod With An Init Container And Limits — Common Mistakes

These are the mistakes that make a check fail, with what you see and how to fix it.

## Adding the init container to a running pod

Symptom: `podman create --init-ctr` prints `Error: cannot add init-ctr to a running pod`.

Stop the pod with `podman pod stop station-146`, create the init container, and start the pod again.

## --share +net instead of --share net

Symptom: `pod` fails with "must share only the net namespace".

`+net` adds to the default list, so the pod also shares `ipc` and `uts`. Remove the pod with `podman pod rm -f station-146` and create it again with `--share net`.

## Limits on the containers instead of the pod

Symptom: `pod` fails with "must have a memory limit of 256m" or "must be limited to 0.5 processors".

The limits belong on `podman pod create`, not on `podman create`. Create the pod again with `--memory 256m --cpus 0.5`.

## --init-ctr once

Symptom: `init` fails with "Missing container init-146" after the pod started.

A `once` init container is removed after it ran. Stop the pod, create `init-146` again with `--init-ctr always`, and start the pod.

## The containers were started with podman run

Symptom: `init` fails with "must be an init container", or the file is missing when `cargo-146` starts.

`podman run` starts a container right away, before the pod order applies. Use `podman create` for both containers and start them with `podman pod start`.
