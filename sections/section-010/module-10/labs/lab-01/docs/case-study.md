---
learning_objectives:
- Create a network and let containers reach each other by name
---
# Starting Environment

The machine is a Fedora Linux 45 virtual machine with SELinux in enforcing mode and Podman 6.1.3 installed. You are logged in as `student`, a normal user with a systemd user session. The images `docker.io/library/postgres:18.7-alpine` and `docker.io/library/busybox:1.37.0` are in the container store of `student`. Only the default network `podman` exists, and no container exists.
