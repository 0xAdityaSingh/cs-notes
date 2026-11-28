---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 18
title: "Priority Scheduling"
difficulty: Core
tags: [os, os-module-3]
status: todo
---
# Priority Scheduling

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **Priority scheduling** gives the CPU to the ready process with the **highest priority**. Priorities can be set internally (memory needs, burst time) or externally (user importance). It can be **preemptive** (a higher-priority arrival takes the CPU) or **non-preemptive**.

## Key Points

- Convention varies; often a **lower number = higher priority**. Always state your assumption.
- SJF is a special case where priority = predicted burst time.
- Main problem: **starvation** (indefinite blocking) of low-priority processes.
- Fix: **aging**, gradually increasing the priority of processes that wait long.
- Can suffer **priority inversion** when a low-priority process holds a lock a high-priority one needs.

## Example

Non-preemptive, lower number = higher priority.

| Process | AT | BT | Priority | CT | WT |
|---|---|---|---|---|---|
| P1 | 0 | 4 | 2 | 4 | 0 |
| P2 | 1 | 3 | 1 | 7 | 3 |
| P3 | 2 | 1 | 3 | 8 | 5 |
| P4 | 3 | 2 | 4 | 10 | 5 |

![[gantt-985b591e.svg]]

Average WT = 13/4 = **3.25**.

## Interview Questions

> [!question]- What is the main problem with priority scheduling and how is it solved?
> Starvation of low-priority processes. Aging solves it by increasing a process's priority the longer it waits.

> [!question]- Preemptive vs non-preemptive priority scheduling?
> Preemptive: a newly arrived higher-priority process immediately takes the CPU. Non-preemptive: it waits until the running process finishes or blocks.

> [!question]- What is aging?
> A technique that gradually raises the priority of processes that have waited a long time, ensuring they eventually run.

---
[[os-017-round-robin-rr-scheduling|← Prev]] · [[00-os-index|Operating Systems]] · [[os-019-multilevel-queue-mlq-scheduling|Next →]]
