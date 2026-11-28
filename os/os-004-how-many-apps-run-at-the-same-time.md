---
course: Operating Systems
module: 1
module_name: "Operating System Basics and OS Introduction"
order: 4
title: "How Many Apps Run at the Same Time?"
difficulty: Basic
tags: [os, os-module-1]
status: todo
---
# How Many Apps Run at the Same Time?

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 1: Operating System Basics and OS Introduction</span>

> [!abstract] Concept
> A single CPU core runs **one instruction stream at a time**, yet you can have a browser, music and an editor all running together. The OS creates this illusion with **time-sharing**: it switches the CPU between processes so quickly (every few milliseconds) that they all appear to run at once. With multiple cores, several processes really do run in parallel.

## Key Points

- **Concurrency:** many tasks make progress by interleaving on one core.
- **Parallelism:** multiple cores execute tasks at literally the same time.
- A **context switch** saves one process's state and restores another's.
- Most processes spend much of their time **waiting for I/O**, so the CPU is free to run others.
- The number of runnable apps isn't limited by core count, but by memory and scheduling overhead.
- Too many processes can cause **thrashing** (constant swapping) and slow everything down.

## Example

One core, 10 ms time slices:

![[gantt-9d821129.svg]]

## Interview Questions

> [!question]- How can a single-core CPU run multiple applications at once?
> Through time-sharing: the scheduler gives each process a short time slice and context-switches between them so fast that they appear simultaneous.

> [!question]- What is the difference between concurrency and parallelism?
> Concurrency is multiple tasks in progress over overlapping time periods (possibly interleaved on one core). Parallelism is multiple tasks executing at the same instant on different cores.

> [!question]- What limits how many processes a system can run?
> Mainly memory, plus scheduling and context-switch overhead and OS limits (e.g. max PIDs). Beyond a point, thrashing makes the system unusable.

---
[[os-003-what-happens-when-we-open-an-app|← Prev]] · [[00-os-index|Operating Systems]] · [[os-005-os-and-protection|Next →]]
