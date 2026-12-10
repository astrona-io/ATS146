# The Pod Idea

A container runs one main program. That is a good rule, because each program then gets its own image, its own updates and its own logs. But some programs are not useful alone. A web application may need a cache right next to it; a program may need a helper that renews a certificate or forwards its logs. These programs are separate, but they live and die together.

## A pod is a group that shares a machine view

A pod is a group of one or more containers that Podman creates, starts, stops and removes as one unit. The containers of a pod share some Linux namespaces, most importantly the network namespace. To the programs inside, it looks almost as if they ran on one small machine: they share one network address and reach each other on `localhost`. Each container still has its own image, its own files and its own main program.

Compare the two ways to run a web application with its cache:

| | Two containers on a network | Two containers in one pod |
| --- | --- | --- |
| Address | one address per container | one address for the whole pod |
| How the application finds the cache | by container name, through DNS | on `localhost` (`127.0.0.1`) |
| Published ports | on each container with `-p` | on the pod, once |
| Start, stop, remove | each container on its own | the whole pod with one command |

## Where the idea comes from

Kubernetes, the most widely used system for running containers on many machines, never runs a single container directly. Its smallest unit is the pod. Kubernetes places all containers of a pod on the same machine, gives the pod one IP address and lets the containers talk over `localhost`. A container that helps the main container of a pod is often called a sidecar.

Podman uses the same model on a single machine. That makes a Podman pod a good place to try out a group of containers before it runs in Kubernetes: `podman kube generate` can describe a pod in the YAML format of Kubernetes, and `podman kube play` can run such YAML with Podman.

## When containers belong in one pod

Put containers in one pod when they:

- must always run together and on the same machine;
- talk to each other a lot and are meant to be reached only by each other;
- are started, stopped and removed together.

Keep them in separate containers or pods when they scale on their own, for example a database that many web applications share, or when one of them must keep running while the other is replaced. A database usually gets its own container, reached by name over a network, so that it can outlive any single application.

![Diagram: on the left, two containers on a network, each with its own address, reach each other by name; on the right, a pod with an infra container and two containers that share one network namespace, one address and one set of ports, and reach each other on localhost](images/pod-vs-containers.svg)
