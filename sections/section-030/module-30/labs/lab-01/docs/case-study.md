---
learning_objectives:
- Create a pod with a named infra container, selective sharing, limits and an init container
---
# Starting Environment

The machine is a Fedora Linux 45 virtual machine with SELinux in enforcing mode and Podman 6.1.3 installed. You are logged in as `student`, a normal user with a systemd user session. The image `docker.io/library/busybox:1.37.0` is in the container store of `student`. No pod, no container and no volume exists.
