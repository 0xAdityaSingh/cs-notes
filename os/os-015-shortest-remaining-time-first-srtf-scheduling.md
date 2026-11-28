---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 15
title: "Shortest Remaining Time First (SRTF) Scheduling"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Shortest Remaining Time First (SRTF) Scheduling

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **Shortest Remaining Time First (SRTF)** is the **preemptive** version of SJF. Whenever a new process arrives, the scheduler compares its burst time with the **remaining** time of the running process and switches if the newcomer is shorter.

## Key Points

- Preemptive; decisions are made at every arrival and completion.
- Gives the minimum average waiting time among all algorithms (with known burst times).
- More context switches than SJF.
- Long processes can **starve**.
- Needs the remaining time of each process, which, like SJF, must be estimated.

## Example

| Process | AT | BT | CT | TAT | WT |
|---|---|---|---|---|---|
| P1 | 0 | 8 | 17 | 17 | 9 |
| P2 | 1 | 4 | 5 | 4 | 0 |
| P3 | 2 | 9 | 26 | 24 | 15 |
| P4 | 3 | 5 | 10 | 7 | 2 |

![[gantt-2123a5dd.svg]]

At t=1, P2 (4) is shorter than P1's remaining 7, so P1 is preempted. Average TAT = 52/4 = **13**, average WT = 26/4 = **6.5**.

## Interview Questions

> [!question]- How does SRTF differ from SJF?
> SRTF is preemptive: when a process arrives with a burst shorter than the running process's remaining time, the running process is preempted. SJF lets the chosen process finish.

> [!question]- When does the SRTF scheduler make decisions?
> Whenever a process arrives or a process completes.

> [!question]- Disadvantages of SRTF?
> Starvation of long processes, more context-switch overhead, and the need to know or predict burst times.

---
[[os-014-shortest-job-first-sjf-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-016-highest-response-ratio-next-hrrn-scheduling|Next →]]
