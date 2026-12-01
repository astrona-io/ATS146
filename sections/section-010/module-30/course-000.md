# What Is A Pod?

Some containers belong so closely together that they should always run side by side: a web application and the small cache it talks to all the time, or a program and a helper that ships its logs. Starting them as separate containers works, but you have to keep them on the same network, start them in the right order and remove them together. A pod groups such containers into one unit.

Podman takes its name from the pod: it is short for "pod manager". The idea comes from Kubernetes, where the pod is the smallest unit you run. This module explains what a pod is, what its containers share, and what the extra container that every pod gets is for.

This module is reading only. It has no playground and no lab, so you can read it on any device.

## What you will learn

After this module, you can:

- explain what a pod is and why Kubernetes and Podman group containers into pods;
- explain which namespaces the containers of a pod share, and why they reach each other on `localhost`;
- explain what the infra container does and why a pod has one;
- explain why ports are published on the pod and not on a container in it.

## How the module is laid out

You start with **The Pod Idea**, which explains where pods come from and when containers belong in one. **What A Pod Shares** then looks inside a pod: the shared network, the infra container that holds it, and what stays separate.

## Before you start

You should know that a container is a process that the Linux kernel isolates with namespaces, and that a network namespace gives a container its own network interfaces, addresses and ports. You should also know how a port is published with `-p`.
