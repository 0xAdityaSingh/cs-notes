---
course: Operating Systems
module: 3
module_name: "CPU Scheduling Algorithms in Operating System"
order: 12
title: "CPU Scheduling Basics"
difficulty: Basic
tags: [os, os-module-3]
status: todo
---
# CPU Scheduling Basics

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 3: CPU Scheduling Algorithms in Operating System</span>

> [!abstract] Concept
> **CPU scheduling** decides which ready process gets the CPU next. Processes alternate between **CPU bursts** and **I/O bursts**, and the scheduler's job is to use the CPU well while keeping response times low. Schedulers can be **preemptive** (the OS can take the CPU away) or **non-preemptive** (a process keeps it until it blocks or finishes).

## Key Points

- **Arrival Time (AT)**, **Burst Time (BT)**, **Completion Time (CT)**.
- **Turnaround Time (TAT) = CT − AT**.
- **Waiting Time (WT) = TAT − BT**.
- **Response Time (RT) = first time on CPU − AT**.
- Goals: maximise **CPU utilisation** and **throughput**; minimise TAT, WT and RT.
- Scheduling decisions happen when a process: switches running→waiting, running→ready, waiting→ready, or terminates.
- Only the 1st and 4th happen in non-preemptive scheduling.

## Example

| Process | AT | BT | CT | TAT = CT − AT | WT = TAT − BT |
|---|---|---|---|---|---|
| P1 | 0 | 4 | 4 | 4 | 0 |
| P2 | 1 | 3 | 7 | 6 | 3 |

## Interview Questions

> [!question]- Define turnaround time, waiting time and response time.
> Turnaround = completion − arrival. Waiting = turnaround − burst (time spent in the ready queue). Response = first time the process gets the CPU − arrival.

> [!question]- Preemptive vs non-preemptive scheduling?
> Preemptive: the OS can interrupt a running process (time slice, higher priority arrival). Non-preemptive: a process runs until it blocks or terminates.

> [!question]- What are the criteria for a good scheduling algorithm?
> High CPU utilisation and throughput, low turnaround, waiting and response times, and fairness (no starvation).

---
[[os-011-context-switching-in-os|← Prev]] · [[00-os-index|Operating Systems]] · [[os-013-first-come-first-serve-fcfs-scheduling|Next →]]
