---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 17
title: "Round Robin (RR) Scheduling"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Round Robin (RR) Scheduling

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **Round Robin (RR)** gives each ready process a fixed **time quantum** (time slice) in turn. If a process doesn't finish within its quantum, it's preempted and goes to the **back** of the ready queue. It's the classic algorithm for **time-sharing** systems because it gives good response time.

## Key Points

- Preemptive FCFS with a time quantum `q`.
- No starvation; every process gets the CPU within `(n−1)·q` time.
- **Large q** → behaves like FCFS. **Small q** → too many context switches.
- Rule of thumb: ~80% of CPU bursts should be shorter than `q`.
- Average waiting time is often higher than SJF, but response time is much better.
- Convention when times tie: a newly arrived process enters the queue **before** the preempted one.

## Example

Time quantum = 2.

| Process | AT | BT | CT | TAT | WT |
|---|---|---|---|---|---|
| P1 | 0 | 5 | 11 | 11 | 6 |
| P2 | 1 | 3 | 10 | 9 | 6 |
| P3 | 2 | 1 | 5 | 3 | 2 |
| P4 | 3 | 2 | 9 | 6 | 4 |

![[gantt-6e36e700.svg]]

Average TAT = 29/4 = **7.25**, average WT = 18/4 = **4.5**.

## Interview Questions

> [!question]- How does the time quantum affect Round Robin?
> Too large and RR degenerates into FCFS with poor response time; too small and context-switch overhead dominates. It should be large relative to the context-switch time but small enough for good responsiveness.

> [!question]- Does Round Robin cause starvation?
> No. Each process gets a turn every cycle through the ready queue.

> [!question]- Why is RR used in time-sharing systems?
> It bounds how long any process waits for its next turn, giving every user quick, fair response.

---
[[os-016-highest-response-ratio-next-hrrn-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-018-priority-scheduling|Next →]]
