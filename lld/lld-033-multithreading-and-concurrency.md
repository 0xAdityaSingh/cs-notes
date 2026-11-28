---
course: Low-Level Design
module: 7
module_name: "Multithreading and Concurrency"
order: 33
title: "Multithreading and Concurrency"
difficulty: Core
tags: [lld, lld-module-7]
status: todo
---
# Multithreading and Concurrency

<span class="badge core">Core</span> <span class="badge topic">Low-Level Design</span> <span class="badge topic">Module 7: Multithreading and Concurrency</span>

> [!abstract] Concept
> **Multithreading** lets one program run several tasks at the same time inside a single process. In LLD interviews it shows up whenever a design has shared state touched by many callers: a parking lot with several entry gates, a logger written to by every request thread, a wallet debited by concurrent payments.
>
> The OS view (scheduling, kernel threads) is covered in [[os-028-threads-in-operating-system|Threads in OS]] and [[os-035-concurrency-vs-parallelism|Concurrency vs Parallelism]]. Here the focus is on **writing correct concurrent classes** in C++17 with `std::thread`, `std::mutex`, `std::condition_variable`, `std::atomic` and `std::future`.

## Key Points

- **Concurrency** = structuring work as independent tasks; **parallelism** = actually running them at the same time on multiple cores.
- Use threads for **I/O-bound** work (waiting on network/disk) and **CPU-bound** work that can be split across cores.
- Every piece of **shared mutable state** needs a strategy: lock it, make it atomic, make it immutable, or confine it to one thread.
- Common bugs: **race conditions**, **deadlocks**, **starvation**, **lost wakeups**, and data races (undefined behaviour in C++).
- Prefer higher-level tools (thread pools, futures, concurrent queues) over raw threads in production code.
- In an interview, say out loud which methods can be called concurrently and how each shared field is protected.

## Example

```mermaid
flowchart LR
    R1[Request thread 1] --> S[(Shared state: counters, maps, queues)]
    R2[Request thread 2] --> S
    R3[Request thread 3] --> S
    S --> P{Protection strategy}
    P --> M[Mutex]
    P --> A[Atomic]
    P --> I[Immutable data]
    P --> C[Thread confinement]
```

## Interview Questions

> [!question]- Why do LLD interviewers ask about thread safety?
> Real systems serve many requests at once. A design like a booking system or a rate limiter is wrong if two concurrent callers can double-book a seat or exceed a limit, so the interviewer wants to see you identify shared state and protect it.

> [!question]- Concurrency vs parallelism?
> Concurrency is about dealing with many tasks at once (they may interleave on one core); parallelism is about doing many tasks at the same instant on multiple cores. A concurrent design enables parallelism but doesn't require it.

> [!question]- What are the main ways to make shared state safe?
> Guard it with a mutex, use atomic operations for simple values, make it immutable so it can be shared freely, or confine it to a single thread and communicate by passing messages.

---
[[lld-032-memento-pattern|← Prev]] · [[00-lld-index|Low-Level Design]] · [[lld-034-creating-and-managing-threads|Next →]]
