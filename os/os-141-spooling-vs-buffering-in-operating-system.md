---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 141
title: "Spooling vs Buffering in Operating System"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# Spooling vs Buffering in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> A **buffer** is a memory area that temporarily holds data being transferred between two devices or a device and an application, smoothing out **speed or size mismatches**. **Spooling** (Simultaneous Peripheral Operations On-Line) goes further: it queues **whole jobs on disk** for a device that can serve only one job at a time, such as a printer, so many processes can "use" it at once.

## Key Points

- **Buffering** reasons: speed mismatch (network vs disk), transfer-size mismatch, and **copy semantics** (the app can reuse its buffer right after `write()`).
- **Single buffering**, **double buffering** (fill one while the other is processed), **circular buffering** (ring of buffers).
- **Spooling** uses disk as a large buffer queue; a **spooler daemon** feeds jobs to the device one at a time.
- Spooling lets a **non-shareable** device (printer) appear shareable.
- Buffers live in memory and hold data for one job; a spool holds many complete jobs on disk.
- Examples: print queues (CUPS), mail queues, batch job queues.

## Example

| | Buffering | Spooling |
|---|---|---|
| Storage | Main memory | Disk |
| Holds | Part of one job's data | Many complete jobs |
| Purpose | Smooth speed / size mismatch | Share a dedicated device among many jobs |
| Overlap | I/O of one job with its own processing | I/O of one job with computation of others |
| Example | Keyboard buffer, double-buffered video | Printer queue |

```mermaid
flowchart LR
    P1[Process 1] --> Q[(Spool directory on disk)]
    P2[Process 2] --> Q
    P3[Process 3] --> Q
    Q --> SD[Spooler daemon] --> PR[Printer: one job at a time]
```

## Interview Questions

> [!question]- Difference between spooling and buffering?
> Buffering holds data temporarily in memory to bridge speed or size differences within a single transfer. Spooling queues entire jobs on disk so a dedicated device like a printer can be shared by many processes, served one job at a time.

> [!question]- What is double buffering?
> Using two buffers so that while one is being filled by the producer (e.g. a device), the other is being consumed, allowing continuous transfer without waiting.

> [!question]- Why is spooling used for printers?
> A printer can only print one job at a time. Spooling lets every process write its output to disk immediately and continue, while a spooler daemon sends the queued jobs to the printer in order.

---
[[os-140-polling-vs-interrupts-and-blocking-vs-non-blocking-i-o|← Prev]] · [[00-os-index|Operating Systems]] · [[os-142-event-based-i-o-and-network-i-o-path|Next →]]
