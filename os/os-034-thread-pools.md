---
course: Operating Systems
module: 5
module_name: "Threads and Multithreading in Operating System"
order: 34
title: "Thread Pools"
difficulty: Core
tags: [os, os-module-5]
status: todo
---
# Thread Pools

<span class="badge core">Core</span> <span class="badge topic">Operating Systems</span> <span class="badge topic">Module 5: Threads and Multithreading in Operating System</span>

> [!abstract] Concept
> A **thread pool** creates a fixed set of worker threads **up front** and reuses them to run many short tasks from a **task queue**. This avoids the cost of creating and destroying a thread per task, and caps how many threads run at once.

## Key Points

- Workers loop: take a task from the queue → run it → repeat.
- Benefits: lower latency (no thread creation per task), bounded resource use, easier load control.
- Pool size: ≈ number of cores for CPU-bound work; more for I/O-bound work.
- The queue is shared, so it needs a mutex + condition variable (or a lock-free queue).
- Used in web servers, databases, Java `ExecutorService`, and C# `ThreadPool`.
- Watch out for: deadlocks when tasks wait on other tasks in the same pool, and unbounded queues.

## Example

```mermaid
flowchart LR
    T[Incoming tasks] --> Q[(Task queue)]
    Q --> W1[Worker 1]
    Q --> W2[Worker 2]
    Q --> W3[Worker 3]
```

## Interview Questions

> [!question]- Why use a thread pool instead of creating a thread per request?
> Thread creation and destruction is expensive, and unbounded threads can exhaust memory. A pool reuses threads and limits concurrency.

> [!question]- How do you choose the size of a thread pool?
> For CPU-bound tasks, about the number of cores. For I/O-bound tasks, larger, roughly cores × (1 + wait time / compute time).

> [!question]- What synchronization does a thread pool need?
> A thread-safe task queue, typically a mutex with condition variables so idle workers sleep until a task arrives.

---
[[os-033-posix-threads|← Prev]] · [[00-os-index|Operating Systems]] · [[os-035-concurrency-vs-parallelism|Next →]]
