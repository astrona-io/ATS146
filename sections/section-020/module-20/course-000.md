# How Rootless Ports Work

When root publishes a port, Podman can change the firewall rules of the host and send the traffic straight to the container. A normal user cannot change those rules. Still, `podman run -p 8080:80` works without root. Something on the host must take the connection and carry it into the container, and that something is a normal program that runs as you.

This module shows which program that is. A rootless container gets one of two port forwarders, depending on its network mode: `pasta` for a container in `pasta` mode, and `rootlessport` for a container on a bridge network. You find both on a running machine, see what each one listens on, and learn what that means for the addresses that clients see.

## What you will learn

After this module, you can:

- explain why a rootless container needs a port forwarder on the host;
- name the forwarder that holds a published port of a container in `pasta` mode and of a container on a bridge network;
- find the program that holds a host port with `ss`;
- publish a UDP port and explain what the rootless network namespace is.

## How the module is laid out

**Two Port Forwarders** publishes ports from containers in both network modes and follows each port to the program that holds it. A graded lab follows right after it. This module looks only at ports; the course Rootless Containers (ATS144) covers how `pasta` builds the network of a rootless container in more detail.

## Before you start

You should know how to publish a port with `-p`, how to read the mapping with `podman port`, and the difference between a bridge network and `pasta`.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on and Podman 6.1.3 installed. You are logged in as `student`, a normal user who may also use `sudo`. The images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/library/busybox:1.37.0` are already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
