---
course: Operating Systems
module: 10
module_name: "Paging and Virtual Memory in Operating System"
order: 93
title: "Paging vs Segmentation"
difficulty: Core
tags: [os, os-module-10]
status: todo
---
# Paging vs Segmentation

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 10: Paging and Virtual Memory in Operating System</span>

> [!abstract] Concept
> **Paging** divides memory into **fixed-size** pages that have no meaning to the program. **Segmentation** divides it into **variable-size** segments that match the program's **logical structure**: code, stack, heap, arrays. Modern systems (x86-64) rely almost entirely on paging; segmentation survives mostly in concept and in legacy hardware.

## Key Points

- Segmentation address = **(segment number, offset)**; the segment table holds **base + limit**.
- Segmentation suits the programmer's view and per-segment protection/sharing, but has **external fragmentation**.
- Paging is invisible to the programmer, has **no external fragmentation**, but has **internal fragmentation**.
- **Segmentation with paging** (e.g. Intel IA-32): each segment is itself paged.
- Paging tables can be large; segment tables are small.

## Example

| | Paging | Segmentation |
|---|---|---|
| Unit size | Fixed (pages) | Variable (segments) |
| Programmer-visible | No | Yes (code, stack, heap…) |
| Address | (page, offset) | (segment, offset) |
| Table entry | Frame number | Base + limit |
| Fragmentation | Internal | External |
| Sharing / protection | Per page | Per logical unit, more natural |

## Interview Questions

> [!question]- Paging vs segmentation?
> Paging uses fixed-size, programmer-invisible pages with no external fragmentation. Segmentation uses variable-size segments matching logical program units, which makes protection and sharing natural but causes external fragmentation.

> [!question]- What does a segment table entry contain?
> The segment's base (starting physical address) and limit (length). An offset larger than the limit causes a trap.

> [!question]- What is segmented paging?
> A hybrid where memory is first divided into segments, and each segment is divided into pages with its own page table. This combines logical segmentation with paging's lack of external fragmentation.

---
[[os-092-paging-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-094-pages-frames-page-tables-and-ptes|Next →]]
