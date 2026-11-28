---
course: Operating Systems
module: 9
module_name: "Memory Management in Operating System"
order: 89
title: "First Fit, Best Fit, Worst Fit, and Next Fit"
difficulty: Core
tags: [os, os-module-9]
status: todo
---
# First Fit, Best Fit, Worst Fit, and Next Fit

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 9: Memory Management in Operating System</span>

> [!abstract] Concept
> With variable partitions, the OS must choose **which free hole** to put a new process in. **First fit** takes the first hole big enough. **Best fit** takes the smallest hole that fits. **Worst fit** takes the largest hole. **Next fit** is first fit that resumes searching from where the last allocation ended.

## Key Points

- **First fit:** fast; tends to leave small holes near the start of memory.
- **Best fit:** minimises leftover per allocation, but leaves many tiny unusable holes; must search the whole list (unless sorted).
- **Worst fit:** leaves the biggest leftover (hoping it's still useful); usually performs worst in practice.
- **Next fit:** spreads allocations across memory; slightly worse than first fit in simulations.
- Simulations: first fit and best fit beat worst fit in speed and utilisation; first fit is usually fastest.

## Example

Free holes: **100, 500, 200, 300, 600 KB** (in order). Requests: **212, 417, 112, 426 KB**.

| Request | First fit | Best fit | Worst fit | Next fit |
|---|---|---|---|---|
| 212 | 500 → 288 left | 300 → 88 left | 600 → 388 left | 500 → 288 left |
| 417 | 600 → 183 left | 500 → 83 left | 500 → 83 left | 600 → 183 left |
| 112 | 288 → 176 left | 200 → 88 left | 388 → 276 left | 183 → 71 left |
| 426 | **must wait** | 600 → 174 left | **must wait** | **must wait** |

Here **best fit** is the only strategy that places all four processes.

## Interview Questions

> [!question]- Explain first, best and worst fit.
> First fit allocates the first hole large enough; best fit the smallest adequate hole; worst fit the largest hole.

> [!question]- Which placement strategy is generally best?
> First fit and best fit are similar in storage utilisation, and first fit is faster. Worst fit generally performs worst.

> [!question]- What is next fit?
> A variant of first fit that starts each search from where the previous allocation ended rather than from the beginning of memory.

---
[[os-088-fixed-vs-variable-partitioning|← Prev]] · [[00-os-index|Operating Systems]] · [[os-090-internal-vs-external-fragmentation|Next →]]
