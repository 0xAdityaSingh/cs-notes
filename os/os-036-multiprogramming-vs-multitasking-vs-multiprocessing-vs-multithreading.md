---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 36
title: "Multiprogramming vs Multitasking vs Multiprocessing vs Multithreading"
difficulty: Core
tags: [os, os-module-5]
status: todo
---
# Multiprogramming vs Multitasking vs Multiprocessing vs Multithreading

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> These four terms are often confused. **Multiprogramming** keeps several programs in memory so the CPU always has work. **Multitasking** adds time-slicing for interactive use. **Multiprocessing** means multiple CPUs. **Multithreading** means multiple threads within one process.

## Key Points

- **Multiprogramming:** several jobs in memory; when one waits for I/O, the CPU switches to another. Goal: CPU utilisation.
- **Multitasking (time-sharing):** multiprogramming + time slices, so users get fast interactive response.
- **Multiprocessing:** two or more CPUs/cores run processes in parallel. Goal: throughput.
- **Multithreading:** one process split into multiple threads that run concurrently.
- Modern systems do all four at once.

## Example

| Term | Unit | Needs multiple CPUs? | Main goal |
|---|---|---|---|
| Multiprogramming | Programs/jobs | No | Keep the CPU busy |
| Multitasking | Tasks/processes | No | Responsiveness |
| Multiprocessing | Processors | Yes | Parallel throughput |
| Multithreading | Threads in a process | No (benefits from it) | Concurrency within an app |

## Interview Questions

> [!question]- Difference between multiprogramming and multitasking?
> Multiprogramming switches jobs only when the running one blocks, to maximise CPU use. Multitasking also preempts using time slices, giving interactive responsiveness.

> [!question]- Difference between multiprocessing and multithreading?
> Multiprocessing uses multiple CPUs or cores (or multiple processes); multithreading runs multiple threads inside one process sharing its memory.

> [!question]- Can a single-core system do multitasking?
> Yes, through time-sharing: rapid context switching between tasks.

---
[[os-035-concurrency-vs-parallelism|← Prev]] · [[00-os-index|Operating Systems]] · [[os-037-thread-safety-reentrancy-and-race-condition|Next →]]
