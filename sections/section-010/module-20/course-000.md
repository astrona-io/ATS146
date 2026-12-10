# DNS, Internal Networks, Custom Subnets And Static IPs

A network that Podman creates for you picks its own address range, hands out addresses in any order and lets its containers reach the internet. That is fine for most applications. Some setups need more control: a firewall rule that expects one fixed address, an address range that must not clash with the office network, or a database that must never talk to the outside world.

This module sets the subnet, the gateway and the address range of a network, gives a container a fixed IP address and extra names, and builds an internal network that has no way out. It also changes the DNS servers a network uses and adds fixed host names to a container.

## What you will learn

After this module, you can:

- create a network with your own subnet, gateway and address range;
- give a container a fixed IP address with `--ip` and extra names with `--network-alias`;
- create an internal network with `--internal` and explain what it blocks and what still works;
- turn name lookups off with `--disable-dns`, set the DNS servers of a network with `--dns`, and add host names with `--add-host`.

## How the module is laid out

You start with **Custom Subnets And Static IPs**, which creates a network with a subnet you choose and places a container on a fixed address. **Internal Networks And DNS Settings** then cuts a network off from the outside and changes how its containers look up names. A graded lab follows right after it.

## Before you start

You should know how to create a network with `podman network create`, run a container on it with `--network`, and reach one container from another by its name. It helps to know that an IPv4 subnet such as `10.146.0.0/24` is a range of addresses, here `10.146.0.0` to `10.146.0.255`.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on and Podman 6.1.3 installed. You are logged in as `student`, a normal user. The images `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
