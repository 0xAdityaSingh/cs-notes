---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 92
title: "Paging in Operating System"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Paging in Operating System

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> **Paging** splits a process's logical memory into fixed-size **pages** and physical memory into same-size **frames**. Any page can go into any free frame, so a process **doesn't need contiguous physical memory**. A **page table** records which frame holds each page, and the MMU uses it to translate every address.

## Key Points

- Logical address = **page number (p)** + **page offset (d)**.
- Physical address = **frame number (f)** from `page_table[p]`, + the same offset d.
- Page size is a power of two (typically **4 KB**; huge pages of 2 MB / 1 GB also exist).
- **No external fragmentation**; internal fragmentation only in each process's last page.
- Each process has its own page table; the **PTBR** (page-table base register) points to it.
- Without help, each access costs **two** memory accesses (page table + data) → solved by the **TLB**.

## Example

Page size 4 KB (4096). Logical address **13000** → page = 13000 / 4096 = **3**, offset = 13000 − 12288 = **712**.
If `page_table[3] = 7`, physical address = 7 × 4096 + 712 = **29384**.

```mermaid
flowchart LR
    LA["Logical address: page 3 | offset 712"] --> PT[(Page table)]
    PT -->|"entry 3 → frame 7"| PA["Physical address: frame 7 | offset 712 = 29384"]
    PA --> RAM[(Physical memory)]
```

## Interview Questions

> [!question]- What is paging?
> A memory-management scheme that divides logical memory into fixed-size pages and physical memory into equal-size frames, mapping pages to any free frames via a page table, so physical allocation need not be contiguous.

> [!question]- How is a logical address translated in paging?
> Split it into page number and offset; look up the page number in the page table to get the frame number; the physical address is frame number × page size + offset.

> [!question]- Does paging eliminate fragmentation?
> It eliminates external fragmentation, but internal fragmentation remains in the last page of each process.

---
[[os-091-compaction-and-buddy-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-093-paging-vs-segmentation|Next →]]
