---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 140
title: "Polling vs Interrupts and Blocking vs Non-Blocking I/O"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Polling vs Interrupts and Blocking vs Non-Blocking I/O

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> Two separate choices shape I/O. **Polling vs interrupts** is about how the CPU **learns that a device is ready**: by repeatedly checking a status register, or by being notified. **Blocking vs non-blocking** is about what a **system call does when data isn't ready**: put the caller to sleep, or return immediately so it can do something else.

## Key Points

- **Polling (busy waiting):** low latency when the device is fast or the event is imminent; wastes CPU otherwise.
- **Interrupts:** CPU-efficient for infrequent events; overhead per interrupt (context save, handler).
- High-speed devices (NVMe, 100 GbE NICs) often use **hybrid**: interrupt first, then poll while traffic is high (Linux NAPI, io_uring SQPOLL).
- **Blocking I/O:** `read()` sleeps until data arrives. Simple code; one thread per waiting I/O.
- **Non-blocking I/O:** `read()` returns `EAGAIN` immediately if no data; used with `select/poll/epoll`.
- **Asynchronous I/O:** submit a request and get notified on completion (`io_uring`, Windows IOCP, POSIX AIO).

## Example

| | Polling | Interrupts |
|---|---|---|
| How readiness is detected | CPU checks status repeatedly | Device signals the CPU |
| CPU usage while waiting | High (busy wait) | Low (CPU does other work) |
| Latency | Very low | Slightly higher (handler overhead) |
| Best for | Very fast devices, high event rates | Slow or infrequent events |

| | Blocking | Non-blocking | Asynchronous |
|---|---|---|---|
| If data isn't ready | Caller sleeps | Returns immediately (EAGAIN) | Returns immediately |
| Completion learned by | Call returns | Re-trying / readiness API (epoll) | Completion notification |
| Code style | Simple, sequential | Event loop | Callbacks / completion queue |

## Interview Questions

> [!question]- When is polling better than interrupts?
> When the device is very fast or events are very frequent, so the overhead of taking an interrupt per event exceeds the cost of briefly busy-waiting (e.g. high-throughput NVMe or network devices).

> [!question]- Blocking vs non-blocking I/O?
> Blocking I/O suspends the calling thread until the operation completes. Non-blocking I/O returns immediately with whatever is available (or EAGAIN), letting the thread do other work and retry later.

> [!question]- Non-blocking vs asynchronous I/O?
> Non-blocking calls return immediately but the program must later retry or wait for readiness (epoll) and then perform the I/O itself. Asynchronous I/O submits the whole operation, and the kernel notifies the program when it has completed.

---
[[os-139-dma-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-141-spooling-vs-buffering-in-operating-system|Next →]]
