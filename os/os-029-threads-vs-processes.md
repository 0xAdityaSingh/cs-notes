---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 29
title: "Threads vs Processes"
difficulty: Basic
tags: [os, os-module-5]
status: todo
---
# Threads vs Processes

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> **Processes** are independent programs with their own address spaces; **threads** are execution paths that share one address space inside a process. Choose processes for **isolation and fault tolerance**, threads for **speed and easy data sharing**.

## Key Points

- Memory: processes have separate address spaces; threads share one.
- Creation and context switching: threads are much cheaper.
- Communication: processes need **IPC** (pipes, sockets, shared memory); threads just share variables.
- Fault isolation: a crashing process doesn't take down others; a crashing thread kills its process.
- Security: processes give stronger separation (e.g. Chrome runs each site in its own process).

## Example

| | Process | Thread |
|---|---|---|
| Address space | Own | Shared within process |
| Creation cost | High | Low |
| Context switch | Expensive (page tables, TLB) | Cheaper |
| Communication | IPC | Shared memory directly |
| Failure impact | Isolated | Whole process |

## Interview Questions

> [!question]- When would you use processes instead of threads?
> When you need isolation, so that a crash or security breach in one task can't affect others, or to run different programs. Examples: browser tab sandboxes, worker processes in servers.

> [!question]- Why is a thread context switch faster than a process switch?
> Threads of the same process share the address space, so there's no need to switch page tables or flush the TLB.

> [!question]- How do threads communicate compared with processes?
> Threads read and write shared memory directly (with synchronization). Processes must use IPC mechanisms provided by the OS.

---
[[os-028-threads-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-030-what-memory-is-shared-between-threads|Next →]]
