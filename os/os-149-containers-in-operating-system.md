---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 149
title: "Containers in Operating System"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Containers in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> A **container** is a group of ordinary processes that the kernel **isolates** so they see their own file system, process tree, network and hostname, and **limits** in how much CPU and memory they may use. Unlike a VM, a container has **no guest kernel**: all containers share the host's kernel.

## Key Points

- Built from kernel features: **namespaces** (what a process can see) + **cgroups** (what it can use) + a root file system.
- **Images** are stacks of read-only layers (OverlayFS); a container adds a thin writable layer on top.
- Start in milliseconds and use little memory, since no OS has to boot.
- Runtimes: Docker, containerd, CRI-O, Podman; low-level runtime `runc` creates the namespaces and cgroups.
- Orchestration at scale: Kubernetes.
- Security: a shared kernel means a kernel bug can break isolation; harden with seccomp, dropped capabilities, user namespaces, rootless containers.

## Example

```mermaid
flowchart TB
    subgraph Host["Host (one Linux kernel)"]
        C1["Container A: nginx (own PID, net, mount namespaces)"]
        C2["Container B: postgres (own PID, net, mount namespaces)"]
        K["Shared kernel: namespaces + cgroups + OverlayFS"]
    end
    C1 --> K
    C2 --> K
```

## Interview Questions

> [!question]- What is a container at the OS level?
> A set of normal processes running on the host kernel, isolated with namespaces, resource-limited with cgroups, and given their own root file system from an image.

> [!question]- Why do containers start faster than VMs?
> There's no guest OS to boot: starting a container just means creating namespaces and cgroups and starting a process.

> [!question]- What is a container image layer?
> A read-only file-system snapshot. Images are stacks of layers combined with a union file system like OverlayFS; containers add a writable layer on top, and identical layers are shared between images.

---
[[os-148-virtual-machines-and-hypervisors|← Prev]] · [[00-os-index|Operating Systems]] · [[os-150-containers-vs-virtual-machines|Next →]]
