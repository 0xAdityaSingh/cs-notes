---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 35
title: "Concurrency vs Parallelism"
difficulty: Basic
tags: [os, os-module-5]
status: todo
---
# Concurrency vs Parallelism

<span class="badge basic">Basic</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> **Concurrency** is about **dealing with** many tasks at once: their lifetimes overlap, even if they take turns on one core. **Parallelism** is about **doing** many tasks at the same instant on multiple cores. A program can be concurrent without being parallel, and parallel execution is one way to run concurrent work.

## Key Points

- Concurrency is a property of program **structure**; parallelism is a property of **execution**.
- Single core: concurrency via interleaving; no parallelism.
- Multicore: concurrent tasks can also run in parallel.
- Concurrency helps **responsiveness** and I/O overlap; parallelism helps **throughput** for CPU-heavy work.
- Both raise shared-state problems (races) when tasks share data.

## Example

**Concurrency** (one core, interleaved):

![[gantt-a82af5e8.svg]]

**Parallelism** (two cores, same time):

![[gantt-97e16c5f.svg]]

## Interview Questions

> [!question]- Concurrency vs parallelism?
> Concurrency means multiple tasks are in progress in overlapping time periods, possibly interleaved. Parallelism means multiple tasks execute simultaneously on different processors.

> [!question]- Can you have concurrency without parallelism?
> Yes, e.g. multiple threads time-sliced on a single core.

> [!question]- Can you have parallelism without concurrency?
> Yes, in a sense: data parallelism (SIMD, or splitting one loop across cores) executes in parallel without independently progressing tasks.

---
[[os-034-thread-pools|← Prev]] · [[00-os-index|Operating Systems]] · [[os-036-multiprogramming-vs-multitasking-vs-multiprocessing-vs-multithreading|Next →]]
