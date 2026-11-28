---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 142
title: "Event-Based I/O and Network I/O Path"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Event-Based I/O and Network I/O Path

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> Servers handling thousands of connections can't afford one blocked thread per socket. **Event-based I/O** uses a single thread (or a few) that asks the kernel **which sockets are ready** (`select`, `poll`, `epoll`, `kqueue`) and handles only those, in an **event loop**. Understanding the **network I/O path**, from the NIC through the kernel to the application, shows where time and copies are spent.

## Key Points

- `select`/`poll`: pass the full fd list every call, O(n) per call.
- `epoll` (Linux) / `kqueue` (BSD, macOS): register interest once, get only ready fds, O(ready).
- **Level-triggered** (notify while ready) vs **edge-triggered** (notify on change; must drain fully).
- Event loops power nginx, Node.js (libuv), Redis and Netty: the **reactor pattern**.
- `io_uring` (Linux): submission and completion ring buffers shared with the kernel; true async with few syscalls.
- Receive path: NIC → DMA into a ring buffer → interrupt / NAPI poll → driver → IP/TCP stack → socket receive buffer → app `read()` copies to user space.
- Optimisations: interrupt coalescing, RSS (multi-queue NICs), zero-copy (`sendfile`, `splice`), kernel bypass (DPDK).

## Example

```mermaid
flowchart LR
    NIC[NIC] -->|DMA| RB[(RX ring buffer)]
    RB -->|"IRQ / NAPI poll"| DRV[Driver]
    DRV --> STK[IP / TCP stack]
    STK --> SB[(Socket receive buffer)]
    SB -->|"epoll: fd ready"| EL[Event loop thread]
    EL -->|"read(): copy to user space"| APP[Application handler]
```

## Interview Questions

> [!question]- Why is epoll more scalable than select?
> select passes and scans the entire set of file descriptors on every call (O(n)) and has a size limit. epoll registers descriptors once in the kernel and returns only the ready ones, so the cost depends on the number of active connections.

> [!question]- Level-triggered vs edge-triggered epoll?
> Level-triggered reports a descriptor as long as it's ready (e.g. data remains unread). Edge-triggered reports only when its state changes, so the application must read until EAGAIN or it may miss data.

> [!question]- Describe the path of an incoming network packet to the application.
> The NIC DMAs the packet into a receive ring buffer and raises an interrupt (or is polled via NAPI); the driver passes it up the IP and TCP layers, which place the payload in the socket's receive buffer; the waiting process or event loop is notified, and read() copies the data into user space.

---
[[os-141-spooling-vs-buffering-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-143-booting-bios-vs-uefi-and-bootloader|Next →]]
