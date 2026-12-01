---
learning_objectives:
- Publish a container port on the host and keep another container private
---
# Starting Environment

The machine is a Fedora Linux 45 virtual machine with SELinux in enforcing mode and Podman 6.1.3 installed. You are logged in as `student`, a normal user with a systemd user session. The images `docker.io/library/nginx:1.30.8-alpine` and `docker.io/valkey/valkey:9.2.1-alpine` are in the container store of `student`, and the network `starfleet-146` exists. No container exists.
