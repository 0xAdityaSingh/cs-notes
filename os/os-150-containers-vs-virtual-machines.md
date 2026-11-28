---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 150
title: "Containers vs Virtual Machines"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Containers vs Virtual Machines

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> **VMs virtualize hardware**: each VM runs a full guest OS on a hypervisor. **Containers virtualize the operating system**: they're isolated processes sharing the host kernel. Containers are lighter and faster; VMs give stronger isolation and can run a different OS.

## Key Points

- **Kernel:** each VM has its own; all containers share the host's.
- **Startup:** VMs take seconds to minutes; containers take milliseconds.
- **Size:** VM images are GBs; container images are often MBs.
- **Isolation:** VMs have a hardware-enforced boundary (smaller attack surface); containers rely on kernel features.
- **OS flexibility:** a VM can run Windows on a Linux host; a Linux container needs a Linux kernel.
- Common hybrid: containers inside VMs (cloud Kubernetes nodes), or micro-VMs like **Firecracker** and **Kata Containers** for VM isolation with container speed.

## Example

| | Virtual machine | Container |
|---|---|---|
| Virtualizes | Hardware | OS (kernel features) |
| Guest kernel | Yes, one per VM | No, shared host kernel |
| Startup time | Seconds to minutes | Milliseconds |
| Image size | GBs | MBs |
| Isolation | Strong (hypervisor) | Weaker (namespaces, cgroups) |
| Density per host | Tens | Hundreds to thousands |
| Different OS than host | Yes | No (same kernel type) |

## Interview Questions

> [!question]- Main difference between containers and VMs?
> A VM emulates hardware and runs its own guest kernel on a hypervisor; a container is an isolated group of processes sharing the host kernel. Containers are lighter and faster; VMs isolate more strongly.

> [!question]- Can you run a Windows container on a Linux host?
> Not natively: containers share the host kernel, so Windows containers need a Windows kernel. Docker Desktop runs Linux containers on Mac and Windows by starting a lightweight Linux VM.

> [!question]- When would you choose a VM over a container?
> When you need strong isolation between untrusted tenants, a different OS or kernel version, or kernel-level customisation.

---
[[os-149-containers-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-151-namespaces-and-cgroups|Next →]]
