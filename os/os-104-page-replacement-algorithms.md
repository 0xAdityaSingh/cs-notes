---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 104
title: "Page Replacement Algorithms"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# Page Replacement Algorithms

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> When a page fault occurs and **no frame is free**, the OS must pick a **victim page** to evict. A **page replacement algorithm** makes that choice. The goal is the **lowest page-fault rate**: evict the page that won't be needed for the longest time.

## Key Points

- Steps: find the page on disk → pick a victim frame → write the victim out **if dirty** → read the new page in → update tables → restart.
- The **dirty bit** halves the I/O when the victim is clean (no write-back needed).
- Algorithms: **FIFO**, **Optimal (OPT)**, **LRU**, LRU approximations (**second chance / clock**), counting-based (**LFU, MFU**).
- Evaluated by running a **reference string** and counting faults.
- More frames should mean fewer faults, except for FIFO, which can show **Belady's anomaly**.
- Real OSes use LRU approximations (clock variants, Linux active/inactive lists).

## Example

Faults on the reference string `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1` with **3 frames**:

| Algorithm | Page faults |
|---|---|
| FIFO | 15 |
| LRU | 12 |
| Clock (second chance) | 11 |
| Optimal | 9 |

## Interview Questions

> [!question]- Why is page replacement needed?
> When a page fault occurs and memory is full, a resident page must be evicted to make room for the new one.

> [!question]- How does the dirty bit reduce page-replacement cost?
> If the victim page hasn't been modified, it doesn't need to be written back to disk, so only one disk I/O (the read) is needed instead of two.

> [!question]- How do you compare page replacement algorithms?
> Run each on the same reference string with the same number of frames and count the page faults. Fewer faults is better.

---
[[os-103-copy-on-write-and-lazy-allocation|← Prev]] · [[00-os-index|Operating Systems]] · [[os-105-fifo-page-replacement|Next →]]
