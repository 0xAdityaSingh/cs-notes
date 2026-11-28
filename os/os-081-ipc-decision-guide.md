---
course: Operating Systems
module: 8
module_name: "System Calls and Inter-Process Communication"
order: 81
title: "IPC Decision Guide"
difficulty: Pro
tags: [os, os-module-8]
status: todo
---
# IPC Decision Guide

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 8: System Calls and Inter-Process Communication</span>

> [!abstract] Concept
> Each IPC mechanism has a sweet spot. Choose based on whether the processes are **related**, on the **same machine**, how **much data** moves, whether you need **message boundaries**, and how much **synchronization** you want to manage yourself.

## Key Points

- **Parent ↔ child, simple stream:** anonymous pipe.
- **Unrelated local processes, stream:** named pipe (FIFO) or UNIX domain socket.
- **Discrete messages with priority, decoupled timing:** message queue.
- **Large data, highest speed:** shared memory or `mmap` (+ your own synchronization).
- **Event notification only (no data):** signals (or eventfd).
- **Across machines, or local request/response:** sockets (TCP/UDP, or UNIX domain locally).
- **Coordinating access, not moving data:** semaphores / mutexes in shared memory.

## Example

```mermaid
flowchart TD
    A{Same machine?} -->|No| S[Sockets: TCP / UDP]
    A -->|Yes| B{Just notify an event?}
    B -->|Yes| SIG[Signals]
    B -->|No| C{Large data, need max speed?}
    C -->|Yes| SHM[Shared memory / mmap + sync]
    C -->|No| D{Need message boundaries or priorities?}
    D -->|Yes| MQ[Message queue]
    D -->|No| E{Related processes?}
    E -->|Yes| P[Anonymous pipe]
    E -->|No| F[FIFO or UNIX domain socket]
```

## Interview Questions

> [!question]- Which IPC would you use to send a 1 GB dataset between two local processes?
> Shared memory (or a shared mmap of a file): it avoids copying the data through the kernel. Pair it with a semaphore or mutex for coordination.

> [!question]- Which IPC works between machines?
> Sockets (TCP or UDP). The other mechanisms are local to one host.

> [!question]- Pipe vs UNIX domain socket?
> Both are local byte streams, but UNIX domain sockets are bidirectional, can be connected by unrelated processes by path, support datagrams, and can pass file descriptors and credentials.

---
[[os-080-sockets-in-operating-systems|← Prev]] · [[00-os-index|Operating Systems]] · [[os-082-address-space-in-operating-system|Next →]]
