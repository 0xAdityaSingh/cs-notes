---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 90
title: "Internal vs. External Fragmentation"
difficulty: Core
tags: [os, os-module-9]
status: todo
---
# Internal vs. External Fragmentation

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> **Fragmentation** is memory that's free but **can't be used**. **Internal fragmentation** is wasted space **inside** an allocated block (the block is bigger than requested). **External fragmentation** is enough total free memory **outside** allocations, but split into holes too small to use.

## Key Points

- **Internal:** caused by fixed-size units (fixed partitions, pages, allocator size classes). Example: 18,462 bytes in 4 KB pages → last page wastes 4,096·5 − 18,462 = 2,018 bytes.
- **External:** caused by variable-size allocation leaving scattered holes.
- **50-percent rule** (first fit): for N allocated blocks, about 0.5N blocks are lost to fragmentation → up to 1/3 of memory unusable.
- Fix internal: smaller units (but bigger page tables).
- Fix external: **compaction**, **paging**/**segmentation with paging**, buddy or slab allocators.
- Paging eliminates external fragmentation but has internal fragmentation in the last page (half a page per process on average).

## Example

**Internal:** a 10 KB process placed in a 16 KB partition wastes 6 KB **inside** it.
![[layers-c4b67599.svg]]

**External:** 30 + 40 + 20 = 90 KB free, but a 60 KB process still can't fit anywhere.
![[layers-05751e5e.svg]]

## Interview Questions

> [!question]- Internal vs external fragmentation?
> Internal: wasted space inside an allocated block because the block is larger than requested. External: free memory exists in total but is split into non-contiguous holes, none big enough for a request.

> [!question]- Does paging suffer from fragmentation?
> Paging removes external fragmentation, but has internal fragmentation in the last page of each process (on average half a page).

> [!question]- How can external fragmentation be reduced?
> Compaction, non-contiguous allocation (paging or segmentation), better placement strategies, or buddy and slab allocators.

---
[[os-089-first-fit-best-fit-worst-fit-and-next-fit|← Prev]] · [[00-os-index|Operating Systems]] · [[os-091-compaction-and-buddy-system|Next →]]
