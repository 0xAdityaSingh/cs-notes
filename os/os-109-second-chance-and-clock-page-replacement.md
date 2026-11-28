---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 109
title: "Second-Chance and Clock Page Replacement"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# Second-Chance and Clock Page Replacement

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> The **second-chance** algorithm is FIFO with a twist: each page has a **reference bit** that hardware sets when the page is used. When the oldest page is chosen, if its bit is **1**, the page gets a **second chance**: the bit is cleared and the page moves on. The **clock** algorithm implements this with a circular list and a moving **hand**.

## Key Points

- Clock: frames in a circle; the hand points at the next candidate.
- On replacement: if the hand's page has ref bit 0 → evict it; if 1 → clear it to 0 and advance.
- If every bit is 1, the hand goes all the way round and it degenerates to FIFO.
- Cheap approximation of LRU, used widely.
- **Enhanced second chance:** uses (reference, dirty) pairs; prefers evicting (0,0), then (0,1), (1,0), (1,1).

## Example

Reference string `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1`, 3 frames → **11 page faults** (between LRU's 12 and FIFO's 15 on this string). A hit sets the page's reference bit; the hand starts at frame 1.

![[frames-c9bb062d.svg]]

Purple = page loaded on that reference; **F** = page fault, **H** = hit.

## Interview Questions

> [!question]- How does the second-chance algorithm work?
> It's FIFO with a reference bit: when the oldest page has its reference bit set, the bit is cleared and the page is skipped (given a second chance); the first page found with bit 0 is evicted.

> [!question]- Why is it called the clock algorithm?
> Pages are arranged in a circular list with a pointer (the hand) that sweeps around like a clock hand, clearing reference bits until it finds a victim.

> [!question]- What does the enhanced second-chance algorithm add?
> It also considers the dirty bit, preferring to evict pages that are neither recently used nor modified, to avoid write-back I/O.

---
[[os-108-lfu-and-mfu-page-replacement|← Prev]] · [[00-os-index|Operating Systems]] · [[os-110-beladys-anomaly|Next →]]
