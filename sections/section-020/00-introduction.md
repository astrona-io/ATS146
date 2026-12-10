# Ports

A container on a network can talk to other containers, but nobody outside reaches it yet: not a web browser on the host, and not a user on another computer. To let them in, you publish a port. Podman then forwards traffic from a port on the host to a port in the container.

This section publishes ports. You publish a web server on the host, read the mapping, limit who can connect and compare the network setups a container can use. Then you look underneath: a rootless container cannot change the firewall of the host, so a small program that runs as you carries each connection into the container. You find that program for each network mode.

## What you will learn

The section moves from publishing a port to how the port reaches the container:

- **Ports And Common Setups.** Publish a container port on the host, read the mapping with `podman port`, and choose between the common network setups.
- **How Rootless Ports Work.** The port forwarders `pasta` and `rootlessport`, how to find the program behind a host port, and how to publish a UDP port.

## How this section works

Every module has its own playground: a private Fedora Linux virtual machine with Podman installed, where you work as the normal user `student`. Start it from the first page of the module and keep it running while you read, because every page has commands to try.

When a page teaches a skill you can be graded on, a lab comes right after it. A lab gives you a short task on a fresh machine and checks your result. Each module ends with a summary and a short quiz.

## By the end of this section

You will be able to:

- publish a container port on the host and keep another container private;
- choose between a bridge network, `pasta`, the host network and no network;
- name the program that holds a published port of a rootless container;
- publish a UDP port.
