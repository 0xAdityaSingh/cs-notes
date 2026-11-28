---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 107
title: "LRU Page Replacement"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# LRU Page Replacement

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> **Least Recently Used (LRU)** evicts the page that **hasn't been used for the longest time**, using the recent past to predict the future (locality). It performs close to optimal and has **no Belady's anomaly**, but exact LRU is expensive to implement in hardware.

## Key Points

- Implementations: a **counter/timestamp** per page (search for the minimum), or a **stack / doubly-linked list** (move to top on every access).
- Both need updates on **every memory reference** → too costly without special hardware.
- Real systems use approximations: the **reference bit**, additional reference bits (aging), **second chance / clock**.
- A stack algorithm → no Belady's anomaly.
- Same idea as the **LRU cache** interview problem (hash map + doubly-linked list, O(1)).

## Example

Reference string `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1`, 3 frames → **12 page faults** (FIFO: 15, OPT: 9).

![[frames-8c2f9dd5.svg]]

Purple = page loaded on that reference; **F** = page fault, **H** = hit.

## Interview Questions

> [!question]- How does LRU page replacement work?
> On a fault with no free frame, it evicts the page whose last access is furthest in the past.

> [!question]- Why is exact LRU hard to implement?
> It needs to record the order of every memory access, updating a timestamp or list on each reference, which is too slow without dedicated hardware.

> [!question]- How is LRU approximated in practice?
> With hardware reference bits: aging (shifting reference bits into a history byte) or second-chance / clock algorithms.

---
[[os-106-optimal-page-replacement|← Prev]] · [[00-os-index|Operating Systems]] · [[os-108-lfu-and-mfu-page-replacement|Next →]]
