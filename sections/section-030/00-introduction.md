# Pods

Some containers belong so closely together that they should always run side by side, start together and stop together. A pod groups them into one unit that shares a network, so its containers reach each other on `localhost`. The idea comes from Kubernetes, and Podman takes its name from it.

This section builds pods. You learn what a pod is and what its containers share, then run an application and its cache together in one pod. Last, you shape a pod yourself: you choose what it shares, set limits for the whole group and add an init container that prepares data before the application starts.

## What you will learn

The section moves from the idea of a pod to a pod you shape yourself:

- **What Is A Pod?** What a pod is, what its containers share, and what the infra container does.
- **Working With Pods.** Create a pod, run containers in it, and stop, start and remove the whole group.
- **Infra Container, Init Containers, Selective Namespace Sharing, Pod Limits.** Name the infra container, choose the shared namespaces, limit the pod and run an init container first.

## How this section works

Every module has its own playground: a private Fedora Linux virtual machine with Podman installed, where you work as the normal user `student`. Start it from the first page of the module and keep it running while you read, because every page has commands to try.

When a page teaches a skill you can be graded on, a lab comes right after it. A lab gives you a short task on a fresh machine and checks your result. Each module ends with a summary and a short quiz.

## By the end of this section

You will be able to:

- explain what a pod is and what its containers share;
- run an application and its cache together in one pod;
- add the PID namespace to a pod, or share only the network;
- limit the memory and processor time of a pod;
- run an init container before the application starts.
