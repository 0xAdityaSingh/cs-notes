---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 13
title: "First Come First Serve (FCFS) Scheduling"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# First Come First Serve (FCFS) Scheduling

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **First Come First Serve (FCFS)** runs processes in the **order they arrive**, like a queue at a ticket counter. It's **non-preemptive** and simple to implement with a FIFO queue, but one long job can make everyone behind it wait.

## Key Points

- Non-preemptive; implemented with a FIFO ready queue.
- Simple and fair in arrival order; no starvation.
- Suffers from the **convoy effect**: short jobs stuck behind a long job.
- Average waiting time is often high and depends heavily on arrival order.
- Poor for interactive/time-sharing systems.

## Example

| Process | AT | BT | CT | TAT | WT |
|---|---|---|---|---|---|
| P1 | 0 | 5 | 5 | 5 | 0 |
| P2 | 1 | 3 | 8 | 7 | 4 |
| P3 | 2 | 8 | 16 | 14 | 6 |
| P4 | 3 | 6 | 22 | 19 | 13 |

![[gantt-98da158f.svg]]

Average TAT = 45/4 = **11.25**, average WT = 23/4 = **5.75**.

## Interview Questions

> [!question]- What is the convoy effect?
> In FCFS, when a long CPU-bound process holds the CPU, many short processes queue behind it, increasing average waiting time and leaving I/O devices idle.

> [!question]- Is FCFS preemptive?
> No. Once a process gets the CPU it keeps it until it finishes or blocks for I/O.

> [!question]- Does FCFS cause starvation?
> No. Every process eventually reaches the front of the queue, although it may wait a long time.

---
[[os-012-cpu-scheduling-basics|← Prev]] · [[00-os-index|Operating Systems]] · [[os-014-shortest-job-first-sjf-scheduling|Next →]]
