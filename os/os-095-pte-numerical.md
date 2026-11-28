---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 95
title: "PTE Numerical"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# PTE Numerical

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> PTE numericals ask you to work out **bit splits** and **page table sizes** from the address size, page size and physical memory size. The key formulas: **offset bits = log₂(page size)**, **page number bits = logical address bits − offset bits**, **frame bits = physical address bits − offset bits**, and **page table size = number of pages × PTE size**.

## Key Points

- Number of pages = 2^(logical bits) / page size.
- Number of frames = physical memory / page size.
- Minimum PTE size ≥ frame number bits + control bits (round up to bytes).
- Page table size = number of entries × PTE size.
- Always convert sizes to powers of two: 1 KB = 2¹⁰, 4 KB = 2¹², 1 MB = 2²⁰, 1 GB = 2³⁰.

## Example

**Given:** 32-bit logical address, page size 4 KB, physical memory 1 GB, PTE = 4 bytes.

| Quantity | Calculation | Result |
|---|---|---|
| Offset bits | log₂(4 KB) = log₂(2¹²) | **12** |
| Page number bits | 32 − 12 | **20** |
| Pages per process | 2²⁰ | **1,048,576** |
| Physical address bits | log₂(2³⁰) | **30** |
| Frame number bits | 30 − 12 | **18** |
| Page table size | 2²⁰ × 4 B | **4 MB per process** |

The 18-bit frame number fits easily in a 4-byte PTE, leaving 14 bits for valid, dirty, protection and other flags.

## Interview Questions

> [!question]- For a 32-bit address and 4 KB pages, how many bits are the page number and offset?
> Offset = 12 bits (2¹² = 4096); page number = 32 − 12 = 20 bits.

> [!question]- How big is a single-level page table for 2²⁰ pages with 4-byte entries?
> 2²⁰ × 4 bytes = 4 MB per process.

> [!question]- How many frames does 512 MB of RAM with 4 KB pages have?
> 2²⁹ / 2¹² = 2¹⁷ = 131,072 frames, needing a 17-bit frame number.

---
[[os-094-pages-frames-page-tables-and-ptes|← Prev]] · [[00-os-index|Operating Systems]] · [[os-096-multilevel-paging|Next →]]
