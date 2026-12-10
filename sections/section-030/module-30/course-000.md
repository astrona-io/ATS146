# Infra Container, Init Containers, Selective Namespace Sharing, Pod Limits

A pod with default settings is fine for most work: it shares the network, `ipc` and `uts` namespaces, has an infra container with a generated name, and can use as much memory and processor time as the host gives it. Real applications often need more control. A setup step must finish before the application starts, one pod must not starve the others on the host, and some containers should share less than the default.

This module shapes a pod. You name its infra container, choose exactly which namespaces it shares, set a memory and processor limit for the whole pod, and add an init container that prepares data before the application starts.

## What you will learn

After this module, you can:

- name the infra container of a pod with `--infra-name` and find it in the container list;
- choose the shared namespaces of a pod with `--share` and see what changes when `uts` is not shared;
- limit the memory and processor time of a whole pod with `--memory` and `--cpus` and read the limits back;
- add an init container with `--init-ctr` and explain the difference between `always` and `once`.

## How the module is laid out

You start with **Shape The Pod**, which names the infra container, picks the shared namespaces and sets the limits of a pod. **Init Containers** then adds a container that runs to completion before the application starts. A graded lab follows right after it.

## Before you start

You should know how to create a pod, run containers in it and read its shared namespaces with `podman pod inspect`. You should also know what a named volume is and how to mount one with `-v`.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on and Podman 6.1.3 installed. You are logged in as `student`, a normal user. The image `docker.io/library/busybox:1.37.0` is already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
