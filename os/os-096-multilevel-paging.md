---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 96
title: "Multilevel Paging"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Multilevel Paging

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> A single-level page table can be huge (4 MB per process for 32-bit, far worse for 64-bit), and most of it is empty. **Multilevel (hierarchical) paging** pages the page table itself: the page number is split into several parts, each indexing a level of tables. Only the inner tables that are actually needed exist.

## Key Points

- Two-level (32-bit, 4 KB pages): **10 | 10 | 12** → outer index p1, inner index p2, offset d.
- Outer table: 2¹⁰ entries × 4 B = **4 KB** (one page).
- Unused regions of the address space → no inner table → big savings.
- Each extra level adds a memory access per translation (TLB hides most of it).
- x86-64 uses **4 levels** (48-bit addresses: 9 | 9 | 9 | 9 | 12), or 5 levels for 57-bit.

## Example

```mermaid
flowchart LR
    VA["p1 (10 bits) | p2 (10 bits) | offset (12 bits)"] --> O[(Outer page table)]
    O -->|"entry p1"| I[(Inner page table)]
    I -->|"entry p2 → frame f"| PA["frame f | offset"]
```

## Interview Questions

> [!question]- Why use multilevel paging?
> To avoid keeping a huge contiguous page table in memory. Only the parts of the page table that map used regions of the address space are allocated.

> [!question]- How is a 32-bit address split in two-level paging with 4 KB pages and 4-byte PTEs?
> 10 bits outer index, 10 bits inner index, 12 bits offset, because each table fits exactly in one 4 KB page (1024 entries × 4 B).

> [!question]- What's the cost of more levels?
> Each level adds a memory access on a TLB miss; a 4-level walk needs 4 accesses before the data access.

---
[[os-095-pte-numerical|← Prev]] · [[00-os-index|Operating Systems]] · [[os-097-inverted-page-table|Next →]]
