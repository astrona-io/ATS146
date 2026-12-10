---
learning_objectives:
- Build an internal network with a fixed subnet and a container on a fixed address
---
# Starting Environment

The machine is a Fedora Linux 45 virtual machine with SELinux in enforcing mode and Podman 6.1.3 installed. You are logged in as `student`, a normal user with a systemd user session. The images `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in the container store of `student`. Only the default network `podman` exists, and no container exists.
