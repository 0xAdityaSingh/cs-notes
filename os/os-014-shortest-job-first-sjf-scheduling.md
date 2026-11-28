---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 14
title: "Shortest Job First (SJF) Scheduling"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Shortest Job First (SJF) Scheduling

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **Shortest Job First (SJF)** picks the ready process with the **smallest burst time**. The non-preemptive version runs the chosen job to completion. SJF gives the **minimum average waiting time** for a given set of processes, but the OS can't know burst times in advance, so in practice it **predicts** them.

## Key Points

- Optimal for average waiting time (non-preemptive case, all jobs known).
- Needs burst-time knowledge → estimated by **exponential averaging**: `τ(n+1) = α·t(n) + (1−α)·τ(n)`.
- Can cause **starvation** of long jobs if short ones keep arriving.
- Preemptive version = **SRTF**.
- Ties are usually broken by FCFS.

## Example

| Process | AT | BT | CT | TAT | WT |
|---|---|---|---|---|---|
| P1 | 0 | 5 | 5 | 5 | 0 |
| P2 | 1 | 3 | 8 | 7 | 4 |
| P3 | 2 | 8 | 22 | 20 | 12 |
| P4 | 3 | 6 | 14 | 11 | 5 |

![[gantt-dd81eae2.svg]]

Only P1 has arrived at 0, so it runs first. Average TAT = 43/4 = **10.75**, average WT = 21/4 = **5.25** (better than FCFS's 5.75).

## Interview Questions

> [!question]- Why is SJF optimal?
> Running shorter jobs first reduces the waiting time of every job behind them more than it increases the waiting time of the long job, so the average waiting time is minimised.

> [!question]- What is the main practical problem with SJF?
> The OS doesn't know the length of the next CPU burst. It has to predict it, typically with exponential averaging of past bursts.

> [!question]- Can SJF cause starvation?
> Yes. A long job can wait indefinitely if shorter jobs keep arriving. Aging (raising priority over time) fixes this.

---
[[os-013-first-come-first-serve-fcfs-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-015-shortest-remaining-time-first-srtf-scheduling|Next →]]
