---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 94
title: "Pages, Frames, Page Tables, and PTEs"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Pages, Frames, Page Tables, and PTEs

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> **Pages** are fixed-size blocks of logical memory; **frames** are same-size blocks of physical memory. The **page table** maps page numbers to frame numbers, one **Page Table Entry (PTE)** per page. Besides the frame number, each PTE carries **control bits** the OS and MMU use.

## Key Points

- **Frame number:** where the page lives in RAM.
- **Valid / present bit:** is the page in memory (and part of the address space)? If not → page fault.
- **Protection bits:** read / write / execute permissions; user vs kernel.
- **Dirty (modified) bit:** set when the page is written; dirty pages must be written back before eviction.
- **Referenced (accessed) bit:** set on access; used by page replacement (clock, LRU approximations).
- **Caching-disabled bit:** for memory-mapped device registers.

## Example

```mermaid
flowchart LR
    subgraph PTE["One page table entry"]
        direction LR
        F[Frame number] --- V[Valid] --- P["Protection (R/W/X)"] --- D[Dirty] --- R[Referenced] --- C[Cache disable]
    end
```

## Interview Questions

> [!question]- What is a page table entry?
> An entry in the page table describing one page: its frame number plus control bits like valid, protection, dirty, referenced and caching flags.

> [!question]- What is the dirty bit used for?
> It shows whether the page has been modified since it was loaded. Only dirty pages must be written back to disk when evicted, saving I/O.

> [!question]- What happens if the valid bit is 0 during an access?
> The MMU raises a page fault. The OS checks whether the access is legal (page on disk → load it) or invalid (segmentation fault).

---
[[os-093-paging-vs-segmentation|← Prev]] · [[00-os-index|Operating Systems]] · [[os-095-pte-numerical|Next →]]
