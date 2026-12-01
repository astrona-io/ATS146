# Networking And Pods

A real application is rarely one container. A web application talks to a database, and often to a cache as well. These containers must find each other, and the outside world must reach the one container that serves users, but not the others. Podman solves this with networks, published ports and pods.

This section connects containers. You learn how Podman networks work and how containers on the same network find each other by name. Then you publish one port to the host and keep the other services private. Last, you meet the pod: a group of containers that share one network namespace, the same idea that Kubernetes uses.

## What you will learn

The section moves from single containers on a network to groups of containers in a pod:

- **Networks.** The default network, your own networks, and how containers on a network find each other by name.
- **Ports And Common Setups.** Publish a container port on the host, read the mapping with `podman port`, and choose between the common network setups.
- **What Is A Pod?** What a pod is, what its containers share, and what the infra container does.
- **Working With Pods.** Create a pod, run containers in it, and stop, start and remove the whole group.

## How this section works

Three modules each have their own playground: a private Fedora Linux virtual machine with Podman installed, where you work as the normal user `student`. Start it from the first page of the module and keep it running while you read, because every page has commands to try. The module about the idea of a pod is reading only and ends with a quiz.

When a page teaches a skill you can be graded on, a lab comes right after it. A lab gives you a short task on a fresh machine and checks your result. Each module ends with a summary and a short quiz.

## By the end of this section

You will be able to:

- create a network and let containers reach each other by name;
- explain why the default network has no name lookups;
- publish a container port on the host and keep another container private;
- explain what a pod is and what its containers share;
- run an application and its cache together in one pod.
