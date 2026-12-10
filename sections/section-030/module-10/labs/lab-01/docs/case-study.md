---
learning_objectives:
- Create a pod that shares the PID namespace and check what its containers share
---
# Starting Environment

The machine is a Fedora Linux 45 virtual machine with SELinux in enforcing mode and Podman 6.1.3 installed. You are logged in as `student`, a normal user with a systemd user session. The images `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in the container store of `student`. No pod and no container exists.
