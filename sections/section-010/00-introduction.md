# Networks

A real application is rarely one container. A web application talks to a database, and often to a cache as well. These containers must find each other by name, some of them must stay cut off from the internet, and when a connection fails you must find out why. Podman handles all of this with networks.

This section connects containers. You learn how Podman networks work and how containers on the same network find each other by name. Then you take control of the addresses and the name lookups of a network, and you learn a fixed order of checks for the day a connection does not work.

## What you will learn

The section moves from a first network to one you shape and repair yourself:

- **Networks.** The default network, your own networks, and how containers on a network find each other by name.
- **DNS, Internal Networks, Custom Subnets And Static IPs.** Choose the address range of a network, pin a container to one address, cut a network off from the outside and change how its containers look up names.
- **Troubleshoot Container Connectivity.** Check a broken connection step by step and repair the faults you find.

## How this section works

Every module has its own playground: a private Fedora Linux virtual machine with Podman installed, where you work as the normal user `student`. Start it from the first page of the module and keep it running while you read, because every page has commands to try.

When a page teaches a skill you can be graded on, a lab comes right after it. A lab gives you a short task on a fresh machine and checks your result. Each module ends with a summary and a short quiz.

## By the end of this section

You will be able to:

- create a network and let containers reach each other by name;
- explain why the default network has no name lookups;
- give a network your own subnet and a container a fixed address;
- build an internal network that has no way out;
- find and fix the common faults that stop a connection between containers.
