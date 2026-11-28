---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 77
title: "Shared Memory"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Shared Memory

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> **Shared memory** lets multiple processes **map the same physical memory** into their address spaces. Once set up, they communicate by ordinary reads and writes, with **no kernel involvement per message**, which makes it the **fastest IPC**. The price is that processes must synchronize access themselves.

## Key Points

- POSIX: `shm_open` → `ftruncate` → `mmap(MAP_SHARED)`; System V: `shmget`, `shmat`, `shmdt`.
- Zero-copy: data isn't copied through the kernel.
- Needs synchronization: semaphores, mutexes placed in the shared region (`PTHREAD_PROCESS_SHARED`) or atomics.
- The segment may be mapped at **different virtual addresses** in each process, so store offsets, not pointers.
- Used by databases (e.g. PostgreSQL shared buffers), browsers and high-frequency trading systems.

## Example

```mermaid
flowchart LR
    subgraph PA[Process A address space]
        VA[virtual page 0x7f00]
    end
    subgraph PB[Process B address space]
        VB[virtual page 0x5a00]
    end
    VA --> F[(Same physical frame)]
    VB --> F
```

## Interview Questions

> [!question]- Why is shared memory the fastest IPC?
> After setup, processes access the shared region directly with normal memory operations, with no system calls or data copies through the kernel.

> [!question]- What is the main challenge with shared memory?
> Synchronization: processes must coordinate access (with semaphores, mutexes or atomics) to avoid race conditions.

> [!question]- Why shouldn't you store raw pointers in shared memory?
> The segment can be mapped at different virtual addresses in each process, so a pointer valid in one process may point elsewhere in another. Use offsets instead.

---
[[os-076-message-queues|← Prev]] · [[00-os-index|Operating Systems]] · [[os-078-memory-mapped-files-and-mmap|Next →]]
