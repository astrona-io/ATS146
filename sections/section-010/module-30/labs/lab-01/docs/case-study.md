---
learning_objectives:
- Find and fix connectivity faults between containers and on a published port
---
# Starting Environment

The machine is a Fedora Linux 45 virtual machine with SELinux in enforcing mode and Podman 6.1.3 installed. You are logged in as `student`, a normal user with a systemd user session. The images `docker.io/library/nginx:1.30.8-alpine`, `docker.io/valkey/valkey:9.2.1-alpine` and `docker.io/library/busybox:1.37.0` are in the container store of `student`. The network `starfleet-146` and the running containers `cargo-146`, `bridge-146` and `web-146` already exist, and none of the connections between them works.
