---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 98
title: "TLB in Operating System"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# TLB in Operating System

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> The **Translation Lookaside Buffer (TLB)** is a small, very fast **hardware cache of recent page-to-frame translations** inside the MMU. On a **TLB hit**, translation takes almost no time. On a **TLB miss**, the page table is walked in memory and the result is cached in the TLB.

## Key Points

- Typically 64–1,536 entries, fully or set associative; lookup in parallel.
- Hit ratios are usually **> 99%** thanks to locality.
- On a context switch, the TLB must be **flushed**, unless entries are tagged with an **ASID** (address-space ID) / PCID.
- TLB miss handling: hardware page-table walk (x86) or software handler (some RISC CPUs).
- **Huge pages** increase TLB reach (one entry covers 2 MB instead of 4 KB).
- **TLB shootdown:** on multicore, changing a mapping requires invalidating other cores' TLB entries.

## Example

```mermaid
flowchart TD
    A[Virtual address] --> B{Page number in TLB?}
    B -->|Hit| C[Frame number from TLB]
    B -->|Miss| D[Walk page table in memory]
    D --> E[Insert translation into TLB]
    E --> C
    C --> F[Access physical memory]
```

## Interview Questions

> [!question]- What is a TLB?
> A small associative hardware cache in the MMU that stores recent virtual-page-to-physical-frame translations, avoiding a page-table walk on most memory accesses.

> [!question]- What happens to the TLB on a context switch?
> Its entries belong to the old address space, so they must be flushed, unless the TLB tags entries with an address-space identifier (ASID/PCID), which lets entries from several processes coexist.

> [!question]- Why do huge pages help performance?
> Each TLB entry then covers a much larger region (e.g. 2 MB), so the TLB covers more memory and misses drop.

---
[[os-097-inverted-page-table|← Prev]] · [[00-os-index|Operating Systems]] · [[os-099-effective-access-time-with-tlb|Next →]]
