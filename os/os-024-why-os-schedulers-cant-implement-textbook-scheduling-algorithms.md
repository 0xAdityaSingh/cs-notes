---
course: Operating Systems
module: 4
module_name: "Kernel, OS Structures, and Advanced Scheduling"
order: 24
title: "Why OS Schedulers Can't Implement Textbook Scheduling Algorithms"
difficulty: Pro
tags: [os, os-module-4]
status: todo
---
# Why OS Schedulers Can't Implement Textbook Scheduling Algorithms

<span class="badge pro">Pro</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 4: Kernel, OS Structures, and Advanced Scheduling</span>

> [!abstract] Concept
> Textbook algorithms like SJF, SRTF and HRRN assume things real systems **don't know**: exact burst times, a fixed set of processes, one CPU, and processes that never block. Real schedulers deal with unknown future behaviour, interactive response, many cores, caches and fairness, so they use **heuristics and adaptive designs** instead.

## Key Points

- **Burst times are unknown**; they can only be estimated from history.
- Workloads are **mixed and dynamic**: interactive, batch, real-time, all at once.
- Context switches and **cache/TLB effects** are not free, unlike in textbook models.
- Multicore needs **load balancing** and **affinity**, which textbook algorithms ignore.
- Real goals include **fairness**, **latency** and **power**, not just average waiting time.
- Linux used the **CFS** scheduler (virtual runtime in a red-black tree); since 6.6 it uses **EEVDF**. Windows uses multilevel priority queues with dynamic boosts.

## Interview Questions

> [!question]- Why can't SJF be implemented exactly?
> The scheduler doesn't know the length of a process's next CPU burst. It can only predict it, e.g. with exponential averaging, which can be wrong.

> [!question]- What does Linux's Completely Fair Scheduler (CFS) do?
> It tracks each task's virtual runtime and always runs the task with the smallest vruntime, using a red-black tree, so CPU time is shared fairly according to weights (nice values). Since Linux 6.6 it has been replaced by EEVDF, which adds latency-aware deadlines.

> [!question]- What do real schedulers optimise for besides waiting time?
> Interactive responsiveness, fairness between users and processes, throughput, cache locality, real-time deadlines and power consumption.

---
[[os-023-types-of-kernel-structures|← Prev]] · [[00-os-index|Operating Systems]] · [[os-025-multicore-scheduling|Next →]]
