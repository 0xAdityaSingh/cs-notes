---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 11
title: "Context Switching in OS"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Context Switching in OS

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> A **context switch** is the CPU switching from one process (or thread) to another. The OS **saves** the current process's state (registers, program counter, etc.) into its PCB and **loads** the saved state of the next one. It's pure overhead: no useful work happens during the switch.

## Key Points

- Triggered by: a timer interrupt (time slice over), blocking I/O, a higher-priority process arriving, or a system call.
- Saved state: program counter, CPU registers, stack pointer, memory-management info.
- Switching **processes** may also flush the **TLB** and caches → expensive.
- Switching **threads** of the same process is cheaper (same address space).
- Typical cost: a few microseconds, plus the indirect cost of cold caches.
- Too-small time quanta → too many context switches → throughput drops.

## Example

```mermaid
sequenceDiagram
    participant P1
    participant OS
    participant P2
    P1->>OS: interrupt / system call
    OS->>OS: save P1 state into PCB1
    OS->>OS: load P2 state from PCB2
    OS->>P2: resume P2
```

## Interview Questions

> [!question]- What is a context switch?
> Saving the state of the currently running process into its PCB and restoring the state of another process so that it can run.

> [!question]- Why is context switching considered overhead?
> The CPU does no useful work for any process during the switch, and caches and TLB entries may become invalid, slowing the new process down.

> [!question]- Why is a thread switch cheaper than a process switch?
> Threads of the same process share the address space, so the OS doesn't need to switch page tables or flush the TLB; it only saves and restores registers and the stack pointer.

---
[[os-010-scheduling-queues-and-schedulers|← Prev]] · [[00-os-index|Operating Systems]] · [[os-012-cpu-scheduling-basics|Next →]]
