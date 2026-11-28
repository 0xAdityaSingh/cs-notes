---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 91
title: "Compaction and Buddy System"
difficulty: Pro
tags: [os, os-module-9]
status: todo
---
# Compaction and Buddy System

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> **Compaction** shuffles memory contents to **merge all free holes into one big block**, fixing external fragmentation. The **buddy system** is an allocator that splits memory into blocks of **power-of-two sizes**; freed blocks are merged with their "buddy" when both are free, making coalescing very fast.

## Key Points

- **Compaction** needs **dynamic (execution-time) relocation**; it's expensive (copying memory, pausing processes).
- **Buddy system:** a request of size n gets a block of size 2^k ≥ n, splitting larger blocks in halves as needed.
- Each block's buddy address differs in exactly one bit → fast merge check.
- Pros: fast allocation and coalescing. Cons: **internal fragmentation** (a 33 KB request gets 64 KB).
- Linux uses a buddy allocator for physical pages, with the **slab allocator** on top for small kernel objects.

## Example

Allocating **100 KB** from a **1 MB** block with the buddy system:

```mermaid
flowchart TD
    A[1024 KB] --> B[512 KB]
    A --> B2[512 KB free]
    B --> C[256 KB]
    B --> C2[256 KB free]
    C --> D["128 KB: allocated for the 100 KB request"]
    C --> D2[128 KB free]
```
The 100 KB request wastes 28 KB to internal fragmentation. When it's freed, each 128 KB block merges with its free buddy, all the way back up to 1 MB.

## Interview Questions

> [!question]- What is compaction and what does it require?
> Moving allocated memory blocks together so free space forms one contiguous block. It requires that processes be relocatable at execution time and costs significant copying time.

> [!question]- How does the buddy system allocate memory?
> It rounds the request up to the next power of two and recursively splits a larger free block in half until a block of that size exists. Freed blocks merge with their buddy if the buddy is free.

> [!question]- What is the drawback of the buddy system?
> Internal fragmentation from rounding up to powers of two: up to almost 50% waste for a request just above a power of two.

---
[[os-090-internal-vs-external-fragmentation|← Prev]] · [[00-os-index|Operating Systems]] · [[os-092-paging-in-operating-system|Next →]]
