---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 106
title: "Optimal Page Replacement"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# Optimal Page Replacement

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> **Optimal page replacement (OPT / MIN / Bélády's algorithm)** evicts the page that **won't be used for the longest time in the future**. It gives the **lowest possible** number of faults, but needs future knowledge, so it **can't be implemented**. It's used as a **benchmark** for other algorithms.

## Key Points

- Look ahead in the reference string; evict the page whose next use is farthest away (or never).
- Provably minimal fault count for any reference string and frame count.
- Not implementable in a real OS (the future is unknown).
- A stack algorithm → no Belady's anomaly.
- Used to measure how close practical algorithms come to the ideal.

## Example

Reference string `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1`, 3 frames → **9 page faults** (the minimum possible).

![[frames-dc4a49b8.svg]]

Purple = page loaded on that reference; **F** = page fault, **H** = hit.

## Interview Questions

> [!question]- What is the optimal page replacement algorithm?
> Replace the page that will not be used for the longest period of time in the future.

> [!question]- Why can't OPT be implemented?
> It requires knowing the future sequence of page references, which the OS doesn't have.

> [!question]- What is OPT used for?
> As a lower bound: comparing an algorithm's fault count against OPT shows how good it is.

---
[[os-105-fifo-page-replacement|← Prev]] · [[00-os-index|Operating Systems]] · [[os-107-lru-page-replacement|Next →]]
