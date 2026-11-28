---
course: Operating Systems
module: 4
module_name: "Kernel, OS Structures, and Advanced Scheduling"
order: 22
title: "Types of Operating Systems"
difficulty: Basic
tags: [os, os-module-4]
status: todo
---
# Types of Operating Systems

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 4: Kernel, OS Structures, and Advanced Scheduling</span>

> [!abstract] Concept
> Operating systems are designed around different goals, which gives several **types**: from early **batch** systems to **multiprogramming**, **time-sharing**, **real-time**, **distributed**, **network**, **embedded** and **mobile** OSes.

## Key Points

- **Batch OS:** jobs with similar needs are grouped and run without user interaction (early mainframes).
- **Multiprogramming OS:** several jobs in memory; the CPU switches when one waits for I/O.
- **Time-sharing (multitasking) OS:** short time slices give many users interactive response (UNIX, Linux).
- **Real-time OS (RTOS):** guarantees deadlines. **Hard** real-time (missing a deadline = failure, e.g. airbag) vs **soft** real-time (occasional misses OK, e.g. video streaming).
- **Distributed OS:** many networked machines appear as one system.
- **Network OS:** machines share resources (files, printers) over a network (e.g. Windows Server).
- **Embedded / mobile OS:** constrained hardware, power-aware (FreeRTOS, Android, iOS).

## Interview Questions

> [!question]- Difference between hard and soft real-time systems?
> Hard real-time systems must always meet deadlines; a missed deadline is a system failure (pacemakers, avionics). Soft real-time systems try to meet deadlines, and occasional misses only degrade quality (multimedia).

> [!question]- Difference between multiprogramming and time-sharing?
> Multiprogramming keeps several jobs in memory to maximise CPU utilisation, switching when a job blocks. Time-sharing extends this with short time slices to give each interactive user fast response.

> [!question]- What is a distributed operating system?
> An OS that manages a collection of independent networked computers and makes them appear to users as a single coherent system.

---
[[os-021-kernel-in-os|← Prev]] · [[00-os-index|Operating Systems]] · [[os-023-types-of-kernel-structures|Next →]]
