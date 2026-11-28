---
course: Operating Systems
module: 14
module_name: "OS Security, Virtualization, Containers, and Interview Revision"
order: 148
title: "Virtual Machines and Hypervisors"
difficulty: 
tags: [os, os-module-14]
status: todo
---
# Virtual Machines and Hypervisors

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 14: OS Security, Virtualization, Containers, and Interview Revision</span>

> [!abstract] Concept
> A **virtual machine (VM)** is a software emulation of a full computer that runs its own **guest OS**. The **hypervisor** (virtual machine monitor) creates and runs VMs, sharing the physical CPU, memory and devices among them while keeping each one isolated.

## Key Points

- **Type 1 (bare-metal):** the hypervisor runs directly on the hardware: VMware ESXi, Xen, Microsoft Hyper-V, KVM (part of Linux).
- **Type 2 (hosted):** the hypervisor runs as an application on a host OS: VirtualBox, VMware Workstation, Parallels.
- **Hardware-assisted virtualization** (Intel VT-x, AMD-V) lets guest kernels run at full speed and traps sensitive instructions to the hypervisor.
- Memory virtualization uses **nested / extended page tables** (EPT, NPT): guest virtual → guest physical → host physical.
- **Paravirtualization:** the guest knows it's virtualized and uses efficient drivers (virtio).
- Benefits: strong isolation, running different OSes, snapshots, live migration, consolidating servers.

## Example

```mermaid
flowchart TB
    subgraph T1["Type 1 (bare metal)"]
        direction TB
        A1["VM: App + Guest OS"] --- H1[Hypervisor] --- HW1[Hardware]
    end
    subgraph T2["Type 2 (hosted)"]
        direction TB
        A2["VM: App + Guest OS"] --- H2[Hypervisor app] --- OS2[Host OS] --- HW2[Hardware]
    end
```

## Interview Questions

> [!question]- Type 1 vs Type 2 hypervisor?
> A Type 1 hypervisor runs directly on the hardware and is used in data centres for performance and isolation (ESXi, Xen, KVM). A Type 2 hypervisor runs on top of a host OS like a normal application (VirtualBox), which is convenient for desktops but adds overhead.

> [!question]- What does hardware-assisted virtualization provide?
> CPU support (VT-x / AMD-V) for running guest code directly while trapping privileged operations to the hypervisor, plus nested page tables, removing the need for slow binary translation.

> [!question]- What is live migration?
> Moving a running VM to another physical host with almost no downtime, by copying its memory pages over while it runs and then briefly pausing to transfer the remaining dirty pages and CPU state.

---
[[os-147-common-os-security-risks|← Prev]] · [[00-os-index|Operating Systems]] · [[os-149-containers-in-operating-system|Next →]]
