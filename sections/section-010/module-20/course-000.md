# Ports And Common Setups

A container on a network can talk to other containers, but nobody outside reaches it yet: not a web browser on the host, and not a user on another computer. To let them in, you publish a port: Podman forwards traffic from a port on the host to a port in the container. Publishing is a choice you make per container, and the safe default is to publish as little as possible.

This module publishes a web server on a host port, reads the mapping with `podman port`, and limits who can connect. Then it compares the network setups a container can use and builds the most common one: a front service that the host reaches, with a private service behind it.

## What you will learn

After this module, you can:

- publish a container port on the host with `-p` and read the mapping with `podman port`;
- bind a published port to one host address, or let Podman choose the host port;
- explain why a rootless container cannot publish a port below 1024;
- choose between a bridge network, `pasta`, the host network and no network;
- publish one service and keep another private on the same network.

## How the module is laid out

You start with **Publish A Port**, which forwards a host port to an nginx web server and reads the result. **Common Setups** then compares the network setups and builds a front service with a private cache behind it. A graded lab follows right after it.

## Before you start

You should know how to create a network and how containers on it reach each other by name. It helps to know that a port is a number from 1 to 65535 that picks one program on a computer, and that `curl` fetches a web page in the terminal.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on and Podman 6.1.3 installed. You are logged in as `student`, a normal user. The images `docker.io/library/nginx:1.30.8-alpine`, `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
