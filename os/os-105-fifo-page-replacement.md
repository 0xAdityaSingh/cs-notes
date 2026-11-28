---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 105
title: "FIFO Page Replacement"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# FIFO Page Replacement

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> **FIFO page replacement** evicts the page that has been in memory the **longest**, like a queue: the oldest page goes first. It's trivial to implement but ignores how often or recently a page is used, so it can evict heavily used pages, and it suffers from **Belady's anomaly**.

## Key Points

- Keep a FIFO queue of resident pages; evict the head, insert new pages at the tail.
- Hits don't change the queue order.
- Simple and low overhead.
- Can evict a page that's used constantly (e.g. a loop's code page).
- Not a stack algorithm → **Belady's anomaly** possible.

## Example

Reference string `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1`, 3 frames → **15 page faults**.

![[frames-70d089f5.svg]]

Purple = page loaded on that reference; **F** = page fault, **H** = hit.

## Interview Questions

> [!question]- How does FIFO page replacement work?
> It evicts the page that was loaded earliest, regardless of how recently or frequently it's been used.

> [!question]- What's the main weakness of FIFO?
> It ignores usage: an old but heavily used page gets evicted just because it arrived first. It also suffers from Belady's anomaly.

> [!question]- How many faults does FIFO give for 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1 with 3 frames?
> 15 page faults.

---
[[os-104-page-replacement-algorithms|← Prev]] · [[00-os-index|Operating Systems]] · [[os-106-optimal-page-replacement|Next →]]
