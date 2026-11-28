---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 28
title: "Threads in Operating System"
difficulty: Core
tags: [os, os-module-5]
status: todo
---
# Threads in Operating System

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> A **thread** is the smallest unit of CPU execution. A process can contain **multiple threads** that run concurrently, sharing the process's code, data and resources, while each thread keeps its own **program counter, registers and stack**. Multithreading lets one program do several things at once, such as a browser loading a page while you scroll.

## Key Points

- Each thread has: a thread ID, program counter, register set, stack (and **thread-local storage**).
- Threads share: code, global data, heap, open files and signal handlers.
- Benefits: **responsiveness**, **resource sharing**, **economy** (cheap creation/switching), **scalability** on multicore.
- Downsides: shared data needs **synchronization**; a bug in one thread affects the whole process.
- The OS schedules threads (in kernel-thread models), not processes.

## Interview Questions

> [!question]- What is a thread?
> A lightweight unit of execution within a process, with its own program counter, registers and stack, but sharing the process's memory and resources with its other threads.

> [!question]- What are the benefits of multithreading?
> Better responsiveness, easy resource sharing, cheaper creation and context switching than processes, and the ability to use multiple cores in parallel.

> [!question]- What does each thread have of its own?
> Thread ID, program counter, register set, stack, and thread-local storage.

---
[[os-027-cpu-affinity-cache-locality-and-numa|← Prev]] · [[00-os-index|Operating Systems]] · [[os-029-threads-vs-processes|Next →]]
