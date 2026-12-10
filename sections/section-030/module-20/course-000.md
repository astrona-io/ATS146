# Working With Pods

A pod groups containers that run together and share one network. Knowing the idea is the first half; the second half is the commands. Podman has a `podman pod` command for the pod itself, and the option `--pod` on `podman run` puts a container into a pod.

This module creates a pod with a published port, runs a web server and its cache in it, and shows that they talk over `localhost`. Then it stops, starts and removes the whole group with one command each.

## What you will learn

After this module, you can:

- create a pod and publish its ports with `podman pod create -p`;
- run containers in a pod with `podman run --pod`;
- list pods with `podman pod ps` and the containers of a pod with `podman ps --pod`;
- stop, start and remove a pod with `podman pod stop`, `start` and `rm`, and read its state.

## How the module is laid out

You start with **Create And Fill A Pod**, which builds a pod with nginx and Valkey and connects them over `localhost`. A graded lab follows right after it. **The Life Of A Pod** then stops, starts and removes the pod and explains its states.

## Before you start

You should know what a pod is, what its containers share and what the infra container does. You should also know how to publish a port with `-p` and read it with `podman port`.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on and Podman 6.1.3 installed. You are logged in as `student`, a normal user. The images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/valkey/valkey:9.2.1-alpine` are already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
