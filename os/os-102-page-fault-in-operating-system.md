---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 102
title: "Page Fault in Operating System"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Page Fault in Operating System

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> A **page fault** occurs when a process accesses a page whose PTE is **not valid** (not in RAM). The MMU traps to the OS, which checks the access is legal, finds a free frame (evicting a page if necessary), reads the page from disk, updates the page table, and **restarts the instruction**.

## Key Points

- **Minor (soft) fault:** page is already in RAM (e.g. page cache or shared), just not mapped. Cheap.
- **Major (hard) fault:** the page must be read from disk. Milliseconds.
- **Invalid access:** address not in the address space → `SIGSEGV`.
- EAT with page faults: `EAT = (1 − p)·m + p·(page fault service time)`.
- Even a tiny fault rate devastates performance because disk is ~10⁵× slower than RAM.

## Example

```mermaid
sequenceDiagram
    participant P as Process
    participant MMU
    participant OS
    participant Disk
    P->>MMU: access page 4
    MMU->>OS: trap: page fault (valid bit = 0)
    OS->>OS: legal address? find a free frame (evict if needed)
    OS->>Disk: read page 4
    Disk-->>OS: page loaded into frame
    OS->>OS: update page table: valid = 1
    OS->>P: restart the instruction
```

**Numerical:** memory access 200 ns, page fault service 8 ms, fault rate 1 in 1,000:
EAT = 0.999 × 200 + 0.001 × 8,000,000 ≈ **8,200 ns**: about **40× slower** than with no faults.

## Interview Questions

> [!question]- What happens on a page fault?
> The MMU traps to the OS; the OS verifies the reference is valid, finds a free frame (running page replacement if needed), schedules a disk read, updates the page table when it completes, and restarts the faulting instruction.

> [!question]- Minor vs major page fault?
> A minor fault is resolved without disk I/O (the page is already in memory, just not mapped for this process). A major fault requires reading the page from disk.

> [!question]- Memory access is 100 ns and page fault service is 10 ms. What fault rate keeps the slowdown under 10%?
> Need (1 − p)·100 + p·10,000,000 < 110, so roughly p < 10 / 9,999,900 ≈ 1 × 10⁻⁶: fewer than one fault per million accesses.

---
[[os-101-demand-paging|← Prev]] · [[00-os-index|Operating Systems]] · [[os-103-copy-on-write-and-lazy-allocation|Next →]]
