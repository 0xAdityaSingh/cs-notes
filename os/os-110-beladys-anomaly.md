---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 110
title: "Belady's Anomaly"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# Belady's Anomaly

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> **Belady's anomaly** is the counter-intuitive situation where **adding more frames increases the number of page faults**. It happens with **FIFO**, but never with **stack algorithms** like **LRU** and **OPT**, where the set of pages in memory with n frames is always a subset of the set with n + 1 frames.

## Key Points

- Classic string: `1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5`.
- FIFO: 3 frames → **9** faults; 4 frames → **10** faults.
- **Stack property:** pages(n frames) ⊆ pages(n + 1 frames) at every step. LRU and OPT have it; FIFO doesn't.
- Lesson: buying more memory doesn't always help with a bad replacement policy.

## Example

**FIFO, 3 frames → 9 faults**

![[frames-d45fc6e2.svg]]

**FIFO, 4 frames → 10 faults**

![[frames-96ff566d.svg]]

Purple = page loaded on that reference; **F** = page fault, **H** = hit.

## Interview Questions

> [!question]- What is Belady's anomaly?
> An increase in page faults when the number of frames is increased, observed with FIFO page replacement.

> [!question]- Which algorithms don't suffer from Belady's anomaly?
> Stack algorithms such as LRU and OPT, where the pages resident with n frames are always a subset of those resident with n + 1 frames.

> [!question]- Give a reference string that shows Belady's anomaly.
> 1,2,3,4,1,2,5,1,2,3,4,5: FIFO gives 9 faults with 3 frames but 10 with 4.

---
[[os-109-second-chance-and-clock-page-replacement|← Prev]] · [[00-os-index|Operating Systems]] · [[os-111-thrashing-and-working-set-model|Next →]]
