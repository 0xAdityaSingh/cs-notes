---
course: Operating Systems
module: 4
module_name: "Kernel, OS Structures, and Advanced Scheduling"
order: 23
title: "Types of Kernel Structures"
difficulty: Core
tags: [os, os-module-4]
status: todo
---
# Types of Kernel Structures

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 4: Kernel, OS Structures, and Advanced Scheduling</span>

> [!abstract] Concept
> **Kernel structure** describes how OS services are organised. In a **monolithic** kernel everything runs in kernel space as one big program. A **microkernel** keeps only the bare minimum in the kernel and runs other services as user-space processes. **Hybrid** kernels mix the two, and **exokernels** expose hardware almost directly to applications.

## Key Points

- **Monolithic** (Linux, traditional UNIX): fast (direct function calls), but a bug in any driver can crash the kernel.
- **Microkernel** (MINIX, QNX, seL4): only IPC, scheduling and basic memory in the kernel; drivers and file systems in user space. More reliable and secure, slower due to message passing.
- **Hybrid** (Windows NT, macOS XNU): microkernel-like design with performance-critical parts in kernel space.
- **Layered:** OS built as layers, each using only the one below (easy to debug, can be slow).
- **Modular:** a monolithic core with **loadable kernel modules** (Linux `insmod`).
- **Exokernel:** minimal abstractions; applications manage resources through library OSes.

## Example

| | Monolithic | Microkernel |
|---|---|---|
| Services in kernel | All | Minimal (IPC, scheduling, memory) |
| Performance | High | Lower (message passing) |
| Reliability | A driver crash can crash the OS | Faulty service restarts on its own |
| Size | Large | Small |
| Examples | Linux | QNX, MINIX 3 |

## Interview Questions

> [!question]- Monolithic vs microkernel?
> A monolithic kernel runs all OS services in kernel space for speed; a microkernel runs only the essentials in kernel space and the rest as user-space servers communicating via IPC, trading speed for reliability and security.

> [!question]- Is Linux a monolithic kernel?
> Yes, but modular: it can load and unload kernel modules (like drivers) at runtime, which gives some of the flexibility of a microkernel.

> [!question]- What is a hybrid kernel?
> A kernel that follows a microkernel-style architecture but keeps some services, such as drivers or file systems, in kernel space for performance. Windows NT and macOS's XNU are examples.

---
[[os-022-types-of-operating-systems|← Prev]] · [[00-os-index|Operating Systems]] · [[os-024-why-os-schedulers-cant-implement-textbook-scheduling-algorithms|Next →]]
