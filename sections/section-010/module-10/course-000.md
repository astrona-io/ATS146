# Networks

An application and its database run in two containers. The application needs an address to reach the database, and container IP addresses change every time a container is created again. Podman networks solve this: containers on the same network reach each other by name, and Podman keeps the names up to date.

This module lists and creates networks, reads their settings, and shows why the default network cannot look up container names while a network you create can. Then you connect an application container to a database container by name.

## What you will learn

After this module, you can:

- list, create and inspect networks with `podman network ls`, `create` and `inspect`;
- explain why the default network `podman` has no name lookups (DNS);
- run containers on a network of your own and reach one from the other by its name;
- attach a running container to a network and detach it again.

## How the module is laid out

You start with **The Default Network And Your Own**, which reads the settings of the default network and creates a new one. **Containers Find Each Other By Name** then runs a database and a client on that network and follows a name lookup. A graded lab follows right after it.

## Before you start

You should know how to run, list and remove containers with `podman run`, `podman ps` and `podman rm`, and how `podman exec` runs a command inside a running container. It helps to know that every computer on a network has an IP address and that DNS turns names into IP addresses.

## Your playground

Your playground is a Fedora Linux 45 virtual machine with SELinux turned on and Podman 6.1.3 installed. You are logged in as `student`, a normal user. The images `docker.io/library/postgres:18.7-alpine` and `docker.io/library/busybox:1.37.0` are already stored for `student`. Start your playground now and keep it running while you read:

<!-- astrona:playground -->
