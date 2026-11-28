---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 100
title: "Virtual Memory in Operating System"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Virtual Memory in Operating System

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> **Virtual memory** separates logical memory from physical memory, so a process can run **without being entirely in RAM**. Programs see a large, private address space; only the pages actually in use need to be in physical memory, and the rest live on disk until needed.

## Key Points

- Programs can be **larger than physical memory**.
- More processes fit in memory at once → higher CPU utilisation.
- Less I/O to load or swap programs (only needed pages).
- Easy **sharing** (shared libraries, shared memory) and efficient **fork** (copy-on-write).
- Implemented with **demand paging** (most common) or demand segmentation.
- Cost: page faults are very expensive; too little RAM → **thrashing**.

## Example

```mermaid
flowchart LR
    subgraph V[Virtual address space]
        A[Page 0]
        B[Page 1]
        C[Page 2]
        D[Page 3]
    end
    A --> F1[(RAM frame 5)]
    C --> F2[(RAM frame 2)]
    B -.-> S[(Disk / swap)]
    D -.-> S
```
Only pages 0 and 2 are in RAM; pages 1 and 3 are loaded only if they're touched.

## Interview Questions

> [!question]- What is virtual memory?
> A technique that gives each process a large logical address space that is mapped onto a smaller physical memory plus disk, so processes don't have to be fully resident to run.

> [!question]- What are the benefits of virtual memory?
> Programs larger than RAM, higher degree of multiprogramming, less I/O to load programs, process isolation, easy sharing, and cheap process creation with copy-on-write.

> [!question]- What is the main risk of virtual memory?
> Thrashing: if processes don't have enough frames for their working sets, the system spends most of its time handling page faults.

---
[[os-099-effective-access-time-with-tlb|← Prev]] · [[00-os-index|Operating Systems]] · [[os-101-demand-paging|Next →]]
