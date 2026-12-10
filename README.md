<p align="center">
  <a href="https://astrona.io/courses/podman">
    <img src="https://astrona.io/courses/podman/domains/ATS146.svg" alt="ATS146: Networking And Pods, part of the Podman Fundamentals course on Astrona" width="100%">
  </a>
</p>

# Podman Fundamentals - Networking And Pods (ATS146)

Learn to connect containers on their own networks, publish ports, and group containers into pods. This course is the fifth domain of Podman Fundamentals, the Astrona training path ATP027, and is 20% of the path. It is an Astrona course, not a certification.

You read how each idea works, try it in your own playground, and then prove it in a graded lab. Take the course on [Astrona](https://astrona.io/courses/podman).

## What you will learn

### Networks

**Networks.** Create and inspect networks, see why the default network has no name resolution, and let containers find each other by name with aardvark-dns.

- The Default Network And Your Own
- Containers Find Each Other By Name

**DNS, internal networks, custom subnets and static IPs.** Choose the subnet of a network, pin a container to a fixed address, cut a network off from the outside and change its DNS settings.

- Custom Subnets And Static IPs
- Internal Networks And DNS Settings

**Troubleshoot container connectivity.** Check a broken connection in a fixed order and repair the faults you find.

- A Connectivity Checklist
- Fix Common Faults

### Ports

**Ports and common setups.** Publish container ports with `-p`, read them with `podman port`, and choose between bridge, pasta, host and no network.

- Publish A Port
- Common Setups

**How rootless ports work.** The port forwarders `pasta` and `rootlessport`, finding the program behind a host port with `ss`, and UDP ports.

- Two Port Forwarders

### Pods

**What is a pod?** The Kubernetes pod idea, the namespaces a pod shares, `localhost` between containers, and the infra container.

- The Pod Idea
- What A Pod Shares

**Working with pods.** Create a pod with published ports, run containers in it, and stop, start and remove the whole group.

- Create And Fill A Pod
- The Life Of A Pod

**Infra container, init containers, selective namespace sharing, pod limits.** Name the infra container, choose what a pod shares, limit its memory and processor time, and run an init container first.

- Shape The Pod
- Init Containers

## How the course works

- **Reading pages** explain one idea at a time, with real commands and output.
- **Playgrounds** are private, ungraded Fedora Linux virtual machines (QEMU) with SELinux enforcing, for following along as the normal user `student`.
- **Labs** give you a short task in a fresh virtual machine and grade the result.
- **Knowledge checks** close each module with a short quiz, and a final quiz closes the course.

You start playgrounds and labs with the `astrona` CLI. Linux is the default host; on macOS and Windows, Podman runs inside a Linux virtual machine that `podman machine` manages.

## Contributing

Found a mistake or want to improve something? See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Created by Astrona.io. Course content is licensed under [CC BY-NC-SA 4.0](LICENSE-CONTENT), and code under [AGPL v3](LICENSE). See [NOTICE](NOTICE) for details.
