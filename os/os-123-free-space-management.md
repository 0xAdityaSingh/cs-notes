---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 123
title: "Free Space Management"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# Free Space Management

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> **Free space management** tracks which disk blocks are unused so they can be allocated to new or growing files. The main techniques are a **bit vector (bitmap)**, a **linked list** of free blocks, **grouping**, and **counting** (runs of free blocks).

## Key Points

- **Bit vector:** one bit per block (1 = free in some textbooks, 0 = free in others; state your convention). Easy to find contiguous runs; must fit in memory for speed.
- **Linked list:** each free block points to the next free block. No wasted space, but traversal is slow.
- **Grouping:** the first free block stores the addresses of n free blocks; the last of them stores the next n, and so on.
- **Counting:** store (first free block, count of contiguous free blocks): compact when free space comes in runs.
- Modern systems: ext4 uses bitmaps per block group; XFS and ZFS use B+ trees or space maps of extents.
- SSDs: freed blocks are reported to the drive with **TRIM** so it can erase them in advance.

## Example

**Bit vector size:** a 1 TB disk with 4 KB blocks has 2⁴⁰ / 2¹² = 2²⁸ blocks, so the bitmap needs 2²⁸ bits = 2²⁵ bytes = **32 MB**.

Blocks 2, 3, 4, 5, 8, 9, 10, 11, 12, 13, 17, 18 free (1 = free):
```c
001111001111110001100000...
```
**Counting** representation of the same free space: `(2, 4) (8, 6) (17, 2)`.

## Interview Questions

> [!question]- What is a bit vector in free space management?
> A bitmap with one bit per disk block indicating whether it's free or allocated. It's simple, and finding the first free block or a contiguous run is fast with bit operations.

> [!question]- How large is the free-space bitmap for a 1 TB disk with 4 KB blocks?
> 2⁴⁰ / 2¹² = 2²⁸ blocks, so 2²⁸ bits = 32 MB.

> [!question]- What is the counting method?
> Free space is stored as pairs of (first free block, number of contiguous free blocks), which is very compact when free space comes in long runs.

---
[[os-122-contiguous-linked-and-indexed-file-allocation|← Prev]] · [[00-os-index|Operating Systems]] · [[os-124-caching-and-buffering-in-file-systems|Next →]]
