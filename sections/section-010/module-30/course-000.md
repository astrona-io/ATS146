# Troubleshoot Container Connectivity

Sooner or later a container cannot reach another one, or a browser on the host gets no answer from a published port. The error message rarely names the cause. `bad address`, `Connection refused` and `Connection reset by peer` can each come from several different mistakes, and guessing wastes time.

This module turns the problem into a short list of questions that you check in a fixed order: can the name be looked up, are both containers on the same network, does the server listen on the port you expect, and does the published port point to that port. Each question has one command that answers it. Then it fixes the faults that the checks find most often.

## What you will learn

After this module, you can:

- check a connection between containers step by step with `nc`, `podman inspect` and `podman network inspect`;
- tell a name lookup fault from a network fault and from a port fault by the error message;
- check which port a server listens on inside a container and which host port points to it;
- fix a network without DNS, a container on the wrong network and a published port that points to the wrong container port.

## How the module is laid out

You start with **A Connectivity Checklist**, which builds a small broken setup and runs each check against it. **Fix Common Faults** then repairs each fault the checklist found. A graded troubleshooting lab follows right after it.

## Before you start

You should know how to create a network, run containers on it, reach one container from another by name, and publish a port with `-p`. You should also be able to run a command inside a running container with `podman exec`.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on and Podman 6.1.3 installed. You are logged in as `student`, a normal user. The images `docker.io/library/nginx:1.30.8-alpine`, `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
