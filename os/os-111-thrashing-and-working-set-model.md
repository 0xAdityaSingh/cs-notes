---
course: Operating Systems
module: 11
module_name: "Page Replacement Algorithms and Thrashing"
order: 111
title: "Thrashing and Working Set Model"
difficulty: Core
tags: [os, os-module-11]
status: todo
---
# Thrashing and Working Set Model

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 11: Page Replacement Algorithms and Thrashing</span>

> [!abstract] Concept
> **Thrashing** is when a system spends **more time paging than executing**. Processes don't have enough frames for the pages they're actively using, so they fault constantly, CPU utilisation drops, and a naive OS reacts by **adding more processes**, making it worse. The **working set model** prevents this by giving each process enough frames for its current **working set**.

## Key Points

- Cause: the total of all working sets > available frames (degree of multiprogramming too high).
- Symptom: high page-fault rate, high disk I/O, **low CPU utilisation**.
- **Working set** WS(t, Δ) = the set of pages referenced in the last Δ references.
- If Σ |WS| > frames, **suspend (swap out)** a process; otherwise you can admit more.
- **Page-fault frequency (PFF):** if a process's fault rate is too high, give it frames; if too low, take frames away.
- Fixes: more RAM, fewer processes, better locality, working-set or PFF control.

## Example

![[chart-e234a698.svg]]

Utilisation rises as processes are added, until working sets no longer fit in memory. After that point, thrashing makes it collapse.

## Interview Questions

> [!question]- What is thrashing?
> A state where processes page fault so frequently that the system spends most of its time swapping pages in and out, and CPU utilisation collapses.

> [!question]- What causes thrashing?
> Too high a degree of multiprogramming: the sum of the processes' working sets exceeds physical memory, so each process keeps evicting pages that others, or it itself, need soon.

> [!question]- How does the working set model prevent thrashing?
> It tracks the pages each process used in a recent window Δ. If the total working-set size exceeds available frames, the OS suspends a process instead of letting all of them thrash.

---
[[os-110-beladys-anomaly|← Prev]] · [[00-os-index|Operating Systems]] · [[os-112-frame-allocation-strategies|Next →]]
