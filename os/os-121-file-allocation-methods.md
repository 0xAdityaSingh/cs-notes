---
course: Operating Systems
module: 12
module_name: "File System in Operating System"
order: 121
title: "File Allocation Methods"
difficulty: 
tags: [os, os-module-12]
status: todo
---
# File Allocation Methods

<span class="badge topic">Operating Systems</span> <span class="badge topic">Module 12: File System in Operating System</span>

> [!abstract] Concept
> **File allocation methods** decide **which disk blocks** hold a file's data and how the OS finds them again. The three classic methods are **contiguous**, **linked** and **indexed** allocation. They trade off speed of sequential and random access, fragmentation, and ease of growing files.

## Key Points

- **Contiguous:** each file occupies consecutive blocks; directory stores (start, length).
- **Linked:** each block contains a pointer to the next; directory stores (start, end).
- **Indexed:** an index block lists all the file's block addresses; directory stores the index block.
- Goals: good disk utilisation, fast sequential and direct access, easy file growth.
- Real file systems mix them: **FAT** is linked allocation with the pointers kept in a table; ext2/3 is multilevel indexed; ext4 and NTFS use **extents** (contiguous runs).

## Example

| | Contiguous | Linked | Indexed |
|---|---|---|---|
| Sequential access | Excellent | Good | Good |
| Direct access | Excellent | Poor (follow pointers) | Good |
| External fragmentation | Yes | No | No |
| File growth | Hard | Easy | Easy (until the index is full) |
| Overhead | None | Pointer per block | Index block per file |

## Interview Questions

> [!question]- What are the three main file allocation methods?
> Contiguous allocation, linked allocation and indexed allocation.

> [!question]- Which allocation method gives the best direct access?
> Contiguous: block i is at start + i, computed directly. Indexed is also good (one index lookup); linked is poor.

> [!question]- What does FAT stand for and which method does it use?
> File Allocation Table. It's a variant of linked allocation where the next-block pointers are kept in a table at the start of the volume (cached in memory), which makes random access much faster than following pointers on disk.

---
[[os-120-directory-structure-in-operating-system|← Prev]] · [[00-os-index|Operating Systems]] · [[os-122-contiguous-linked-and-indexed-file-allocation|Next →]]
