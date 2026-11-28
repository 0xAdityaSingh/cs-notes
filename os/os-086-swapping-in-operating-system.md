---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 86
title: "Swapping in Operating System"
difficulty: Core
tags: [os, os-module-9]
status: todo
---
# Swapping in Operating System

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> **Swapping** temporarily moves a process (or parts of it) out of main memory to a **backing store** (disk), freeing RAM for other processes, then brings it back later to continue. It lets the total memory of all processes exceed physical RAM, at the cost of slow disk I/O.

## Key Points

- **Swap out:** write a process's memory to swap space. **Swap in:** read it back.
- Done by the **medium-term scheduler**.
- Whole-process swapping is rare today; modern OSes swap **individual pages** (paging).
- Swap time is dominated by transfer time: proportional to the amount of memory moved.
- A process waiting on I/O into its own memory buffer can't be swapped out (or I/O must go through kernel buffers).
- Mobile OSes (iOS, Android) mostly avoid swapping to flash; they kill background apps instead.
- Linux: swap partition or swap file; `swappiness` controls how eagerly it swaps.

## Example

```mermaid
flowchart LR
    subgraph RAM[Main memory]
        P1[P1]
        P2[P2]
    end
    subgraph Disk[Backing store: swap space]
        P3[P3]
    end
    P1 -->|swap out| Disk
    P3 -->|swap in| RAM
```

## Interview Questions

> [!question]- What is swapping?
> Moving a process (or its pages) between main memory and a backing store on disk, so more processes can run than fit in RAM at once.

> [!question]- Why is swapping slow?
> Disk access is orders of magnitude slower than RAM, and swap time is proportional to the amount of memory transferred.

> [!question]- Swapping vs paging?
> Classic swapping moves entire processes in and out; paging moves individual fixed-size pages, which is finer-grained and what modern OSes do.

---
[[os-085-logical-address-vs-physical-address-and-mmu|← Prev]] · [[00-os-index|Operating Systems]] · [[os-087-contiguous-memory-allocation|Next →]]
