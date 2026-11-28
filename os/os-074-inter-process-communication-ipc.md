---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 74
title: "Inter-Process Communication (IPC)"
difficulty: Core
tags: [os, os-module-8]
status: todo
---
# Inter-Process Communication (IPC)

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> Processes have separate address spaces, so they need OS help to exchange data. **Inter-Process Communication (IPC)** covers the mechanisms for this. There are two basic models: **shared memory** (processes read and write a common region) and **message passing** (processes send and receive messages through the kernel).

## Key Points

- **Shared memory:** fastest (no kernel copy after setup) but needs explicit synchronization.
- **Message passing:** simpler and safer, works across machines, but every message goes through the kernel.
- Mechanisms: pipes, FIFOs, message queues, shared memory, memory-mapped files, signals, sockets, semaphores.
- Message passing can be **direct** (send to process P) or **indirect** (via mailboxes/ports), and **blocking** (synchronous) or **non-blocking** (asynchronous).
- Why IPC: information sharing, speeding up computation, modularity, convenience.

## Example

```mermaid
flowchart LR
    subgraph SM[Shared memory]
        A1[Process A] <--> S[(Shared region)]
        S <--> B1[Process B]
    end
    subgraph MP[Message passing]
        A2[Process A] -->|send| K[Kernel]
        K -->|receive| B2[Process B]
    end
```

## Interview Questions

> [!question]- What are the two fundamental models of IPC?
> Shared memory, where processes share a memory region and communicate by reading and writing it, and message passing, where processes exchange messages through the kernel.

> [!question]- Shared memory vs message passing, which is faster?
> Shared memory is faster for large or frequent data exchange because, after setup, there are no system calls or copies. Message passing involves the kernel for every message but is simpler and works across machines.

> [!question]- List common IPC mechanisms.
> Pipes, named pipes (FIFOs), message queues, shared memory, memory-mapped files, signals, sockets and semaphores.

---
[[os-073-daemon-processes|← Prev]] · [[00-os-index|Operating Systems]] · [[os-075-pipes-and-named-pipes|Next →]]
