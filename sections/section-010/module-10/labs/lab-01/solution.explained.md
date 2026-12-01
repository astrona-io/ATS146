---
title: Why it works
order: 20
summary: Why a network you create can look up container names, and how bridge-146 finds cargo-146.
---
# Connect An Application To Its Database By Name — Why It Works

This page explains which Podman component does the work in each step.

## The network

`podman network create` writes a new network definition with the bridge driver. netavark, the network tool of Podman, creates the Linux bridge and the addresses when the first container joins. Every network you create has DNS turned on; only the default network `podman` has it turned off. That is why the task needs a network of your own: on the default network, `bridge-146` could not find `cargo-146` by name.

## The database

`--network starfleet-146` puts `cargo-146` on the network, and netavark gives it an address from the network's subnet. The PostgreSQL image refuses to start without `POSTGRES_PASSWORD`, which sets the password of the database administrator. `pg_isready` asks the database server whether it accepts connections.

## The application and the name lookup

When `bridge-146` joins the same network, Podman writes the gateway address of `starfleet-146` into its `/etc/resolv.conf`. On that address, `aardvark-dns` answers name lookups for every container on the network. `nc` asks for `cargo-146`, gets its current address and opens port 5432. `DB_HOST=cargo-146` is how a real application would get the host name of its database; because it is a name and not an address, it stays right when `cargo-146` is created again with a new address.

## How the checks work

The checks read `podman network inspect` and `podman inspect` as `student`, run `pg_isready` inside `cargo-146` and run `nc -z -w 3 cargo-146 5432` inside `bridge-146`. That last command uses the name, so it passes only when the name lookup works.
