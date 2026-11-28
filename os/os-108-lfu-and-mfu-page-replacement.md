---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 108
title: "LFU and MFU Page Replacement"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# LFU and MFU Page Replacement

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> **Counting-based** algorithms track **how many times** each page has been referenced. **LFU (Least Frequently Used)** evicts the page with the **smallest count**, on the idea that heavily used pages are important. **MFU (Most Frequently Used)** evicts the page with the **largest count**, on the idea that a page with a small count was probably just brought in and hasn't been used yet.

## Key Points

- Each page keeps a reference counter, reset when the page is loaded.
- Ties are usually broken by FIFO (oldest first).
- **LFU problem:** a page used heavily early on keeps a high count and stays even if it's no longer needed. Fix: periodically decay (shift) the counts.
- **MFU** rarely performs well; mostly an exam topic.
- Neither approximates OPT well and both are costly, so they're not common in OS paging (LFU is used in some caches).

## Example

Reference string `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1`, 3 frames, ties broken by FIFO.

**LFU → 13 faults**

![[frames-954af6d6.svg]]

**MFU → 15 faults**

![[frames-70d089f5.svg]]

Purple = page loaded on that reference; **F** = page fault, **H** = hit.

## Interview Questions

> [!question]- Difference between LFU and MFU?
> LFU evicts the page with the lowest reference count; MFU evicts the page with the highest count, assuming low-count pages were recently brought in and will be needed.

> [!question]- What's the main problem with LFU?
> Pages that were heavily used in the past keep high counts and stay resident long after they stop being used. Periodic count decay (aging) mitigates this.

> [!question]- Are LFU and MFU commonly used for paging?
> No. They're expensive to implement and don't approximate optimal replacement well.

---
[[os-107-lru-page-replacement|← Prev]] · [[00-os-index|Operating Systems]] · [[os-109-second-chance-and-clock-page-replacement|Next →]]
