---
learning_objectives:
- Find the port forwarder of a rootless container for each network mode
---
# Starting Environment

The machine is a Fedora Linux 45 virtual machine with SELinux in enforcing mode and Podman 6.1.3 installed. You are logged in as `student`, a normal user with a systemd user session who may use `sudo`. The images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/library/busybox:1.37.0` are in the container store of `student`. Only the default network `podman` exists, and no container exists.
