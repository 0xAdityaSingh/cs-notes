---
course: Operating Systems
module: 13
module_name: "Storage Management, Disk Scheduling, and I/O Systems"
order: 139
title: "DMA in Operating System"
difficulty: 
tags: [os, os-module-13]
status: todo
---
# DMA in Operating System

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 13: Storage Management, Disk Scheduling, and I/O Systems</span>

> [!abstract] Concept
> **Direct Memory Access (DMA)** lets a device controller move data **directly between the device and main memory** without the CPU copying every byte. The CPU only sets up the transfer (address, size, direction) and gets **one interrupt when the whole transfer finishes**, leaving it free for other work in the meantime.

## Key Points

- Without DMA (**programmed I/O**), the CPU moves each word itself, wasting cycles on large transfers.
- The **DMA controller** (or a bus-mastering device) handles the transfer.
- **Cycle stealing:** DMA takes memory bus cycles, which can slightly slow the CPU's own memory accesses.
- **Burst mode** transfers a whole block at once; **cycle-stealing mode** interleaves with the CPU.
- **Scatter-gather DMA** transfers to and from non-contiguous memory buffers in one operation.
- An **IOMMU** translates and restricts device memory accesses (protection, virtualisation).
- Cache coherence: the OS must flush or invalidate caches around DMA buffers on some architectures.

## Example

```mermaid
sequenceDiagram
    participant CPU
    participant DMA as DMA controller
    participant Disk
    participant RAM
    CPU->>DMA: transfer 64 KB, disk block 900 → RAM 0x8000
    CPU->>CPU: runs other processes
    DMA->>Disk: read data
    Disk->>RAM: data written directly to memory
    DMA->>CPU: one interrupt: transfer complete
```

## Interview Questions

> [!question]- What is DMA and why is it useful?
> Direct Memory Access lets devices transfer data straight to or from memory without the CPU moving each byte. The CPU only initiates the transfer and handles one completion interrupt, so it's free for other work and large transfers are efficient.

> [!question]- What is cycle stealing?
> While a DMA transfer is in progress, the DMA controller takes control of the memory bus for some cycles, temporarily delaying the CPU's memory accesses.

> [!question]- Programmed I/O vs interrupt-driven I/O vs DMA?
> Programmed I/O: the CPU polls and moves every word. Interrupt-driven: the device interrupts per word or small chunk, and the CPU moves data. DMA: the controller moves the whole block and interrupts once at the end.

---
[[os-138-interrupts-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-140-polling-vs-interrupts-and-blocking-vs-non-blocking-i-o|Next →]]
